import os
import json
import feedparser
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

def load_feeds(filepath):
    """
    Reads the RSS feed configuration from a JSON file.
    """
    with open(filepath, 'r') as f:
        return json.load(f)

def fetch_rss_feeds(feeds_dict):
    """
    Iterates through categories and feeds, parsing each one.
    """
    all_articles = []
    
    for category, urls in feeds_dict.items():
        for url in urls:
            print(f"Fetching {category} feed: {url}")
            feed = feedparser.parse(url)
            
            for entry in feed.entries:
                # Basic extraction
                article = {
                    'title': entry.get('title'),
                    'link': entry.get('link'),
                    'published': entry.get('published', 'N/A'),
                    'category': category,
                    'source': feed.feed.get('title', 'Unknown')
                }
                all_articles.append(article)
    return all_articles

if __name__ == "__main__":
    # Get feed file path from environment
    feed_path = os.getenv('RSS_FEEDS_FILE')
    
    if not feed_path or not os.path.exists(feed_path):
        print(f"Error: Feed file not found at {feed_path}")
    else:
        feeds = load_feeds(feed_path)
        articles = fetch_rss_feeds(feeds)
        
        print(f"\nSuccessfully collected {len(articles)} articles (including potential duplicates).")
        # Print a sample to verify
        if articles:
            print(f"Sample: {articles[0]['title']} - {articles[0]['link']}")

# .venv\Scripts\activate; python src/main.py

