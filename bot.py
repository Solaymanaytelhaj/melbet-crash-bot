
import os
import random
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

history = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحبا بك في Melbet Crash Bot 🚀\n\n"
        "استعمل /predict للحصول على تحليل تقريبي.\n"
        "استعمل /history لرؤية آخر التوقعات.\n\n"
        "⚠️ التوقعات غير مضمونة."
    )

async def predict(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prediction = round(random.uniform(1.10, 3.00), 2)
    history.append(prediction)

    if len(history) > 10:
        history.pop(0)

    await update.message.reply_text(
        f"🚀 توقع تقريبي: {prediction}x\n\n"
        "⚠️ هذا رقم عشوائي للتجربة وليس توقعا حقيقيا لنتيجة اللعبة."
    )

async def show_history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not history:
        await update.message.reply_text("لا توجد توقعات بعد.")
        return

    result = "\n".join(
        f"{i+1}. {value}x"
        for i, value in enumerate(history)
    )
    await update.message.reply_text("📊 آخر التوقعات:\n" + result)

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("predict", predict))
    app.add_handler(CommandHandler("history", show_history))

    app.run_polling()

if __name__ == "__main__":
    main()
