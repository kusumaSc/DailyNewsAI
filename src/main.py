
import json
import logging
import os
import sqlite3
import sys
from pathlib import Path

from dotenv import load_dotenv

# Find the project root (one level above the src folder)
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Create the data directory if it does not exist
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# Configure logging to GitHub Actions console
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
    force=True
)

# Import our project modules
from fetch_news import load_feeds, fetch_rss_feeds
from database import init_db, save_articles
from email_service import send_email


def load_config():
    """Load application settings from the config folder."""

    config_path = PROJECT_ROOT / "config" / "settings.json"

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    with config_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    try:
        logging.info("DailyNewsAI application started.")

        # 1. Load configuration
        config = load_config()

        # 2. Prepare database path
        db_path = DATA_DIR / config["database_filename"]

        # 3. Initialize database
        logging.info("Initializing database...")
        init_db(str(db_path))

        # 4. Load RSS feed configuration
        feed_path_value = os.getenv("RSS_FEEDS_FILE")

        if not feed_path_value:
            raise ValueError(
                "RSS_FEEDS_FILE environment variable is missing."
            )

        feed_path = Path(feed_path_value)

        if not feed_path.is_absolute():
            feed_path = PROJECT_ROOT / feed_path

        if not feed_path.exists():
            raise FileNotFoundError(
                f"RSS feeds configuration not found: {feed_path}"
            )

        # 5. Fetch news
        logging.info("Loading RSS feeds...")
        feeds = load_feeds(str(feed_path))

        logging.info("Fetching news articles...")
        all_articles = fetch_rss_feeds(feeds)

        logging.info("Fetched %d articles.", len(all_articles))

        # 6. Save articles to database
        save_articles(all_articles, str(db_path))

        # 7. Retrieve articles that have not been emailed
        logging.info("Checking for unsent articles...")

        conn = sqlite3.connect(str(db_path))

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT title, url, published, category
                FROM articles
                WHERE emailed = 0
            """)

            rows = cursor.fetchall()

            if not rows:
                logging.info("No new articles to send.")
                return

            # 8. Group articles by category
            grouped = {}

            for row in rows:
                title, url, published, category = row

                if category not in grouped:
                    grouped[category] = []

                grouped[category].append({
                    "title": title,
                    "link": url,
                    "published": published
                })

            logging.info(
                "Found %d unsent articles across %d categories.",
                len(rows),
                len(grouped)
            )

            # 9. Send email
            logging.info("Sending daily news email...")

            recipients = config["email_settings"]["recipient_emails"]

            email_sent = send_email(grouped, recipients)

            if email_sent:
                cursor.execute("""
                    UPDATE articles
                    SET emailed = 1
                    WHERE emailed = 0
                """)

                conn.commit()

                logging.info("Email sent successfully.")
            else:
                logging.error(
                    "Email sending failed. Articles remain unsent."
                )

                raise RuntimeError("Email service returned failure.")

        finally:
            # Always close the database connection
            conn.close()

        logging.info("DailyNewsAI execution completed.")

    except Exception:
        logging.exception("DailyNewsAI execution failed.")
        raise


if __name__ == "__main__":
    main()
