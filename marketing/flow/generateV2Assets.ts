import fs from 'fs';
import path from 'path';
import { MARKETING_CONFIG } from '../config/marketingConfig';
import { loadManifest, saveManifest, FlowAssetManifestItem } from './flowManifestManager';
import { generateMultiPlatformPost } from '../social/multiPlatformEngine';

export interface V2ProductPrompt {
  realmId: string;
  topicTitle: string;
  targetFeature: string;
  hook: string;
  actionableProblem: string;
  actionableFix: string;
  realAppDescription: string;
  flowVideoPrompt: string;
  flowCoverPrompt: string;
}

export const V2_REALISTIC_PROMPTS: Record<string, V2ProductPrompt> = {
  shooter: {
    realmId: 'shooter',
    topicTitle: 'CS2 Mirage A-Ramp Pre-Aim & Crosshair Drift',
    targetFeature: 'AIGAMERIA Sub-Tick Crosshair Telestrator',
    hook: 'Your crosshair is 14 pixels too low on this peek. Here is the frame breakdown.',
    actionableProblem: 'Crosshair drifted 14px below head-level during pre-aim transition, delaying counter-strafe release by 68ms.',
    actionableFix: 'Hold off-angles tighter at Tetris contact and let entry flash pop before peeking.',
    realAppDescription: 'Live AIGAMERIA desktop app showing CS2 Mirage tactical analysis with real orange telestrator lines and sub-tick timing badge.',
    flowVideoPrompt: 'Authentic screen capture of AIGAMERIA web application running on a modern monitor in clean studio lighting. The desktop screen displays the real dark UI (#090B0E) analyzing Counter-Strike 2 Mirage A-ramp replay. Visible UI elements: navigation dock, sub-tick input graph, "+68ms Delay" metric card, and sharp orange vector lines tracking crosshair pre-aim directly over gameplay footage. Natural camera dolly in toward the tactical card. Professional gaming software demo, crisp interface typography, no fantasy CGI, clean product showcase.',
    flowCoverPrompt: 'Crisp product showcase photo of AIGAMERIA web app running on desktop monitor. Dark obsidian interface displaying CS2 Mirage crosshair telestrator with orange telemetry badges. Professional tech product photography, clean desk setup, 9:16 vertical crop.',
  },
  sports: {
    realmId: 'sports',
    topicTitle: 'EA FC 25 4-2-3-1 Half-Space Through-Ball Timing',
    targetFeature: 'AIGAMERIA Pitch Lane Vector Engine',
    hook: 'Why your 4-2-3-1 collapses under high press—and the 1 pass that beats it.',
    actionableProblem: 'Midfielder dragged center-back wide, opening high-xG diagonal lane that is missed without pivot bounce pass.',
    actionableFix: 'Use one-touch pivot bounce pass to draw both center-backs before releasing diagonal L1 triangle pass.',
    realAppDescription: 'Live AIGAMERIA pitch dashboard showing EA FC 25 formation overlay, volt green passing triangles, and progression metrics.',
    flowVideoPrompt: 'Authentic screen capture of AIGAMERIA web application displaying EA FC 25 tactical pitch analysis. Clean dark broadcast stadium dashboard (#07130E). Real software interface shows pitch radar, passing lane vectors in volt green (#CCFF00), "+18% Progression" metric card, and player coordinate tracking. Smooth camera pan across the web app cards and match timeline scrubber. Realistic UI demonstration, sharp fonts, modern web app UI, genuine product tutorial.',
    flowCoverPrompt: 'Crisp product showcase photo of AIGAMERIA sports tactics dashboard on desktop screen. Dark stadium glass UI showing EA FC 25 pitch passing vectors and progression metrics. Clean tech product aesthetic, 9:16 vertical format.',
  },
  strategy: {
    realmId: 'strategy',
    topicTitle: 'Dota 2 Roshan Smoke Timing & Wave Equilibrium',
    targetFeature: 'AIGAMERIA Macro Equilibrium Engine',
    hook: 'Your blunder happened 4 seconds before the fight started. Watch the wave timing.',
    actionableProblem: 'Mid wave pushed 4 seconds too late before smoke wrap, conceding river ramp vision to the enemy.',
    actionableFix: 'Push two side lanes simultaneously before smoke transition to force enemy defensive dispersion.',
    realAppDescription: 'Live AIGAMERIA calculation grid showing Dota 2 wave equilibrium timer and depth-28 engine evaluation.',
    flowVideoPrompt: 'Authentic screen capture of AIGAMERIA web application running macro strategy engine. Dark slate interface (#050811) displaying Dota 2 mini-map telemetry and chess legal engine. Real software elements: "Depth-28 Eval: +2.40", Roshan 4-second smoke countdown window, and lane equilibrium graphs in clean cyan (#38BDF8). Smooth camera pan over the tactical web UI. Professional esports analytics software demonstration, crisp typography, clean browser frame.',
    flowCoverPrompt: 'Crisp product photo of AIGAMERIA macro analytics web app on desktop display. Dark calculation grid showing Dota 2 Roshan timer and wave graphs in cyan. Sleek modern workstation, 9:16 vertical crop.',
  },
  story: {
    realmId: 'story',
    topicTitle: 'RDR2 High-Honor Frontier Dusk Cinematography',
    targetFeature: 'AIGAMERIA Narrative Chronicle Engine',
    hook: 'Rockstar hid this lighting transition in Chapter 6—tied directly to your honor score.',
    actionableProblem: 'Camera refuses close-ups until confession beat, relying on ambient violin and golden-hour rim lighting.',
    actionableFix: 'Unlock canon narrative branches by monitoring honor score thresholds before key dialogue crossroads.',
    realAppDescription: 'Live AIGAMERIA chronicle interface showing RDR2 audio waveform, honor score tracker (+8), and branching choice map.',
    flowVideoPrompt: 'Authentic screen capture of AIGAMERIA web application analyzing Red Dead Redemption 2 cinematic cutscene. Dark obsidian editorial chronicle UI (#0E0907). Visible real web components: timeline audio waveform, "+8 High Honor" telemetry card, and crimson (#DC2626) story branch node graph. Subtle rack focus across the responsive web app interface. Genuine creative analytics software showcase, clean UI typography.',
    flowCoverPrompt: 'Crisp product photo of AIGAMERIA narrative analytics web app. Dark chronicle interface displaying RDR2 honor arc graph and cinematic waveform. Minimalist tech setup, 9:16 vertical crop.',
  },
};

export function buildV2Bundles(): void {
  const baseOutputs = path.resolve(process.cwd(), 'marketing/flow/outputs');
  const manifest = loadManifest();
  const now = new Date().toISOString();

  for (const [realmKey, item] of Object.entries(V2_REALISTIC_PROMPTS)) {
    const bundleDir = path.join(baseOutputs, `v2_${realmKey}`);
    fs.mkdirSync(bundleDir, { recursive: true });

    // Multi-platform texts
    const captionText = `${item.hook}\n\nInside @aigameria's live spatial web OS, our coaching engine isolates frame-level mistakes:\n\n❌ Mistake: ${item.actionableProblem}\n✅ Actionable Fix: ${item.actionableFix}\n\n⚡ Sub-tick telemetry & real frame windows\n🎯 Vector telestration on live gameplay\n🧠 100% deterministic local AI (powered by @google ADK)\n\n👉 Test your own gameplay for free right now: https://aigameria.com (Link in bio)\n💾 Save this breakdown for your next competitive match!`;

    const hashtagsText = `#AIGAMERIA #GamingCoach #EsportsCoach #${item.realmId.toUpperCase()} #GamerMindset #ProGaming #CompetitiveGaming #AimTraining #GameTactics`;
    const shortsTitleText = `${item.hook.substring(0, 50)} | AIGAMERIA App #Shorts`;
    const tiktokCaptionText = `Stop making this mistake ❌ Full frame breakdown on aigameria.com #gaming #aicoach #aigameria #fyp #gamertok`;
    const xPostText = `${item.hook}\n\n❌ ${item.actionableProblem}\n✅ ${item.actionableFix}\n\nAnalyze your clips free in the live web app 👉 https://aigameria.com`;

    fs.writeFileSync(path.join(bundleDir, 'caption.txt'), captionText, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'hashtags.txt'), hashtagsText, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'shorts_title.txt'), shortsTitleText, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'tiktok_caption.txt'), tiktokCaptionText, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'x_post.txt'), xPostText, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'flow_prompt_video.txt'), item.flowVideoPrompt, 'utf-8');
    fs.writeFileSync(path.join(bundleDir, 'flow_prompt_cover.txt'), item.flowCoverPrompt, 'utf-8');

    // Register into manifest
    const manifestItem: FlowAssetManifestItem = {
      id: `flow-v2-${realmKey}`,
      realmId: realmKey,
      title: `[v2 Real UI] ${item.topicTitle}`,
      hookAngle: item.hook,
      targetFeature: item.targetFeature,
      aspectRatio: '9:16',
      rawPrompt: item.flowVideoPrompt,
      status: 'queued_for_render',
      durationSeconds: 8,
      tags: [realmKey, '9:16', 'v2-real-ui', 'app-grounded'],
      createdAt: now,
      updatedAt: now,
    };

    const idx = manifest.assets.findIndex(a => a.id === manifestItem.id);
    if (idx >= 0) {
      manifest.assets[idx] = manifestItem;
    } else {
      manifest.assets.unshift(manifestItem);
    }
  }

  saveManifest(manifest);
  console.log('✅ Generated v2 authentic app-grounded prompt bundles in marketing/flow/outputs/v2_*/');
  console.log('✅ Updated assets_manifest.json with v2 product demo specifications.');
}

buildV2Bundles();
