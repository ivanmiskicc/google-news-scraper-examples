import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN in your environment first.');
    process.exit(1);
}

const client = new ApifyClient({ token });

const run = await client.actor('miskic/google-news-scraper').call({
    queries: ['openai', 'anthropic'],
    country: 'us',
    timeframe: '24h',
    maxArticles: 25,
    onlyNew: true,
    monitorName: 'ai-news-daily',
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(JSON.stringify(items, null, 2));
