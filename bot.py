import json
import os
import random
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CallbackQueryHandler, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "9036499463:AAG4d-CZyf0y-QOW5pGa_LxkxLNyVVR1xRw")
QUESTIONS_FILE = "questions.json"
USER_STATE = {}


def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


async def send_question(chat_id, context: ContextTypes.DEFAULT_TYPE):
    questions = load_questions()
    if not questions:
        await context.bot.send_message(chat_id=chat_id, text="Savollar bazasi bo‘sh.")
        return

    q = random.choice(questions)
    options = list(q["options"])
    random.shuffle(options)

    USER_STATE[chat_id] = {
        "question": q["question"],
        "answer": q["answer"],
    }

    keyboard = [
        [InlineKeyboardButton(opt, callback_data=f"ans:{opt}")] for opt in options
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await context.bot.send_message(
        chat_id=chat_id,
        text=f"📝 *CEFR Test*\n\n{q['question']}",
        parse_mode="Markdown",
        reply_markup=reply_markup,
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! @INGLIZTILICEFR_bot ga xush kelibsiz.\n"
        "Yangi test boshlash uchun /test buyrug‘ini yuboring."
    )


async def test_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_question(update.effective_chat.id, context)


async def handle_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    chat_id = query.message.chat_id
    chosen = query.data.replace("ans:", "", 1)
    state = USER_STATE.get(chat_id)

    if not state:
        await query.edit_message_text("Bu savol eskirgan. Yangi savol uchun /test bosing.")
        return

    correct = state["answer"]
    if chosen == correct:
        text = f"✅ To‘g‘ri!\n\n{state['question']}\nJavob: *{correct}*\n\nYana savol uchun /test"
    else:
        text = (
            f"❌ Noto‘g‘ri. Siz tanladingiz: *{chosen}*\n"
            f"To‘g‘ri javob: *{correct}*\n\n"
            f"Yana savol uchun /test"
        )

    await query.edit_message_text(text=text, parse_mode="Markdown")


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("test", test_cmd))
    app.add_handler(CallbackQueryHandler(handle_answer, pattern="^ans:"))
    app.run_polling()


if __name__ == "__main__":
    main()
