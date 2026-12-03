import http.server
import json
import os
import random
import socketserver
import threading
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Poll, Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9036499463:AAG4d-CZyf0y-QOW5pGa_LxkxLNyVVR1xRw")
QUESTIONS_FILE = "questions.json"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        pass


def start_health_server():
    port = int(os.getenv("PORT", "10000"))
    server = socketserver.TCPServer(("0.0.0.0", port), QuietHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()


def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


async def send_quiz_question(chat_id, context: ContextTypes.DEFAULT_TYPE):
    questions = load_questions()
    if not questions:
        await context.bot.send_message(chat_id=chat_id, text="Savollar bazasi bo‘sh.")
        return

    q = random.choice(questions)
    options = list(q["options"])
    random.shuffle(options)

    correct_index = options.index(q["answer"])
    question_text = f"CEFR Test: {q['question']}"[:300]

    await context.bot.send_poll(
        chat_id=chat_id,
        question=question_text,
        options=options,
        type=Poll.QUIZ,
        correct_option_id=correct_index,
        is_anonymous=False,
    )

    keyboard = [[InlineKeyboardButton("➡️ Keyingi savol", callback_data="next_q")]]
    await context.bot.send_message(
        chat_id=chat_id,
        text="Javobni tanlang va Keyingi savol tugmasini bosing:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! @INGLIZTILICEFR_bot ga xush kelibsiz.\n"
        "Testni boshlash uchun /test buyrug‘ini yuboring."
    )


async def test_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_quiz_question(update.effective_chat.id, context)


async def handle_next_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await send_quiz_question(query.message.chat_id, context)


def main():
    start_health_server()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("test", test_cmd))
    app.add_handler(CallbackQueryHandler(handle_next_question, pattern="^next_q$"))
    app.run_polling()


if __name__ == "__main__":
    main()
