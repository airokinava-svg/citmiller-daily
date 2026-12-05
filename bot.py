
import os
import json
import random
import logging
from pathlib import Path
from telegram import Bot
from telegram.constants import ParseMode

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL = "@citmiller_daily"

DATA_FILE = Path("publication_state.json")

QUOTES = [
    {
        "author": "Sigmund Freud",
        "year": "1900",
        "work": "Die Traumdeutung",
        "original": "Der Traum ist die Erfüllung eines Wunsches.",
        "translation": "Сновидение есть исполнение желания.",
        "source": "Die Traumdeutung, 1900. Формулировка требует сверки с изданием."
    },
    {
        "author": "Jacques Lacan",
        "year": "1953",
        "work": "Fonction et champ de la parole et du langage",
        "original": "L'inconscient est le discours de l'Autre.",
        "translation": "Бессознательное есть дискурс Другого.",
        "source": "Écrits, 1966. Формулировка требует сверки с изданием."
    },
    {
        "author": "Jacques-Alain Miller",
        "year": "1991–1992",
        "work": "La nature des semblants",
        "original": "Цитата будет добавлена после проверки.",
        "translation": "Перевод будет добавлен после проверки.",
        "source": "La nature des semblants, 1991–1992."
    }
]

def load_state():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return {"authors": []}

def save_state(state):
    DATA_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

async def main():
    state = load_state()
    authors = ["Sigmund Freud", "Jacques Lacan", "Jacques-Alain Miller"]

    if len(state["authors"]) >= 3:
        state["authors"] = []

    available_authors = [
        author for author in authors
        if author not in state["authors"]
    ]

    author = random.choice(available_authors)
    candidates = [q for q in QUOTES if q["author"] == author]
    quote = random.choice(candidates)

    message = (
        f"<b>{quote['author']} · {quote['year']}</b>\n"
        f"<i>{quote['work']}</i>\n\n"
        f"{quote['original']}\n\n"
        f"{quote['translation']}\n\n"
        f"<i>Источник: {quote['source']}</i>"
    )

    async with Bot(TOKEN) as bot:
        await bot.send_message(
            chat_id=CHANNEL,
            text=message,
            parse_mode=ParseMode.HTML
        )

    state["authors"].append(author)
    save_state(state)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
