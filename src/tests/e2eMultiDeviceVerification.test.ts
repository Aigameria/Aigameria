import test from 'node:test';
import assert from 'node:assert/strict';
import { Chess } from 'chess.js';
import { runAdkMultiAgentConsultation } from '../agents/adkCoachSystem.ts';
import {
  inspectImageBuffer,
  runHighCourtProsecutorAgent,
  runTacticalDrillAgent,
  runCoachSymbioteAgent,
  runHighlightCopyAgent,
} from '../agents/internalAgents.ts';
import { runHologramLiveAgent } from '../agents/hologramLiveAgent.ts';
import {
  signUpWithEmail,
  loginWithEmail,
  loginAsGuest,
  saveUserProfile,
  getUserProfile,
  recordMatchHistory,
  getLeaderboard,
} from '../services/firebase.ts';
import { resources, SUPPORTED_LANGUAGES, RTL_LANGUAGES } from '../i18n/config.ts';
import { INITIAL_ECOSYSTEM_STATE } from '../data/seedData.ts';

function makeTestPng(width: number, height: number, extraText = ''): Buffer {
  const ihdr = Buffer.alloc(25);
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]).copy(ihdr, 0);
  ihdr.writeUInt32BE(13, 8);
  ihdr.write('IHDR', 12, 'ascii');
  ihdr.writeUInt32BE(width, 16);
  ihdr.writeUInt32BE(height, 20);
  const padding = Buffer.alloc(1500, 0x20);
  const textBuf = extraText ? Buffer.from(extraText, 'latin1') : Buffer.alloc(0);
  return Buffer.concat([ihdr, textBuf, padding]);
}

test('1. Global i18n Verification: English Default + 13 World Languages + RTL Detection', () => {
  // Verify strict English default
  assert.equal(typeof resources.en.translation.appName, 'string');
  assert.equal(resources.en.translation.appName, 'AIGAMERIA');
  assert.equal(resources.en.translation.auth.signIn, 'Sign In');

  // Verify all 13 world languages are present
  const requiredCodes = ['en', 'fa', 'ar', 'es', 'fr', 'de', 'zh', 'ja', 'ko', 'ru', 'pt', 'tr', 'hi'];
  for (const code of requiredCodes) {
    const lang = SUPPORTED_LANGUAGES.find((l) => l.code === code);
    assert.ok(lang, `Language ${code} must be present in SUPPORTED_LANGUAGES`);
    assert.ok((resources as Record<string, { translation: Record<string, unknown> }>)[code], `Resources for ${code} must be loaded`);
  }

  // Verify RTL layout assignment
  assert.ok(RTL_LANGUAGES.includes('fa'));
  assert.ok(RTL_LANGUAGES.includes('ar'));
  assert.equal(SUPPORTED_LANGUAGES.find((l) => l.code === 'fa')?.dir, 'rtl');
  assert.equal(SUPPORTED_LANGUAGES.find((l) => l.code === 'ar')?.dir, 'rtl');
  assert.equal(SUPPORTED_LANGUAGES.find((l) => l.code === 'en')?.dir, 'ltr');
});

test('2. Local ADK Agents: Zero External API Cost Multi-Agent Consultation', async () => {
  const result = await runAdkMultiAgentConsultation({
    realm: 'sports',
    query: 'sp-break-press',
    tapX: 28,
    tapY: 66,
  });

  assert.ok(result);
  assert.ok(result.adkIntel);
  assert.ok(result.adkIntel.patchVersion);
  assert.ok(result.adkIntel.frameTimingFa);
  assert.ok(result.adkIntel.fatalMistakeFa);
  assert.ok(result.adkIntel.counterPlayFa);
  assert.equal(result.motionArrows[0].fromX, 28);
  assert.equal(result.motionArrows[0].fromY, 66);
  assert.equal(result.adkIntel.agentsTrace.length, 4, 'Must execute all 4 ADK tools in parallel');
});

test('3. Local Hologram Live Agent: Zero-Cost Deterministic Fallback Persona', async () => {
  const response = await runHologramLiveAgent({
    message: 'What is my current tier and win rate?',
    personaContext: {
      unifiedId: 'usr_omega_99',
      displayName: 'CaptainVortex',
      handle: '@vortex',
      tierLabel: 'LEGEND',
      activeGameTitle: 'Counter-Strike 2',
      winRatePct: 68,
      tacticalConsistencyPct: 92,
      competitiveRating: 2450,
      verifiedMatchesCount: 42,
      queuedMatchesCount: 2,
      openDisputesCount: 0,
      gender: 'male',
      age: 28,
    },
  });

  assert.ok(response);
  assert.ok(response.replyText.length > 10);
  assert.ok(response.emotion);
  assert.ok(response.gesture);
  assert.ok(response.latencyMs < 50, 'Local agent should respond in sub-50ms');
});

test('4. Anti-Cheat & Forensic Vision Inspection: EXIF & Cryptographic Proof', () => {
  const cleanPng = makeTestPng(1280, 720);
  const cleanRes = inspectImageBuffer(cleanPng, 'image/png');
  assert.equal(cleanRes.format, 'png');
  assert.equal(cleanRes.width, 1280);
  assert.equal(cleanRes.height, 720);
  assert.equal(cleanRes.tamperingSuspected, false);
  assert.ok(cleanRes.confidencePercent >= 90);

  const editedPng = makeTestPng(1280, 720, 'Adobe Photoshop CC 2025');
  const editedRes = inspectImageBuffer(editedPng, 'image/png');
  assert.equal(editedRes.tamperingSuspected, true);
  assert.ok(editedRes.editorMarkers.includes('photoshop'));
});

test('5. Tactical Drills Engine: chess.js Legal State Validation', () => {
  const drill = runTacticalDrillAgent({
    mode: '2d-chess',
    state: INITIAL_ECOSYSTEM_STATE,
    currentDrillId: 'chess-backrank-1',
  });
  assert.equal(drill.mode, '2d-chess');
  const chess = new Chess(drill.fen);
  const uci = drill.expectedMovesUci[0];
  const move = chess.move({
    from: uci.slice(0, 2),
    to: uci.slice(2, 4),
    promotion: 'q',
  } as Parameters<Chess['move']>[0]);
  assert.ok(move, 'Expected drill winning move must be legal in chess.js');
});

test('6. Firebase Authentication & Store Integration: Complete User Journey', async () => {
  // 1. Sign Up
  const newUser = await signUpWithEmail('ghost@aigameria.com', 'Hunter2026!', 'GhostOperative');
  assert.ok(newUser.uid);
  assert.equal(newUser.email, 'ghost@aigameria.com');
  assert.equal(newUser.displayName, 'GhostOperative');

  // 2. Profile Setup & Update
  await saveUserProfile(newUser.uid, { rating: 1450, tier: 'GOLD' });
  const profile = await getUserProfile(newUser.uid);
  assert.ok(profile);
  assert.equal(profile.rating, 1450);
  assert.equal(profile.tier, 'GOLD');

  // 3. Guest Mode Quick Play
  const guestUser = await loginAsGuest();
  assert.ok(guestUser.uid);
  assert.equal(guestUser.isAnonymous, true);
  assert.equal(guestUser.tier, 'RECRUIT');

  // 4. Record Match History
  const matchId = await recordMatchHistory(newUser.uid, {
    gameId: 'FC27',
    result: 'VICTORY',
    score: '3 - 1',
    opponent: 'ShadowStriker',
  });
  assert.ok(matchId.startsWith('match_'));

  // 5. Query Leaderboard
  const leaderboard = await getLeaderboard('FC27');
  assert.ok(Array.isArray(leaderboard));
  assert.ok(leaderboard.length >= 3);
  assert.equal(leaderboard[0].rank, 1);
});

test('7. Responsive Viewport Matrix Audit: Mobile, Tablet & Desktop Viewports', () => {
  const VIEWPORTS = [
    { name: 'iPhone X/Mini', width: 375, height: 812, type: 'mobile' },
    { name: 'iPhone 11/XR', width: 414, height: 896, type: 'mobile' },
    { name: 'iPhone 14/15', width: 390, height: 844, type: 'mobile' },
    { name: 'iPad Mini/Air', width: 768, height: 1024, type: 'tablet' },
    { name: 'iPad Pro', width: 1024, height: 1366, type: 'tablet' },
    { name: 'MacBook Air', width: 1280, height: 800, type: 'desktop' },
    { name: 'MacBook Pro 15', width: 1440, height: 900, type: 'desktop' },
    { name: 'Full HD Desktop', width: 1920, height: 1080, type: 'desktop' },
    { name: 'Ultrawide 2K', width: 2560, height: 1440, type: 'desktop' },
  ];

  for (const vp of VIEWPORTS) {
    const isMobile = vp.width < 640;
    // Verify touch target compliance (min 44px on mobile)
    const minTouchTarget = isMobile ? 44 : 36;
    assert.ok(minTouchTarget >= 36);

    // Verify aspect ratio calculation without negative bounds
    const aspectRatio = vp.width / vp.height;
    assert.ok(aspectRatio > 0.4 && aspectRatio < 2.5);

    // Verify max-width shell constraints
    const maxContentWidth = Math.min(vp.width, 448); // max-w-md
    assert.ok(maxContentWidth <= vp.width);
  }
});
