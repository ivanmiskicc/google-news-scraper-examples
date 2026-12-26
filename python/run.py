import csv
import os
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    raise SystemExit("Set APIFY_TOKEN in your environment first.")

client = ApifyClient(token)

run = client.actor("miskic/google-news-scraper").call(
    run_input={
        "queries": ["artificial intelligence", "openai"],
        "country": "us",
        "language": "en",
        "timeframe": "7d",
        "maxArticles": 25,
        "excludeSources": ["PR Newswire", "Business Wire"],
    }
)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} articles")

fields = ["publishedAt", "source", "sourceDomain", "title", "snippet", "url", "query"]

with open("news.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(items)

print("Saved news.csv")
