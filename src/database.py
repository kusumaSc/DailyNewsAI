import sqlite3
import logging

def init_db(db_path):
    """Creates the SQLite database and articles table if they don't exist."""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            url TEXT UNIQUE,
            published TEXT,
            category TEXT,
            source TEXT,
            emailed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')
        conn.commit()
        conn.close()
        logging.info("Database initialized successfully.")
    except sqlite3.Error as e:
        logging.error(f"Database initialization failed: {e}")

def save_articles(articles, db_path):
    """Saves unique articles to the database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    count = 0
    for art in articles:
        try:
            cursor.execute('''INSERT OR IGNORE INTO articles (title, url, published, category, source)
                VALUES (?, ?, ?, ?, ?)''', (art['title'], art['link'], art['published'], art['category'], art['source']))
            if cursor.rowcount > 0:
                count += 1
        except sqlite3.Error as e:
            logging.error(f"Failed to save article {art.get('title')}: {e}")
    conn.commit()
    conn.close()
    logging.info(f"Saved {count} new articles to database.")
