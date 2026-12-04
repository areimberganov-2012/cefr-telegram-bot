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
