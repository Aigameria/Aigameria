import { MARKETING_CONFIG, RealmTheme } from '../config/marketingConfig';

export interface FlowScenePrompt {
  id: string;
  realmId: string;
  title: string;
  aspectRatio: '9:16' | '16:9' | '4:5';
  targetFeature: string;
  hookAngle: string;
  sceneDescription: string;
  cameraMovement: string;
  lightingAndAtmosphere: string;
  uiOverlayDetails: string;
  rawFlowPrompt: string;
  suggestedDurationSeconds: number;
}

export function generateRealmPrompts(realmId: string, aspectRatio: '9:16' | '16:9' = '9:16'): FlowScenePrompt[] {
  const realm = MARKETING_CONFIG.realms[realmId];
  if (!realm) {
    throw new Error(`Unknown realm: ${realmId}`);
  }

  return realm.tacticalTopics.map((topic, index) => {
    const promptId = `flow-${realmId}-${index + 1}-${aspectRatio.replace(':', 'x')}`;
    const isVertical = aspectRatio === '9:16';

    const cameraMovement = isVertical
      ? 'Dolly forward steadily from wide tactical view into close-up on the floating glass HUD, tilting slightly upwards to reveal the glowing 3D holographic coach.'
      : 'Slow 20-degree orbital arc tracking left to right around the floating spatial UI panels with subtle rack focus between the 3D coach and the vector telestrator breakdown.';

    const uiOverlayDetails = `Spatial glass card displaying real AIGAMERIA telemetry: "${topic}", dynamic vector telestrator lines in ${realm.accentHex}, sub-tick frame window counter, and live coach feedback badge.`;

    const lightingAndAtmosphere = `Dark obsidian aesthetic (#090B0E), volumetric edge lighting in ${realm.accentHex}, subtle glassmorphism refraction, soft depth-of-field blur on background gaming arena, clean AAA presentation.`;

    const sceneDescription = `Inside the AIGAMERIA Spatial Gaming OS. A floating VisionOS-inspired translucent dark glass workstation showing a live analysis of ${topic}. A 3D digital twin holographic coach (${realm.coach}) gestures in sync with real-time vector arrows drawn across tactical gameplay moments.`;

    // Construct high-potency raw Veo / Flow prompt
    const rawFlowPrompt = [
      `Cinematic ${aspectRatio} shot inside the futuristic AIGAMERIA gaming software.`,
      sceneDescription,
      `Camera: ${cameraMovement}`,
      `Lighting: ${lightingAndAtmosphere}`,
      `UI: ${uiOverlayDetails}`,
      `Aesthetic: Apple VisionOS spatial UI, ultra-sharp glassmorphism, 4K resolution, 60fps fluid UI animation, photorealistic studio render, no blur, crisp typography.`,
    ].join(' ');

    return {
      id: promptId,
      realmId,
      title: `${realm.name}: ${topic}`,
      aspectRatio,
      targetFeature: `AIGAMERIA ${realm.name} Engine (${topic})`,
      hookAngle: realm.coreHookAngle,
      sceneDescription,
      cameraMovement,
      lightingAndAtmosphere,
      uiOverlayDetails,
      rawFlowPrompt,
      suggestedDurationSeconds: isVertical ? 6 : 8,
    };
  });
}

export function generateAllRealmsBatch(aspectRatio: '9:16' | '16:9' = '9:16'): FlowScenePrompt[] {
  const allPrompts: FlowScenePrompt[] = [];
  for (const realmId of Object.keys(MARKETING_CONFIG.realms)) {
    allPrompts.push(...generateRealmPrompts(realmId, aspectRatio));
  }
  return allPrompts;
}
