import asyncio
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import random
import tempfile
import threading
from gtts import gTTS
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "TOKENINGIZNI_BU_YERGA_YOZING")


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        return


def start_health_server():
    port = int(os.getenv("PORT", "10000"))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()


def generate_listening_audio(script_text: str) -> str:
    clean_text = script_text.replace("[Audio Script]:", "").strip().strip('"')
    tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tmp_path = tmp_file.name
    tmp_file.close()
    tts = gTTS(text=clean_text, lang="en")
    tts.save(tmp_path)
    return tmp_path


QUESTION_BANK = {
    "reading": [
        {
            "id": "r1",
            "level": "B1",
            "part": "Part 2",
            "text": (
                "Urban commuters increasingly rely on electric scooters for short trips, "
                "yet municipal authorities warn that reckless parking on narrow pavements "
                "creates hazards for pedestrians with visual impairments."
            ),
            "question": "What main concern do municipal authorities highlight?",
            "options": [
                "Electric scooters are too expensive to maintain",
                "Improper parking obstructs pedestrians on sidewalks",
                "Commuters avoid using scooters during rush hour",
                "City councils plan to ban all electric vehicles",
            ],
            "answer": 1,
            "vocab_note": (
                "• <b>commuters</b> — ishga/o‘qishga qatnovchilar\n"
                "• <b>reckless</b> — ehtiyotsiz, o‘ylamay qilingan\n"
                "• <b>pavements</b> — piyodalar yo‘laklari (troatuar)\n"
                "• <b>hazards</b> — xavf-xatarlar"
            ),
        },
        {
            "id": "r2",
            "level": "B2",
            "part": "Part 4",
            "text": (
                "Although remote work initially promised unprecedented flexibility, many "
                "employees report that blurred boundaries between professional duties and "
                "personal time have led to chronic fatigue rather than higher well-being."
            ),
            "question": "What paradox does the passage point out about remote work?",
            "options": [
                "Flexibility has paradoxically caused ongoing exhaustion for many workers",
                "Companies require longer office hours than before the pandemic",
                "Employees prefer commuting over working from home",
                "Remote roles offer fewer opportunities for career growth",
            ],
            "answer": 0,
            "vocab_note": (
                "• <b>unprecedented</b> — misli ko‘rilmagan, avval uchramagan\n"
                "• <b>blurred boundaries</b> — noaniq/xiralashgan chegaralar\n"
                "• <b>chronic fatigue</b> — surunkali charchoq"
            ),
        },
    ],
    "listening": [
        {
            "id": "l1",
            "level": "B1",
            "part": "Part 1 (Audio Transcript / Multilevel Style)",
            "text": (
                '[Audio Script]: "Good morning, passengers. Due to signal maintenance near '
                'Central Station, the 8:15 express train to Northgate will depart from '
                'Platform 4 instead of Platform 2 and make one additional stop."'
            ),
            "question": "What has changed for passengers taking the 8:15 train?",
            "options": [
                "The train has been cancelled until afternoon",
                "It leaves from a different platform and adds a stop",
                "Tickets must be bought again at the station",
                "The train will skip Northgate completely",
            ],
            "answer": 1,
            "vocab_note": (
                "• <b>signal maintenance</b> — signallarga texnik xizmat ko‘rsatish\n"
                "• <b>depart</b> — jo‘nab ketmoq\n"
                "• <b>additional stop</b> — qo‘shimcha bekat"
            ),
        },
        {
            "id": "l2",
            "level": "B2",
            "part": "Part 3 (Lecture Extract)",
            "text": (
                '[Audio Script]: "While archival records confirm that the harbor flourished '
                'in the eighteenth century, silting gradually restricted larger vessels, '
                'shifting trade overland within two decades."'
            ),
            "question": "Why did sea trade at the harbor decline over twenty years?",
            "options": [
                "A severe storm destroyed the main docks",
                "Accumulated silt prevented bigger ships from entering",
                "Nearby towns imposed heavy taxes on foreign ships",
                "Railways were built directly to the harbor",
            ],
            "answer": 1,
            "vocab_note": (
                "• <b>flourished</b> — gullab-yashnagan, rivojlangan\n"
                "• <b>silting</b> — loyqa/qum bosishi (sayozlashuv)\n"
                "• <b>vessels</b> — kemalar"
            ),
        },
    ],
    "speaking": [
        {
            "id": "s1",
            "level": "B1",
            "part": "Part 1.2 (Comparing & Opinion)",
            "prompt": (
                "Compare studying in a quiet library with studying at home with family around. "
                "Which environment helps you concentrate better, and why? (Speak for ~45–60 sec)"
            ),
            "sample_points": (
                "• <b>Key structure:</b> State preference → give 2 clear reasons → contrast with the other option.\n"
                "• <b>Useful phrases:</b> <i>\"On the one hand...\", \"What makes a real difference is...\", \"In contrast...\"</i>"
            ),
        },
        {
            "id": "s2",
            "level": "C1",
            "part": "Part 3 (Abstract Discussion)",
            "prompt": (
                "To what extent should public funding prioritize technological innovation over "
                "preserving cultural heritage? Defend your stance with concrete examples."
            ),
            "sample_points": (
                "• <b>Key structure:</b> Nuanced thesis → economic/future argument → cultural identity nuance → balanced conclusion.\n"
                "• <b>Useful phrases:</b> <i>\"While cutting-edge research drives...\", \"Neglecting heritage risks eroding...\"</i>"
            ),
        },
    ],
    "writing": [
        {
            "id": "w1",
            "level": "B2",
            "part": "Task 2 (Opinion / Argumentative)",
            "prompt": (
                "Some people believe standardized exams accurately measure language proficiency, "
                "while others argue they only test exam technique. Discuss both views and give "
                "your opinion. (Write ~150–180 words)"
            ),
            "criteria": (
                "• <b>Checklist:</b> Clear position in intro, two developed body paragraphs, "
                "cohesive linkers (<i>however, conversely, consequently</i>), accurate B2+ lexis."
            ),
        },
    ],
}


def get_user_stats(context: ContextTypes.DEFAULT_TYPE) -> dict:
    return context.user_data.setdefault(
        "stats",
        {
            "correct": 0,
            "wrong": 0,
            "by_section": {
                "reading": {"correct": 0, "wrong": 0},
                "listening": {"correct": 0, "wrong": 0},
                "speaking": {"correct": 0, "wrong": 0},
                "writing": {"correct": 0, "wrong": 0},
            },
        },
    )


def estimate_cefr_level(stats: dict) -> str:
    total = stats["correct"] + stats["wrong"]
    if total == 0:
        return "Hali aniqlanmagan (savol ishlang)"
    acc = stats["correct"] / total
    if total >= 15 and acc >= 0.85:
        return "C1"
    if total >= 8 and acc >= 0.75:
        return "B2"
    if total >= 4 and acc >= 0.60:
        return "B1"
    return "A2 / B1 boshlang‘ich"


def level_keyboard():
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("A1", callback_data="lvl:A1"),
                InlineKeyboardButton("A2", callback_data="lvl:A2"),
                InlineKeyboardButton("B1", callback_data="lvl:B1"),
            ],
            [
                InlineKeyboardButton("B2", callback_data="lvl:B2"),
                InlineKeyboardButton("C1", callback_data="lvl:C1"),
                InlineKeyboardButton("C2", callback_data="lvl:C2"),
            ],
            [
                InlineKeyboardButton("🌐 Barcha darajalar (ALL)", callback_data="lvl:ALL")
            ],
        ]
    )


def section_keyboard(level: str):
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("📖 Reading", callback_data=f"sec:{level}:reading"),
                InlineKeyboardButton("🎧 Listening", callback_data=f"sec:{level}:listening"),
            ],
            [
                InlineKeyboardButton("🗣 Speaking", callback_data=f"sec:{level}:speaking"),
                InlineKeyboardButton("✍️ Writing", callback_data=f"sec:{level}:writing"),
            ],
            [
                InlineKeyboardButton("📊 Statistika", callback_data="show:stats"),
                InlineKeyboardButton("⬅️ Daraja", callback_data="back:levels"),
            ],
        ]
    )


def next_question_keyboard(level: str, section: str):
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("➡️ Keyingi savol", callback_data=f"sec:{level}:{section}"),
                InlineKeyboardButton("📚 Bo‘limlar", callback_data=f"back:sections:{level}"),
            ]
        ]
    )


def pick_question(level: str, section: str, context: ContextTypes.DEFAULT_TYPE):
    pool = QUESTION_BANK.get(section, [])
    if level != "ALL":
        filtered = [q for q in pool if q.get("level") == level]
        if filtered:
            pool = filtered
    if not pool:
        return None

    seen_ids = context.user_data.setdefault("seen_ids", [])
    unseen = [q for q in pool if q["id"] not in seen_ids]
    if not unseen:
        pool_ids = {q["id"] for q in pool}
        context.user_data["seen_ids"] = [qid for qid in seen_ids if qid not in pool_ids]
        unseen = pool

    chosen = random.choice(unseen)
    context.user_data["seen_ids"].append(chosen["id"])
    return chosen


async def send_question(message_target, context: ContextTypes.DEFAULT_TYPE, level: str, section: str, edit: bool = False):
    q = pick_question(level, section, context)
    if not q:
        text = "Bu bo‘lim uchun savol topilmadi."
        if edit:
            await message_target.edit_message_text(text, reply_markup=section_keyboard(level))
        else:
            await message_target.reply_text(text, reply_markup=section_keyboard(level))
        return

    context.user_data["active_question"] = q
    context.user_data["level"] = level
    context.user_data["section"] = section

    if section in ("reading", "listening"):
        letters = ["A", "B", "C", "D"]
        options_text = "\n".join(f"<b>{letters[i]}.</b> {opt}" for i, opt in enumerate(q["options"]))

        if section == "listening":
            audio_path = None
            try:
                audio_path = await asyncio.to_thread(generate_listening_audio, q["text"])
                with open(audio_path, "rb") as audio_file:
                    await context.bot.send_audio(
                        chat_id=message_target.message.chat_id,
                        audio=audio_file,
                        title=f"CEFR Listening ({q['level']} - {q['part']})",
                    )
            finally:
                if audio_path and os.path.exists(audio_path):
                    os.remove(audio_path)

            text = (
                f"<b>Listening</b> | Daraja: <b>{q['level']}</b> ({q['part']})\n\n"
                f"🎧 <i>Audio yuborildi. Tinglab, savolga javob bering:</i>\n\n"
                f"<b>Savol:</b> {q['question']}\n\n"
                f"{options_text}"
            )
        else:
            text = (
                f"<b>Reading</b> | Daraja: <b>{q['level']}</b> ({q['part']})\n\n"
                f"{q['text']}\n\n"
                f"<b>Savol:</b> {q['question']}\n\n"
                f"{options_text}"
            )

        kb = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton("A", callback_data=f"ans:{q['id']}:0"),
                    InlineKeyboardButton("B", callback_data=f"ans:{q['id']}:1"),
                    InlineKeyboardButton("C", callback_data=f"ans:{q['id']}:2"),
                    InlineKeyboardButton("D", callback_data=f"ans:{q['id']}:3"),
                ],
                [InlineKeyboardButton("⬅️ Bo‘limlar", callback_data=f"back:sections:{level}")],
            ]
        )
    else:
        extra = q.get("sample_points") or q.get("criteria") or ""
        text = (
            f"<b>{section.capitalize()}</b> | Daraja: <b>{q['level']}</b> ({q['part']})\n\n"
            f"<b>Topshiriq:</b> {q['prompt']}\n\n"
            f"{extra}\n\n"
            f"<i>Javobingizni matn ko‘rinishida yuboring — tekshirib, fikr bildiraman.</i>"
        )
        kb = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton("➡️ Keyingi topshiriq", callback_data=f"sec:{level}:{section}"),
                    InlineKeyboardButton("⬅️ Bo‘limlar", callback_data=f"back:sections:{level}"),
                ]
            ]
        )

    if edit and section != "listening":
        await message_target.edit_message_text(text, parse_mode="HTML", reply_markup=kb)
    else:
        await context.bot.send_message(
            chat_id=message_target.message.chat_id,
            text=text,
            parse_mode="HTML",
            reply_markup=kb,
        )


def format_stats_text(context: ContextTypes.DEFAULT_TYPE) -> str:
    stats = get_user_stats(context)
    total = stats["correct"] + stats["wrong"]
    acc = round((stats["correct"] / total) * 100, 1) if total > 0 else 0.0
    cefr_est = estimate_cefr_level(stats)

    sec_lines = []
    for sec_name, d in stats["by_section"].items():
        s_tot = d["correct"] + d["wrong"]
        sec_lines.append(
            f"• <b>{sec_name.capitalize()}:</b> {d['correct']} ✅ / {d['wrong']} ❌ (jami {s_tot})"
        )

    return (
        "📊 <b>Sizning natijalaringiz</b>\n\n"
        f"• Jami ishlangan testlar: <b>{total}</b>\n"
        f"• To‘g‘ri javoblar: <b>{stats['correct']}</b> 🟢\n"
        f"• Noto‘g‘ri javoblar: <b>{stats['wrong']}</b> 🔴\n"
        f"• Aniqlik: <b>{acc}%</b>\n"
        f"• Taxminiy CEFR daraja: <b>{cefr_est}</b>\n\n"
        "<b>Bo‘limlar kesimida:</b>\n" + "\n".join(sec_lines)
    )


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "CEFR tayyorgarlik botiga xush kelibsiz!\n"
        "Avval darajani tanlang (statistika uchun /stats buyrug‘ini yuboring):",
        reply_markup=level_keyboard(),
    )


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    level = context.user_data.get("level", "ALL")
    await update.message.reply_text(
        format_stats_text(context),
        parse_mode="HTML",
        reply_markup=section_keyboard(level),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "back:levels":
        await query.edit_message_text("Darajani tanlang:", reply_markup=level_keyboard())
        return

    if data.startswith("back:sections:"):
        level = data.split(":", 2)[2]
        context.user_data["level"] = level
        await query.edit_message_text(
            f"Tanlangan daraja: <b>{level}</b>\nBo‘limni tanlang:",
            parse_mode="HTML",
            reply_markup=section_keyboard(level),
        )
        return

    if data == "show:stats":
        level = context.user_data.get("level", "ALL")
        await query.edit_message_text(
            format_stats_text(context),
            parse_mode="HTML",
            reply_markup=section_keyboard(level),
        )
        return

    if data.startswith("lvl:"):
        level = data.split(":", 1)[1]
        context.user_data["level"] = level
        await query.edit_message_text(
            f"Tanlangan daraja: <b>{level}</b>\nEndi bo‘limni tanlang:",
            parse_mode="HTML",
            reply_markup=section_keyboard(level),
        )
        return

    if data.startswith("sec:"):
        _, level, section = data.split(":", 2)
        await send_question(query, context, level, section, edit=True)
        return

    if data.startswith("ans:"):
        _, q_id, chosen_idx_str = data.split(":", 2)
        chosen_idx = int(chosen_idx_str)
        q = context.user_data.get("active_question")
        level = context.user_data.get("level", "ALL")
        section = context.user_data.get("section", "reading")

        if not q or q["id"] != q_id:
            await query.edit_message_text(
                "Bu savol muddati eskirgan. Yangi savol oling:",
                reply_markup=next_question_keyboard(level, section),
            )
            return

        stats = get_user_stats(context)
        sec_stats = stats["by_section"].setdefault(section, {"correct": 0, "wrong": 0})
        letters = ["A", "B", "C", "D"]
        correct_idx = q["answer"]
        is_correct = chosen_idx == correct_idx

        if is_correct:
            stats["correct"] += 1
            sec_stats["correct"] += 1
            verdict = "🟢 <b>To‘g‘ri javob!</b>"
        else:
            stats["wrong"] += 1
            sec_stats["wrong"] += 1
            verdict = (
                f"🔴 <b>Noto‘g‘ri javob.</b>\n"
                f"To‘g‘ri variant: <b>{letters[correct_idx]}.</b> {q['options'][correct_idx]}"
            )

        vocab_block = f"\n\n<b>Kontekstual lug‘at (tarjima):</b>\n{q['vocab_note']}" if q.get("vocab_note") else ""
        result_text = f"{verdict}{vocab_block}"

        await query.edit_message_text(
            result_text,
            parse_mode="HTML",
            reply_markup=next_question_keyboard(level, section),
        )


async def text_feedback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = context.user_data.get("active_question")
    section = context.user_data.get("section")
    level = context.user_data.get("level", "ALL")
    user_text = (update.message.text or "").strip()

    if section in ("speaking", "writing") and q:
        word_count = len(user_text.split())
        stats = get_user_stats(context)
        sec_stats = stats["by_section"].setdefault(section, {"correct": 0, "wrong": 0})

        if word_count >= 15:
            stats["correct"] += 1
            sec_stats["correct"] += 1
            status_line = f"🟢 <b>Javob qabul qilindi</b> ({word_count} so‘z)."
        else:
            stats["wrong"] += 1
            sec_stats["wrong"] += 1
            status_line = (
                f"🔴 <b>Javob juda qisqa</b> ({word_count} so‘z). "
                "CEFR darajasida fikrni batafsilroq va dalillar bilan yozish tavsiya etiladi."
            )

        feedback = (
            f"{status_line}\n\n"
            f"<b>Sizning matningiz:</b>\n<i>{user_text}</i>\n\n"
            f"<b>Tavsiya:</b> Kirish fikr, asosiy dalil va bog‘lovchi so‘zlardan (<i>however, therefore, moreover</i>) foydalaning."
        )
        await update.message.reply_text(
            feedback,
            parse_mode="HTML",
            reply_markup=next_question_keyboard(level, section),
        )
    else:
        await update.message.reply_text(
            "Menyudan foydalanish uchun /start yoki natijalarni ko‘rish uchun /stats yuboring."
        )


def main():
    start_health_server()

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("stats", stats_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_feedback_handler))
    app.run_polling()


if __name__ == "__main__":
    main()
