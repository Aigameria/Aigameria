/**
 * AIGAMERIA Marketing & Social Production Configuration
 * 
 * Brand Aesthetic:
 * - Dark Obsidian / Apple VisionOS Spatial Glassmorphism (#090B0E, #0D1117)
 * - High-Contrast Neon HUD accents:
 *   - Shooter: Reticle Orange (#FF6B00) & Cyber Amber (#F59E0B)
 *   - Sports: Broadcast Volt Green (#CCFF00) & Pitch Emerald (#34D399)
 *   - Strategy: Sovereign Cyan (#38BDF8) & Imperial Gold (#EAB308)
 *   - Story: Warm Frontier Crimson (#DC2626) & Antique Cream (#F5F0E6)
 * - Motion: Fluid camera glides, rack focus, vector telestrator lines, sub-tick input badges.
 * - Anti-Stock Rule: 100% of footage and prompts must feature the real AIGAMERIA app UI.
 */

export interface RealmTheme {
  id: string;
  name: string;
  franchises: string[];
  coach: string;
  accentHex: string;
  hudStyle: string;
  coreHookAngle: string;
  tacticalTopics: string[];
}

export const MARKETING_CONFIG = {
  brand: {
    name: 'AIGAMERIA',
    tagline: 'Spatial Gaming Operating System & 3D AI Coach',
    url: 'https://aigameria.com',
    primaryColor: '#090B0E',
    glassBorder: 'rgba(255, 255, 255, 0.12)',
  },
  aspectRatios: {
    reels: '9:16',       // 1080x1920 (Instagram Reels, TikTok, YouTube Shorts)
    feed: '4:5',         // 1080x1350 (Instagram Feed Carousels / Single Posts)
    widescreen: '16:9',   // 1920x1080 (YouTube, X / Twitter, Website Hero)
  },
  realms: {
    shooter: {
      id: 'shooter',
      name: 'Shooter Realm',
      franchises: ['Counter-Strike 2', 'Call of Duty: Warzone', 'Apex Legends', 'Valorant'],
      coach: 'Cmdr. Vance (Tactical Recon)',
      accentHex: '#FF6B00',
      hudStyle: 'Chamfered Vector Reticle HUD with sub-tick latency telemetry',
      coreHookAngle: 'Micro-peeking errors & sub-tick counter-strafe delays',
      tacticalTopics: [
        'Mirage A-Ramp Pre-Aim & Crosshair Drift',
        'Inferno Banana Retake Counter-Flash Utility',
        'Sub-Tick Counter-Strafe Timing Window',
        'AWP Off-Angle Micro-Adjustment',
      ],
    },
    sports: {
      id: 'sports',
      name: 'Sports Realm',
      franchises: ['EA SPORTS FC 25', 'eFootball', 'Rocket League'],
      coach: 'Maestro Moreau (Tactical Architect)',
      accentHex: '#CCFF00',
      hudStyle: 'Tilted Broadcast Stadium Spatial Glass with passing lane vectors',
      coreHookAngle: 'Half-space overload lanes & beating 4-2-3-1 constant press',
      tacticalTopics: [
        '4-2-3-1 Half-Space Through-Ball Timing',
        'Bypassing 71-Depth High Press via Pivot Triangles',
        'Green-Timed Finesse Far-Post Angles',
        'Custom Tactics D-Pad Trigger Sequencing',
      ],
    },
    strategy: {
      id: 'strategy',
      name: 'Strategy Realm',
      franchises: ['Chess.com', 'Dota 2', 'StarCraft II', 'League of Legends'],
      coach: 'Grandmaster Kaelen (Macro Sovereign)',
      accentHex: '#38BDF8',
      hudStyle: 'Geometric Calculation Grid with depth-28 engine evaluation',
      coreHookAngle: 'Blunders occurring 3 moves earlier & macro wave equilibrium',
      tacticalTopics: [
        'Roshan Smoke Wrap & Wave Equilibrium Sync',
        'Outpost Knight Outpost Pin-and-Fork Conversion',
        '30-Second Neutral Camp Stacking Rotation',
        'Late-Game Buyback Punishment Timing',
      ],
    },
    story: {
      id: 'story',
      name: 'Story Realm',
      franchises: ['Red Dead Redemption 2', 'Cyberpunk 2077', 'The Witcher 3'],
      coach: 'Archivist Thorne (World Chronicler)',
      accentHex: '#DC2626',
      hudStyle: 'Warm Editorial Chronicle with honor arc branching graphs',
      coreHookAngle: 'Subtle dialogue shifts & cinematography lore secrets',
      tacticalTopics: [
        'High-Honor Lighting Transformations in Chapter 6',
        'Hidden NPC Dialogue Branches Triggered by Camp Timing',
        'Cinematic Rule-of-Thirds in Frontier Standoffs',
        'Ambient Audio Cues Before Narrative Climax',
      ],
    },
  } as Record<string, RealmTheme>,
  socialChannels: {
    instagram: {
      handle: '@aigameria',
      maxHashtags: 18,
      recommendedIntervalMinutes: 45, // Rate limit safety buffer
    },
    youtubeShorts: {
      handle: '@aigameria',
    },
    tiktok: {
      handle: '@aigameria',
    },
    x: {
      handle: '@aigameria',
    },
  },
};
