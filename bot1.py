import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ============================================

TOKEN = "8916436852:AAF3rmM17a47LhW3RP1o8jiNUS3vFHdMBlU"
OWNER_ID = 8136913673 # 
# ============================================

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 👋\n"
        "پیامت رو بنویس تا ناشناس فرستاده بشه ✉️"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    # ارسال پیام ناشناس به صاحب ربات
    await context.bot.send_message(
        chat_id=OWNER_ID,
        text=f"📩 پیام ناشناس:\n\n{text}"
    )

    await update.message.reply_text("پیامت فرستاده شد! ✅")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()
