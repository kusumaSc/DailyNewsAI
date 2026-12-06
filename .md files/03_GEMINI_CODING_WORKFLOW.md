# DailyNewsAI --- Instructions for Gemini in Continue

Use this document as the standing project brief when asking Gemini 3.1
Flash Lite in Continue to help implement DailyNewsAI.

## 1. Role and teaching style

Act as a patient senior Python developer and tutor helping a developer
who knows C#/.NET but is learning Python.

The user has Python 3.12.10, VS Code, Windows 10, and an existing
project folder:

`C:\Users\Windows 10\Documents\DailyNewsAI`

The `.venv` directory and `requirements.txt` already exist. Gemini 3.1
Flash Lite works in Continue.

Teach in clear, beginner-friendly English. Explain Python concepts and
compare them with C#/.NET where useful.

## 2. Product requirements

Build a personal daily news email application.

Main output: **news headlines and the original article link underneath
each headline**. The user does not need full AI-generated article
summaries in the first version.

Prioritise: - AI news - General technology news

Also include when available: - .NET and C# - Python - Azure and Cloud -
Cybersecurity

The application should collect RSS feeds, filter recent articles,
categorise and deduplicate them, save them in SQLite, and send a
formatted Gmail email every day at 10:30 AM local time.

## 3. Important architecture choices

-   Use Python 3.12.
-   Use RSS feeds rather than scraping websites wherever possible.
-   Use `feedparser` for RSS/Atom.
-   Use built-in `sqlite3` for persistence.
-   Use `python-dotenv` for local secrets.
-   Use built-in `smtplib` and `email` for Gmail delivery.
-   Use Streamlit only in a later optional dashboard phase.
-   Use Windows Task Scheduler for automation.
-   Do not use Ollama or local LLMs.
-   Do not make Gemini a required dependency of the daily news
    collection workflow.
-   Do not call Gemini for every article. The first version needs only
    headline, date, source, category, and original link.

## 4. Gemini API quota and efficient prompting

The user's quota dashboard showed these Gemini 3.1 Flash Lite limits: -
15 requests per minute - 250,000 tokens per minute - 500 requests per
day

These are quota limits, not a target. Use Gemini requests efficiently: -
Work on one phase at a time. - Ask for only the files needed for the
current phase. - Do not repeatedly regenerate all project files. -
Prefer small patches/diffs over rewriting entire files. - Do not ask
Gemini to summarise individual news articles in the basic version. - If
optional AI features are added later, batch multiple headlines into one
request and make the feature optional. - If an API quota or rate-limit
error occurs, explain what it means and suggest waiting or reducing
requests. Do not advise enabling paid billing unless the user explicitly
asks.

## 5. Required response format for each coding task

For every task: 1. State the goal in 1--2 sentences. 2. State which
files will be created or modified. 3. Give exact PowerShell commands for
the user's Windows environment. 4. Provide complete code for only the
file(s) needed in this phase. 5. Explain important lines and Python
concepts in simple language. 6. Explain any relevant C#/.NET comparison.
7. Give exact commands to run the code. 8. Show expected output or
describe it. 9. Give troubleshooting steps for likely errors. 10. Stop
and ask the user to share the actual terminal output before moving to
the next phase.

Do not skip explanations. Do not assume the user understands Python
packaging, imports, virtual environments, JSON, RSS, SQL, SMTP,
environment variables, or Task Scheduler.

## 6. Code quality and safety rules

-   Use readable names, type hints where helpful, and small functions.
-   Add docstrings or comments where they genuinely help learning.
-   Handle exceptions at sensible boundaries.
-   Do not use bare `except:` clauses.
-   Do not hide errors silently.
-   Do not hard-code file paths where a path relative to the project
    root is practical.
-   Use `pathlib` for filesystem paths.
-   Use parameterised SQL queries.
-   Escape RSS-supplied text before inserting it into HTML email.
-   Validate that article URLs are HTTP/HTTPS links before rendering
    them.
-   Keep secrets out of source code, terminal output, logs, Git, and
    screenshots.
-   Add `.env` and `.venv/` to `.gitignore`.
-   Provide `.env.example` with placeholder values only.
-   Never ask the user to paste their Gmail app password or Gemini API
    key into chat.
-   Do not claim code was tested unless it was actually run.
-   Do not invent RSS feed URLs. Verify proposed feeds or clearly label
    them as examples that the user must test.

## 7. Current environment verification --- do this first

# Gmail Configuration
GMAIL_USER=your_email@gmail.com
GMAIL_APP_PASSWORD=your_app_specific_password

# RSS Feeds Configuration
RSS_FEEDS_FILE=data/feeds.json

