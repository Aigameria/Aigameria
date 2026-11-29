import fs from 'fs';
import path from 'path';
import { MARKETING_CONFIG } from '../config/marketingConfig';
import { KEYWORD_CLUSTERS } from './keywordStrategy';

export interface ProgrammaticPage {
  path: string;
  title: string;
  changefreq: 'daily' | 'weekly' | 'monthly';
  priority: number;
}

export function generateSitemapAndRobots(): { sitemapXml: string; robotsTxt: string; totalUrls: number } {
  const baseUrl = MARKETING_CONFIG.brand.url;

  // Core Pages
  const pages: ProgrammaticPage[] = [
    { path: '/', title: 'AIGAMERIA — Spatial Gaming Operating System', changefreq: 'daily', priority: 1.0 },
    { path: '/coach', title: '3D AI Holographic Gaming Coach', changefreq: 'daily', priority: 0.9 },
    { path: '/tournament', title: '3D Tournament War Room & Scrims', changefreq: 'weekly', priority: 0.8 },
    { path: '/profile', title: 'Cross-Game Spatial Gamer Card', changefreq: 'weekly', priority: 0.8 },
    { path: '/social', title: 'GTA Social World & Prediction Arena', changefreq: 'daily', priority: 0.8 },
  ];

  // Programmatic Realm Landing Pages
  for (const realm of Object.values(MARKETING_CONFIG.realms)) {
    pages.push({
      path: `/realm/${realm.id}`,
      title: `${realm.name} — AI Tactical Coaching & Telemetry`,
      changefreq: 'weekly',
      priority: 0.85,
    });

    // Programmatic Tactical Drill Pages for SEO Keyword Dominance
    for (const topic of realm.tacticalTopics) {
      const slug = topic.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
      pages.push({
        path: `/tactics/${realm.id}/${slug}`,
        title: `${topic} — Free AI Tactical Breakdown | AIGAMERIA`,
        changefreq: 'monthly',
        priority: 0.75,
      });
    }
  }

  // Programmatic High-Intent SEO Keyword Landing Pages
  for (const cluster of KEYWORD_CLUSTERS) {
    if (!pages.some(p => p.path === cluster.targetLandingPage)) {
      pages.push({
        path: cluster.targetLandingPage,
        title: `${cluster.primaryKeyword} | Free AI Coach & Pro Tactics — AIGAMERIA`,
        changefreq: 'weekly',
        priority: 0.80,
      });
    }
  }

  const sitemapXml = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...pages.map(p => `  <url>\n    <loc>${baseUrl}${p.path}</loc>\n    <changefreq>${p.changefreq}</changefreq>\n    <priority>${p.priority.toFixed(2)}</priority>\n  </url>`),
    '</urlset>',
  ].join('\n');

  const robotsTxt = [
    '# AIGAMERIA Robots.txt',
    'User-agent: *',
    'Allow: /',
    'Disallow: /api/',
    'Disallow: /dist/',
    '',
    `Sitemap: ${baseUrl}/sitemap.xml`,
  ].join('\n');

  // Write directly to public/
  const publicDir = path.resolve(process.cwd(), 'public');
  fs.mkdirSync(publicDir, { recursive: true });
  fs.writeFileSync(path.join(publicDir, 'sitemap.xml'), sitemapXml, 'utf-8');
  fs.writeFileSync(path.join(publicDir, 'robots.txt'), robotsTxt, 'utf-8');

  return { sitemapXml, robotsTxt, totalUrls: pages.length };
}
