import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

HELP = "Что я умею? Нажми на команду:"

IMAGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

# Товары лавки. Картинки лежат в images/ (сгенерированы один раз).
ITEMS = [
    {"emoji": "🔮", "name": "Кристалл дзена", "price": 150, "img": "zen_crystal.png", "desc": "Говорят, от него даже тролли успокаиваются."},
    {"emoji": "🦷", "name": "Зуб дракона", "price": 500, "img": "dragon_tooth.png", "desc": "Тёплый на ощупь. Дракон очень сердит."},
    {"emoji": "🪶", "name": "Перо феникса", "price": 800, "img": "phoenix_feather.png", "desc": "Не горит. Проверено трижды."},
    {"emoji": "🧪", "name": "Эликсир бодрости", "price": 30, "img": "elixir.png", "desc": "Вкус мокрой брони, зато бодрит."},
    {"emoji": "🍄", "name": "Светящийся гриб", "price": 12, "img": "glow_mushroom.png", "desc": "Светит в темноте, если его не есть."},
    {"emoji": "🗡️", "name": "Ржавый меч", "price": 5, "img": "rusty_sword.png", "desc": "Почти не ржавый."},
]


def grid(buttons):
    return InlineKeyboardMarkup([buttons[i : i + 2] for i in range(0, len(buttons), 2)])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.effective_user.first_name
    await update.effective_message.reply_text(f"Привет, {name}! Добро пожаловать в лавку фэнтези-редкостей.")
    await help_cmd(update, context)


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buttons = [InlineKeyboardButton(f"/{name}", callback_data=name) for name in COMMANDS]
    await update.effective_message.reply_text(HELP, reply_markup=grid(buttons))


async def shop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buttons = [
        InlineKeyboardButton(f"{item['emoji']} {item['name']} — {item['price']}🪙", callback_data=f"item:{i}")
        for i, item in enumerate(ITEMS)
    ]
    await update.effective_message.reply_text("🏪 Лавка. Что берём?", reply_markup=grid(buttons))


async def button_pressed(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data.startswith("item:"):
        item = ITEMS[int(query.data[5:])]
        with open(os.path.join(IMAGES, item["img"]), "rb") as photo:
            await update.effective_message.reply_photo(
                photo, caption=f"{item['emoji']} {item['name']}\n{item['desc']}\nЦена: {item['price']}🪙"
            )
        return
    context.args = []  # кнопка не передаёт текст: команды сами попросят его
    await COMMANDS[query.data](update, context)


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(update.effective_message.text)


COMMANDS = {
    "start": start,
    "help": help_cmd,
    "shop": shop,
}


def main():
    token = os.environ["BOT_TOKEN"]
    app = Application.builder().token(token).build()
    for name, handler in COMMANDS.items():
        app.add_handler(CommandHandler(name, handler))
    app.add_handler(CallbackQueryHandler(button_pressed))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.run_polling()


if __name__ == "__main__":
    main()
