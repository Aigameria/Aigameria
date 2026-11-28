import fs from 'fs';
import path from 'path';
import { loadManifest, saveManifest, FlowAssetManifestItem } from './flowManifestManager';
import { loadQueue, saveQueue, QueueItem } from '../instagram/queueManager';

const DOWNLOADS_DIR = '/Users/mym1/.gemini/antigravity/brain/31722053-7853-4d63-923b-754d050d03d2/browser_sandbox/downloads';
const BASE_OUTPUTS = path.resolve(process.cwd(), 'marketing/flow/outputs');

const batch3Data = [
  {
    folder: 'v3_shooter',
    realmId: 'shooter',
    assetId: 'a82779b0',
    coverId: '99afc5b5',
    videoSrc: 'AIGAMERIA_web_application_tactic__a82779b0.mp4',
    coverSrc: 'AIGAMERIA_web_app_desktop_showcase_99afc5b5.jpg',
    videoDest: 'aigameria_reel_v3_shooter_a82779b0.mp4',
    coverDest: 'aigameria_cover_v3_shooter_99afc5b5.jpg',
    title: 'CS2 Inferno Banana Retake Utility & Spacing',
    hook: 'You are throwing this counter-flash wrong. Watch the CT smoke gap.',
    mistake: 'Entry flash pops 0.4s too early, leaving a one-way gap for the defender to hold off Tetris.',
    fix: 'Wait for the bounce audio cue before committing shoulder peek; pair with second-man high flash.',
    hashtags: ['#AIGAMERIA', '#CS2', '#CounterStrike2', '#GamingCoach', '#AimTraining', '#EsportsCoach', '#CS2Highlights'],
  },
  {
    folder: 'v3_sports',
    realmId: 'sports',
    assetId: '50ba6e49',
    coverId: '99169e5d',
    videoSrc: 'AIGAMERIA_web_application_finish__50ba6e49.mp4',
    coverSrc: 'Sports_tactics_dashboard_on_desktop_99169e5d.jpg',
    videoDest: 'aigameria_reel_v3_sports_50ba6e49.mp4',
    coverDest: 'aigameria_cover_v3_sports_99169e5d.jpg',
    title: 'EA FC 25 Green-Timed Finesse & Keeper Shift Detection',
    hook: 'The goalkeeper shifted early. This exact angle guarantees a goal.',
    mistake: 'Shooting near post when the goalkeeper weight is already committed across the six-yard box.',
    fix: 'Green-time the far-post driven finesse the moment the keeper shifts lateral weight.',
    hashtags: ['#AIGAMERIA', '#EAFC25', '#FC25', '#FIFA25', '#ProClubs', '#GamingCoach', '#UltimateTeam'],
  },
  {
    folder: 'v3_strategy',
    realmId: 'strategy',
    assetId: 'b82533cd',
    coverId: 'c5516495',
    videoSrc: 'Analytics_software_displaying_ch__b82533cd.mp4',
    coverSrc: 'Analytics_web_app_on_desktop_c5516495.jpg',
    videoDest: 'aigameria_reel_v3_strategy_b82533cd.mp4',
    coverDest: 'aigameria_cover_v3_strategy_c5516495.jpg',
    title: 'Chess & Dota 2 Knight Outpost Pin-and-Fork',
    hook: 'This knight outpost wins the game. Watch the legal move restriction.',
    mistake: 'Greedy trade in the center concessions the key d5 outpost to black.',
    fix: 'Lock the outpost with c4 support to permanently paralyze the kingside bishop.',
    hashtags: ['#AIGAMERIA', '#Chess', '#ChessTactics', '#Dota2', '#Grandmaster', '#MacroGaming', '#Esports'],
  },
  {
    folder: 'v3_story',
    realmId: 'story',
    assetId: 'e23a8d66',
    coverId: '6c1601ca',
    videoSrc: 'Application_analyzing_Red_Dead_R__e23a8d66.mp4',
    coverSrc: 'Analytics_web_app_displaying_dia__6c1601ca.jpg',
    videoDest: 'aigameria_reel_v3_story_e23a8d66.mp4',
    coverDest: 'aigameria_cover_v3_story_6c1601ca.jpg',
    title: 'RDR2 Narrative Crossroads & Dialogue Audio Cues',
    hook: 'Did you notice the subtle audio cue before this camp confrontation?',
    mistake: 'Committing dialogue choices before checking camp honor state triggers.',
    fix: 'Monitor ambient violin frequency shifts to unlock canonical high-honor responses.',
    hashtags: ['#AIGAMERIA', '#RDR2', '#RedDeadRedemption2', '#ArthurMorgan', '#CinematicGaming', '#GamingCommunity'],
  },
];

export function syncBatch3(): void {
  const manifest = loadManifest();
  const queue = loadQueue();
  const now = new Date();

  for (const item of batch3Data) {
    const destDir = path.join(BASE_OUTPUTS, item.folder);
    fs.mkdirSync(destDir, { recursive: true });

    // Copy video and cover
    const srcVideoPath = path.join(DOWNLOADS_DIR, item.videoSrc);
    const srcCoverPath = path.join(DOWNLOADS_DIR, item.coverSrc);
    const destVideoPath = path.join(destDir, item.videoDest);
    const destCoverPath = path.join(destDir, item.coverDest);

    if (fs.existsSync(srcVideoPath)) {
      fs.copyFileSync(srcVideoPath, destVideoPath);
    }
    if (fs.existsSync(srcCoverPath)) {
      fs.copyFileSync(srcCoverPath, destCoverPath);
    }

    // Write cross-posting text bundles
    const captionText = `${item.hook}\n\nInside @aigameria's live spatial web OS, our coaching engine isolates frame-level mistakes:\n\n❌ Mistake: ${item.mistake}\n✅ Actionable Fix: ${item.fix}\n\n⚡ Sub-tick telemetry & real frame windows\n🎯 Vector telestration on live gameplay\n🧠 100% deterministic local AI (powered by @google ADK)\n\n👉 Test your own gameplay for free right now: https://aigameria.com (Link in bio)\n💾 Save this breakdown for your next match!`;

    const hashtagsText = item.hashtags.join(' ');
    const shortsTitleText = `${item.hook.substring(0, 50)} | AIGAMERIA #Shorts`;
    const tiktokCaptionText = `${item.hook} 🤯 Full frame breakdown on aigameria.com #gaming #aicoach #aigameria #fyp #gamertok`;
    const xPostText = `${item.hook}\n\n❌ ${item.mistake}\n✅ ${item.fix}\n\nAnalyze your clips free in the live web app 👉 https://aigameria.com`;

    fs.writeFileSync(path.join(destDir, 'caption.txt'), captionText, 'utf-8');
    fs.writeFileSync(path.join(destDir, 'hashtags.txt'), hashtagsText, 'utf-8');
    fs.writeFileSync(path.join(destDir, 'shorts_title.txt'), shortsTitleText, 'utf-8');
    fs.writeFileSync(path.join(destDir, 'tiktok_caption.txt'), tiktokCaptionText, 'utf-8');
    fs.writeFileSync(path.join(destDir, 'x_post.txt'), xPostText, 'utf-8');

    // Register into Flow Manifest
    const manifestEntry: FlowAssetManifestItem = {
      id: `flow-v3-${item.realmId}-${item.assetId}`,
      realmId: item.realmId,
      title: `[Batch 3 Real App UI] ${item.title}`,
      hookAngle: item.hook,
      targetFeature: `AIGAMERIA ${item.realmId.toUpperCase()} Engine (${item.title})`,
      aspectRatio: '9:16',
      rawPrompt: `Rendered with Omni 1.2 Flash (720p, 8s, 9:16). Cover with Nano Banana Pro.`,
      status: 'rendered',
      localMediaPath: `marketing/flow/outputs/${item.folder}/${item.videoDest}`,
      thumbnailPath: `marketing/flow/outputs/${item.folder}/${item.coverDest}`,
      durationSeconds: 8,
      tags: [item.realmId, '9:16', 'omni-1.2-flash', 'batch-3', 'real-app-ui', 'rendered'],
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    };

    const idx = manifest.assets.findIndex(a => a.id === manifestEntry.id);
    if (idx >= 0) {
      manifest.assets[idx] = manifestEntry;
    } else {
      manifest.assets.unshift(manifestEntry);
    }
  }

  saveManifest(manifest);

  // Update Instagram Queue with Reel #2 marked published, Strategy next, and Batch 3 enqueued
  queue.items = [
    {
      id: 'ig-post-v2-shooter-94bbc30b',
      realmId: 'shooter',
      title: 'AIGAMERIA Reel #1: CS2 Mirage A-Ramp Pre-Aim & Crosshair Drift',
      mediaPath: 'marketing/flow/outputs/v2_shooter/aigameria_reel_v2_shooter_94bbc30b.mp4',
      mediaType: 'REELS',
      caption: 'Your crosshair is 14 pixels too low on this peek...',
      hashtags: ['#AIGAMERIA', '#CS2'],
      status: 'published',
      publishedPostId: 'DgQAXrEMicn',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    {
      id: 'ig-post-v2-sports-d904daa4',
      realmId: 'sports',
      title: 'AIGAMERIA Reel #2: EA FC 25 4-2-3-1 Half-Space Through-Ball Timing',
      mediaPath: 'marketing/flow/outputs/v2_sports/aigameria_reel_v2_sports_d904daa4.mp4',
      mediaType: 'REELS',
      caption: 'Why your 4-2-3-1 collapses under high press—and the 1 pass that beats it...',
      hashtags: ['#AIGAMERIA', '#EAFC25', '#FC25'],
      status: 'published',
      publishedPostId: 'DgScS5WhmW5',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    {
      id: 'ig-post-v2-strategy-ac18c98b',
      realmId: 'strategy',
      title: 'AIGAMERIA Reel #3: Dota 2 Roshan Smoke Timing & Wave Equilibrium',
      mediaPath: 'marketing/flow/outputs/v2_strategy/aigameria_reel_v2_strategy_ac18c98b.mp4',
      mediaType: 'REELS',
      caption: 'Your blunder happened 4 seconds before the fight started...',
      hashtags: ['#AIGAMERIA', '#Dota2', '#Chess'],
      scheduledTime: new Date(now.getTime() + 45 * 60000).toISOString(),
      status: 'pending',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    {
      id: 'ig-post-v2-story-fd1fe54f',
      realmId: 'story',
      title: 'AIGAMERIA Reel #4: RDR2 High-Honor Frontier Dusk Cinematography',
      mediaPath: 'marketing/flow/outputs/v2_story/aigameria_reel_v2_story_fd1fe54f.mp4',
      mediaType: 'REELS',
      caption: 'Rockstar hid this lighting transition in Chapter 6...',
      hashtags: ['#AIGAMERIA', '#RDR2'],
      scheduledTime: new Date(now.getTime() + 90 * 60000).toISOString(),
      status: 'pending',
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    },
    ...batch3Data.map((b, i) => ({
      id: `ig-post-v3-${b.realmId}-${b.assetId}`,
      realmId: b.realmId,
      title: `AIGAMERIA Reel #${5 + i}: ${b.title}`,
      mediaPath: `marketing/flow/outputs/${b.folder}/${b.videoDest}`,
      mediaType: 'REELS' as const,
      caption: `${b.hook}\n\nInside @aigameria's live spatial web OS: ${b.mistake}\nFix: ${b.fix}`,
      hashtags: b.hashtags,
      scheduledTime: new Date(now.getTime() + (135 + i * 45) * 60000).toISOString(),
      status: 'pending' as const,
      retryCount: 0,
      maxRetries: 3,
      createdAt: now.toISOString(),
      updatedAt: now.toISOString(),
    })),
  ];

  queue.lastRun = now.toISOString();
  saveQueue(queue);

  console.log('✅ Batch 3 synced successfully!');
  console.log(`✅ Total Queue Size: ${queue.items.length} (Published: 2, Pending: ${queue.items.length - 2})`);
}

syncBatch3();
