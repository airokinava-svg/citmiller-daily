
import os
import json
import random
import logging
import html
from pathlib import Path

from telegram import Bot
from telegram.constants import ParseMode

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL = "@citmiller_daily"
QUOTES_FILE = Path(__file__).with_name("quotes.json")


def load_quotes():
    with QUOTES_FILE.open("r", encoding="utf-8") as file:
        quotes = json.load(file)

    if not isinstance(quotes, list) or not quotes:
        raise ValueError("The quotes database is empty.")

    required = [
        "author", "year", "work",
        "original", "translation", "source"
    ]

    for quote in quotes:
        if not all(
            isinstance(quote.get(key), str) and quote[key].strip()
            for key in required
        ):
            raise ValueError(
                "A quote has missing or empty fields."
            )

    return quotes


def format_message(quote):
    author = html.escape(quote["author"])
    year = html.escape(quote["year"])
    work = html.escape(quote["work"])
    original = html.escape(quote["original"])
    translation = html.escape(quote["translation"])
    source = html.escape(quote["source"])

    return (
        f"<b>{author} · {year}</b>\n"
        f"<i>{work}</i>\n\n"
        f"{original}\n\n"
        f"{translation}\n\n"
        f"<i>Источник: {source}</i>"
    )


async def main():
    quotes = load_quotes()
    quote = random.choice(quotes)
    message = format_message(quote)

    async with Bot(TOKEN) as bot:
        await bot.send_message(
            chat_id=CHANNEL,
            text=message,
            parse_mode=ParseMode.HTML
        )

    logging.info("Publication sent: %s", quote["author"])


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
