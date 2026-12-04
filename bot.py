import http.server
import json
import os
import random
import socketserver
import threading
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Poll,
    ReplyKeyboardMarkup,
    Update,
)
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9036499463:AAG4d-CZyf0y-QOW5pGa_LxkxLNyVVR1xRw")
QUESTIONS_FILE = "questions.json"

SEEN_IDS = {}
ACTIVE_MODE = {}

MAIN_MENU = ReplyKeyboardMarkup(
    [
        ["📝 Quiz (Grammar/Vocab)", "📖 Reading"],
        ["🎧 Listening", "✍️ Writing"],
        ["🗣 Speaking", "📊 Statistika"],
    ],
    resize_keyboard=True,
)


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


def ensure_questions():
    if not os.path.exists(QUESTIONS_FILE):
        import generate_questions
        generate_questions.build_all()


def load_by_type(q_type: str):
    ensure_questions()
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [item for item in data if item.get("type") == q_type]


def pick_unseen(chat_id: int, q_type: str):
    items = load_by_type(q_type)
    if not items:
        return None
    user_seen = SEEN_IDS.setdefault(chat_id, {}).setdefault(q_type, set())
    unseen = [x for x in items if x["id"] not in user_seen]
    if not unseen:
        user_seen.clear()
        unseen = items
    chosen = random.choice(unseen)
    user_seen.add(chosen["id"])
    return chosen


async def send_section_item(chat_id: int, q_type: str, context: ContextTypes.DEFAULT_TYPE):
    ACTIVE_MODE[chat_id] = q_type
    item = pick_unseen(chat_id, q_type)
    if not item:
        await context.bot.send_message(chat_id=chat_id, text="Bu bo‘limda savollar topilmadi.")
        return

    next_btn = InlineKeyboardMarkup(
        [[InlineKeyboardButton("➡️ Keyingi savol", callback_data=f"next:{q_type}")]]
    )

    if q_type in ("quiz", "reading", "listening"):
        if q_type == "reading":
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"📖 <b>READING [{item['level']}]</b>\n\n{item['passage']}",
                parse_mode="HTML",
            )
        elif q_type == "listening":
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"🎧 <b>LISTENING SCRIPT [{item['level']}]</b>\n\n<i>{item['audio_script']}</i>",
                parse_mode="HTML",
            )

        options = list(item["options"])
        random.shuffle(options)
        correct_idx = options.index(item["answer"])
        q_title = f"[{item['level']} • {q_type.upper()}] {item['question']}"[:300]

        await context.bot.send_poll(
            chat_id=chat_id,
            question=q_title,
            options=options,
            type=Poll.QUIZ,
            correct_option_id=correct_idx,
            is_anonymous=False,
        )
        await context.bot.send_message(
            chat_id=chat_id,
            text="Javobni tanlang va Keyingi savol tugmasini bosing:",
            reply_markup=next_btn,
        )

    elif q_type == "writing":
        await context.bot.send_message(
            chat_id=chat_id,
            text=(
                f"✍️ <b>WRITING TOPSHIRIQ [{item['level']}]</b>\n\n"
                f"📌 <b>Mavzu:</b> {item['prompt']}\n"
                f"📏 <b>Hajm:</b> kamida {item['min_words']} ta so‘z\n"
                f"💡 <b>Maslahat:</b> {item['tip']}\n\n"
                "Javobingizni shu yerga yozib yuboring yoki keyingi topshiriqqa o‘ting:"
            ),
            parse_mode="HTML",
            reply_markup=next_btn,
        )

    elif q_type == "speaking":
        await context.bot.send_message(
            chat_id=chat_id,
            text=(
                f"🗣 <b>SPEAKING SAVOL [{item['level']}]</b>\n\n"
                f"❓ <b>Savol:</b> {item['prompt']}\n"
                f"⏱ <b>Tavsiya etilgan vaqt:</b> {item['seconds']} soniya\n\n"
                "Ovozli xabar (🎤) yuboring yoki keyingi savolga o‘ting:"
            ),
            parse_mode="HTML",
            reply_markup=next_btn,
        )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ensure_questions()
    await update.message.reply_text(
        "Assalomu alaykum! <b>@INGLIZTILICEFR_bot</b> ga xush kelibsiz.\n\n"
        "Har bir bo‘limda <b>200 tadan</b> (jami 1 000 ta) takrorlanmas CEFR savol va topshiriqlar mavjud.\n"
        "Quyidagi menyudan bo‘limni tanlang:",
        parse_mode="HTML",
        reply_markup=MAIN_MENU,
    )


async def handle_menu_and_inputs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    chat_id = update.effective_chat.id

    mapping = {
        "📝 Quiz (Grammar/Vocab)": "quiz",
        "📖 Reading": "reading",
        "🎧 Listening": "listening",
        "✍️ Writing": "writing",
        "🗣 Speaking": "speaking",
    }

    if text in mapping:
        await send_section_item(chat_id, mapping[text], context)
        return

    if text == "📊 Statistika":
        seen = SEEN_IDS.get(chat_id, {})
        msg = (
            "📊 <b>Sizning natijalaringiz:</b>\n\n"
            f"📝 Quiz: {len(seen.get('quiz', []))} / 200\n"
            f"📖 Reading: {len(seen.get('reading', []))} / 200\n"
            f"🎧 Listening: {len(seen.get('listening', []))} / 200\n"
            f"✍️ Writing: {len(seen.get('writing', []))} / 200\n"
            f"🗣 Speaking: {len(seen.get('speaking', []))} / 200"
        )
        await update.message.reply_text(msg, parse_mode="HTML")
        return

    mode = ACTIVE_MODE.get(chat_id)
    if mode == "writing" and text:
        words = len(text.split())
        next_btn = InlineKeyboardMarkup(
            [[InlineKeyboardButton("➡️ Keyingi Writing", callback_data="next:writing")]]
        )
        await update.message.reply_text(
            f"✅ Yozma javobingiz qabul qilindi! So‘zlar soni: <b>{words} ta</b>.\n"
            "Grammatika va bog‘lovchi so‘zlarni (however, because, firstly) tekshirib chiqing.",
            parse_mode="HTML",
            reply_markup=next_btn,
        )


async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    duration = update.message.voice.duration if update.message.voice else 0
    next_btn = InlineKeyboardMarkup(
        [[InlineKeyboardButton("➡️ Keyingi Speaking", callback_data="next:speaking")]]
    )
    await update.message.reply_text(
        f"🎙 Ovozli javobingiz qabul qilindi (davomiyligi: <b>{duration} soniya</b>)!\n"
        "Ajoyib mashq — keyingi savolga o‘tishingiz mumkin:",
        parse_mode="HTML",
        reply_markup=next_btn,
    )


async def handle_next_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    q_type = query.data.split(":", 1)[1]
    await send_section_item(query.message.chat_id, q_type, context)


def main():
    ensure_questions()
    start_health_server()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("test", lambda u, c: send_section_item(u.effective_chat.id, "quiz", c)))
    app.add_handler(CallbackQueryHandler(handle_next_callback, pattern="^next:"))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu_and_inputs))
    app.run_polling()


if __name__ == "__main__":
    main()
