EXACT_TRANSLATIONS = {
    # Gaplar (Reading matnlaridagi asosiy gaplar)
    "wakes up at": "soat ... da uyg‘onadi",
    "every weekday": "har ish kuni",
    "prepares breakfast": "nonushta tayyorlaydi",
    "is traveling to": "...ga safar qilmoqda",
    "by express train": "tezkor poyezdda",
    "before leaving": "ketishdan oldin",
    "always checks": "doim tekshiradi",
    "on the station board": "bekat jadvalidan",
    "every evening": "har oqshom",
    "sits in the library": "kutubxonada o‘tiradi",
    "takes short notes": "qisqa qaydlar yozadi",
    "drinks green tea": "ko‘k choy ichadi",
    "while studying": "o‘qiyotgan paytda",
    "goal is to finish": "maqsadi ... tugatish",
    "before dinner": "kechki ovqatdan oldin",
    "on weekends": "dam olish kunlari",
    "enjoys swimming": "suzishni yoqtiradi",
    "in the local park": "mahalliy bog‘da",
    "practices for one hour": "bir soat mashq qiladi",
    "in the morning": "ertalab",
    "with friends": "do‘stlari bilan",
    "after that": "shundan so‘ng",
    "goes home to rest": "dam olish uchun uyga qaytadi",
    "plan the next week": "keyingi haftani rejalashtiradi",
    "works at a small design studio": "kichik dizayn studiyasida ishlaydi",
    "in the city center": "shahar markazida",
    "checks messages": "xabarlarni tekshiradi",
    "plans daily tasks": "kundalik vazifalarni rejalashtiradi",
    "in the afternoon": "tushdan keyin",
    "meets clients": "mijozlar bilan uchrashadi",
    "finishes project on time": "loyihani o‘z vaqtida yakunlaydi",
    "last month": "o‘tgan oy",
    "started a new course": "yangi kurs boshladi",
    "to improve skills": "ko‘nikmalarini oshirish uchun",
    "practices every day": "har kuni mashq qiladi",
    "asks questions": "savollar beradi",
    "when something is unclear": "biror narsa tushunarsiz bo‘lganda",
    "feels much more confident": "o‘zini ancha ishonchli his qiladi",
    "than before": "avvalgidan ko‘ra",

    # So'zlar va iboralar
    "wake up": "uyg‘onmoq",
    "wakes": "uyg‘onadi",
    "weekday": "ish kuni",
    "prepare": "tayyorlamoq",
    "prepares": "tayyorlaydi",
    "breakfast": "nonushta",
    "traveling": "sayohat qilmoqda",
    "express train": "tezkor poyezd",
    "train": "poyezd",
    "before": "oldin",
    "leaving": "ketish / jo‘nab ketish",
    "always": "har doim",
    "check": "tekshirmoq",
    "checks": "tekshiradi",
    "station": "bekat / vokzal",
    "board": "ma’lumot taxtasi / jadval",
    "evening": "kechqurun",
    "library": "kutubxona",
    "read": "o‘qimoq",
    "short notes": "qisqa qaydlar",
    "notes": "qaydlar",
    "drink": "ichmoq",
    "drinks": "ichadi",
    "while": "-yotganda / paytda",
    "studying": "o‘qish / o‘rganish",
    "goal": "maqsad",
    "finish": "tugatmoq / yakunlamoq",
    "finishes": "yakunlaydi",
    "chapter": "bob",
    "dinner": "kechki ovqat",
    "weekends": "dam olish kunlari",
    "enjoy": "yoqtirmoq / zavqlanmoq",
    "enjoys": "yoqtiradi",
    "local": "mahalliy",
    "park": "bog‘",
    "usually": "odatda",
    "practice": "mashq qilmoq",
    "practices": "mashq qiladi",
    "morning": "ertalab",
    "friends": "do‘stlar",
    "after that": "shundan keyin",
    "rest": "dam olmoq",
    "next week": "keyingi hafta",
    "design studio": "dizayn studiyasi",
    "city center": "shahar markazi",
    "messages": "xabarlar",
    "daily tasks": "kundalik vazifalar",
    "afternoon": "tushdan keyin",
    "meet": "uchrashmoq",
    "meets": "uchrashadi",
    "clients": "mijozlar",
    "project": "loyiha",
    "on time": "o‘z vaqtida",
    "last month": "o‘tgan oy",
    "new course": "yangi kurs",
    "improve": "yaxshilamoq / oshirmoq",
    "skills": "ko‘nikmalar",
    "ask questions": "savol bermoq",
    "unclear": "tushunarsiz / noaniq",
    "confident": "ishonchli",
    "whenever": "har safar ... da",
    "although": "garchi",
    "despite": "qaramay",
    "instead": "o‘rniga",
}


def translate_to_uzbek(text: str) -> str:
    cleaned = text.strip()
    lower = re.sub(r"\s+", " ", cleaned.lower()).strip(" .!?")

    # 1. Aniq mos keluvchi ibora yoki so'z
    if lower in EXACT_TRANSLATIONS:
        uz = EXACT_TRANSLATIONS[lower]
        return f"🇺🇿 <b>Aniq tarjima:</b>\n<i>{cleaned}</i> → <b>{uz}</b>"

    # 2. Gap ichidagi tanish iboralarni o'zbekcha ma'nolariga almashtirish
    matched_meanings = []
    for phrase, uz_meaning in sorted(EXACT_TRANSLATIONS.items(), key=lambda x: len(x[0]), reverse=True):
        if re.search(rf"\b{re.escape(phrase)}\b", lower):
            matched_meanings.append(f"• <b>{phrase}</b> — {uz_meaning}")

    if matched_meanings:
        unique_lines = list(dict.fromkeys(matched_meanings))[:6]
        return (
            f"🇺🇿 <b>Matn bo‘yicha aniq ma’nolar:</b>\n"
            f"<i>{cleaned}</i>\n\n"
            + "\n".join(unique_lines)
        )

    return (
        f"ℹ️ <b>{cleaned}</b> so‘zi yoki gapi hozircha tayyor lug‘at ro‘yxatida uchramadi.\n"
        "Reading matnidagi boshqa so‘z yoki iborani yuborib ko‘ring."
    )
