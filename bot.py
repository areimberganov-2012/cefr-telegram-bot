import http.server
from io import BytesIO
import json
import os
import random
import re
import socketserver
import threading
from gtts import gTTS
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
    PollAnswerHandler,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9036499463:AAG4d-CZyf0y-QOW5pGa_LxkxLNyVVR1xRw")
QUESTIONS_FILE = "questions.json"

SEEN_IDS = {}
ACTIVE_MODE = {}
SELECTED_LEVEL = {}
CORRECT_COUNTS = {}
POLL_META = {}
WAITING_READING_TRANSLATION = {}

MAIN_MENU = ReplyKeyboardMarkup(
    [
        ["📝 Quiz (Grammar/Vocab)", "📖 Reading"],
        ["🎧 Listening", "✍️ Writing"],
        ["🗣 Speaking", "🎯 Daraja"],
        ["📊 Statistika"],
    ],
    resize_keyboard=True,
)

WORD_DICT = {
    "wakes": "uyg‘onadi",
    "wake": "uyg‘onmoq",
    "up": "yuqoriga / o‘rnidan",
    "every": "har",
    "weekday": "ish kuni",
    "and": "va",
    "prepares": "tayyorlaydi",
    "prepare": "tayyorlamoq",
    "breakfast": "nonushta",
    "today": "bugun",
    "is": "dir / bo‘lmoqda",
    "traveling": "sayohat qilmoqda",
    "to": "-ga / uchun",
    "by": "orqali / bilan",
    "express": "tezkor / ekspress",
    "train": "poyezd",
    "at": "-da / soat",
    "before": "oldin",
    "leaving": "ketishdan",
    "leave": "ketmoq / qoldirmoq",
    "always": "doim",
    "checks": "tekshiradi",
    "check": "tekshirmoq",
    "the": "(aniq artikl)",
    "station": "bekat / vokzal",
    "board": "taxta / jadval",
    "evening": "kechqurun",
    "sits": "o‘tiradi",
    "sit": "o‘tirmoq",
    "in": "ichida / -da",
    "library": "kutubxona",
    "read": "o‘qimoq",
    "takes": "oladi / yozadi",
    "short": "qisqa",
    "notes": "qaydlar / eslatmalar",
    "drinks": "ichadi",
    "drink": "ichmoq",
    "while": "-yotganda / davomida",
    "studying": "o‘qiyotganda / o‘rganayotganda",
    "study": "o‘qimoq / o‘rganmoq",
    "goal": "maqsad",
    "finish": "tugatmoq",
    "finishes": "tugatadi",
    "chapter": "bob",
    "dinner": "kechki ovqat",
    "weekends": "dam olish kunlari",
    "weekend": "dam olish kuni",
    "enjoys": "yoqtiradi / zavqlanadi",
    "enjoy": "yoqtirmoq",
    "local": "mahalliy",
    "park": "bog‘",
    "usually": "odatda",
    "practices": "mashq qiladi",
    "practice": "mashq qilmoq",
    "for": "uchun / davomida",
    "one": "bir",
    "hour": "soat",
    "morning": "ertalab",
    "friends": "do‘stlar",
    "after": "keyin",
    "that": "o‘sha / u",
    "goes": "boradi",
    "go": "bormoq",
    "home": "uyga / uy",
    "rest": "dam olmoq",
    "plan": "rejalashtirmoq",
    "next": "keyingi",
    "week": "hafta",
    "works": "ishlaydi",
    "work": "ishlamoq / ish",
    "small": "kichik",
    "design": "dizayn",
    "studio": "studiya",
    "city": "shahar",
    "center": "markaz",
    "messages": "xabarlar",
    "plans": "rejalar / rejalashtiradi",
    "daily": "kundalik",
    "tasks": "topshiriqlar",
    "afternoon": "tushdan keyin",
    "meets": "uchrashadi",
    "meet": "uchrashmoq",
    "clients": "mijozlar",
    "project": "loyiha",
    "on": "ustida / -da",
    "time": "vaqt",
    "last": "o‘tgan / oxirgi",
    "month": "oy",
    "started": "boshladi",
    "start": "boshlamoq",
    "new": "yangi",
    "course": "kurs",
    "improve": "yaxshilamoq",
    "skills": "ko‘nikmalar",
    "asks": "so‘raydi",
    "ask": "so‘ramoq",
    "questions": "savollar",
    "when": "qachon",
    "something": "biror narsa",
    "unclear": "noaniq / tushunarsiz",
    "now": "endi / hozir",
    "feels": "his qiladi",
    "feel": "his qilmoq",
    "much": "ancha / ko‘p",
    "more": "ko‘proq",
    "confident": "ishonchli",
    "than": "-dan ko‘ra",
    "but": "lekin / ammo",
    "unless": "-masa / agarda ... bo‘lmasa",
    "although": "garchi / -sa ham",
    "from": "-dan",
    "without": "-siz",
    "over": "ustidan / davomida",
    "whenever": "har safar ... da / qachonki",
    "instead": "o‘rniga",
    "despite": "qaramay",
}


def translate_to_uzbek(text: str) -> str:
    cleaned = text.strip()
    lower = cleaned.lower()

    if lower in WORD_DICT:
        return f"🔤 <b>{cleaned}</b> — <b>{WORD_DICT[lower]}</b>"

    tokens = re.findall(r"[A-Za-z']+|[.,!?;:—-]", cleaned)
    translated_parts = []
    known_count = 0
    total_words = 0

    for tok in tokens:
        if re.match(r"^[A-Za-z']+$", tok):
            total_words += 1
            t_low = tok.lower()
            if t_low in WORD_DICT:
                translated_parts.append(WORD_DICT[t_low])
                known_count += 1
            elif t_low.endswith("s") and t_low[:-1] in WORD_DICT:
                translated_parts.append(WORD_DICT[t_low[:-1]] + "(lar)")
                known_count += 1
            elif t_low.endswith("ed") and t_low[:-2] in WORD_DICT:
                translated_parts.append(WORD_DICT[t_low[:-2]] + "(di)")
                known_count += 1
            elif t_low.endswith("ing") and len(t_low) > 4:
                stem = t_low[:-3]
                if stem in WORD_DICT:
                    translated_parts.append(WORD_DICT[stem] + "(ish)")
                    known_count += 1
                elif (stem + "e") in WORD_DICT:
                    translated_parts.append(WORD_DICT[stem + "e"] + "(ish)")
                    known_count += 1
                else:
                    translated_parts.append(tok)
            else:
                translated_parts.append(tok)
        else:
            translated_parts.append(tok)

    rough_uz = " ".join(translated_parts)
    rough_uz = re.sub(r"\s+([.,!?;:])", r"\1", rough_uz)

    if total_words == 1:
        return (
            f"🔤 <b>{cleaned}</b>\n"
            f"🇺🇿 Tarjimasi: <b>{rough_uz}</b>"
        )

    return (
        f"📝 <b>Asl matn:</b> <i>{cleaned}</i>\n"
        f"🇺🇿 <b>So‘zma-so‘z / taxminiy tarjima:</b> {rough_uz}\n"
        f"ℹ️ <i>Lug‘atda tanilgan so‘zlar: {known_count}/{total_words}</i>"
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


def get_estimated_level(chat_id: int) -> str:
    correct = CORRECT_COUNTS.get(chat_id, 0)
    if correct >= 45:
        return "B2"
    if correct >= 26:
        return "B1"
    if correct >= 11:
        return "A2"
    return "A1"


def load_by_type_and_level(q_type: str, level: str = "ALL"):
    ensure_questions()
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    by_type = [item for item in data if item.get("type") == q_type]
    if level and level != "ALL":
        filtered = [item for item in by_type if item.get("level") == level]
        if filtered:
            return filtered
    return by_type


def pick_unseen(chat_id: int, q_type: str):
    level = SELECTED_LEVEL.get(chat_id, "ALL")
    items = load_by_type_and_level(q_type, level)
    if not items:
        return None
    user_seen = SEEN_IDS.setdefault(chat_id, {}).setdefault(f"{q_type}_{level}", set())
    unseen = [x for x in items if x["id"] not in user_seen]
    if not unseen:
        user_seen.clear()
        unseen = items
    chosen = random.choice(unseen)
    user_seen.add(chosen["id"])
    return chosen


def level_keyboard():
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("A1", callback_data="lvl:A1"),
                InlineKeyboardButton("A2", callback_data="lvl:A2"),
                InlineKeyboardButton("B1", callback_data="lvl:B1"),
                InlineKeyboardButton("B2", callback_data="lvl:B2"),
            ],
            [InlineKeyboardButton("🔄 Barcha darajalar (ALL)", callback_data="lvl:ALL")],
        ]
    )


def synthesize_voice_bytes(text: str) -> BytesIO | None:
    try:
        buf = BytesIO()
        tts = gTTS(text=text, lang="en")
        tts.write_to_fp(buf)
        buf.seek(0)
        buf.name = "listening.mp3"
        return buf
    except Exception:
        return None


async def send_section_item(chat_id: int, q_type: str, context: ContextTypes.DEFAULT_TYPE):
    ACTIVE_MODE[chat_id] = q_type
    if q_type != "reading":
        WAITING_READING_TRANSLATION[chat_id] = False

    item = pick_unseen(chat_id, q_type)
    if not item:
        await context.bot.send_message(chat_id=chat_id, text="Bu bo‘limda savollar topilmadi.")
        return

    next_btn = InlineKeyboardMarkup(
        [[InlineKeyboardButton("➡️ Keyingi savol", callback_data=f"next:{q_type}")]]
    )

    if q_type in ("quiz", "reading", "listening"):
        if q_type == "reading":
            WAITING_READING_TRANSLATION[chat_id] = False
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"📖 <b>READING [{item['level']}]</b>\n\n{item['passage']}",
                parse_mode="HTML",
            )
        elif q_type == "listening":
            voice_buf = synthesize_voice_bytes(item["audio_script"])
            if voice_buf is not None:
                await context.bot.send_voice(
                    chat_id=chat_id,
                    voice=voice_buf,
                    caption=f"🎧 <b>LISTENING [{item['level']}]</b> — Audio xabarni tinglang:",
                    parse_mode="HTML",
                )
            else:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=(
                        f"🎧 <b>LISTENING SCRIPT [{item['level']}]</b>\n\n"
                        f"<i>{item['audio_script']}</i>"
                    ),
                    parse_mode="HTML",
                )

        options = list(item["options"])
        random.shuffle(options)
        correct_idx = options.index(item["answer"])
        q_title = f"[{item['level']} • {q_type.upper()}] {item['question']}"[:300]

        poll_msg = await context.bot.send_poll(
            chat_id=chat_id,
            question=q_title,
            options=options,
            type=Poll.QUIZ,
            correct_option_id=correct_idx,
            is_anonymous=False,
        )
        POLL_META[poll_msg.poll.id] = {
            "chat_id": chat_id,
            "correct_option_id": correct_idx,
            "level": item["level"],
            "q_type": q_type,
        }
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
    chat_id = update.effective_chat.id
    WAITING_READING_TRANSLATION[chat_id] = False
    sel_lvl = SELECTED_LEVEL.get(chat_id, "ALL")
    est_lvl = get_estimated_level(chat_id)
    await update.message.reply_text(
        "Assalomu alaykum! <b>@INGLIZTILICEFR_bot</b> ga xush kelibsiz.\n\n"
        f"🎯 Tanlangan filtr: <b>{sel_lvl}</b>\n"
        f"📈 To‘g‘ri javoblar bo‘yicha taxminiy daraja: <b>{est_lvl}</b>\n\n"
        "Quyidagi menyudan bo‘lim yoki darajani tanlang:",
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

    if text == "🎯 Daraja":
        WAITING_READING_TRANSLATION[chat_id] = False
        sel_lvl = SELECTED_LEVEL.get(chat_id, "ALL")
        est_lvl = get_estimated_level(chat_id)
        await update.message.reply_text(
            f"🎯 <b>Daraja sozlamasi</b>\n\n"
            f"Hozirgi tanlov: <b>{sel_lvl}</b>\n"
            f"To‘g‘ri javoblar bo‘yicha daraja: <b>{est_lvl}</b>\n\n"
            "Savollarni qaysi daraja bo‘yicha chiqarishni tanlang:",
            parse_mode="HTML",
            reply_markup=level_keyboard(),
        )
        return

    if text == "📊 Statistika":
        WAITING_READING_TRANSLATION[chat_id] = False
        seen = SEEN_IDS.get(chat_id, {})
        est_lvl = get_estimated_level(chat_id)
        sel_lvl = SELECTED_LEVEL.get(chat_id, "ALL")
        correct = CORRECT_COUNTS.get(chat_id, 0)
        msg = (
            "📊 <b>Sizning natijalaringiz:</b>\n\n"
            f"📈 Taxminiy CEFR daraja: <b>{est_lvl}</b>\n"
            f"🎯 Tanlangan filtr: <b>{sel_lvl}</b>\n"
            f"✅ To‘g‘ri viktorina javoblari: <b>{correct} ta</b>\n\n"
            f"📝 Quiz: {len(seen.get(f'quiz_{sel_lvl}', []))}\n"
            f"📖 Reading: {len(seen.get(f'reading_{sel_lvl}', []))}\n"
            f"🎧 Listening: {len(seen.get(f'listening_{sel_lvl}', []))}\n"
            f"✍️ Writing: {len(seen.get(f'writing_{sel_lvl}', []))}\n"
            f"🗣 Speaking: {len(seen.get(f'speaking_{sel_lvl}', []))}"
        )
        await update.message.reply_text(msg, parse_mode="HTML")
        return

    if WAITING_READING_TRANSLATION.get(chat_id) and text:
        translated = translate_to_uzbek(text)
        next_btn = InlineKeyboardMarkup(
            [[InlineKeyboardButton("➡️ Keyingi Reading", callback_data="next:reading")]]
        )
        await update.message.reply_text(
            f"{translated}\n\n"
            "Yana boshqa so‘z yoki gap yuborishingiz mumkin, yoki keyingi savolga o‘ting:",
            parse_mode="HTML",
            reply_markup=next_btn,
        )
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


async def handle_poll_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ans = update.poll_answer
    if not ans or not ans.option_ids:
        return
    meta = POLL_META.get(ans.poll_id)
    if not meta:
        return

    chat_id = meta["chat_id"]
    if ans.option_ids[0] == meta["correct_option_id"]:
        CORRECT_COUNTS[chat_id] = CORRECT_COUNTS.get(chat_id, 0) + 1

    if meta.get("q_type") == "reading":
        WAITING_READING_TRANSLATION[chat_id] = True
        await context.bot.send_message(
            chat_id=chat_id,
            text=(
                "💬 Agar readingdagi bu so‘zlar yoki gapning tarjimasini bilmasangiz, ayting — "
                "o‘sha so‘z yoki gapni shu yerga yozib yuboring, tarjimasini chiqarib beraman!"
            ),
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


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data.startswith("next:"):
        q_type = data.split(":", 1)[1]
        await send_section_item(query.message.chat_id, q_type, context)
    elif data.startswith("lvl:"):
        lvl = data.split(":", 1)[1]
        chat_id = query.message.chat_id
        SELECTED_LEVEL[chat_id] = lvl
        await query.edit_message_text(
            f"✅ Daraja filtri <b>{lvl}</b> qilib o‘rnatildi. Endi istalgan bo‘limni tanlashingiz mumkin!",
            parse_mode="HTML",
        )


def main():
    ensure_questions()
    start_health_server()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("test", lambda u, c: send_section_item(u.effective_chat.id, "quiz", c)))
    app.add_handler(CallbackQueryHandler(handle_callback, pattern="^(next:|lvl:)"))
    app.add_handler(PollAnswerHandler(handle_poll_answer))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu_and_inputs))
    app.run_polling()


if __name__ == "__main__":
    main()
