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

EXACT_TRANSLATIONS = {
    "wakes up": "uyg‘onadi",
    "wake up": "uyg‘onmoq",
    "wakes": "uyg‘onadi",
    "every weekday": "har ish kuni",
    "prepares breakfast": "nonushta tayyorlaydi",
    "prepare breakfast": "nonushta tayyorlamoq",
    "breakfast": "nonushta",
    "is traveling to": "...ga safar qilmoqda",
    "traveling": "sayohat qilmoqda",
    "express train": "tezkor poyezd",
    "train": "poyezd",
    "before leaving": "ketishdan oldin",
    "before": "oldin",
    "always": "har doim",
    "checks": "tekshiradi",
    "check": "tekshirmoq",
    "on the station board": "bekat jadvalidan",
    "station": "bekat",
    "board": "jadval",
    "every evening": "har oqshom",
    "sits in the library": "kutubxonada o‘tiradi",
    "library": "kutubxona",
    "read": "o‘qish",
    "takes short notes": "qisqa qaydlar oladi",
    "drinks green tea": "ko‘k choy ichadi",
    "drinks fresh coffee": "yangi qahva ichadi",
    "drinks": "ichadi",
    "while studying": "o‘qiyotgan paytda",
    "studying": "o‘qish",
    "goal is to finish": "maqsadi ... tugatish",
    "chapter": "bob",
    "before dinner": "kechki ovqatdan oldin",
    "dinner": "kechki ovqat",
    "on weekends": "dam olish kunlari",
    "weekends": "dam olish kunlari",
    "enjoys": "yoqtiradi",
    "enjoy": "yoqtirmoq",
    "swimming": "suzish",
    "cycling": "velosport",
    "tennis": "tennis",
    "running": "yugurish",
    "chess": "shaxmat",
    "in the local park": "mahalliy bog‘da",
    "local park": "mahalliy bog‘",
    "usually": "odatda",
    "practices": "mashq qiladi",
    "practice": "mashq qilmoq",
    "for one hour": "bir soat davomida",
    "in the morning": "ertalab",
    "morning": "ertalab",
    "with friends": "do‘stlari bilan",
    "friends": "do‘stlar",
    "after that": "shundan so‘ng",
    "goes home to rest": "dam olish uchun uyga qaytadi",
    "goes home": "uyga qaytadi",
    "rest": "dam olish",
    "plan the next week": "keyingi haftani rejalashtiradi",
    "next week": "keyingi hafta",
    "works at a small design studio": "kichik dizayn studiyasida ishlaydi",
    "in the city center": "shahar markazida",
    "checks messages": "xabarlarni tekshiradi",
    "plans daily tasks": "kundalik vazifalarni rejalashtiradi",
    "in the afternoon": "tushdan keyin",
    "afternoon": "tushdan keyin",
    "meets clients": "mijozlar bilan uchrashadi",
    "finishes project on time": "loyihani o‘z vaqtida yakunlaydi",
    "last month": "o‘tgan oy",
    "started a new course": "yangi kurs boshladi",
    "to improve skills": "ko‘nikmalarini oshirish uchun",
    "improve": "yaxshilamoq",
    "skills": "ko‘nikmalar",
    "practices every day": "har kuni mashq qiladi",
    "asks questions": "savollar beradi",
    "when something is unclear": "biror narsa tushunarsiz bo‘lganda",
    "feels much more confident": "o‘zini ancha ishonchli his qiladi",
    "confident": "ishonchli",
    "than before": "avvalgidan ko‘ra",
    "whenever": "har safar ... da",
    "although": "garchi",
    "despite": "qaramay",
    "instead": "o‘rniga",
}

SENTENCE_PATTERNS = [
    (
        r"([a-z]+)\s+works\s+at\s+a\s+small\s+design\s+studio\s+in\s+the\s+city\s+center\.",
        lambda m: f"{m.group(1).capitalize()} shahar markazidagi kichik dizayn studiyasida ishlaydi.",
    ),
    (
        r"in\s+the\s+morning,\s*(?:she|he)\s+checks\s+messages\s+and\s+plans\s+daily\s+tasks\.",
        lambda m: "Ertalab u xabarlarni tekshiradi va kundalik vazifalarni rejalashtiradi.",
    ),
    (
        r"in\s+the\s+afternoon,\s*(?:she|he)(?:\s+___)?\s+clients\s+and\s+finishes\s+(?:her|his)\s+project\s+on\s+time\.",
        lambda m: "Tushdan keyin u mijozlar bilan uchrashadi va loyihasini o‘z vaqtida yakunlaydi.",
    ),
    (
        r"on weekends,\s*([a-z]+)\s+enjoys\s+([a-z]+)\s+in the local park\.",
        lambda m: f"Dam olish kunlari {m.group(1).capitalize()} mahalliy bog‘da {EXACT_TRANSLATIONS.get(m.group(2), m.group(2))} bilan shug‘ullanishni yoqtiradi.",
    ),
    (
        r"(?:she|he)\s+usually\s+practices\s+for\s+one\s+hour\s+in\s+the\s+morning(?:\s+___)?\s+friends\.",
        lambda m: "U odatda ertalab bir soat davomida do‘stlari bilan mashq qiladi.",
    ),
    (
        r"after\s+that,\s*(?:she|he)\s+goes\s+home\s+to\s+rest\s+and\s+plan\s+the\s+next\s+week\.",
        lambda m: "Shundan so‘ng u dam olish va keyingi haftani rejalashtirish uchun uyga qaytadi.",
    ),
    (
        r"([a-z]+)\s+wakes\s+up\s+at\s+([0-9:]+(?:\s*[ap]m)?)\s+every\s+weekday\s+and\s+prepares\s+breakfast\.",
        lambda m: f"{m.group(1).capitalize()} har ish kuni soat {m.group(2)} da uyg‘onadi va nonushta tayyorlaydi.",
    ),
    (
        r"today,\s*(?:he|she)\s+is\s+traveling\s+to\s+([a-z]+)\s+by\s+express\s+train\s+at\s+([0-9:]+\s*[ap]m)\.",
        lambda m: f"Bugun u soat {m.group(2)} da tezkor poyezdda {m.group(1).capitalize()}ga safar qilmoqda.",
    ),
    (
        r"before\s+leaving,\s*([a-z]+)\s+always\s+checks\s+([a-z0-9\s]+?)\s+on\s+the\s+station\s+board\.",
        lambda m: f"Ketishdan oldin {m.group(1).capitalize()} bekat jadvalidan {m.group(2).strip()}ni doim tekshiradi.",
    ),
]


def translate_to_uzbek(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^Part\s*\d+\s*[—-]\s*Gap-fill:\s*", "", cleaned, flags=re.IGNORECASE).strip()
    lower = re.sub(r"\s+", " ", cleaned.lower()).strip()

    key_clean = lower.strip(" .!?")
    if key_clean in EXACT_TRANSLATIONS:
        return f"🇺🇿 <b>{cleaned}</b> — <b>{EXACT_TRANSLATIONS[key_clean]}</b>"

    raw_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", lower) if s.strip()]
    uz_sentences = []

    for sent in raw_sentences:
        matched = False
        for pattern, builder in SENTENCE_PATTERNS:
            m = re.match(pattern, sent)
            if m:
                uz_sentences.append(builder(m))
                matched = True
                break

        if not matched:
            temp = sent
            for phrase, uz_val in sorted(EXACT_TRANSLATIONS.items(), key=lambda x: len(x[0]), reverse=True):
                if "..." not in uz_val:
                    temp = re.sub(rf"\b{re.escape(phrase)}\b", uz_val, temp)
            temp = temp.replace("___", "...").strip()
            if temp:
                temp = temp[0].upper() + temp[1:]
                if temp[-1] not in ".!?":
                    temp += "."
                uz_sentences.append(temp)

    joined_uz = " ".join(uz_sentences)
    return (
        f"🇺🇿 <b>Tarjima:</b>\n"
        f"{joined_uz}"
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
