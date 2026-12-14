# 🏪 Fantasy Curio Shop Bot

A Telegram bot for a fantasy curio shop: browse a small catalog of magical items, view each item's picture, description and price, and navigate everything through inline buttons — no typing commands by hand.

Built with [`python-telegram-bot`](https://github.com/python-telegram/python-telegram-bot) (v21+), fully async, single file.

## Features

- **`/start`** — greeting by the user's first name, followed by the command menu
- **`/help`** — the same menu as tappable inline buttons (2 columns)
- **`/shop`** — the catalog as inline buttons with emoji, name and price
- **Item cards** — tapping an item sends its image with a caption: name, flavour description and price
- **Echo fallback** — any plain text message is echoed back (unknown commands are ignored by the text filter)

> ℹ️ This is a showcase/catalog bot: prices are displayed, but there is no cart, balance or checkout yet.

## Commands

| Command | What it does |
|---|---|
| `/start` | Greet the user and show the command menu |
| `/help` | Show the command menu as inline buttons |
| `/shop` | Show the shop catalog as inline buttons |

Buttons in the help menu and messages in general work the same way: pressing a button reuses the corresponding command handler.

## Catalog

| Item | Price | Picture |
|---|---|---|
| 🔮 Crystal of Zen | 150 🪙 | <img src="images/zen_crystal.png" width="100" alt="Crystal of Zen"> |
| 🦷 Dragon's Tooth | 500 🪙 | <img src="images/dragon_tooth.png" width="100" alt="Dragon's Tooth"> |
| 🪶 Phoenix Feather | 800 🪙 | <img src="images/phoenix_feather.png" width="100" alt="Phoenix Feather"> |
| 🧪 Elixir of Vigor | 30 🪙 | <img src="images/elixir.png" width="100" alt="Elixir of Vigor"> |
| 🍄 Glowing Mushroom | 12 🪙 | <img src="images/glow_mushroom.png" width="100" alt="Glowing Mushroom"> |
| 🗡️ Rusty Sword | 5 🪙 | <img src="images/rusty_sword.png" width="100" alt="Rusty Sword"> |

Item descriptions and prices live in the `ITEMS` list in [`bot.py`](bot.py); pictures can be found in [`images/`](images/).

## Quick start

### Requirements

- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get a token

1. Open [@BotFather](https://t.me/BotFather) in Telegram and send `/newbot`
2. Follow the prompts (name + username ending in `bot`) and copy the token it gives you

### 3. Run

```bash
export BOT_TOKEN="123456789:AA-your-token-from-BotFather"
python bot.py
```

> The token is read from the `BOT_TOKEN` environment variable — the bot stops with a `KeyError` without it. Never commit the real token to GitHub; `.env` is already listed in [`.gitignore`](.gitignore).

Then open your bot in Telegram and send `/start`.

## Project structure

```
.
├── bot.py              # the whole bot: commands, shop catalog, handlers
├── requirements.txt    # python-telegram-bot>=21
├── images/             # item pictures shown in the shop
│   ├── zen_crystal.png
│   ├── dragon_tooth.png
│   ├── phoenix_feather.png
│   ├── elixir.png
│   ├── glow_mushroom.png
│   └── rusty_sword.png
└── .gitignore          # .venv/, .env, __pycache__/
```

## How it works

- `main()` builds a `telegram.ext.Application` with `BOT_TOKEN` and registers handlers, then runs long polling (`run_polling()`).
- The `COMMANDS` dict maps command names (`start`, `help`, `shop`) to their handlers and is used both to register `CommandHandler`s and to build the help-menu buttons — one dict drives both.
- `CallbackQueryHandler` (`button_pressed`) handles all button presses:
  - `item:<index>` opens that item's card (photo + caption) from `ITEMS`,
  - any other `callback_data` is a command name and is dispatched to `COMMANDS[...]`.
- `grid()` lays buttons out two per row in an `InlineKeyboardMarkup`.
- `MessageHandler(filters.TEXT & ~filters.COMMAND, echo)` echoes plain text back.

## Adding a new item

1. Drop a picture into `images/` (e.g. `images/moon_opal.png`).
2. Add an entry to the `ITEMS` list in `bot.py`:

```python
{"emoji": "🌙", "name": "Moon Opal", "price": 250, "img": "moon_opal.png", "desc": "Glows a little brighter under a full moon."},
```

No other code changes are needed — the shop and item cards are generated from `ITEMS`.

## Tech stack

- Python 3 (async/await)
- [python-telegram-bot](https://github.com/python-telegram/python-telegram-bot) ≥ 21 (`telegram` + `telegram.ext`)
