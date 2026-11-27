#!/usr/bin/env node
/**
 * AIGAMERIA Marketing & Social Media Unified Control Hub CLI
 * 
 * Usage:
 *   npx tsx marketing/cli.ts <command> [subcommand] [options]
 * 
 * Commands:
 *   flow generate-prompts [--aspect=9:16|16:9]
 *   flow status
 *   ig generate-captions [--realm=shooter]
 *   ig queue [--dry-run]
 *   ig publish [--dry-run]
 *   seo audit
 *   seo generate-sitemap
 *   batch-dry-run (Runs a full safe end-to-end dry-run across all channels)
 */

import { generateAllRealmsBatch, generateRealmPrompts } from './flow/flowPromptEngine';
import { loadManifest, registerPromptsInManifest } from './flow/flowManifestManager';
import { generateInstagramCaption } from './instagram/captionEngine';
import { enqueuePost, loadQueue } from './instagram/queueManager';
import { processNextInQueue } from './instagram/publisher';
import { generateSitemapAndRobots } from './seo/sitemapGenerator';
import { runSeoAudit } from './seo/seoAuditor';
import { MARKETING_CONFIG } from './config/marketingConfig';

async function main() {
  const args = process.argv.slice(2);
  const command = args[0] || 'help';
  const subcommand = args[1] || '';

  console.log('====================================================');
  console.log('🎮 AIGAMERIA MARKETING & SOCIAL CONTROL HUB');
  console.log('====================================================');

  switch (command) {
    case 'flow': {
      if (subcommand === 'generate-prompts') {
        const aspect = (args.find(a => a.startsWith('--aspect='))?.split('=')[1] || '9:16') as '9:16' | '16:9';
        console.log(`🎬 Generating Google Flow Scene Prompts [Aspect Ratio: ${aspect}]...`);
        const prompts = generateAllRealmsBatch(aspect);
        const { added, updated } = registerPromptsInManifest(prompts);
        console.log(`✅ Generated ${prompts.length} scene prompts across 4 realms.`);
        console.log(`📁 Manifest updated: ${added} added, ${updated} refreshed.`);
        console.log('\nSample Generated Flow Prompt:');
        console.log(`[${prompts[0].title}]`);
        console.log(`Prompt: ${prompts[0].rawFlowPrompt.substring(0, 180)}...`);
      } else if (subcommand === 'status') {
        const manifest = loadManifest();
        console.log(`📊 Google Flow Asset Manifest Status:`);
        console.log(`- Total Tracked Assets: ${manifest.totalAssets}`);
        console.log(`- Manifest Version: ${manifest.version}`);
        console.log(`- Last Updated: ${manifest.lastUpdated}`);
        const byStatus = manifest.assets.reduce((acc, curr) => {
          acc[curr.status] = (acc[curr.status] || 0) + 1;
          return acc;
        }, {} as Record<string, number>);
        console.log('- Status Breakdown:', JSON.stringify(byStatus, null, 2));
      } else {
        console.log('Usage: marketing flow [generate-prompts|status]');
      }
      break;
    }

    case 'ig': {
      if (subcommand === 'generate-captions') {
        console.log('✍️ Generating punchy gamer captions with high-converting hooks...');
        for (const realmId of Object.keys(MARKETING_CONFIG.realms)) {
          const caption = generateInstagramCaption({
            realmId,
            topicTitle: MARKETING_CONFIG.realms[realmId].tacticalTopics[0],
            featureName: MARKETING_CONFIG.realms[realmId].name,
          });
          console.log(`\n--- Realm: ${realmId.toUpperCase()} ---`);
          console.log(`🔥 Hook: ${caption.hook}`);
          console.log(`🎵 Audio Mood: ${caption.suggestedAudioMood}`);
          console.log(`🏷️ Hashtags (${caption.hashtags.length}): ${caption.hashtags.slice(0, 6).join(' ')}...`);
        }
      } else if (subcommand === 'queue') {
        const queue = loadQueue();
        console.log(`📬 Instagram Posting Queue Status:`);
        console.log(`- Total Queue Size: ${queue.items.length}`);
        console.log(`- Rate Limit Safety: ${queue.rateLimitSafetyMinutes} min buffer between posts`);
        const pending = queue.items.filter(i => i.status === 'pending').length;
        const published = queue.items.filter(i => i.status === 'published').length;
        const failed = queue.items.filter(i => i.status === 'failed').length;
        console.log(`- Pending: ${pending} | Published: ${published} | Failed: ${failed}`);
      } else if (subcommand === 'publish') {
        const isDryRun = !args.includes('--live');
        console.log(`🚀 Processing next item in queue [Mode: ${isDryRun ? 'DRY-RUN' : 'LIVE'}]...`);
        const result = await processNextInQueue({ dryRun: isDryRun });
        console.log(`Result: ${result.message}`);
      } else {
        console.log('Usage: marketing ig [generate-captions|queue|publish]');
      }
      break;
    }

    case 'seo': {
      if (subcommand === 'generate-sitemap') {
        console.log('🗺️ Generating dynamic sitemap.xml and robots.txt with programmatic pages...');
        const { totalUrls } = generateSitemapAndRobots();
        console.log(`✅ Created public/sitemap.xml (${totalUrls} indexable URLs) and public/robots.txt.`);
      } else if (subcommand === 'audit') {
        console.log('🔍 Running On-Page & Technical SEO Audit...');
        const report = runSeoAudit();
        console.log(`📈 Overall SEO Score: ${report.overallScore}/100`);
        if (report.warnings.length > 0) {
          console.log('⚠️ Warnings:', report.warnings);
        }
        if (report.recommendations.length > 0) {
          console.log('💡 Recommendations:', report.recommendations);
        }
      } else {
        console.log('Usage: marketing seo [audit|generate-sitemap]');
      }
      break;
    }

    case 'batch-dry-run': {
      console.log('⚡ EXECUTING COMPLETE END-TO-END MARKETING DRY-RUN...\n');

      // 1. Flow Prompts
      console.log('Step 1: Generating Google Flow Scene Prompts...');
      const prompts = generateAllRealmsBatch('9:16');
      registerPromptsInManifest(prompts);
      console.log(`✓ Stored ${prompts.length} Google Flow prompts in manifest.\n`);

      // 2. SEO Sitemap & Robots
      console.log('Step 2: Generating Programmatic SEO Sitemap & Robots...');
      const { totalUrls } = generateSitemapAndRobots();
      console.log(`✓ Programmatic sitemap ready with ${totalUrls} targeted game keywords.\n`);

      // 3. Instagram Captions & Sample Queue
      console.log('Step 3: Generating Captions and Enqueuing Sample Reels...');
      let enqueuedCount = 0;
      for (const realmId of Object.keys(MARKETING_CONFIG.realms)) {
        const realm = MARKETING_CONFIG.realms[realmId];
        const topic = realm.tacticalTopics[0];
        const captionData = generateInstagramCaption({
          realmId,
          topicTitle: topic,
          featureName: realm.name,
        });

        try {
          enqueuePost({
            realmId,
            title: `AIGAMERIA Reel: ${topic}`,
            mediaPath: `/media/showcase_${realmId}_9x16.mp4`,
            mediaType: 'REELS',
            caption: captionData.fullCaption,
            hashtags: captionData.hashtags,
          });
          enqueuedCount++;
        } catch {
          // Already in queue
        }
      }
      console.log(`✓ Enqueued ${enqueuedCount} verified items into post_queue.json.\n`);

      // 4. Safe Publishing Dry-Run
      console.log('Step 4: Executing Safe Publisher Dry-Run...');
      const publishResult = await processNextInQueue({ dryRun: true });
      console.log(`✓ Publisher Verification: ${publishResult.message}\n`);

      // 5. SEO Audit
      console.log('Step 5: Running Technical SEO Audit...');
      const seoReport = runSeoAudit();
      console.log(`✓ Technical SEO Health Score: ${seoReport.overallScore}/100\n`);

      console.log('====================================================');
      console.log('🎉 FULL BATCH DRY-RUN COMPLETED SAFELY WITHOUT COST!');
      console.log('====================================================');
      break;
    }

    default: {
      console.log(`
Available commands:
  npx tsx marketing/cli.ts batch-dry-run
  npx tsx marketing/cli.ts flow generate-prompts [--aspect=9:16|16:9]
  npx tsx marketing/cli.ts flow status
  npx tsx marketing/cli.ts ig generate-captions
  npx tsx marketing/cli.ts ig queue
  npx tsx marketing/cli.ts ig publish [--live]
  npx tsx marketing/cli.ts seo audit
  npx tsx marketing/cli.ts seo generate-sitemap
      `);
      break;
    }
  }
}

main().catch(err => {
  console.error('Fatal CLI Error:', err);
  process.exit(1);
});
