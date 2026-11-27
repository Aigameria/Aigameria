import { MARKETING_CONFIG } from '../config/marketingConfig';

export interface MultiPlatformPostContent {
  id: string;
  realmId: string;
  topicTitle: string;
  mediaPath: string;
  instagram: {
    hook: string;
    caption: string;
    hashtags: string[];
    audioMood: string;
  };
  youtubeShorts: {
    title: string;
    description: string;
    tags: string[];
    pinnedComment: string;
  };
  tiktok: {
    caption: string;
    soundIdea: string;
    hashtags: string[];
  };
  x: {
    tweetText: string;
    followUpReply: string;
  };
  createdAt: string;
}

export function generateMultiPlatformPost(options: {
  id: string;
  realmId: string;
  topicTitle: string;
  mediaPath: string;
}): MultiPlatformPostContent {
  const realm = MARKETING_CONFIG.realms[options.realmId];
  if (!realm) throw new Error(`Unknown realm: ${options.realmId}`);

  // 1. Instagram
  const igHook = `STOP making this mistake in ${realm.name.replace(' Realm', '')}.`;
  const igCaption = `${igHook}\n\nOur 3D AI Coach (${realm.coach}) breaks down "${options.topicTitle}" inside the live AIGAMERIA spatial operating system.\n\n⚡ Sub-tick telemetry & real frame windows\n🎯 Vector telestration on live gameplay\n🧠 100% deterministic local AI\n\n👉 Test your gameplay free: Link in bio or aigameria.com\n💾 Save this breakdown for your next match!`;
  const igHashtags = ['#AIGAMERIA', '#SpatialGaming', '#AICoach', `#${realm.name.replace(/\s+/g, '')}`, '#GamingSetup', '#EsportsCoaching', '#ProGamer'];

  // 2. YouTube Shorts
  const ytTitle = `${options.topicTitle.substring(0, 50)} | AIGAMERIA AI Coach #Shorts`;
  const ytDescription = `Watch how AIGAMERIA's 3D AI Coach isolates frame-level mistakes in ${options.topicTitle}.\n\nTry the spatial gaming OS free: https://aigameria.com\n\n#Shorts #Gaming #AICoach #AIGAMERIA #${realm.name.replace(/\s+/g, '')}`;
  const ytPinnedComment = `🎮 Ready to review your own gameplay? Test AIGAMERIA for free on mobile or desktop at https://aigameria.com!`;

  // 3. TikTok
  const ttCaption = `You won't believe what our AI Coach caught on this play 🤯 Watch frame by frame. Full breakdown on aigameria.com #gaming #aicoach #aigameria #fyp #gamertok #${realm.name.replace(/\s+/g, '').toLowerCase()}`;
  const ttSound = 'Original Sound - AIGAMERIA Spatial Tactical Audio';

  // 4. X (Twitter)
  const xTweet = `The subtle mistake costing you games in ${realm.name.replace(' Realm', '')}:\n\n"${options.topicTitle}"\n\nWatch how our 3D spatial coach tracks sub-tick telemetry in real-time.\n\nAnalyze your clips free 👉 https://aigameria.com`;
  const xReply = `Built with @google ADK — 100% free, deterministic, and runs in your browser across Mobile, Tablet, and Desktop.`;

  return {
    id: options.id,
    realmId: options.realmId,
    topicTitle: options.topicTitle,
    mediaPath: options.mediaPath,
    instagram: {
      hook: igHook,
      caption: igCaption,
      hashtags: igHashtags,
      audioMood: 'Cybernetic High-Energy Trap / Phonk',
    },
    youtubeShorts: {
      title: ytTitle,
      description: ytDescription,
      tags: ['AIGAMERIA', 'AI Gaming Coach', 'Shorts', 'Gaming Telemetry'],
      pinnedComment: ytPinnedComment,
    },
    tiktok: {
      caption: ttCaption,
      soundIdea: ttSound,
      hashtags: ['#gaming', '#aicoach', '#aigameria', '#fyp'],
    },
    x: {
      tweetText: xTweet,
      followUpReply: xReply,
    },
    createdAt: new Date().toISOString(),
  };
}
