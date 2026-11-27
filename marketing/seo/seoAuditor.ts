import fs from 'fs';
import path from 'path';

export interface SeoAuditReport {
  htmlFileFound: boolean;
  hasTitle: boolean;
  hasDescription: boolean;
  hasOpenGraph: boolean;
  hasTwitterCards: boolean;
  hasCanonicalOrManifest: boolean;
  hasStructuredData: boolean;
  hasRobotsTxt: boolean;
  hasSitemapXml: boolean;
  warnings: string[];
  recommendations: string[];
  overallScore: number;
}

export function runSeoAudit(): SeoAuditReport {
  const warnings: string[] = [];
  const recommendations: string[] = [];
  let score = 0;

  const htmlPath = path.resolve(process.cwd(), 'index.html');
  const publicDir = path.resolve(process.cwd(), 'public');

  const htmlFileFound = fs.existsSync(htmlPath);
  let content = '';
  if (htmlFileFound) {
    content = fs.readFileSync(htmlPath, 'utf-8');
    score += 10;
  } else {
    warnings.push('index.html not found in project root.');
  }

  const hasTitle = /<title>[^<]+<\/title>/i.test(content);
  if (hasTitle) score += 15;
  else warnings.push('Missing or empty <title> tag.');

  const hasDescription = /<meta\s+name=["']description["']/i.test(content);
  if (hasDescription) score += 15;
  else warnings.push('Missing <meta name="description"> tag.');

  const hasOpenGraph = /<meta\s+property=["']og:title["']/i.test(content) &&
                       /<meta\s+property=["']og:description["']/i.test(content);
  if (hasOpenGraph) score += 15;
  else warnings.push('Missing OpenGraph title or description meta tags.');

  const hasTwitterCards = /<meta\s+name=["']twitter:card["']/i.test(content);
  if (hasTwitterCards) score += 10;
  else warnings.push('Missing <meta name="twitter:card"> tag.');

  const hasCanonicalOrManifest = /<link\s+rel=["']manifest["']/i.test(content);
  if (hasCanonicalOrManifest) score += 10;
  else warnings.push('Missing manifest link.');

  const hasStructuredData = /<script\s+type=["']application\/ld\+json["']/i.test(content);
  if (hasStructuredData) score += 15;
  else {
    warnings.push('Missing JSON-LD structured data in index.html.');
    recommendations.push('Inject WebApplication and FAQPage JSON-LD schemas into index.html <head>.');
  }

  const hasRobotsTxt = fs.existsSync(path.join(publicDir, 'robots.txt'));
  if (hasRobotsTxt) score += 5;
  else recommendations.push('Generate public/robots.txt via "npm run marketing seo sitemap".');

  const hasSitemapXml = fs.existsSync(path.join(publicDir, 'sitemap.xml'));
  if (hasSitemapXml) score += 5;
  else recommendations.push('Generate public/sitemap.xml via "npm run marketing seo sitemap".');

  return {
    htmlFileFound,
    hasTitle,
    hasDescription,
    hasOpenGraph,
    hasTwitterCards,
    hasCanonicalOrManifest,
    hasStructuredData,
    hasRobotsTxt,
    hasSitemapXml,
    warnings,
    recommendations,
    overallScore: Math.min(100, score),
  };
}
