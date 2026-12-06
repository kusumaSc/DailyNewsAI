import yagmail
import os
import logging
def send_email(articles_by_category, recipient_list):
    try:
        # yagmail is the most robust library for Gmail App Passwords
        yag = yagmail.SMTP(os.getenv('GMAIL_USER'), os.getenv('GMAIL_APP_PASSWORD'))

        body = "Here is your daily news digest:\n\n"
        for category, articles in articles_by_category.items():
            body += f"### {category}\n\n"
            for i, art in enumerate(articles, 1):
                body += f"{i}. **{art['title']}**\n   Published: {art['published']}\n   Read article: {art['link']}\n\n"

        yag.send(to=recipient_list, subject="Daily News Briefing", contents=body)
        logging.info("Email sent successfully via yagmail.")
        return True
    except Exception as e:
        logging.error(f"Yagmail Connection Error: {e}")
        return False

