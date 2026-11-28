/**
 * Lightweight client-side behavioral tracking (localStorage) for AIGAMERIA Search.
 * Tracks user preferences without login:
 * - recent_games: list of game IDs clicked or viewed, ordered by recency/frequency.
 * - recent_queries: recent search queries.
 * - preferred_platform: 'ps5' | 'xbox' | 'pc' | 'mobile'.
 */

const STORAGE_KEYS = {
  RECENT_GAMES: 'aigameria_recent_games',
  RECENT_QUERIES: 'aigameria_recent_queries',
  PREFERRED_PLATFORM: 'aigameria_preferred_platform',
} as const;

export interface UserSearchPreferences {
  preferredGames: string[];
  recentQueries: string[];
  preferredPlatform: string;
}

export function getStoredRecentGames(): string[] {
  try {
    if (typeof window === 'undefined') return [];
    const raw = window.localStorage.getItem(STORAGE_KEYS.RECENT_GAMES);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed.filter(Boolean) : [];
  } catch {
    return [];
  }
}

export function trackRecentGame(gameId: string): void {
  try {
    if (typeof window === 'undefined' || !gameId) return;
    const current = getStoredRecentGames();
    const normalized = gameId.toLowerCase().trim();
    // Move to front, cap at 10
    const updated = [normalized, ...current.filter((g) => g !== normalized)].slice(0, 10);
    window.localStorage.setItem(STORAGE_KEYS.RECENT_GAMES, JSON.stringify(updated));
  } catch {
    // Graceful fallback on private browsing or quota limits
  }
}

export function getStoredRecentQueries(): string[] {
  try {
    if (typeof window === 'undefined') return [];
    const raw = window.localStorage.getItem(STORAGE_KEYS.RECENT_QUERIES);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed.filter(Boolean) : [];
  } catch {
    return [];
  }
}

export function trackRecentQuery(query: string): void {
  try {
    if (typeof window === 'undefined' || !query) return;
    const trimmed = query.trim();
    if (trimmed.length < 2) return;
    const current = getStoredRecentQueries();
    const updated = [trimmed, ...current.filter((q) => q.toLowerCase() !== trimmed.toLowerCase())].slice(0, 10);
    window.localStorage.setItem(STORAGE_KEYS.RECENT_QUERIES, JSON.stringify(updated));
  } catch {
    // Graceful fallback
  }
}

export function getPreferredPlatform(): string {
  try {
    if (typeof window === 'undefined') return 'ps5';
    return window.localStorage.getItem(STORAGE_KEYS.PREFERRED_PLATFORM) || 'ps5';
  } catch {
    return 'ps5';
  }
}

export function setPreferredPlatform(platform: string): void {
  try {
    if (typeof window === 'undefined' || !platform) return;
    window.localStorage.setItem(STORAGE_KEYS.PREFERRED_PLATFORM, platform.toLowerCase().trim());
  } catch {
    // Graceful fallback
  }
}

export function getUserSearchPreferences(): UserSearchPreferences {
  return {
    preferredGames: getStoredRecentGames(),
    recentQueries: getStoredRecentQueries(),
    preferredPlatform: getPreferredPlatform(),
  };
}
