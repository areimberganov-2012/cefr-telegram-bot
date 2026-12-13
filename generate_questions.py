import json

QUIZ_BASE = [
    # A1 - A2
    ("A1", "Neither the manager nor the assistants ___ aware of the schedule change.", ["were", "was", "is", "be"], "were"),
    ("A1", "Could you tell me where ___ the nearest bus stop?", ["is", "it is", "does it", "are"], "it is"),
    ("A2", "By the time we arrived at the hall, the lecture ___.", ["had already started", "has already started", "already starts", "was start"], "had already started"),
    ("A2", "She apologized ___ arriving late to the seminar.", ["for", "to", "at", "about"], "for"),
    ("A2", "This task is far ___ than the previous one.", ["more demanding", "demanding", "most demanding", "much demanding"], "more demanding"),

    # B1 - B2 (Paraphrasing, Inversion, Conditionals, Collocations)
    ("B1", "CEFR Paraphrase: 'The company postponed the conference until next month' is closest to:", ["The company put off the conference until next month.", "The company called off the conference permanently.", "The company looked into the conference.", "The company carried out the survey."], "The company put off the conference until next month."),
    ("B1", "CEFR Gap-fill: ___ having limited resources, the team completed the research ahead of schedule.", ["Despite", "Although", "Because", "Unless"], "Despite"),
    ("B1", "CEFR Collocation: Public transport can significantly reduce traffic ___ in major cities.", ["congestion", "pollutionist", "hesitation", "prediction"], "congestion"),
    ("B1", "If candidates ___ their answers carefully, they would avoid avoidable mistakes.", ["reviewed", "review", "will review", "had reviewed"], "reviewed"),
    ("B1", "The new policy aims to ___ waste and encourage recycling across local districts.", ["minimize", "exaggerate", "complicate", "delay"], "minimize"),
    ("B2", "Hardly ___ the results when the committee called an emergency meeting.", ["had they announced", "they had announced", "did they announced", "they announced"], "had they announced"),
    ("B2", "CEFR Paraphrase: 'It is essential that every applicant submit the form on time' means:", ["Every applicant must submit the form on time.", "Applicants may submit the form whenever they wish.", "Submitting the form is optional for applicants.", "The form does not need to be submitted."], "Every applicant must submit the form on time."),
    ("B2", "Had the municipality invested in renewable energy earlier, air quality ___ by now.", ["would have improved", "will improve", "improved", "had improved"], "would have improved"),
    ("B2", "CEFR Collocation: The report highlights a strong ___ between screen time and sleep quality.", ["correlation", "contradiction", "reservation", "prohibition"], "correlation"),
    ("B2", "Not only ___ higher costs, but the delay also damaged the project's reputation.", ["did it incur", "it incurred", "was incurred", "it does incur"], "did it incur"),
    ("B2", "CEFR Paraphrase: 'Her argument was convincing enough to change their minds' is closest to:", ["Her argument persuaded them to reconsider.", "Her argument confused everyone present.", "Her argument failed to make any sense.", "Her argument ignored the main issue."], "Her argument persuaded them to reconsider."),

    # C1 - C2 (High-level syntax, nuanced vocabulary, academic precision)
    ("C1", "Seldom ___ such a rigorous synthesis of empirical evidence and policy analysis.", ["has one encountered", "one has encountered", "did one encountered", "one encountered"], "has one encountered"),
    ("C1", "Her remarks were ___ diplomatic, concealing sharp reservations beneath polite phrasing.", ["ostensibly", "superficially", "ardently", "unwittingly"], "ostensibly"),
    ("C1", "The committee's findings ___ earlier assumptions about long-term commuter behavior.", ["called into question", "called on", "called for", "called off"], "called into question"),
    ("C2", "The treaty proved to be little more than a ___ measure, leaving underlying disputes unresolved.", ["palliative", "salutary", "perfunctory", "stringent"], "palliative"),
    ("C2", "Far from resolving the ambiguity, the amendment ___ existing statutory contradictions.", ["exacerbated", "mitigated", "extenuated", "obviated"], "exacerbated"),
]

READING_PASSAGES = [
    {
        "level": "A2",
        "part": 1,
        "passage": (
            "<b>Part 1 — Daily Life & Schedules:</b> Although the train usually departs at 8:15 AM, commuters "
            "are advised to arrive at least twenty minutes early during winter mornings because icy roads "
            "and security checks can slow down access to the platforms."
        ),
        "question": "Part 1: Why are passengers advised to arrive early in winter?",
        "options": [
            "Weather and station checks may cause delays getting to platforms.",
            "The train schedule changes to 6:00 AM in winter.",
            "Tickets are no longer sold at the station.",
            "Trains only run on weekends during winter.",
        ],
        "answer": "Weather and station checks may cause delays getting to platforms.",
    },
    {
        "level": "A2",
        "part": 2,
        "passage": (
            "<b>Part 2 — Notice & Instructions:</b> Please note that quiet study zones on the third floor "
            "are reserved for individual reading and exam preparation. Group discussions and phone calls "
            "should take place in the ground-floor lounge so other visitors are not disturbed."
        ),
        "question": "Part 2: Where should students go if they want to discuss a project together?",
        "options": [
            "To the ground-floor lounge",
            "To the third-floor quiet zone",
            "To the main entrance desk",
            "To the basement archive",
        ],
        "answer": "To the ground-floor lounge",
    },
    {
        "level": "B1",
        "part": 1,
        "passage": (
            "<b>Part 1 — Academic & Policy Gap-fill:</b> Many metropolitan authorities are encouraging cyclists "
            "and pedestrians by creating dedicated lanes and restricting private vehicles in central zones. "
            "While some shopkeepers initially feared a drop in customers, recent surveys suggest that calmer "
            "streets often ___ foot traffic and improve the overall appeal of commercial districts."
        ),
        "question": "Part 1: Which verb best fits the blank ('often ___ foot traffic')?",
        "options": ["boost", "conceal", "distract", "suspend"],
        "answer": "boost",
    },
    {
        "level": "B1",
        "part": 2,
        "passage": (
            "<b>Part 2 — Workplace & Learning Gap-fill:</b> Employees who review complex material in short, "
            "focused sessions tend to retain information far better than those who cram for hours right before "
            "an assessment. ___ , taking brief breaks between study blocks helps prevent mental fatigue and "
            "keeps concentration steady throughout the day."
        ),
        "question": "Part 2: Choose the most logical discourse marker for the blank.",
        "options": ["Furthermore", "Conversely", "Whereas", "Otherwise"],
        "answer": "Furthermore",
    },
    {
        "level": "B2",
        "part": 3,
        "passage": (
            "<b>Part 3 — Critical Reading & Inference:</b> Although automated translation tools have become "
            "remarkably fast at handling routine correspondence, specialists warn against relying on them "
            "uncritically in legal or diplomatic contexts. Subtle shifts in tone, cultural nuance, and "
            "ambiguous phrasing can easily distort meaning if a human expert does not verify the final text."
        ),
        "question": "Part 3: What does the passage imply about automated translation tools?",
        "options": [
            "They require human review when nuance and precision are critical.",
            "They are completely unsuitable for any written communication.",
            "They eliminate all cultural differences in international texts.",
            "They are slower than manual translation in everyday emails.",
        ],
        "answer": "They require human review when nuance and precision are critical.",
    },
    {
        "level": "B2",
        "part": 4,
        "passage": (
            "<b>Part 4 — Research & Evidence Gap-fill:</b> Long-term studies on urban forestry show that mature "
            "trees do far more than decorate public squares. By providing shade and releasing moisture into "
            "the air, they moderate peak summer temperatures, ___ cooling demand in nearby buildings during "
            "heatwaves."
        ),
        "question": "Part 4: Select the phrase that accurately completes the cause-and-effect link.",
        "options": [
            "thereby reducing",
            "in spite of",
            "regardless of",
            "contrary to",
        ],
        "answer": "thereby reducing",
    },
    {
        "level": "B2",
        "part": 5,
        "passage": (
            "<b>Part 5 — Paraphrase & Argument Analysis:</b> Critics of standardized testing argue that a single "
            "high-stakes exam rewards test-taking strategies rather than deep analytical mastery. Proponents, "
            "however, contend that clear, comparable benchmarks help institutions identify skill gaps early "
            "and maintain consistent standards across different regions."
        ),
        "question": "Part 5: What is the main argument made by supporters of standardized tests?",
        "options": [
            "They offer uniform standards and reveal learning gaps early.",
            "They replace the need for classroom instruction entirely.",
            "They guarantee identical scores across every school.",
            "They eliminate all exam anxiety among students.",
        ],
        "answer": "They offer uniform standards and reveal learning gaps early.",
    },
    {
        "level": "C1",
        "part": 5,
        "passage": (
            "<b>Part 5 — Cognitive & Analytical Reading:</b> Confirmation bias leads observers to weight "
            "evidence that aligns with prior expectations while discounting counter-evidence. Notably, "
            "domain familiarity can intensify this distortion when experts treat recurring surface patterns "
            "as conclusive proof rather than testing alternative hypotheses."
        ),
        "question": "Part 5: How can domain expertise sometimes worsen confirmation bias according to the text?",
        "options": [
            "Experts may mistake familiar patterns for definitive proof instead of testing alternatives.",
            "Experts always ignore quantitative measurements in favor of guesses.",
            "Familiarity prevents specialists from recognizing any recurring trends.",
            "Experienced researchers rarely hold prior expectations.",
        ],
        "answer": "Experts may mistake familiar patterns for definitive proof instead of testing alternatives.",
    },
    {
        "level": "C2",
        "part": 5,
        "passage": (
            "<b>Part 5 — Institutional Discourse & Nuance:</b> Administrative prose frequently relies on "
            "nominalization and passive voice to convey detachment, yet such structures can obscure causal "
            "agency when systemic failures occur. Rigorous readers look past smoothed-over phrasing to "
            "pinpoint concrete decision points and accountability."
        ),
        "question": "Part 5: What risk does the passage associate with heavily nominalized, passive writing?",
        "options": [
            "It can mask who is causally responsible for systemic shortcomings.",
            "It forces authors to write in overly casual slang.",
            "It prevents organizations from summarizing numerical data.",
            "It eliminates all ambiguity in legal agreements.",
        ],
        "answer": "It can mask who is causally responsible for systemic shortcomings.",
    },
]

PLACES = [
    ("Samarkand", "10:15 AM", "Platform 3"),
    ("Bukhara", "11:30 AM", "Platform 1"),
    ("Khiva", "08:45 AM", "Platform 2"),
    ("Fergana", "02:20 PM", "Platform 4"),
    ("Andijan", "04:10 PM", "Platform 5"),
]

BOOKS = ["Academic Writing", "Applied Economics", "Cognitive Psychology", "Urban Planning"]
LEVELS = ["B1", "B2", "C1", "C2", "B2", "C1"]


def make_reading_item(i: int) -> dict:
    base = READING_PASSAGES[(i - 1) % len(READING_PASSAGES)]
    variant = (i - 1) // len(READING_PASSAGES) + 1
    q_text = base["question"] if variant == 1 else f"[Set {variant}] {base['question']}"

    return {
        "id": f"reading_{i}",
        "type": "reading",
        "level": base["level"],
        "passage": base["passage"],
        "question": q_text,
        "options": list(base["options"]),
        "answer": base["answer"],
    }


def make_listening_item(i: int) -> dict:
    city, time_str, plat = PLACES[(i - 1) % len(PLACES)]
    book = BOOKS[(i - 1) % len(BOOKS)]
    lvl = LEVELS[(i - 1) % len(LEVELS)]
    part_num = ((i - 1) % 6) + 1

    if part_num == 1:
        script = f"Attention passengers: Due to unscheduled track maintenance, the {time_str} express departure to {city} has been reassigned to {plat}, and boarding closes ten minutes prior to departure."
        question = f"Part 1: What specific detail is noted regarding the {time_str} service to {city}?"
        options = [
            f"It now departs from {plat} due to track maintenance",
            "It has been postponed until the following week",
            "Passengers may board up until the final second",
            "Ticket refunds are issued automatically at the gate",
        ]
        answer = f"It now departs from {plat} due to track maintenance"
    elif part_num == 2:
        script = f"Speaker A: I hoped to join the '{book}' seminar, yet the morning cohort is already at capacity. Speaker B: Two places remain in the evening session, though enrollment closes at noon."
        question = "Part 2: What condition applies to the remaining seats in the evening session?"
        options = [
            "Two spots are open if registration happens before noon",
            "The evening seminar is completely full",
            "Seats are reserved exclusively for visiting lecturers",
            "Registration remains open until next month",
        ]
        answer = "Two spots are open if registration happens before noon"
    elif part_num == 3:
        script = f"Good morning everyone. Before we examine '{book}', please silence all devices and hold analytical questions until the final ten minutes so the core framework is covered uninterrupted."
        question = "Part 3: Why are participants asked to save questions for the final ten minutes?"
        options = [
            "To allow the core framework to be presented without interruption",
            "Because the speaker has no time for discussion",
            "To give attendees time to leave the hall early",
            "Because questions must be submitted in writing first",
        ]
        answer = "To allow the core framework to be presented without interruption"
    elif part_num == 4:
        script = f"In our longitudinal study on '{book}', participants who paired theoretical reading with applied case analysis demonstrated noticeably stronger transfer of concepts than those relying on theory alone."
        question = "Part 4: What advantage did combining theory with case analysis provide?"
        options = [
            "Stronger transfer of concepts compared to theory alone",
            "Shorter reading passages with fewer examples",
            "Elimination of all written coursework",
            "Identical outcomes across every participant group",
        ]
        answer = "Stronger transfer of concepts compared to theory alone"
    elif part_num == 5:
        script = f"Excuse me, does the express coach to {city} stop by the central library? Only on weekdays; on Sundays it diverts along the outer ring road to avoid congestion."
        question = "Part 5: Why does the Sunday coach route take the outer ring road?"
        options": [
            "To avoid traffic congestion",
            "Because the central library is closed on Sundays",
            "To shorten the total distance by half",
            "Because weekday buses do not operate",
        ]
        answer = "To avoid traffic congestion"
    else:
        script = f"Please note that preliminary outlines for the '{book}' module are due Thursday at five, whereas the final revised paper must be submitted by Monday noon."
        question = "Part 6: Which deadline applies to the preliminary outline?"
        options = [
            "Thursday at five o'clock",
            "Monday at noon",
            "Friday morning",
            "Next Wednesday",
        ]
        answer = "Thursday at five o'clock"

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
    part_num = ((i - 1) % 3) + 1
    if part_num == 1:
        lvl = "B1" if i % 2 == 1 else "B2"
        prompt = (
            "<b>Part 1 (Formal / Semi-formal Email):</b> Write an email to a course director explaining that a scheduled "
            "exam date clashes with an official commitment. Politely request an alternative arrangement and propose two solutions."
        )
        min_w = 130
        tip = "Use polite formal register (Dear ..., I am writing to inquire..., Would it be possible...), state the conflict clearly, and offer solutions."
    elif part_num == 2:
        lvl = "B2"
        prompt = (
            "<b>Part 2 (CEFR Opinion / Argumentative Essay):</b> Some people argue that universities should prioritize "
            "practical job skills over broad theoretical knowledge, while others believe strong fundamentals are essential "
            "for long-term adaptability. Discuss both views and give your own well-reasoned opinion."
        )
        min_w = 180
        tip = "Write 4 clear paragraphs (Introduction, View 1 & counter-point, View 2 & your stance, Conclusion) with cohesive devices."
    else:
        lvl = "C1" if i % 2 == 1 else "C2"
        prompt = (
            "<b>Part 2 Extended (C1/C2 Critical Essay):</b> Evaluate the claim that rapid reliance on AI summaries "
            "weakens independent critical judgment in higher education. Discuss trade-offs, nuance, and institutional policy."
        )
        min_w = 240
        tip = "Maintain precise academic register, hedge claims appropriately, and weigh counterarguments substantively."

    return {
        "id": f"writing_{i}",
        "type": "writing",
        "level": lvl,
        "prompt": prompt,
        "min_words": min_w,
        "tip": tip,
    }


def make_speaking_item(i: int) -> dict:
    part_num = ((i - 1) % 4) + 1
    if part_num == 1:
        lvl = "B1"
        prompt = (
            "<b>Part 1 (Personal & Analytical Questions):</b> How do you manage your time when preparing for an "
            "important exam or deadline, and what study strategy has proven most effective for you?"
        )
        sec = 60
    elif part_num == 2:
        lvl = "B2"
        prompt = (
            "<b>Part 2 (Describe & Interpret a Complex Scene):</b> Imagine a busy urban transit hub during rush hour "
            "alongside a quiet university reading room. Describe the contrasts in pace, behavior, and atmosphere, "
            "and explain what each environment demands from people."
        )
        sec = 75
    elif part_num == 3:
        lvl = "B2"
        prompt = (
            "<b>Part 3 (Critical Comparison & Discussion):</b> Compare relying on digital tools for language learning "
            "with practicing structured conversation and reading authentic texts. Evaluate the strengths and "
            "limitations of each approach for reaching higher proficiency."
        )
        sec = 90
    else:
        lvl = "C1" if i % 2 == 1 else "C2"
        prompt = (
            "<b>Part 3 Advanced (C1/C2 Nuanced Synthesis):</b> When empirical evidence points in one direction while "
            "public sentiment favors another, how should decision-makers balance transparency, caution, and responsiveness?"
        )
        sec = 105

    return {
        "id": f"speaking_{i}",
        "type": "speaking",
        "level": lvl,
        "prompt": prompt,
        "seconds": sec,
    }


def build_all():
    all_items = []

    for i in range(1, 201):
        base = QUIZ_BASE[(i - 1) % len(QUIZ_BASE)]
        lvl, q_text, opts, ans = base
        variant = (i - 1) // len(QUIZ_BASE) + 1
        all_items.append({
            "id": f"quiz_{i}",
            "type": "quiz",
            "level": lvl,
            "question": f"[#{i}] {q_text}" if variant > 1 else q_text,
            "options": list(opts),
            "answer": ans,
        })

    for i in range(1, 201):
        all_items.append(make_reading_item(i))

    for i in range(1, 201):
        all_items.append(make_listening_item(i))

    for i in range(1, 201):
        all_items.append(make_writing_item(i))

    for i in range(1, 201):
        all_items.append(make_speaking_item(i))

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build_all()
