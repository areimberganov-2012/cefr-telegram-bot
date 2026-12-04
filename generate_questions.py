import json

QUIZ_BASE = [
    ("A1", "She ___ to school every day.", ["go", "goes", "going", "gone"], "goes"),
    ("A1", "There ___ two books on the table.", ["am", "is", "are", "be"], "are"),
    ("A1", "My brother ___ a doctor.", ["am", "is", "are", "be"], "is"),
    ("A1", "We ___ football on Sundays.", ["plays", "play", "playing", "played"], "play"),
    ("A1", "___ you like coffee?", ["Does", "Do", "Is", "Are"], "Do"),
    ("A2", "I have lived in Tashkent ___ 2020.", ["for", "since", "during", "from"], "since"),
    ("A2", "Yesterday we ___ to the museum.", ["go", "gone", "went", "going"], "went"),
    ("A2", "This book is ___ than that one.", ["interesting", "more interesting", "most interesting", "interest"], "more interesting"),
    ("A2", "She was cooking when I ___ home.", ["arrive", "arrived", "arriving", "arrives"], "arrived"),
    ("A2", "You ___ wear a seatbelt in the car.", ["must", "can", "may", "might"], "must"),
    ("B1", "If I ___ more time, I would learn German.", ["have", "had", "will have", "am having"], "had"),
    ("B1", "The report ___ by the manager yesterday.", ["was signed", "signed", "is signing", "has signed"], "was signed"),
    ("B1", "He suggested ___ earlier to avoid traffic.", ["leave", "to leave", "leaving", "left"], "leaving"),
    ("B1", "By next year, she ___ her university degree.", ["finishes", "will have finished", "finished", "is finishing"], "will have finished"),
    ("B1", "Neither Ali nor his friends ___ ready yet.", ["is", "was", "are", "has been"], "are"),
    ("B2", "Hardly ___ the station when the train departed.", ["had I reached", "I had reached", "I reached", "have I reached"], "had I reached"),
    ("B2", "She acts as though she ___ everything.", ["knows", "knew", "known", "knowing"], "knew"),
    ("B2", "Had I known about the meeting, I ___ attended.", ["will have", "would have", "would", "had"], "would have"),
    ("B2", "The project was cancelled ___ lack of funding.", ["because", "due to", "although", "despite of"], "due to"),
    ("B2", "Not only ___ late, but he also forgot his notes.", ["he was", "was he", "he is", "is he"], "was he"),
]

SUBJECTS = [
    ("Ali", "he", "his"),
    ("Sara", "she", "her"),
    ("Dilshod", "he", "his"),
    ("Madina", "she", "her"),
    ("Jasur", "he", "his"),
    ("Nilufar", "she", "her"),
    ("Kamol", "he", "his"),
    ("Zarina", "she", "her"),
    ("Bekzod", "he", "his"),
    ("Laylo", "she", "her"),
]

PLACES = [
    ("Samarkand", "10:15 AM", "Platform 3"),
    ("Bukhara", "11:30 AM", "Platform 1"),
    ("Khiva", "08:45 AM", "Platform 2"),
    ("Fergana", "02:20 PM", "Platform 4"),
    ("Andijan", "04:10 PM", "Platform 5"),
    ("Namangan", "06:00 PM", "Platform 2"),
    ("Nukus", "09:05 AM", "Platform 1"),
    ("Navoi", "01:40 PM", "Platform 3"),
    ("Karshi", "03:50 PM", "Platform 4"),
    ("Termez", "07:25 AM", "Platform 5"),
]

BOOKS = ["English Grammar", "World History", "Modern Science", "Short Stories", "Computer Basics"]
FOODS = ["green tea", "fresh coffee", "fruit salad", "vegetable soup", "warm bread"]
SPORTS = ["swimming", "cycling", "tennis", "running", "chess"]

TOPICS = [
    "daily routine", "favorite food", "hometown", "learning English", "technology",
    "healthy lifestyle", "weekend plans", "traveling", "books and reading", "sports",
    "friendship", "family traditions", "time management", "online education", "environment",
    "future career", "music and movies", "shopping habits", "public transport", "seasons and weather",
    "mobile phones", "teamwork", "holiday memories", "cooking at home", "city vs village"
]

LEVELS = ["A1", "A2", "B1", "B2"]


def make_reading_item(i: int) -> dict:
    name, pron, poss = SUBJECTS[(i - 1) % len(SUBJECTS)]
    city, time_str, plat = PLACES[(i - 1) % len(PLACES)]
    book = BOOKS[(i - 1) % len(BOOKS)]
    drink = FOODS[(i - 1) % len(FOODS)]
    sport = SPORTS[(i - 1) % len(SPORTS)]
    lvl = LEVELS[(i - 1) % len(LEVELS)]
    hour = 7 + (i % 4)
    pattern = i % 5

    if pattern == 1:
        passage = (
            f"{name} wakes up at {hour}:00 AM every weekday and prepares breakfast. "
            f"Today, {pron} is traveling to {city} by express train at {time_str}. "
            f"Before leaving, {name} always checks {plat} on the station board."
        )
        question = f"Where is {name} traveling today?"
        options = [city, "Tashkent", "London", "Istanbul"]
        answer = city
    elif pattern == 2:
        passage = (
            f"Every evening at {hour}:00 PM, {name} sits in the library to read '{book}'. "
            f"{pron.capitalize()} takes short notes and drinks {drink} while studying. "
            f"{poss.capitalize()} goal is to finish the chapter before dinner."
        )
        question = f"What does {name} drink while studying?"
        options = [drink, "cold soda", "black tea", "orange juice"]
        answer = drink
    elif pattern == 3:
        passage = (
            f"On weekends, {name} enjoys {sport} in the local park. "
            f"{pron.capitalize()} usually practices for one hour in the morning with friends. "
            f"After that, {pron} goes home to rest and plan the next week."
        )
        question = f"What activity does {name} enjoy on weekends?"
        options = [sport, "painting", "skateboarding", "fishing"]
        answer = sport
    elif pattern == 4:
        passage = (
            f"{name} works at a small design studio in the city center. "
            f"In the morning, {pron} checks messages and plans daily tasks. "
            f"In the afternoon, {pron} meets clients and finishes {poss} project on time."
        )
        question = f"When does {name} meet clients?"
        options = ["In the afternoon", "At midnight", "Early in the morning", "During breakfast"]
        answer = "In the afternoon"
    else:
        passage = (
            f"Last month, {name} started a new course on '{book}' to improve {poss} skills. "
            f"{pron.capitalize()} practices every day and asks questions when something is unclear. "
            f"Now {name} feels much more confident than before."
        )
        question = f"Why did {name} start the course on '{book}'?"
        options = [f"To improve {poss} skills", "To sell old books", "To travel abroad", "To teach a class"]
        answer = f"To improve {poss} skills"

    return {
        "id": f"reading_{i}",
        "type": "reading",
        "level": lvl,
        "passage": passage,
        "question": question,
        "options": options,
        "answer": answer,
    }


def build_all():
    all_items = []

    # 1. QUIZ (200 ta)
    for i in range(1, 201):
        base = QUIZ_BASE[(i - 1) % len(QUIZ_BASE)]
        lvl, q_text, opts, ans = base
        variant = (i - 1) // len(QUIZ_BASE) + 1
        all_items.append({
            "id": f"quiz_{i}",
            "type": "quiz",
            "level": lvl,
            "question": f"[#{i}] {q_text}" if variant > 1 else q_text,
            "options": opts,
            "answer": ans,
        })

    # 2. READING (200 ta — 5 xil mavzu shablonida)
    for i in range(1, 201):
        all_items.append(make_reading_item(i))

    # 3. LISTENING (200 ta)
    for i in range(1, 201):
        city, time_str, plat = PLACES[(i - 1) % len(PLACES)]
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        gate = (i % 9) + 1
        script = (
            f"Attention passengers: The express service to {city} scheduled for {time_str} "
            f"will now depart from {plat}, Gate {gate}. Please have your tickets ready."
        )
        all_items.append({
            "id": f"listening_{i}",
            "type": "listening",
            "level": lvl,
            "audio_script": script,
            "question": f"Which platform is used for the {city} train?",
            "options": ["Platform 1", "Platform 2", "Platform 3", "Platform 4", "Platform 5"][:4]
            if plat in ["Platform 1", "Platform 2", "Platform 3", "Platform 4"]
            else ["Platform 1", "Platform 2", "Platform 3", "Platform 5"],
            "answer": plat,
        })

    # 4. WRITING (200 ta)
    for i in range(1, 201):
        topic = TOPICS[(i - 1) % len(TOPICS)]
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        min_w = {"A1": 40, "A2": 70, "B1": 110, "B2": 150}[lvl]
        all_items.append({
            "id": f"writing_{i}",
            "type": "writing",
            "level": lvl,
            "prompt": f"Task #{i}: Write a clear paragraph or short essay about '{topic}'. Explain your personal experience and opinion.",
            "min_words": min_w,
            "tip": "Use clear topic sentences and linking words (firstly, for example, in conclusion).",
        })

    # 5. SPEAKING (200 ta)
    for i in range(1, 201):
        topic = TOPICS[(i - 1) % len(TOPICS)]
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        sec = {"A1": 30, "A2": 45, "B1": 60, "B2": 90}[lvl]
        all_items.append({
            "id": f"speaking_{i}",
            "type": "speaking",
            "level": lvl,
            "prompt": f"Question #{i}: Speak about '{topic}'. Describe details, give examples, and explain why it matters to you.",
            "seconds": sec,
        })

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build_all()
