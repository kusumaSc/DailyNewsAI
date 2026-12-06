import json
import logging
import os
import smtplib
import sqlite3
from email.message import EmailMessage
from dotenv import load_dotenv
from fetch_news import load_feeds, fetch_rss_feeds
from database import init_db, save_articles

if os.getenv('GITHUB_ACTIONS') is None:
load_dotenv()

# Configure logging
log_dir = None
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# Ensure logging config uses the absolute path or is handled after directory creation
log_file = os.path.join(log_dir, 'news.log')

logging.basicConfig(level=logging.INFO,
    filename=log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    force=True  # Force re-configuration
)

def load_config():
    with open('config/settings.json', 'r') as f:
        return json.load(f)

def send_email(articles_by_category, recipient_list):
    """Sends the formatted news digest via Gmail."""
    msg = EmailMessage()
    msg['Subject'] = "Daily News Briefing"
    msg['From'] = os.getenv('GMAIL_USER')
    msg['To'] = ", ".join(recipient_list)

    body = "Here is your daily news digest:\n\n"
    
    for category, articles in articles_by_category.items():
        body += f"### {category}\n\n"
        for i, art in enumerate(articles, 1):
            body += f"{i}. **{art['title']}**\n   Published: {art['published']}\n   Read article: {art['link']}\n\n"
    
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(os.getenv('GMAIL_USER'), os.getenv('GMAIL_APP_PASSWORD'))
            smtp.send_message(msg)
        logging.info("Email sent successfully.")
        return True
    except Exception as e:
        logging.error(f"Failed to send email: {e}")
        return False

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

