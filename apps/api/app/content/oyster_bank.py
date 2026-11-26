"""Unique IELTS listening paper: oyster-bed form, packing flow, unique matching, lecture MCQs."""

from __future__ import annotations

OYSTER_S1 = """
Narrator: You will hear a fisher booking an oyster-bed week. First you have some time to look at questions 1 to 10.

Clerk: South Bed hold desk, Sian speaking. If you rang for the souvenir-oyster photograph queue, hang up. That queue is a gift-shop shell, not a bed week.

Fisher: I need a Friday oyster week, not a cafe shell. My surname is Okonkwo — O-K-O-N-K-W-O.

Clerk: Okonkwo. Write that spelling, not the visitor tag on the gift-shop door. Book the week on form OB-5. A website scan after twenty-one hundred is not enough.

Fisher: OB-5. Which bed still has a wet-cut shelf a night fisher can use?

Clerk: South Bed, not the souvenir oyster by the cafe. Weekend weeks are a tourist photograph. Arrive at seven fifteen, not the Sunday lantern show at ten.

Fisher: Seven fifteen is fine. I finish a harbour rota at six, so I can walk from the quay without a cafe stop.

Clerk: I'll flag the harbour rota. The vest colour is blue. Do not wear a cafe apron on the trestle. A painted vest from the souvenir rail is not blue.

Fisher: Blue. If the trestle is jammed?

Clerk: Call extension three two nine. Do not post a video before you report the spat. The fee is thirty-one pounds if you pay today. A later transfer is not today's fee.

Fisher: Three two nine, thirty-one. Where do I collect the card?

Clerk: Crate 6, not Crate 1. Crate 1 is last year's lamp store. The mobile for the next card is zero seven seven zero zero, three two nine, three one six. See you Friday, and bring the form, not a cafe leaflet.

Fisher: Crate 6. I'll keep the vest visible.
""".strip()

OYSTER_FORM = {"id": "oyster-bed-booking", "title": "Oyster-bed booking form"}

OYSTER_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_oyster_s1",
        "transcript": OYSTER_S1,
    }
]


def _form(stem: str, answer: str, variants: list[str], field: str, limit: int = 3, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "note_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["note_completion", "section1", "form"],
        "options": {"form": {**OYSTER_FORM, "field": field}},
    }


OYSTER_FORM_QUESTIONS = [
    {**_form("Surname", "Okonkwo", ["okonkwo"], "Surname", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_form("Form", "OB-5", ["ob-5", "OB5", "form OB-5"], "Form", 1), "number": 2, "audio_order": 1},
    {**_form("Station", "South Bed", ["south bed"], "Station", 2), "number": 3, "audio_order": 1},
    {**_form("Week day", "Friday", ["friday", "Fri"], "Day", 1), "number": 4, "audio_order": 1},
    {**_form("Arrive at", "7:15", ["7.15", "seven fifteen", "07:15"], "Time", 2), "number": 5, "audio_order": 1},
    {**_form("Vest colour", "blue", ["Blue"], "Vest", 1), "number": 6, "audio_order": 1},
    {**_form("Jammed trestle: extension", "329", ["three two nine"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_form("Fee if paid today, in pounds", "31", ["thirty-one", "31 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_form("Collect the card from", "Crate 6", ["crate 6", "6"], "Crate", 2), "number": 9, "audio_order": 1},
    {**_form("Mobile for the next card", "07700329316", ["07700 329316", "07700 329 316"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


OYSTER_S2 = """
Narrator: You will hear a lecture on how a night oyster-bed takes spat from the trestle to the crate. Look at the flow-chart and questions 1 to 10.

Lecturer: An oyster-bed path is a fitted sequence, not souvenir oyster left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go.

First the fisher seeds spat. Do not write souvenir oyster. A shell on that bed is how tourist boards photograph South Bed. Then the team packs a mesh bag. That bag is how spat keep until the trestle. If you skip the bag the spat wash off on the next tide.

Next the trestle takes the load. Cities that omit the trestle on west beds discover a wet week after the first clear morning. After that the team rinses the catch. Crate 1 is last year's lamp store. Finally they stack Crate 6. A website scan is not a crate.

Students should not write souvenir oyster for the first stage. If the spat is missing, the bed will not keep. Collect the card from Window 8, not Window 1. The useful inspection is twenty-one days, not a Sunday photograph. A souvenir-oyster count at noon misses the dawn seed, then the mill budget is cut.

Please read chapter five. Chapter nine is last term's rope-walk paper. Next week we compare this path to a jammed trestle on South Bed that sat wet after Friday. Leave the souvenir shell on the cafe rail.
""".strip()

OYSTER_FLOW = {
    "id": "oyster-bed-path",
    "title": "How a night oyster-bed takes spat from the trestle to the crate",
    "steps": [
        {"id": "s1", "label": "Seed spat", "blank": True},
        {"id": "s2", "label": "Pack a mesh bag", "blank": True},
        {"id": "s3", "label": "Load the trestle", "blank": True},
        {"id": "s4", "label": "Rinse the catch", "blank": True},
        {"id": "s5", "label": "Stack Crate 6", "blank": True},
        {"id": "s6", "label": "Log at Window 8", "blank": False},
    ],
}

OYSTER_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_oyster_s2",
        "transcript": OYSTER_S2,
    }
]


def _comp(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["completion"],
        "word_limit": 3,
    }


def _short(stem: str, answer: str, variants: list[str], limit: int, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "short_answer",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["short_answer"],
    }


def _mcq(stem: str, choices: list[str], answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "mcq",
        "stem": stem,
        "options": {"choices": choices},
        "canonical": answer,
        "variants": [answer.lower()],
        "skill_tags": tags or ["mcq"],
    }


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = OYSTER_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


OYSTER_FLOW_QUESTIONS = [
    {**_flow(_comp("First, fishers seed ______.", "spat", ["the spat"], ["flowchart_completion", "section2"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they pack a ______.", "mesh bag", ["the mesh bag", "bag"], ["flowchart_completion", "section2"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "trestle", ["the trestle"], ["flowchart_completion", "section2"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they ______ the catch.", "rinse", ["rinse the catch"], ["flowchart_completion", "section2"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they stack", "Crate 6", ["crate 6"], 2, ["flowchart_completion", "section2"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Window 8", ["window 8"], 2, ["flowchart_completion", "section2"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the spat is missing, the bed will not ______.", "keep", ["not keep"], ["flowchart_completion", "section2"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Seed spat", "B Souvenir oyster", "C Pack a mesh bag", "D Load the trestle"], "B", ["flowchart_completion", "section2"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "21", ["twenty-one", "twenty-one days"], 1, ["flowchart_completion", "section2", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter five", "C Chapter nine", "D Form OB-5 only"], "B", ["flowchart_completion", "section2"])), "number": 10, "audio_order": 1},
]


OYSTER_S3 = """
Narrator: You will hear a crew lead matching oyster-bed jobs. Look at questions 1 to 10. You may use each letter only once.

Guide: Look at the list of people. Each letter is used once. I will walk the bed so you can match the jobs, and I will name the traps.

A is the bed team. That is who seeds spat. Do not write souvenir oyster. A shell on that rail is a tourist photograph, not a seed.

B is the trestle team. They rinse the catch, not in the canteen sink. A sink rinse stains the lunch tray and fails the twenty-one-day contract.

C is the hut cook. Food stays there. Coats stay with you. A bag on a canteen bench is removed.

D is the tutor. I write the method. I will not swap that page. Souvenir oyster is not a method section.

E is the named officer. Form OB-5 is logged there. Desk C is not the officer. Desk C is for lost cards this month.

F is the gift-shop clerk. Souvenir oyster tags leave there. A website scan after twenty-one hundred is not a tag.

G is the Saturday photographer. That person must not film a video before the spat is reported. A climbed trestle is a silent night.

Students should not write souvenir oyster for the bed team. Call extension three two nine if a trestle is jammed. A named officer on Friday is the inspection, not a Sunday photograph.

Which TWO people may work after 21:00? The bed team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count.

Which TWO things stay at the rope? Mesh bags and spare spat. Coats stay with you. Souvenir oyster on the first stage is a trap. Read those letters back before you leave.
""".strip()

OYSTER_ROLES = [
    "A Bed team",
    "B Trestle team",
    "C Hut cook",
    "D Tutor",
    "E Named officer",
    "F Gift-shop clerk",
    "G Saturday photographer",
]

OYSTER_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_oyster_s3",
        "transcript": OYSTER_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": OYSTER_ROLES, "unique": True},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_features", "section3"],
    }


def _mcq_multi(stem: str, choices: list[str], answers: list[str], tags: list[str] | None = None) -> dict:
    letters = [item.strip().upper()[:1] for item in answers]
    return {
        "qtype": "mcq_multi",
        "stem": stem,
        "options": {"choices": choices, "select": 2},
        "canonical": ",".join(sorted(letters)),
        "variants": [",".join(letters), " ".join(sorted(letters))],
        "marks": 2,
        "skill_tags": tags or ["mcq_multi"],
    }


OYSTER_MATCH_QUESTIONS = [
    {**_match("Who seeds spat?", "A"), "number": 1, "audio_order": 1},
    {**_match("Who rinses the catch?", "B"), "number": 2, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 3, "audio_order": 1},
    {**_match("Who writes the method?", "D"), "number": 4, "audio_order": 1},
    {**_match("Who logs form OB-5?", "E"), "number": 5, "audio_order": 1},
    {**_match("Who issues souvenir oyster tags?", "F"), "number": 6, "audio_order": 1},
    {**_match("Who must not film a video before the spat is reported?", "G"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 21:00?",
        ["A Bed team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Mesh bags", "B Spare spat", "C Souvenir oyster", "D Coats", "E Form OB-5"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the trestle is jammed, call extension", "329", ["three two nine"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


OYSTER_S4 = """
Narrator: You will hear a lecture on night oyster-beds. Look at questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night oyster-bed is a fitted store, not souvenir oyster left on a cafe rail. I will ask you to choose from the options as I go, and I will name the traps.

The first useful object on the yard is form OB-5. Houses that received only a decorative shell looked tidy for a brochure week and then sat wet. South Bed still has a wet-cut shelf if you arrive at seven fifteen. Walkers who arrive for the Sunday lantern show find a photograph queue and a jammed trestle.

A review of 13 mid-size beds found that nights sold as open heritage were the nights when souvenir oyster stood by a jammed trestle. The brochure photograph was taken at ten. The jammed trestle had been logged at seven fifteen and then ignored because the visitor book looked full.

Students should not write souvenir oyster for the first fitting. A bed that stays unread after two hours has failed the oyster contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed trestle and no named officer on Friday.

The useful inspection is twenty-one days, not a Sunday photograph. Extension three two nine helps only if someone answers the same day. Please read chapter five. Chapter seven is last term's rope-walk paper. Next week we compare this bed to a jammed trestle on South Bed after Friday. Leave the souvenir shell on Window 1.
""".strip()

OYSTER_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_oyster_s4",
        "transcript": OYSTER_S4,
    }
]


OYSTER_MCQ_QUESTIONS = [
    {**_mcq("The first useful object on the yard is:", ["A Form OB-5", "B A souvenir oyster", "C A cafe leaflet", "D Chapter seven"], "A", ["mcq", "section4"]), "number": 1, "audio_order": 1},
    {**_mcq("A decorative shell left the bed:", ["A Tidy then wet", "B Dry through winter", "C Funded for 21 days", "D Logged at Window 8"], "A", ["mcq", "section4"]), "number": 2, "audio_order": 1},
    {**_mcq("Arrive at South Bed at:", ["A Ten o’clock", "B 7:15", "C Dawn photographs", "D The Sunday show"], "B", ["mcq", "section4"]), "number": 3, "audio_order": 1},
    {**_mcq("The Sunday lantern show leaves a fisher with:", ["A A wet-cut shelf", "B A jammed trestle", "C Form OB-5", "D Window 8"], "B", ["mcq", "section4"]), "number": 4, "audio_order": 1},
    {**_mcq("How many mid-size beds were reviewed?", ["A 12", "B 13", "C 15", "D 21"], "B", ["mcq", "section4"]), "number": 5, "audio_order": 1},
    {**_mcq("Open-heritage nights left souvenir oyster by:", ["A A named officer", "B A jammed trestle", "C Window 8", "D Crate 6"], "B", ["mcq", "section4"]), "number": 6, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Mesh bag", "B Souvenir oyster", "C Trestle", "D Spat"], "B", ["mcq", "section4"]), "number": 7, "audio_order": 1},
    {**_mcq("A bed closed after two hours has failed the:", ["A Planting list", "B Oyster contract", "C Visitor mural", "D Cafe queue"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Useful inspection, in days", "21", ["twenty-one", "twenty-one days"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter five", "C Chapter seven", "D Form OB-5 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


OYSTER_AUDIO = [
    {**OYSTER_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**OYSTER_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**OYSTER_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**OYSTER_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

OYSTER_QUESTIONS = [
    *_renumber(OYSTER_FORM_QUESTIONS, 1, 1),
    *_renumber(OYSTER_FLOW_QUESTIONS, 11, 2),
    *_renumber(OYSTER_MATCH_QUESTIONS, 21, 3),
    *_renumber(OYSTER_MCQ_QUESTIONS, 31, 4),
]
