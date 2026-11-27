export function getWebApplicationJsonLd(): object {
  return {
    '@context': 'https://schema.org',
    '@type': 'WebApplication',
    'name': 'AIGAMERIA',
    'url': 'https://aigameria.com',
    'applicationCategory': 'GameApplication, SportsApplication, MultimediaApplication',
    'operatingSystem': 'Web, iOS, Android, macOS, Windows',
    'description': 'AAA spatial gaming operating system uniting 4 morphing game realms, a 3D holographic AI coach, omnichannel cinema analyzer, 3D war room, and decentralized prediction arena.',
    'offers': {
      '@type': 'Offer',
      'price': '0',
      'priceCurrency': 'USD',
      'availability': 'https://schema.org/InStock',
    },
    'browserRequirements': 'Requires WebGL / WebGPU and JavaScript enabled.',
    'inLanguage': [
      'en', 'fa', 'ar', 'es', 'fr', 'de', 'zh', 'ja', 'ko', 'ru', 'pt', 'tr', 'hi'
    ],
    'creator': {
      '@type': 'Organization',
      'name': 'AIGAMERIA Labs',
      'url': 'https://aigameria.com',
    },
    'featureList': [
      'Zero-Cost Local AI Agents powered by Google ADK',
      'Sub-Tick Micro-Mechanics and Counter-Strafe Timing Auditor',
      'Vector Telestrator with Automated Origin-to-Target Arrow Tracing',
      '3D Holographic Legend Coach with Unreal Engine 5.8 MetaHuman Digital Twin',
      'Cryptographic Anti-Cheat Forensic Scoreboard & EXIF Chunk Parser',
      'Tactical 3D War Room & Decentralized Reality Prediction Arena',
    ],
  };
}

export function getFaqPageJsonLd(): object {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    'mainEntity': [
      {
        '@type': 'Question',
        'name': 'What is AIGAMERIA?',
        'acceptedAnswer': {
          '@type': 'Answer',
          'text': 'AIGAMERIA is an AAA cross-game spatial operating system and AI coaching platform designed for competitive gamers in Counter-Strike 2, EA Sports FC 25, Dota 2, Chess, and Red Dead Redemption 2.',
        },
      },
      {
        '@type': 'Question',
        'name': 'Does AIGAMERIA require a paid subscription or API keys?',
        'acceptedAnswer': {
          '@type': 'Answer',
          'text': 'No. AIGAMERIA features a deterministic local engine powered by Google ADK that runs 100% locally with zero external API dependencies and zero cost, with optional Gemini cloud acceleration.',
        },
      },
      {
        '@type': 'Question',
        'name': 'How does the AI Coach analyze my gaming clips?',
        'acceptedAnswer': {
          '@type': 'Answer',
          'text': 'You can paste a clip URL, Reddit strat thread, or upload gameplay footage. The system computes frame-level crosshair drift, counter-strafe delays, passing lanes, or macro wave equilibrium, drawing vector telestration arrows directly on screen.',
        },
      },
      {
        '@type': 'Question',
        'name': 'Which devices are supported?',
        'acceptedAnswer': {
          '@type': 'Answer',
          'text': 'AIGAMERIA runs in any modern browser across mobile phones (iPhone, Android), tablets (iPad Mini, iPad Pro), and desktop screens with full PWA offline installation support.',
        },
      },
    ],
  };
}
