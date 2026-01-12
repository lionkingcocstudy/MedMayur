from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8530529661:AAH9Wa-9KvoEruZkdI0F7dsZFPD8SGcBuY8"
LINK = "https://meet.google.com/pbg-hqyy-hxt"

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "hi":
        await update.message.reply_text(LINK)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("Bot is running...")
app.run_polling()
