import fs from 'fs';
import path from 'path';

export interface QueueItem {
  id: string;
  realmId: string;
  title: string;
  mediaPath: string;
  mediaType: 'REELS' | 'VIDEO' | 'CAROUSEL' | 'IMAGE';
  caption: string;
  hashtags: string[];
  scheduledTime?: string;
  status: 'pending' | 'processing' | 'published' | 'failed' | 'paused';
  retryCount: number;
  maxRetries: number;
  publishedPostId?: string;
  errorMessage?: string;
  createdAt: string;
  updatedAt: string;
}

export interface PostQueueStore {
  version: string;
  lastRun?: string;
  rateLimitSafetyMinutes: number;
  items: QueueItem[];
}

const QUEUE_FILE = path.resolve(process.cwd(), 'marketing/instagram/post_queue.json');

export function loadQueue(): PostQueueStore {
  if (fs.existsSync(QUEUE_FILE)) {
    try {
      const data = fs.readFileSync(QUEUE_FILE, 'utf-8');
      return JSON.parse(data) as PostQueueStore;
    } catch {
      // Fallback
    }
  }
  return {
    version: '1.0.0',
    rateLimitSafetyMinutes: 45,
    items: [],
  };
}

export function saveQueue(store: PostQueueStore): void {
  const dir = path.dirname(QUEUE_FILE);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  fs.writeFileSync(QUEUE_FILE, JSON.stringify(store, null, 2), 'utf-8');
}

export function enqueuePost(item: Omit<QueueItem, 'id' | 'status' | 'retryCount' | 'maxRetries' | 'createdAt' | 'updatedAt'>): QueueItem {
  const store = loadQueue();

  // Deduplication check: prevent identical caption or identical title
  const duplicate = store.items.find(
    existing => (existing.title === item.title && existing.status !== 'failed') ||
                (existing.caption.substring(0, 40) === item.caption.substring(0, 40) && existing.status !== 'failed')
  );

  if (duplicate) {
    throw new Error(`Duplicate post detected: "${item.title}" is already queued or published with status [${duplicate.status}]`);
  }

  const now = new Date().toISOString();
  const newItem: QueueItem = {
    ...item,
    id: `ig-post-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
    status: 'pending',
    retryCount: 0,
    maxRetries: 3,
    createdAt: now,
    updatedAt: now,
  };

  store.items.push(newItem);
  saveQueue(store);
  return newItem;
}

export function getNextPendingItem(): QueueItem | null {
  const store = loadQueue();
  return store.items.find(item => item.status === 'pending') || null;
}

export function updateItemStatus(id: string, updates: Partial<QueueItem>): void {
  const store = loadQueue();
  const index = store.items.findIndex(item => item.id === id);
  if (index >= 0) {
    store.items[index] = {
      ...store.items[index],
      ...updates,
      updatedAt: new Date().toISOString(),
    };
    saveQueue(store);
  }
}
