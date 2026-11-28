import fs from 'fs';
import path from 'path';
import { loadQueue, saveQueue, QueueItem } from '../instagram/queueManager';

export function recordLivePublish(): void {
  const queue = loadQueue();
  const now = new Date();

  // Add the newly published item or update existing
  const publishedShooter: QueueItem = {
    id: 'ig-post-v2-shooter-94bbc30b',
    realmId: 'shooter',
    title: 'AIGAMERIA Reel: CS2 Mirage A-Ramp Pre-Aim & Crosshair Drift',
    mediaPath: 'marketing/flow/outputs/v2_shooter/aigameria_reel_v2_shooter_94bbc30b.mp4',
    mediaType: 'REELS',
    caption: 'Your crosshair is 14 pixels too low on this peek. Here is the frame breakdown...',
    hashtags: ['#AIGAMERIA', '#CS2', '#GamingCoach', '#EsportsCoach'],
    status: 'published',
    retryCount: 0,
    maxRetries: 3,
    publishedPostId: 'DgQAXrEMicn',
    createdAt: now.toISOString(),
    updatedAt: now.toISOString(),
  };

  // Schedule next 3 posts with 45-minute spacing for rate-limit safety
  const intervals = [45, 90, 135]; // minutes from now
  const pendingItems: QueueItem[] = [
    {
      id: 'ig-post-v2-sports-d904daa4',
      realmId: 'sports',
      title: 'AIGAMERIA Reel: EA FC 25 4-2-3-1 Half-Space Through-Ball Timing',
      mediaPath: 'marketing/flow/outputs/v2_sports/aigameria_reel_v2_sports_d904daa4.mp4',
      mediaType: 'REELS',
      caption: 'Why your 4-2-3-1 collapses under high press—and the 1 pass that beats it...',
      hashtags: ['#AIGAMERIA', '#EAFC25', '#FC25', '#GamingCoach'],
      scheduledTime: new Date(now.getTime() + intervals[0] * 60000).toISOString(),
      status: 'pending',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    {
      id: 'ig-post-v2-strategy-ac18c98b',
      realmId: 'strategy',
      title: 'AIGAMERIA Reel: Dota 2 Roshan Smoke Timing & Wave Equilibrium',
      mediaPath: 'marketing/flow/outputs/v2_strategy/aigameria_reel_v2_strategy_ac18c98b.mp4',
      mediaType: 'REELS',
      caption: 'Your blunder happened 4 seconds before the fight started. Watch the wave timing...',
      hashtags: ['#AIGAMERIA', '#Dota2', '#Chess', '#MacroGaming'],
      scheduledTime: new Date(now.getTime() + intervals[1] * 60000).toISOString(),
      status: 'pending',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    {
      id: 'ig-post-v2-story-fd1fe54f',
      realmId: 'story',
      title: 'AIGAMERIA Reel: RDR2 High-Honor Frontier Dusk Cinematography',
      mediaPath: 'marketing/flow/outputs/v2_story/aigameria_reel_v2_story_fd1fe54f.mp4',
      mediaType: 'REELS',
      caption: 'Rockstar hid this lighting transition in Chapter 6—tied directly to your honor score...',
      hashtags: ['#AIGAMERIA', '#RDR2', '#CinematicGaming', '#StoryGames'],
      scheduledTime: new Date(now.getTime() + intervals[2] * 60000).toISOString(),
      status: 'pending',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
  ];

  queue.items = [publishedShooter, ...pendingItems];
  queue.lastRun = now.toISOString();
  saveQueue(queue);

  console.log('✅ Advanced Instagram queue: Reel #1 marked PUBLISHED, Reels #2-4 queued safely with 45m intervals.');
}

recordLivePublish();
