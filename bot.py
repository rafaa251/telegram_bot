from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv
from telegram.ext import MessageHandler, filters
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackQueryHandler
import os

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я пробный тг бот")

async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "Вот что я умею:\n"
        "/start - приветствие\n"
        "/help - путиводитель\n"
        "могу отвечать на обычные сообщения\n"
        "/menu - Доп функции"
    )
    await update.message.reply_text(text)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.reply.lower()
    if "Привет" in text:
        await update.message.reply_text("Салам братуха")
    else:
        await update.message.reply_text(update.message.text)

keyboard = [
    [InlineKeyboardButton("Создание списка", callback_data="list"),
     InlineKeyboardButton("Мем", callback_data="ha-ha")],
    [InlineKeyboardButton("Игра", callback_data="hz"),
     InlineKeyboardButton("Топ мира", callback_data="top")]
     
    ]

menu = InlineKeyboardMarkup(keyboard)

async def  menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Выбери кнопку:",
        reply_markup=menu
    )

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data == "list":
        await query.edit_message_text("Отправь хрень для создания списка")
    elif data == "ha-ha":
        await query.edit_message_text("Муж говорит жене: Ты на первом месте в моем массиве интересов")
    elif data == "hz":
        await query.edit_message_text("Игра")
    elif data == "top":
        await query.edit_message_text("Топ мира")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler('start', start))
app.add_handler(CommandHandler('help', help))
app.add_handler(CommandHandler("menu", menu_handler))
app.add_handler(CallbackQueryHandler(handle_buttons))
app.add_handler(MessageHandler(filters.TEXT, echo))

app.run_polling()




