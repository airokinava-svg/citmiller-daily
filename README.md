# citmiller-daily

Daily bilingual excerpts from Freud, Lacan and Jacques-Alain Miller.

## Files
- `bot.py` — sends one randomly selected quote to the Telegram channel.
- `quotes.json` — quote database. Every entry must include `author`, `year`, `work`, `original`, `translation`, and `source`.

## Local test
Python 3.10+; no third-party packages are required.

```bash
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
export TELEGRAM_CHANNEL="@citmiller_daily"
python bot.py
```

Never commit the bot token to GitHub.

## Render Cron Job
- Runtime: Python 3
- Build command: `pip install -r requirements.txt`
- Start command: `python bot.py`
- Environment variables:
  - `TELEGRAM_BOT_TOKEN` = token from BotFather
  - `TELEGRAM_CHANNEL` = `@citmiller_daily`
- Schedule: `0 8 * * *` (08:00 UTC; 09:00 Paris in winter, 10:00 Paris in summer).
  Change to `0 7 * * *` during French summer time if the post must remain at 09:00 Paris.

Make sure the bot is an administrator of the channel and has permission to post messages.
