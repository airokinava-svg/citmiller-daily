import html
import json
import os
import random
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
QUOTES_FILE = BASE_DIR / "quotes.json"

def load_quotes():
    if not QUOTES_FILE.exists():
        raise FileNotFoundError(f"Missing database: {QUOTES_FILE}")
    with QUOTES_FILE.open("r", encoding="utf-8") as f:
        quotes = json.load(f)
    if not isinstance(quotes, list) or not quotes:
        raise ValueError("quotes.json must contain at least one quote.")
    required = ("author", "year", "work", "original", "translation", "source")
    for i, quote in enumerate(quotes, 1):
        if not isinstance(quote, dict):
            raise ValueError(f"Quote #{i} must be a JSON object.")
        missing = [key for key in required if not str(quote.get(key, "")).strip()]
        if missing:
            raise ValueError(f"Quote #{i} is missing: {', '.join(missing)}")
    return quotes

def make_message(q):
    author = html.escape(str(q["author"]))
    year = html.escape(str(q["year"]))
    original = html.escape(str(q["original"]))
    translation = html.escape(str(q["translation"]))
    work = html.escape(str(q["work"]))
    source = str(q["source"]).strip()

    if source.startswith("https://") or source.startswith("http://"):
        safe_url = html.escape(source, quote=True)
        source_line = f'<a href="{safe_url}">Source</a>'
    else:
        source_line = html.escape(source)

    return (
        f"🇫🇷 <b>{author}</b> · {year}\n\n"
        f"<blockquote>{original}</blockquote>\n\n"
        f"🇷🇺 {translation}\n\n"
        f"<i>{work}</i>\n"
        f"{source_line}"
    )

def send_message(text):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    channel = os.environ.get("TELEGRAM_CHANNEL", "@citmiller_daily")
    if not token:
        raise RuntimeError("Set the TELEGRAM_BOT_TOKEN environment variable.")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = urllib.parse.urlencode({
        "chat_id": channel,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": "true",
    }).encode("utf-8")
    request = urllib.request.Request(url, data=payload, method="POST")
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))
    if not result.get("ok"):
        raise RuntimeError(f"Telegram API error: {result}")
    print("Published successfully.")

def main():
    quotes = load_quotes()
    quote = random.choice(quotes)
    send_message(make_message(quote))

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
