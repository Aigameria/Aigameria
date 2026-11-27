import fs from 'fs';
import path from 'path';

export interface FlowAssetManifestItem {
  id: string;
  realmId: string;
  title: string;
  hookAngle: string;
  targetFeature: string;
  aspectRatio: string;
  rawPrompt: string;
  status: 'draft_prompt' | 'queued_for_render' | 'rendered' | 'approved_for_social' | 'archived';
  localMediaPath?: string;
  thumbnailPath?: string;
  durationSeconds?: number;
  tags: string[];
  createdAt: string;
  updatedAt: string;
}

export interface FlowManifest {
  version: string;
  lastUpdated: string;
  totalAssets: number;
  assets: FlowAssetManifestItem[];
}

const MANIFEST_PATH = path.resolve(process.cwd(), 'marketing/flow/assets_manifest.json');

export function loadManifest(): FlowManifest {
  if (fs.existsSync(MANIFEST_PATH)) {
    try {
      const data = fs.readFileSync(MANIFEST_PATH, 'utf-8');
      return JSON.parse(data) as FlowManifest;
    } catch {
      // Fallback if file corrupted
    }
  }
  return {
    version: '1.0.0',
    lastUpdated: new Date().toISOString(),
    totalAssets: 0,
    assets: [],
  };
}

export function saveManifest(manifest: FlowManifest): void {
  manifest.lastUpdated = new Date().toISOString();
  manifest.totalAssets = manifest.assets.length;
  const dir = path.dirname(MANIFEST_PATH);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), 'utf-8');
}

export function registerPromptsInManifest(prompts: Array<{
  id: string;
  realmId: string;
  title: string;
  hookAngle: string;
  targetFeature: string;
  aspectRatio: string;
  rawFlowPrompt: string;
}>): { added: number; updated: number } {
  const manifest = loadManifest();
  let added = 0;
  let updated = 0;

  for (const p of prompts) {
    const existingIndex = manifest.assets.findIndex(a => a.id === p.id);
    const now = new Date().toISOString();
    if (existingIndex >= 0) {
      manifest.assets[existingIndex] = {
        ...manifest.assets[existingIndex],
        rawPrompt: p.rawFlowPrompt,
        title: p.title,
        targetFeature: p.targetFeature,
        updatedAt: now,
      };
      updated++;
    } else {
      manifest.assets.push({
        id: p.id,
        realmId: p.realmId,
        title: p.title,
        hookAngle: p.hookAngle,
        targetFeature: p.targetFeature,
        aspectRatio: p.aspectRatio,
        rawPrompt: p.rawFlowPrompt,
        status: 'draft_prompt',
        tags: [p.realmId, p.aspectRatio, 'google-flow', 'aigameria-ui'],
        createdAt: now,
        updatedAt: now,
      });
      added++;
    }
  }

  saveManifest(manifest);
  return { added, updated };
}
