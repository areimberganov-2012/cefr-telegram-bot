import json

QUIZ_BASE = [
    ("A1", "She ___ to school every day.", ["go", "goes", "going", "gone"], "goes"),
    ("A1", "There ___ two books on the table.", ["am", "is", "are", "be"], "are"),
    ("A1", "My brother ___ a doctor.", ["am", "is", "are", "be"], "is"),
    ("A1", "We ___ football on Sundays.", ["plays", "play", "playing", "played"], "play"),
    ("A1", "___ you like coffee?", ["Does", "Do", "Is", "Are"], "Do"),
    ("A1", "This is ___ apple.", ["a", "an", "the", "-"], "an"),
    ("A2", "I have lived in Tashkent ___ 2020.", ["for", "since", "during", "from"], "since"),
    ("A2", "Yesterday we ___ to the museum.", ["go", "gone", "went", "going"], "went"),
    ("A2", "This book is ___ than that one.", ["interesting", "more interesting", "most interesting", "interest"], "more interesting"),
    ("A2", "She was cooking when I ___ home.", ["arrive", "arrived", "arriving", "arrives"], "arrived"),
    ("A2", "You ___ wear a seatbelt in the car.", ["must", "can", "may", "might"], "must"),
    ("A2", "There isn't ___ milk left in the fridge.", ["some", "any", "many", "few"], "any"),
    ("B1", "If I ___ more time, I would learn German.", ["have", "had", "will have", "am having"], "had"),
    ("B1", "The report ___ by the manager yesterday.", ["was signed", "signed", "is signing", "has signed"], "was signed"),
    ("B1", "He suggested ___ earlier to avoid traffic.", ["leave", "to leave", "leaving", "left"], "leaving"),
    ("B1", "By next year, she ___ her university degree.", ["finishes", "will have finished", "finished", "is finishing"], "will have finished"),
    ("B1", "Neither Ali nor his friends ___ ready yet.", ["is", "was", "are", "has been"], "are"),
    ("B1", "I wish I ___ how to drive a car.", ["know", "knew", "known", "am knowing"], "knew"),
    ("B2", "Hardly ___ the station when the train departed.", ["had I reached", "I had reached", "I reached", "have I reached"], "had I reached"),
    ("B2", "She acts as though she ___ everything.", ["knows", "knew", "known", "knowing"], "knew"),
    ("B2", "Had I known about the meeting, I ___ attended.", ["will have", "would have", "would", "had"], "would have"),
    ("B2", "The project was cancelled ___ lack of funding.", ["because", "due to", "although", "despite of"], "due to"),
    ("B2", "Not only ___ late, but he also forgot his notes.", ["he was", "was he", "he is", "is he"], "was he"),
    ("B2", "It's high time we ___ a serious decision.", ["make", "made", "making", "will make"], "made"),
    # CEFR Paraphrasing & Vocabulary / Gap-fill
    ("A2", "CEFR Paraphrase: 'The exam is not difficult' means the exam is ___.", ["easy", "expensive", "noisy", "long"], "easy"),
    ("A2", "CEFR Vocabulary: A person who teaches students is a ___.", ["teacher", "baker", "driver", "plumber"], "teacher"),
    ("B1", "CEFR Paraphrase: 'I started learning English three years ago' = 'I have been learning English ___ three years.'", ["for", "since", "ago", "by"], "for"),
    ("B1", "CEFR Gap-fill: 'Although it rained, we went out' is closest in meaning to:", ["Despite the rain, we went out.", "Because it rained, we stayed home.", "We went out before it rained.", "It didn't rain, so we went out."], "Despite the rain, we went out."),
    ("B1", "CEFR Collocation: Please ___ attention to the instructions.", ["pay", "make", "do", "take"], "pay"),
    ("B2", "CEFR Paraphrase: 'She refused to accept the offer' is closest to:", ["She turned down the offer.", "She took up the offer.", "She put off the offer.", "She looked after the offer."], "She turned down the offer."),
    ("B2", "CEFR Idiom/Phrase: 'At the end of the day' usually means:", ["In conclusion / finally", "At midnight", "Every morning", "In the beginning"], "In conclusion / finally"),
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

# Multilevel Speaking uslubidagi maxsus savollar banki (Part 1, Part 2, Part 3)
SPEAKING_PART1_BANK = [
    ("A1", "What is your name and where are you from? Tell me a little about your home.", 30),
    ("A1", "What do you usually do in the morning on a weekday?", 30),
    ("A2", "What kind of food do you enjoy eating with your family and why?", 40),
    ("A2", "How do you usually spend your weekends or free time?", 40),
    ("B1", "How long have you been studying English, and what is the hardest part for you?", 45),
    ("B1", "Do you prefer reading books or watching movies? Why?", 45),
    ("B2", "How has technology changed the way people communicate in your country?", 60),
    ("B2", "What qualities make a good teacher or mentor in your opinion?", 60),
]

SPEAKING_PART2_BANK = [
    ("A2", "Look at a busy train station scene in your mind: describe the people, what they are doing, and how the place feels.", 45),
    ("A2", "Describe a student studying at a desk with books and a notebook. What is happening in the scene?", 45),
    ("B1", "Describe a crowded city street or market: mention the activities, transport, and atmosphere.", 60),
    ("B1", "Describe a family or friends having a meal together. What details show their mood?", 60),
    ("B2", "Describe a modern library or co-working space: explain how people use it and what atmosphere it creates.", 75),
    ("B2", "Describe an outdoor sports event or park gathering: talk about the participants, actions, and energy.", 75),
]

SPEAKING_PART3_BANK = [
    ("A2", "Compare traveling by train with traveling by bus. Which one do you think is better and why?", 50),
    ("B1", "Compare studying in a classroom with studying online. What are the main differences?", 60),
    ("B1", "Compare living in a big city with living in a small town or village.", 60),
    ("B2", "Compare shopping in physical stores with shopping online. Which has more advantages for consumers?", 75),
    ("B2", "Compare working alone on a project with working in a team. When is each approach more effective?", 75),
]

# Multilevel Achiever uslubidagi Writing savollar banki (Part 1 & Part 2)
WRITING_PART1_BANK = [
    ("A1", "Part 1 (Short Message): Write a short text to your friend about your favorite day of the week. Say what you do and who you are with.", 45),
    ("A2", "Part 1 (Informal Email): Write an email to your friend inviting them to visit your city next weekend. Suggest two activities and a meeting time.", 75),
    ("B1", "Part 1 (Email / Complaint or Request): Write an email to a course coordinator asking about schedule changes and requesting extra practice materials.", 100),
    ("B2", "Part 1 (Formal / Semi-formal Letter): Write a letter to a local library or club suggesting improvements to study facilities and opening hours.", 120),
]

WRITING_PART2_BANK = [
    ("A2", "Part 2 (Short Opinion): Do you think students should use smartphones at school? Give two reasons.", 85),
    ("B1", "Part 2 (Opinion Essay): Some people think learning a foreign language is easier at a young age, while others disagree. What is your opinion?", 130),
    ("B1", "Part 2 (Advantages & Disadvantages): What are the advantages and disadvantages of using public transport every day?", 130),
    ("B2", "Part 2 (Argumentative Essay): Many people believe that remote work improves work-life balance, but others feel it reduces teamwork. Discuss both views and give your opinion.", 170),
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
        "question": question,
        "options": options,
        "answer": answer,
    }


def make_writing_item(i: int) -> dict:
    part_num = ((i - 1) % 2) + 1
    if part_num == 1:
        lvl, prompt, min_w = WRITING_PART1_BANK[(i - 1) % len(WRITING_PART1_BANK)]
        tip = "Use a clear greeting, answer every part of the prompt, and end politely."
    else:
        lvl, prompt, min_w = WRITING_PART2_BANK[(i - 1) % len(WRITING_PART2_BANK)]
        tip = "Structure into paragraphs (Introduction, Body 1, Body 2, Conclusion) and use linking words."

    return {
        "id": f"writing_{i}",
        "type": "writing",
        "level": lvl,
        "prompt": f"<b>{prompt}</b>",
        "min_words": min_w,
        "tip": tip,
    }


def make_speaking_item(i: int) -> dict:
    part_num = ((i - 1) % 3) + 1
    if part_num == 1:
        lvl, text_p, sec = SPEAKING_PART1_BANK[(i - 1) % len(SPEAKING_PART1_BANK)]
        prompt = f"<b>Part 1 (Interview / Personal Questions):</b> {text_p}"
    elif part_num == 2:
        lvl, text_p, sec = SPEAKING_PART2_BANK[(i - 1) % len(SPEAKING_PART2_BANK)]
        prompt = f"<b>Part 2 (Describe a Scene / Situation):</b> {text_p}"
    else:
        lvl, text_p, sec = SPEAKING_PART3_BANK[(i - 1) % len(SPEAKING_PART3_BANK)]
        prompt = f"<b>Part 3 (Comparison & Discussion):</b> {text_p}"

    return {
        "id": f"speaking_{i}",
        "type": "speaking",
        "level": lvl,
        "prompt": prompt,
        "seconds": sec,
    }


def build_all():
    all_items = []

    # 1. QUIZ + CEFR PARAPHRASE / COLLOCATION (200 ta)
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

    # 4. WRITING — Part 1..2 Multilevel Achiever (200 ta)
    for i in range(1, 201):
        all_items.append(make_writing_item(i))

    # 5. SPEAKING — Part 1..3 Multilevel Speaking (200 ta)
    for i in range(1, 201):
        all_items.append(make_speaking_item(i))

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build_all()
