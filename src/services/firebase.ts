import { initializeApp, getApps, type FirebaseApp } from 'firebase/app';
import {
  getAuth,
  connectAuthEmulator,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  signInWithPopup,
  GoogleAuthProvider,
  signInAnonymously,
  signOut,
  sendPasswordResetEmail,
  onAuthStateChanged,
  updateProfile,
  type User,
  type Auth,
} from 'firebase/auth';
import {
  getFirestore,
  connectFirestoreEmulator,
  doc,
  setDoc,
  getDoc,
  collection,
  addDoc,
  query,
  where,
  getDocs,
  orderBy,
  limit,
  type Firestore,
} from 'firebase/firestore';
import {
  getStorage,
  connectStorageEmulator,
  ref,
  uploadBytes,
  getDownloadURL,
  type FirebaseStorage,
} from 'firebase/storage';

const env = typeof import.meta !== 'undefined' && import.meta.env ? import.meta.env : (process.env as unknown as Record<string, string | undefined>);

const firebaseConfig = {
  apiKey: env.VITE_FIREBASE_API_KEY || 'AIzaSyAigameriaLocalDemoKey00000000',
  authDomain: env.VITE_FIREBASE_AUTH_DOMAIN || 'aigameria-prod.firebaseapp.com',
  projectId: env.VITE_FIREBASE_PROJECT_ID || 'aigameria-prod',
  storageBucket: env.VITE_FIREBASE_STORAGE_BUCKET || 'aigameria-prod.appspot.com',
  messagingSenderId: env.VITE_FIREBASE_MESSAGING_SENDER_ID || '1029384756',
  appId: env.VITE_FIREBASE_APP_ID || '1:1029384756:web:a1b2c3d4e5f6',
};

export const isFirebaseConfigured = Boolean(
  env.VITE_FIREBASE_API_KEY &&
  env.VITE_FIREBASE_API_KEY !== 'AIzaSyAigameriaLocalDemoKey00000000'
);

let app: FirebaseApp | null = null;
let auth: Auth | null = null;
let db: Firestore | null = null;
let storage: FirebaseStorage | null = null;

try {
  app = getApps().length === 0 ? initializeApp(firebaseConfig) : getApps()[0];
  auth = getAuth(app);
  db = getFirestore(app);
  storage = getStorage(app);

  if (env.VITE_USE_FIREBASE_EMULATOR === 'true') {
    connectAuthEmulator(auth, 'http://localhost:9099', { disableWarnings: true });
    connectFirestoreEmulator(db, 'localhost', 8080);
    connectStorageEmulator(storage, 'localhost', 9199);
  }
} catch (err) {
  console.warn('[Firebase] Running in resilient offline mode:', err);
}

// Local mock storage for offline / zero-credential mode
const inMemoryStore = new Map<string, string>();

function safeStorageGet(key: string): string | null {
  try {
    if (typeof localStorage !== 'undefined') {
      return localStorage.getItem(key);
    }
  } catch {
    // ignore
  }
  return inMemoryStore.get(key) || null;
}

function safeStorageSet(key: string, val: string): void {
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem(key, val);
      return;
    }
  } catch {
    // ignore
  }
  inMemoryStore.set(key, val);
}

function safeStorageRemove(key: string): void {
  try {
    if (typeof localStorage !== 'undefined') {
      localStorage.removeItem(key);
      return;
    }
  } catch {
    // ignore
  }
  inMemoryStore.delete(key);
}

const LOCAL_STORAGE_USER_KEY = 'aigameria_auth_user_v1';
const LOCAL_STORAGE_PROFILES_KEY = 'aigameria_profiles_v1';
const LOCAL_STORAGE_MATCHES_KEY = 'aigameria_matches_v1';

export interface AuthUserProfile {
  uid: string;
  email: string | null;
  displayName: string | null;
  photoURL: string | null;
  isAnonymous: boolean;
  tier?: string;
  rating?: number;
  createdAt?: string;
}

function getStoredLocalUser(): AuthUserProfile | null {
  try {
    const raw = safeStorageGet(LOCAL_STORAGE_USER_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

function setStoredLocalUser(user: AuthUserProfile | null) {
  try {
    if (user) {
      safeStorageSet(LOCAL_STORAGE_USER_KEY, JSON.stringify(user));
    } else {
      safeStorageRemove(LOCAL_STORAGE_USER_KEY);
    }
  } catch {
    // Ignore storage quota
  }
}

// Authentication Helpers
export async function signUpWithEmail(email: string, pass: string, displayName: string): Promise<AuthUserProfile> {
  if (auth && isFirebaseConfigured) {
    const cred = await createUserWithEmailAndPassword(auth, email, pass);
    await updateProfile(cred.user, { displayName });
    const profile: AuthUserProfile = {
      uid: cred.user.uid,
      email: cred.user.email,
      displayName: cred.user.displayName || displayName,
      photoURL: cred.user.photoURL,
      isAnonymous: false,
    };
    await saveUserProfile(profile.uid, profile);
    return profile;
  }
  // Local zero-cost fallback
  const mockUser: AuthUserProfile = {
    uid: `local_usr_${Date.now()}`,
    email,
    displayName,
    photoURL: null,
    isAnonymous: false,
    tier: 'NOVICE',
    rating: 1200,
    createdAt: new Date().toISOString(),
  };
  setStoredLocalUser(mockUser);
  return mockUser;
}

export async function loginWithEmail(email: string, pass: string): Promise<AuthUserProfile> {
  if (auth && isFirebaseConfigured) {
    const cred = await signInWithEmailAndPassword(auth, email, pass);
    return {
      uid: cred.user.uid,
      email: cred.user.email,
      displayName: cred.user.displayName,
      photoURL: cred.user.photoURL,
      isAnonymous: cred.user.isAnonymous,
    };
  }
  const existing = getStoredLocalUser();
  if (existing && existing.email === email) {
    return existing;
  }
  const user: AuthUserProfile = {
    uid: `local_usr_${Date.now()}`,
    email,
    displayName: email.split('@')[0],
    photoURL: null,
    isAnonymous: false,
    rating: 1250,
  };
  setStoredLocalUser(user);
  return user;
}

export async function loginWithGoogle(): Promise<AuthUserProfile> {
  if (auth && isFirebaseConfigured) {
    const provider = new GoogleAuthProvider();
    const cred = await signInWithPopup(auth, provider);
    const profile: AuthUserProfile = {
      uid: cred.user.uid,
      email: cred.user.email,
      displayName: cred.user.displayName,
      photoURL: cred.user.photoURL,
      isAnonymous: false,
    };
    await saveUserProfile(profile.uid, profile);
    return profile;
  }
  const mockUser: AuthUserProfile = {
    uid: `google_demo_${Date.now()}`,
    email: 'gamer@aigameria.com',
    displayName: 'Aigameria Champion',
    photoURL: 'https://images.unsplash.com/photo-1566492031773-4f4e44671857?w=150',
    isAnonymous: false,
    tier: 'PRO',
    rating: 1650,
  };
  setStoredLocalUser(mockUser);
  return mockUser;
}

export async function loginAsGuest(): Promise<AuthUserProfile> {
  if (auth && isFirebaseConfigured) {
    const cred = await signInAnonymously(auth);
    return {
      uid: cred.user.uid,
      email: null,
      displayName: 'Guest Operative',
      photoURL: null,
      isAnonymous: true,
      tier: 'RECRUIT',
      rating: 1000,
    };
  }
  const guest: AuthUserProfile = {
    uid: `guest_${Math.random().toString(36).substring(2, 9)}`,
    email: null,
    displayName: 'Guest Operative',
    photoURL: null,
    isAnonymous: true,
    tier: 'RECRUIT',
    rating: 1000,
    createdAt: new Date().toISOString(),
  };
  setStoredLocalUser(guest);
  return guest;
}

export async function logoutUser(): Promise<void> {
  if (auth && isFirebaseConfigured) {
    await signOut(auth);
  }
  setStoredLocalUser(null);
}

export async function sendPasswordReset(email: string): Promise<void> {
  if (auth && isFirebaseConfigured) {
    await sendPasswordResetEmail(auth, email);
  }
}

export function subscribeToAuth(callback: (user: AuthUserProfile | null) => void): () => void {
  if (auth && isFirebaseConfigured) {
    return onAuthStateChanged(auth, (fbUser: User | null) => {
      if (fbUser) {
        callback({
          uid: fbUser.uid,
          email: fbUser.email,
          displayName: fbUser.displayName,
          photoURL: fbUser.photoURL,
          isAnonymous: fbUser.isAnonymous,
        });
      } else {
        callback(null);
      }
    });
  }
  // Immediately emit stored local user
  callback(getStoredLocalUser());
  const handler = () => callback(getStoredLocalUser());
  if (typeof window !== 'undefined') {
    window.addEventListener('storage', handler);
    return () => window.removeEventListener('storage', handler);
  }
  return () => {};
}

// Firestore Database & Schemas
export async function saveUserProfile(uid: string, data: Partial<AuthUserProfile>): Promise<void> {
  if (db && isFirebaseConfigured) {
    const refDoc = doc(db, 'profiles', uid);
    await setDoc(refDoc, data, { merge: true });
    return;
  }
  const raw = safeStorageGet(LOCAL_STORAGE_PROFILES_KEY) || '{}';
  const profiles = JSON.parse(raw);
  profiles[uid] = { ...(profiles[uid] || {}), ...data, updatedAt: new Date().toISOString() };
  safeStorageSet(LOCAL_STORAGE_PROFILES_KEY, JSON.stringify(profiles));
}

export async function getUserProfile(uid: string): Promise<AuthUserProfile | null> {
  if (db && isFirebaseConfigured) {
    const refDoc = doc(db, 'profiles', uid);
    const snap = await getDoc(refDoc);
    return snap.exists() ? (snap.data() as AuthUserProfile) : null;
  }
  const raw = safeStorageGet(LOCAL_STORAGE_PROFILES_KEY) || '{}';
  const profiles = JSON.parse(raw);
  return profiles[uid] || null;
}

export async function recordMatchHistory(userId: string, matchData: Record<string, unknown>): Promise<string> {
  const matchId = `match_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`;
  if (db && isFirebaseConfigured) {
    const refCol = collection(db, 'match_histories');
    await addDoc(refCol, { ...matchData, userId, createdAt: new Date().toISOString() });
    return matchId;
  }
  const raw = safeStorageGet(LOCAL_STORAGE_MATCHES_KEY) || '[]';
  const matches = JSON.parse(raw);
  matches.unshift({ ...matchData, matchId, userId, createdAt: new Date().toISOString() });
  safeStorageSet(LOCAL_STORAGE_MATCHES_KEY, JSON.stringify(matches.slice(0, 50)));
  return matchId;
}

export async function getLeaderboard(gameId: string): Promise<Array<{ rank: number; name: string; rating: number; tier: string }>> {
  if (db && isFirebaseConfigured) {
    try {
      const q = query(collection(db, 'leaderboards', gameId, 'ranks'), orderBy('rating', 'desc'), limit(10));
      const snap = await getDocs(q);
      return snap.docs.map((d, index) => ({
        rank: index + 1,
        ...(d.data() as { name: string; rating: number; tier: string }),
      }));
    } catch {
      // Fallback
    }
  }
  return [
    { rank: 1, name: 'S1mple_Ghost', rating: 2840, tier: 'GRANDMASTER' },
    { rank: 2, name: 'Faker_Reborn', rating: 2795, tier: 'MASTER' },
    { rank: 3, name: 'Aigameria_Zero', rating: 2710, tier: 'ELITE' },
    { rank: 4, name: 'Vortex_Rider', rating: 2650, tier: 'DIAMOND' },
    { rank: 5, name: 'CyberSamurai', rating: 2580, tier: 'PLATINUM' },
  ];
}

// Storage Helpers
export async function uploadUserAvatar(userId: string, file: File): Promise<string> {
  if (storage && isFirebaseConfigured) {
    const fileRef = ref(storage, `avatars/${userId}/${file.name}`);
    await uploadBytes(fileRef, file);
    return await getDownloadURL(fileRef);
  }
  // Local base64 simulation
  return new Promise((resolve) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result as string);
    reader.readAsDataURL(file);
  });
}

export async function uploadEvidenceFile(userId: string, file: File, matchId: string): Promise<string> {
  if (storage && isFirebaseConfigured) {
    const fileRef = ref(storage, `evidence/${userId}/${matchId}_${file.name}`);
    await uploadBytes(fileRef, file);
    return await getDownloadURL(fileRef);
  }
  return new Promise((resolve) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result as string);
    reader.readAsDataURL(file);
  });
}
