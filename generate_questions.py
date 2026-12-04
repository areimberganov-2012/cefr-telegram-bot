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
    # CEFR Paraphrasing / Gap to'ldirish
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

WRITING_TASKS = [
    ("Write an informal email to a friend inviting them to visit your city this weekend. Mention two activities and a meeting time.", 60),
    ("Write a short opinion paragraph: 'Is studying online better than studying in a classroom?' Give two reasons and an example.", 90),
    ("Write a message to your teacher explaining why you missed yesterday's class and asking about the homework.", 65),
    ("Write a review of a book, movie, or app you recently used. Explain what you liked and who it is for.", 110),
]

SPEAKING_TASKS = [
    ("Describe a daily habit that helps you stay productive. Say what you do, when you do it, and why it helps.", 45),
    ("Compare traveling by train with traveling by car. Which one do you prefer for a long trip and why?", 60),
    ("Talk about a skill you want to improve this year (such as speaking English or time management) and your plan.", 60),
    ("Describe a memorable event or celebration in your family. Explain what happened and how you felt.", 45),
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
    pattern = i % 6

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
    elif pattern == 5:
        passage = (
            f"Last month, {name} started a new course on '{book}' to improve {poss} skills. "
            f"{pron.capitalize()} practices every day and asks questions when something is unclear. "
            f"Now {name} feels much more confident than before."
        )
        question = f"Why did {name} start the course on '{book}'?"
        options = [f"To improve {poss} skills", "To sell old books", "To travel abroad", "To teach a class"]
        answer = f"To improve {poss} skills"
    else:
        passage = (
            f"{name} takes a 20-minute walk to work every morning instead of driving. "
            f"{pron.capitalize()} listens to English podcasts on the way. "
            f"The text does not mention how much {name} earns."
        )
        question = f"CEFR True/False/Not Given: 'The text states {name}'s monthly salary.'"
        options = ["Not Given", "True", "False", "Only in winter"]
        answer = "Not Given"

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

    # 1. QUIZ + CEFR PARAPHRASE / GAP-FILL (200 ta)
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

    # 2. READING + CEFR TRUE/FALSE/NOT GIVEN (200 ta)
    for i in range(1, 201):
        all_items.append(make_reading_item(i))

    # 3. LISTENING + CEFR DETAIL / TIME / PLATFORM (200 ta)
    for i in range(1, 201):
        city, time_str, plat = PLACES[(i - 1) % len(PLACES)]
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        gate = (i % 9) + 1
        ask_time = (i % 2 == 0)

        if ask_time:
            script = (
                f"Announcement: The train to {city} is scheduled for {time_str}. "
                f"It departs from {plat}, Gate {gate}. Please arrive ten minutes early."
            )
            question = f"What time is the train to {city} scheduled?"
            options = [time_str, "07:00 AM", "05:45 PM", "09:30 PM"]
            answer = time_str
        else:
            script = (
                f"Attention passengers: The express service to {city} scheduled for {time_str} "
                f"will now depart from {plat}, Gate {gate}. Please have your tickets ready."
            )
            all_platforms = ["Platform 1", "Platform 2", "Platform 3", "Platform 4", "Platform 5"]
            distractors = [p for p in all_platforms if p != plat][:3]
            options = distractors + [plat]
            question = f"Which platform is used for the {city} train?"
            answer = plat

        all_items.append({
            "id": f"listening_{i}",
            "type": "listening",
            "level": lvl,
            "audio_script": script,
            "question": question,
            "options": options,
            "answer": answer,
        })

    # 4. WRITING + CEFR EMAIL / OPINION / REVIEW (200 ta)
    for i in range(1, 201):
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        if i % 2 == 0:
            task_prompt, min_w = WRITING_TASKS[(i - 1) % len(WRITING_TASKS)]
            prompt = f"CEFR Writing #{i}: {task_prompt}"
        else:
            topic = TOPICS[(i - 1) % len(TOPICS)]
            min_w = {"A1": 40, "A2": 70, "B1": 110, "B2": 150}[lvl]
            prompt = f"Task #{i}: Write a clear paragraph or short essay about '{topic}'. Explain your personal experience and opinion."

        all_items.append({
            "id": f"writing_{i}",
            "type": "writing",
            "level": lvl,
            "prompt": prompt,
            "min_words": min_w,
            "tip": "Use clear paragraphs, linking words (however, because, in addition), and check spelling.",
        })

    # 5. SPEAKING + CEFR COMPARE / DESCRIBE / OPINION (200 ta)
    for i in range(1, 201):
        lvl = LEVELS[(i - 1) % len(LEVELS)]
        sec = {"A1": 30, "A2": 45, "B1": 60, "B2": 90}[lvl]
        if i % 2 == 0:
            spk_prompt, spk_sec = SPEAKING_TASKS[(i - 1) % len(SPEAKING_TASKS)]
            prompt = f"CEFR Speaking #{i}: {spk_prompt}"
            sec = max(sec, spk_sec)
        else:
            topic = TOPICS[(i - 1) % len(TOPICS)]
            prompt = f"Question #{i}: Speak about '{topic}'. Describe details, give examples, and explain why it matters to you."

        all_items.append({
            "id": f"speaking_{i}",
            "type": "speaking",
            "level": lvl,
            "prompt": prompt,
            "seconds": sec,
        })

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build_all()
