
import os
import random
import logging
from telegram import Bot
from telegram.constants import ParseMode

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL = "@citmiller_daily"

QUOTES = [
    {
        "author": "Sigmund Freud",
        "date": "1900",
        "work": "Die Traumdeutung",
        "original": "Der Traum ist die Erfüllung eines Wunsches.",
        "translation": "Сновидение есть исполнение желания.",
    },
    {
        "author": "Jacques Lacan",
        "date": "1953",
        "work": "Fonction et champ de la parole et du langage",
        "original": "L'inconscient est le discours de l'Autre.",
        "translation": "Бессознательное есть дискурс Другого.",
    },
    {
        "author": "Jacques-Alain Miller",
        "date": "1991–1992",
        "work": "La nature des semblants",
        "original": "À compléter après vérification de la source.",
        "translation": "Фрагмент будет добавлен после проверки источника.",
    },
]

async def main():
    quote = random.choice(QUOTES)

    message = (
        f"<b>{quote['author']} · {quote['date']}</b>\n"
        f"<i>{quote['work']}</i>\n\n"
        f"{quote['original']}\n\n"
        f"{quote['translation']}"
    )

    async with Bot(TOKEN) as bot:
        await bot.send_message(
            chat_id=CHANNEL,
            text=message,
            parse_mode=ParseMode.HTML,
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
