import json
import logging
import os
import smtplib
import sqlite3
from email.message import EmailMessage
from dotenv import load_dotenv
from fetch_news import load_feeds, fetch_rss_feeds
from database import init_db, save_articles
from email_service import send_email

load_dotenv()

# Explicitly remove any existing handlers to prevent FileHandler from persisting
for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)
# Configure logging to STDOUT only
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def load_config():
    with open('config/settings.json', 'r') as f:
        return json.load(f)

def main():
    if not os.path.exists('data'): os.makedirs('data')
    try:
        config = load_config()
        db_path = os.path.join('data', config['database_filename'])
        
        # 1. Initialize
        init_db(db_path)

        # 2. Fetch News
        feed_path = os.getenv('RSS_FEEDS_FILE')
        feeds = load_feeds(feed_path)
        all_articles = fetch_rss_feeds(feeds)

        # 3. Save to DB
        save_articles(all_articles, db_path)

        # 4. Fetch unsent articles
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT title, url, published, category FROM articles WHERE emailed = 0")
        rows = cursor.fetchall()

        if not rows:
            logging.info("No new articles to send.")
            return

        grouped = {}
        for row in rows:
            cat = row[3]
            if cat not in grouped: grouped[cat] = []
            grouped[cat].append({'title': row[0], 'link': row[1], 'published': row[2]})

        # 5. Send
        if send_email(grouped, config['email_settings']['recipient_emails']):
            cursor.execute("UPDATE articles SET emailed = 1 WHERE emailed = 0")
            conn.commit()
            
        conn.close()
    except Exception as e:
        logging.critical(f"Application error: {e}")

if __name__ == "__main__":
    main()

