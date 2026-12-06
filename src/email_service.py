import os
import json
import logging
import urllib.request
def send_email(articles_by_category, recipient_list):
    url = "https://api.sendgrid.com/v3/mail/send"
        body = "Here is your daily news digest:\n\n"
        for category, articles in articles_by_category.items():
            body += f"### {category}\n\n"
            for i, art in enumerate(articles, 1):
                body += f"{i}. {art['title']}\n   Published: {art['published']}\n   Read article: {art['link']}\n\n"

    data = {
        "personalizations": [{"to": [{"email": email} for email in recipient_list]}],
        "from": {"email": os.getenv('GMAIL_USER')},
        "subject": "Daily News Briefing",
        "content": [{"type": "text/plain", "value": body}]
    }

    req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'))
    req.add_header("Authorization", f"Bearer {os.getenv('SENDGRID_API_KEY')}")
    req.add_header("Content-Type", "application/json")

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            logging.info(f"Email sent via pure-python. Status: {response.status}")
        return True
    except Exception as e:
        logging.error(f"Pure-Python Request Error: {e}")
        return False

