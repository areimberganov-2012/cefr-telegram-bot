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
    ("A2", "CEFR Paraphrase: 'The exam is not difficult' means the exam is ___.", ["easy", "expensive", "noisy", "long"], "easy"),
    ("B1", "CEFR Paraphrase: 'I started learning English three years ago' = 'I have been learning English ___ three years.'", ["for", "since", "ago", "by"], "for"),
    ("B1", "CEFR Gap-fill: 'Although it rained, we went out' is closest in meaning to:", ["Despite the rain, we went out.", "Because it rained, we stayed home.", "We went out before it rained.", "It didn't rain, so we went out."], "Despite the rain, we went out."),
    ("B2", "CEFR Paraphrase: 'She refused to accept the offer' is closest to:", ["She turned down the offer.", "She took up the offer.", "She put off the offer.", "She looked after the offer."], "She turned down the offer."),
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
    part_num = ((i - 1) % 5) + 1

    if part_num == 1:
        passage = (
            f"<b>Part 1 — Gap-fill:</b> {name} wakes up at {hour}:00 AM every weekday and ___ breakfast. "
            f"Today, {pron} is traveling to {city} by express train at {time_str}. "
            f"Before leaving, {name} always checks {plat} on the station board."
        )
        question = "Part 1: Fill in the blank ('___ breakfast')."
        options = ["prepares", "prepare", "preparing", "prepared"]
        answer = "prepares"
    elif part_num == 2:
        passage = (
            f"<b>Part 2 — Gap-fill:</b> Every evening at {hour}:00 PM, {name} sits in the library to read '{book}'. "
            f"{pron.capitalize()} takes short notes ___ drinks {drink} while studying. "
            f"{poss.capitalize()} goal is to finish the chapter before dinner."
        )
        question = "Part 2: Choose the best linking word for the blank."
        options = ["and", "but", "unless", "although"]
        answer = "and"
    elif part_num == 3:
        passage = (
            f"<b>Part 3 — Gap-fill:</b> On weekends, {name} enjoys {sport} in the local park. "
            f"{pron.capitalize()} usually practices for one hour in the morning ___ friends. "
            f"After that, {pron} goes home to rest and plan the next week."
        )
        question = "Part 3: Choose the correct preposition ('___ friends')."
        options = ["with", "from", "without", "over"]
        answer = "with"
    elif part_num == 4:
        passage = (
            f"<b>Part 4 — Gap-fill:</b> {name} works at a small design studio in the city center. "
            f"In the morning, {pron} checks messages and plans daily tasks. "
            f"In the afternoon, {pron} ___ clients and finishes {poss} project on time."
        )
        question = "Part 4: Fill in the blank ('___ clients')."
        options = ["meets", "meet", "meeting", "met"]
        answer = "meets"
    else:
        passage = (
            f"<b>Part 5 — Gap-fill:</b> Last month, {name} started a new course on '{book}' to improve {poss} skills. "
            f"{pron.capitalize()} practices every day and asks questions ___ something is unclear. "
            f"Now {name} feels much more confident than before."
        )
        question = "Part 5: Choose the correct word ('___ something is unclear')."
        options = ["whenever", "although", "instead", "despite"]
        answer = "whenever"

    return {
        "id": f"reading_{i}",
        "type": "reading",
        "level": lvl,
        "passage": passage,
        "question": question,
        "options": options,
        "answer": answer,
    }


def make_listening_item(i: int) -> dict:
    name, pron, poss = SUBJECTS[(i - 1) % len(SUBJECTS)]
    city, time_str, plat = PLACES[(i - 1) % len(PLACES)]
    book = BOOKS[(i - 1) % len(BOOKS)]
    drink = FOODS[(i - 1) % len(FOODS)]
    sport = SPORTS[(i - 1) % len(SPORTS)]
    lvl = LEVELS[(i - 1) % len(LEVELS)]
    gate = (i % 9) + 1
    part_num = ((i - 1) % 6) + 1

    if part_num == 1:
        script = f"Attention passengers: The train to {city} leaves at {time_str} from {plat}, Gate {gate}."
        question = f"Part 1: What time does the train to {city} leave?"
        options = [time_str, "07:00 AM", "05:45 PM", "09:30 PM"]
        answer = time_str
    elif part_num == 2:
        script = f"Hi {name}, I am at the cafe near the station. I ordered {drink} and a sandwich while waiting for you."
        question = f"Part 2: What did the speaker order at the cafe?"
        options = [drink, "cold soda", "black tea", "orange juice"]
        answer = drink
    elif part_num == 3:
        script = f"Hello {name}, our {sport} club session starts at 4:00 PM at the sports center. Please bring water."
        question = f"Part 3: Which club session is mentioned?"
        options = [sport, "painting", "chess", "cooking"]
        answer = sport
    elif part_num == 4:
        script = f"Welcome to the library workshop on '{book}'. Today we focus on practical examples and note-taking."
        question = f"Part 4: What is the main focus of today's workshop?"
        options = ["Practical examples and note-taking", "Selling old books", "Buying tickets", "Weather forecast"]
        answer = "Practical examples and note-taking"
    elif part_num == 5:
        script = f"Good morning. {name} called to say {pron} will arrive 15 minutes late because of city traffic."
        question = f"Part 5: Why will {name} arrive late?"
        options = ["Because of city traffic", "Because of train delay", "Because of bad weather", "Because of an exam"]
        answer = "Because of city traffic"
    else:
        script = f"Reminder: Please submit your '{book}' assignment before Friday evening. Late submissions will not be graded."
        question = f"Part 6: When is the deadline for the assignment?"
        options = ["Before Friday evening", "On Monday morning", "Next month", "Tomorrow noon"]
        answer = "Before Friday evening"

    return {
        "id": f"listening_{i}",
        "type": "listening",
        "level": lvl,
        "audio_script": script,
        "question": f"Part {part_num}: {question.split(': ', 1)[1]}",
        "options": options,
        "answer": answer,
    }


def make_writing_item(i: int) -> dict:
    topic = TOPICS[(i - 1) % len(TOPICS)]
    lvl = LEVELS[(i - 1) % len(LEVELS)]
    part_num = ((i - 1) % 2) + 1

    if part_num == 1:
        min_w = {"A1": 45, "A2": 70, "B1": 90, "B2": 110}[lvl]
        prompt = (
            f"<b>Part 1 (Message / Email):</b> Write a short message or email to a friend about '{topic}'. "
            f"Include what happened, share your feelings, and ask a question at the end."
        )
        tip = "Use a friendly greeting, clear details, and a closing question."
    else:
        min_w = {"A1": 60, "A2": 90, "B1": 130, "B2": 170}[lvl]
        prompt = (
            f"<b>Part 2 (Opinion / Essay):</b> Discuss '{topic}' in a structured response. "
            f"Give your opinion, support it with two reasons/examples, and write a brief conclusion."
        )
        tip = "Use linking words (firstly, however, for example, in conclusion) and organize into paragraphs."

    return {
        "id": f"writing_{i}",
        "type": "writing",
        "level": lvl,
        "prompt": prompt,
        "min_words": min_w,
        "tip": tip,
    }


def make_speaking_item(i: int) -> dict:
    topic = TOPICS[(i - 1) % len(TOPICS)]
    lvl = LEVELS[(i - 1) % len(LEVELS)]
    part_num = ((i - 1) % 3) + 1

    if part_num == 1:
        sec = {"A1": 30, "A2": 40, "B1": 45, "B2": 60}[lvl]
        prompt = (
            f"<b>Part 1 (Personal Questions):</b> Answer questions about '{topic}'. "
            f"How often do you experience it, and what do you usually do?"
        )
    elif part_num == 2:
        sec = {"A1": 40, "A2": 50, "B1": 60, "B2": 75}[lvl]
        prompt = (
            f"<b>Part 2 (Picture / Situation Description):</b> Imagine a scene related to '{topic}'. "
            f"Describe who/what is there, what is happening, and what mood it creates."
        )
    else:
        sec = {"A1": 45, "A2": 60, "B1": 75, "B2": 90}[lvl]
        prompt = (
            f"<b>Part 3 (Comparison & Discussion):</b> Compare two approaches or viewpoints on '{topic}'. "
            f"Explain the advantages and disadvantages and state which one you prefer."
        )

    return {
        "id": f"speaking_{i}",
        "type": "speaking",
        "level": lvl,
        "prompt": prompt,
        "seconds": sec,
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

    # 2. READING — Part 1..5 (200 ta)
    for i in range(1, 201):
        all_items.append(make_reading_item(i))

    # 3. LISTENING — Part 1..6 (200 ta)
    for i in range(1, 201):
        all_items.append(make_listening_item(i))

    # 4. WRITING — Part 1..2 (200 ta)
    for i in range(1, 201):
        all_items.append(make_writing_item(i))

    # 5. SPEAKING — Part 1..3 (200 ta)
    for i in range(1, 201):
        all_items.append(make_speaking_item(i))

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build_all()
