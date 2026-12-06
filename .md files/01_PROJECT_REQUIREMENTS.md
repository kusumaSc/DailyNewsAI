# DailyNewsAI --- Project Requirements

## 1. Project goal

Build a simple personal daily news briefing application for Windows 10.

Every day at **10:30 AM India Standard Time**, the application should
collect recent news from selected RSS feeds, organise the articles,
remove duplicates, and send an email containing **headlines and original
article links**.

The user mainly wants AI and technology news. The first version should
prioritise reliability and simplicity over advanced AI features.

## 2. Email output

The email should be easy to scan on a phone or computer.

Example:

### AI News

1.  **Headline of article one** Published: 5 Dec 2026\
    Read article: \[Original article link\]

2.  **Headline of article two** Published: 5 Dec 2026\
    Read article: \[Original article link\]

### Technology News

1.  **Headline** Published: 5 Dec 2026\
    Read article: \[Original article link\]

Only show categories that have articles. Each headline must link to the
original publisher's article. Do not invent headlines, summaries, dates,
or URLs.

## 3. Topics and categories

Use these categories:

1.  AI
2.  General Technology
3.  .NET and C#
4.  Python
5.  Azure and Cloud
6.  Cybersecurity

AI and General Technology are the highest priorities. The other
categories should appear when relevant articles are available.

## 4. Core requirements

-   Read news from RSS feeds; prefer RSS over scraping web pages.
-   Keep source URLs configurable in a JSON file.
-   Collect article title, original URL, publication date, source name,
    and description/summary if supplied by the feed.
-   Categorise articles using simple keyword rules initially.
-   Remove duplicates using the canonical article URL (normalise
    tracking query parameters if practical).
-   Filter out old articles using a configurable look-back period
    (default: last 24 hours).
-   Store collected articles in SQLite.
-   Avoid sending the same article repeatedly.
-   Send a formatted HTML email through Gmail SMTP.
-   Read credentials from a `.env` file. Never hard-code passwords or
    API keys.
-   Log collection, filtering, database, and email errors.
-   Continue processing other feeds if one feed fails.
-   Provide a test mode that collects and displays news without sending
    email.
-   Do not send an empty email. Log that no eligible articles were found
    instead.

## 5. Gemini usage

The user has confirmed that Gemini 3.1 Flash Lite works in the Continue
extension.

For the first working version, **Gemini is not required to collect or
display headlines and links**. RSS already supplies those fields. This
reduces API usage and avoids making the daily news workflow dependent on
Gemini availability.

Gemini may optionally be added later for: - Improving category
classification when keyword rules are insufficient. - Generating a
one-line summary, only if the user chooses to add summaries. - Helping
write, explain, debug, and review the project code through Continue.

Do not call Gemini once per article in the basic version. Do not send
full article text to Gemini when only headlines and links are required.
Do not add an AI feature unless it provides clear value.

## 6. Technology stack

-   Python 3.12
-   VS Code
-   `feedparser` for RSS feeds
-   `python-dotenv` for environment variables
-   Python standard-library `sqlite3` for the database
-   Python standard-library `smtplib` and `email` for Gmail SMTP
-   `requests` only if genuinely needed
-   Streamlit for an optional dashboard in a later phase
-   Windows Task Scheduler for daily automation
-   Gemini 3.1 Flash Lite through Continue for coding assistance

Prefer fewer dependencies. Do not install or use Ollama or another local
LLM.

## 7. Current environment

The user has: - Windows 10 - Python 3.12.10 - VS Code - Project folder:
`C:\Users\Windows 10\Documents\DailyNewsAI` - Existing `.venv`
directory - Existing `requirements.txt` file (46 bytes) - Gemini 3.1
Flash Lite working in Continue

Important: the previous `pip show` command reported packages missing.
The terminal prompt did not show `(.venv)`, so it may have checked
global Python rather than the project virtual environment. First
activate `.venv`, then install dependencies using `python -m pip`.

## 8. Security

-   Never ask the user to paste Gmail app passwords or Gemini API keys
    into chat.
-   Store secrets in `.env`.
-   Add `.env`, `.venv/`, `data/`, `__pycache__/`, and generated
    database files to `.gitignore`.
-   Provide `.env.example` with placeholder values only.
-   Never print secrets in logs.
-   Explain that Gmail app passwords should be revoked if exposed.

## 9. Definition of done

The first version is complete when: 1. Running a test command reads RSS
feeds successfully. 2. It displays genuine headlines and original links.
3. It categorises and deduplicates articles. 4. It stores articles in
SQLite. 5. It sends a correctly formatted test email. 6. It avoids
repeating already-emailed articles. 7. Windows Task Scheduler can run it
daily at 10:30 AM, provided the computer is awake and connected to the
internet. 8. Errors are logged and do not expose credentials.
