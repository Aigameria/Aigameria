import fs from 'fs';
import path from 'path';
import { loadManifest, saveManifest, FlowAssetManifestItem } from './flowManifestManager';
import { generateMultiPlatformPost, MultiPlatformPostContent } from '../social/multiPlatformEngine';

const renderedBatch = [
  {
    realmId: 'shooter',
    assetId: '5fb1ea43',
    title: 'CS2 Mirage A-Ramp Pre-Aim & Crosshair Drift',
    videoFile: 'aigameria_reel_shooter_5fb1ea43.mp4',
    coverFile: 'aigameria_cover_shooter_2be72636.jpg',
    model: 'Omni 1.2 Flash (720p, 8s, 9:16)',
    coverModel: 'Nano Banana Pro (9:16)',
    hookAngle: 'Micro-peeking errors & sub-tick counter-strafe delays',
    targetFeature: 'AIGAMERIA Shooter Realm Engine',
  },
  {
    realmId: 'sports',
    assetId: '320d9678',
    title: 'EA FC 25 4-2-3-1 Half-Space Through-Ball Timing',
    videoFile: 'aigameria_reel_sports_320d9678.mp4',
    coverFile: 'aigameria_cover_sports_7be21835.jpg',
    model: 'Omni 1.2 Flash (720p, 8s, 9:16)',
    coverModel: 'Nano Banana Pro (9:16)',
    hookAngle: 'Half-space overload lanes & beating 4-2-3-1 constant press',
    targetFeature: 'AIGAMERIA Sports Realm Engine',
  },
  {
    realmId: 'strategy',
    assetId: 'ccf34137',
    title: 'Dota 2 Roshan Smoke Timing & Wave Equilibrium',
    videoFile: 'aigameria_reel_strategy_ccf34137.mp4',
    coverFile: 'aigameria_cover_strategy_753c31c8.jpg',
    model: 'Omni 1.2 Flash (720p, 8s, 9:16)',
    coverModel: 'Nano Banana Pro (9:16)',
    hookAngle: 'Blunders occurring 3 moves earlier & macro wave equilibrium',
    targetFeature: 'AIGAMERIA Strategy Realm Engine',
  },
  {
    realmId: 'story',
    assetId: '60fbc914',
    title: 'RDR2 High-Honor Frontier Dusk Cinematography',
    videoFile: 'aigameria_reel_story_60fbc914.mp4',
    coverFile: 'aigameria_cover_story_84a9ab38.jpg',
    model: 'Omni 1.2 Flash (720p, 8s, 9:16)',
    coverModel: 'Nano Banana Pro (9:16)',
    hookAngle: 'Subtle dialogue shifts & cinematography lore secrets',
    targetFeature: 'AIGAMERIA Story Realm Engine',
  },
];

export function syncRenderedBatch(): void {
  const manifest = loadManifest();
  const now = new Date().toISOString();
  const multiPlatformQueue: MultiPlatformPostContent[] = [];

  for (const item of renderedBatch) {
    const videoRelPath = `marketing/flow/outputs/${item.videoFile}`;
    const coverRelPath = `marketing/flow/outputs/${item.coverFile}`;

    const manifestEntry: FlowAssetManifestItem = {
      id: `flow-rendered-${item.realmId}-${item.assetId}`,
      realmId: item.realmId,
      title: item.title,
      hookAngle: item.hookAngle,
      targetFeature: item.targetFeature,
      aspectRatio: '9:16',
      rawPrompt: `Rendered with ${item.model}. Cover with ${item.coverModel}.`,
      status: 'rendered',
      localMediaPath: videoRelPath,
      thumbnailPath: coverRelPath,
      durationSeconds: 8,
      tags: [item.realmId, '9:16', 'omni-1.2-flash', 'batch-1', 'rendered'],
      createdAt: now,
      updatedAt: now,
    };

    // Replace or push to manifest
    const existingIdx = manifest.assets.findIndex(a => a.id === manifestEntry.id);
    if (existingIdx >= 0) {
      manifest.assets[existingIdx] = manifestEntry;
    } else {
      manifest.assets.unshift(manifestEntry);
    }

    // Generate multi-platform social package
    const socialPkg = generateMultiPlatformPost({
      id: `social-${item.realmId}-${item.assetId}`,
      realmId: item.realmId,
      topicTitle: item.title,
      mediaPath: videoRelPath,
    });
    multiPlatformQueue.push(socialPkg);
  }

  saveManifest(manifest);

  // Write multi-platform social queue
  const queuePath = path.resolve(process.cwd(), 'marketing/social/multi_platform_queue.json');
  fs.writeFileSync(queuePath, JSON.stringify(multiPlatformQueue, null, 2), 'utf-8');

  console.log(`✅ Synced ${renderedBatch.length} rendered assets into assets_manifest.json!`);
  console.log(`✅ Multi-platform queue generated with ${multiPlatformQueue.length} platform-specific packages!`);
}

syncRenderedBatch();
