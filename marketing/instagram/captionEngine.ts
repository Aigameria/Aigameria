import { MARKETING_CONFIG } from '../config/marketingConfig';

export interface InstagramPostContent {
  hook: string;
  body: string;
  callToAction: string;
  hashtags: string[];
  fullCaption: string;
  suggestedAudioMood: string;
}

const HASHTAG_BANKS = {
  global: [
    '#AIGAMERIA', '#SpatialGaming', '#AICoach', '#GamingSetup',
    '#EsportsCoaching', '#GamerMindset', '#PCGaming', '#ConsoleGaming'
  ],
  shooter: [
    '#CS2', '#CounterStrike2', '#Valorant', '#Warzone',
    '#AimTraining', '#SubTick', '#CS2Highlights', '#CrosshairPlacement'
  ],
  sports: [
    '#FC25', '#EAFC25', '#EASPORTSFC', '#UltimateTeam',
    '#ProClubs', '#FIFA25', '#FCTactics', '#FUT'
  ],
  strategy: [
    '#Dota2', '#ChessCom', '#ChessTactics', '#LeagueOfLegends',
    '#Grandmaster', '#MacroGaming', '#StrategyGames', '#Esports'
  ],
  story: [
    '#RDR2', '#RedDeadRedemption2', '#ArthurMorgan', '#StoryGames',
    '#CinematicGaming', '#GamerLore', '#Cyberpunk2077', '#GamingCommunity'
  ],
};

const HOOK_TEMPLATES: Record<string, string[]> = {
  shooter: [
    'STOP over-peeking this angle. You are losing 68ms on every gunfight.',
    'Your crosshair is lying to you on this counter-strafe.',
    '3 micro-aim mistakes 94% of CS2 players make right here.',
    'Watch what our AI telestrator caught in this Mirage execute.',
  ],
  sports: [
    'Why your 4-2-3-1 completely collapses against high press.',
    'The 1 pass that unlocks 100% of 71-depth defenses in FC 25.',
    'Never force this through-ball without checking the half-space lane first.',
    'Watch our AI tactical board break down this instant xG opening.',
  ],
  strategy: [
    'Your chess blunder actually happened 3 moves earlier. Here is the proof.',
    'The exact 4-second timing window that decides every Roshan fight.',
    'Grandmaster calculation revealed: why this knight outpost is unstoppable.',
    'AI macro engine breakdown: wave equilibrium explained in 20 seconds.',
  ],
  story: [
    'This subtle dialogue change in Chapter 6 depends on one single choice.',
    'Rockstar hid this cinematic lighting trick in plain sight.',
    'The unspoken audio cue that plays right before every moral crossroad.',
    'Why RDR2 storytelling still beats modern movies: shot breakdown.',
  ],
};

export function generateInstagramCaption(options: {
  realmId: string;
  topicTitle: string;
  featureName: string;
  hookIndex?: number;
}): InstagramPostContent {
  const realm = MARKETING_CONFIG.realms[options.realmId];
  if (!realm) {
    throw new Error(`Unknown realm: ${options.realmId}`);
  }

  const hooks = HOOK_TEMPLATES[options.realmId] || HOOK_TEMPLATES.shooter;
  const selectedHook = hooks[(options.hookIndex ?? 0) % hooks.length];

  const body = [
    `Inside @aigameria's ${realm.name}, our 3D AI Coach (${realm.coach}) breaks down ${options.topicTitle} with zero-latency vector telestration.`,
    `⚡ Sub-tick telemetry & real frame windows`,
    `🎯 Interactive tactical overlays on live gameplay`,
    `🧠 Deterministic local AI — zero cloud delay, 100% focused on your rank progression`,
  ].join('\n\n');

  const callToAction = `👉 Test your own clips for free inside the spatial web OS: Link in bio or visit aigameria.com (works on Mobile, Tablet & Desktop).\n\n💾 Save this breakdown for your next competitive session!`;

  const realmHashtags = HASHTAG_BANKS[options.realmId as keyof typeof HASHTAG_BANKS] || [];
  const combinedHashtags = Array.from(new Set([...HASHTAG_BANKS.global.slice(0, 8), ...realmHashtags])).slice(0, 16);

  const fullCaption = `${selectedHook}\n\n${body}\n\n${callToAction}\n\n${combinedHashtags.join(' ')}`;

  const audioMoodMap: Record<string, string> = {
    shooter: 'Dark Phonk / Fast Industrial Cyberpunk Synth',
    sports: 'High-Energy Stadium Trap / UK Drill Instrumental',
    strategy: 'Deep Focus Ambient / Grand Orchestral Electronic',
    story: 'Atmospheric Western Acoustic / Cinematic Dusk Strings',
  };

  return {
    hook: selectedHook,
    body,
    callToAction,
    hashtags: combinedHashtags,
    fullCaption,
    suggestedAudioMood: audioMoodMap[options.realmId] || 'Cybernetic Spatial Ambient',
  };
}
