"""Unique IELTS listening paper: brick-clamp form, flowchart, classification, clamp diagram."""

from __future__ import annotations

CLAMP_S1 = """
Narrator: You will hear a setter and a clerk completing a brick-clamp booking form. Look at questions 1 to 10 and the form. You now have some time to look at the questions.

Clerk: South Clamp hold desk, this is Sian. This is a boxed booking form, not a notes sheet. If you rang for the souvenir-brick photograph queue, hang up. That rail is a gift-shop wreath, not a clamp week. I will not copy a cafe tag onto this form.

Setter: I need a Thursday clamp week, not a cafe wreath. I'll spell my name first. It's Yara — Y-A-R-A. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Yara, thank you. Which clamp should I write? People keep asking me to put souvenir brick on the first line.

Setter: South Clamp, not the souvenir brick by the cafe. The cafe wreath is where the tourist display sits. Do not copy that display. I am setting a dawn load, not posing for a lantern show.

Clerk: South Clamp. And the kit? I have a postcard rack if you only want a photograph.

Setter: Book it on form BC-4. Bring the setting bar, not a souvenir postcard. The next fire is Thursday at eight ten, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Eight ten is when the clamp still holds.

Clerk: Thursday eight ten. What colour is the marker? A red flag went out with the yacht club last week.

Setter: Mark the press with an umber flag. A red flag is a yacht trap. If the bay is jammed, call extension five two seven. The fee is thirty-one pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a clamp card.

Clerk: Five two seven, thirty-one. Which bay takes the stack? Bay 1 is nearer the cafe.

Setter: Stack Bay 3, not Bay 1. Bay 1 is last year's lamp store. Do not write souvenir brick for the first stage. Souvenir brick is how the visitor centre photographs a clamp. A clamp that photographs well can still sit wet.

Clerk: Bay 3. Where does the log book stay? Some crews leave it on the cafe rail.

Setter: The log book stays at Hatch 4, not in the cafe. The mobile for the next card is zero seven seven zero zero, five two seven, five two seven. Read that form back before you leave the garden. If a bay jams after two hours, log it at Hatch 4 the same night.

Clerk: Hatch 4. I'll see you Thursday, Yara. Bring the bar, not a cafe leaflet. I will keep the form open until eight ten.
""".strip()

CLAMP_FORM = {"id": "brick-clamp-booking", "title": "Brick-clamp booking form"}

CLAMP_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_clamp_s1",
        "transcript": CLAMP_S1,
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
        "options": {"form": {**CLAMP_FORM, "field": field}},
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


def _comp(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["completion"],
        "word_limit": 3,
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


CLAMP_FORM_QUESTIONS = [
    {**_form("Surname", "Yara", ["yara"], "Surname", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_form("Form", "BC-4", ["bc-4", "BC4", "form BC-4"], "Form", 1), "number": 2, "audio_order": 1},
    {**_form("Clamp", "South Clamp", ["south clamp"], "Clamp", 2), "number": 3, "audio_order": 1},
    {**_form("Week day", "Thursday", ["thursday", "Thu"], "Day", 1), "number": 4, "audio_order": 1},
    {**_form("Arrive at", "8:10", ["8.10", "eight ten", "08:10"], "Time", 2), "number": 5, "audio_order": 1},
    {**_form("Marker colour", "umber", ["umber flag"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_form("Jammed bay: extension", "527", ["five two seven"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_form("Fee if paid today, in pounds", "31", ["thirty-one", "31 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_form("Stack", "Bay 3", ["bay 3"], "Bay", 2), "number": 9, "audio_order": 1},
    {**_form("Mobile for the next card", "07700527527", ["07700 527527", "07700 527 527"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


CLAMP_S2 = """
Narrator: You will hear a lecture on how a night brick-clamp takes a brick from the yard to the hatch. Look at the flow-chart and questions 1 to 10.

Lecturer: A brick path is a fitted sequence, not souvenir brick left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A clamp that photographs well can still sit wet. South Clamp is a working fire, not a wreath shop. If you copy a cafe leaflet into this chart I will send it back.

First the setter stacks a brick. Do not write souvenir brick. A wreath on that stack is how tourist boards photograph South Clamp. Then the team binds wattle. That bind should sit in Bay 3. If you skip the bind the brick snaps on the next thaw. A skipped bind looks tidy in a brochure because the camera never waits for the fire.

Next the fire takes the load. After that they stack Hatch 4. Finally they close the clamp gate. Collect the card from Hatch 4. If the brick is missing, the clamp will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Thursday. Weather is the story tourist boards like. The failure is usually a jammed bay and no named officer on Thursday.

Students should not write souvenir brick for the first stage. A useful inspection lasts seventeen days, not a Sunday photograph. A clamp left to a Sunday lantern show had more jammed bays than form BC-4. Form BC-4 names the brick, the fire, and the hatch. A lantern show names a queue. If a bay jams after two hours, log it at Hatch 4 the same night. A website scan after 20:00 is not a log.

Please read chapter fourteen. Chapter thirteen is last term's reed-fen paper. Next week we compare this path to a jammed bay on South Clamp that sat wet after Thursday. Leave the souvenir wreath on the cafe rail and write the stages before you walk to Bay 3. A setter who arrives at eight ten still has a dry shelf. A setter who arrives for the Sunday lantern show finds a photograph queue and a jammed bay.
""".strip()

CLAMP_FLOW = {
    "id": "brick-clamp-path",
    "title": "How a night brick-clamp takes a brick from the yard to Hatch 4",
    "steps": [
        {"id": "s1", "label": "Stack a brick", "blank": True},
        {"id": "s2", "label": "Bind wattle", "blank": True},
        {"id": "s3", "label": "Light the fire", "blank": True},
        {"id": "s4", "label": "Stack Hatch 4", "blank": True},
        {"id": "s5", "label": "Close the clamp gate", "blank": True},
        {"id": "s6", "label": "Log at Hatch 4", "blank": False},
    ],
}

CLAMP_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_clamp_s2",
        "transcript": CLAMP_S2,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = CLAMP_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


CLAMP_FLOW_QUESTIONS = [
    {**_flow(_comp("First, setters stack a ______.", "brick", ["a brick"], ["flowchart_completion", "section2"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they bind ______.", "wattle", ["the wattle"], ["flowchart_completion", "section2"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "fire", ["the fire"], ["flowchart_completion", "section2"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 4", ["hatch 4"], ["flowchart_completion", "section2"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "clamp gate", ["the clamp gate", "gate"], 2, ["flowchart_completion", "section2"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Hatch 4", ["hatch 4"], 2, ["flowchart_completion", "section2"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the brick is missing, the clamp will not ______.", "keep", ["not keep"], ["flowchart_completion", "section2"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Stack a brick", "B Souvenir brick", "C Bind wattle", "D Light the fire"], "B", ["flowchart_completion", "section2"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "17", ["seventeen", "seventeen days"], 1, ["flowchart_completion", "section2", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter fourteen", "C Chapter thirteen", "D Form BC-4 only"], "B", ["flowchart_completion", "section2"])), "number": 10, "audio_order": 1},
]


CLAMP_S3 = """
Narrator: You will hear a tutor and two setters classifying jobs on a clamp week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Yara, Tomasz — name the jobs before Thursday. I write the method. I will not swap that page. Souvenir brick is not a method section.

Yara: I'll take the clamp-team list. The clamp team stacks the bricks. Tomasz maps who binds the wattle. I will not swap those jobs. If the clock file is late I still keep the fire with the clamp team.

Tomasz: Yes. The wattle team binds the wattle. I will not swap the wattle. The hut cook stays at the watch hut. The wattle team also logs form BC-4, not a cafe leaflet.

Tutor: Good. I check the word limit. Yara presents first. Do not write souvenir brick for the first stage. The bar is on the chart, not a postcard.

Yara: If the bay is jammed?

Tutor: Call extension five two seven. Form BC-4 stays with the wattle team. The Sunday lantern show is not the inspection. A named officer on Thursday is the inspection.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The clamp team does not film a video before the brick is reported. A souvenir-brick count at noon misses the afternoon fire. If you copy a cafe leaflet into this outline I will send it back. A late clock file is not a reason to send setters to the gift shop.

Yara: Understood. We'll send the outline on Monday. Which TWO people may work after 19:00?

Tutor: The clamp team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. A website scan after 20:00 is not a named officer. If the bay jams after two hours, log it at Hatch 4 the same night, not on a cafe leaflet.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare bars and spare flags. Coats stay with you. Souvenir brick on the first stage is a trap. Form BC-4 stays with the wattle team even if the hut cook is late. Read those names back before you leave, then send the outline on Monday. Next week we compare this rota to a jammed bay on South Clamp after Thursday. Leave the souvenir wreath on Hatch 1.
""".strip()

CLAMP_ROLES = [
    "A Clamp team",
    "B Wattle team",
    "C Hut cook",
    "D Tutor",
]

CLAMP_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_clamp_s3",
        "transcript": CLAMP_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": CLAMP_ROLES, "unique": False},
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


CLAMP_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who stacks the bricks?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who binds the wattle?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form BC-4?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 19:00?",
        ["A Clamp team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare bars", "B Spare flags", "C Souvenir brick", "D Coats", "E Form BC-4"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the bay is jammed, call extension", "527", ["five two seven"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


CLAMP_S4 = """
Narrator: You will hear a lecture on a brick clamp. Look at the diagram and questions 1 to 10.

Lecturer: A brick clamp is a fitted instrument, not souvenir brick left on a cafe rail. I will name the parts from the scove down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a scove. Do not write souvenir brick. A wreath on that scove is how tourist boards photograph South Clamp. Immediately below the scove, the brick leaves through a wattle. That wattle is how we hold the fire across the yard. Beside the wattle sits the wick. Skip the wick and the clamp will not draw after the first wet night.

Clipped to the wick is a breeze. A website scan is not a breeze. Above the breeze, on the same frame, sits the flue. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the spy. At the base, a foot lets the clamp stop after a wet night, not a picnic tap.

Students should not write souvenir brick for the scove. If the wattle is missing, the clamp will not draw. The useful inspection is seventeen days, not a Sunday lantern show. A quay left to an open day had more jammed bays than form BC-4.

Please read chapter fourteen. Chapter thirteen is last term's reed-fen paper. Next week we compare this tool to a jammed wattle on South Clamp that sat silent after Thursday. Leave the cafe leaflet on the hut bench and write the seven labels before you walk to Bay 3. A setter who arrives at eight ten still has a dry shelf. A setter who arrives for the Sunday lantern show finds a photograph queue and a jammed bay.
""".strip()

CLAMP_DIAGRAM = {
    "id": "brick-clamp",
    "title": "Brick clamp (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the scove"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the wattle"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the wick"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the breeze"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

CLAMP_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_clamp_s4",
        "transcript": CLAMP_S4,
    }
]


def _diagram(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "diagram_label",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": 2,
        "skill_tags": tags or ["diagram_label", "section4"],
        "options": {"diagram": CLAMP_DIAGRAM, "unique": False},
    }


CLAMP_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "scove", ["the scove"]), "number": 1, "audio_order": 1},
    {**_diagram("The brick leaves through the", "wattle", ["the wattle"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the wattle", "wick", ["the wick"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the wick", "breeze", ["the breeze"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the breeze", "flue", ["the flue"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "spy", ["the spy"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "foot", ["the foot"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Scove", "B Souvenir brick", "C Wattle", "D Flue"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the wattle is missing, the clamp will not ______.", "draw", ["not draw"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "17", ["seventeen", "seventeen days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


CLAMP_AUDIO = [
    {**CLAMP_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**CLAMP_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**CLAMP_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**CLAMP_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

CLAMP_QUESTIONS = [
    *_renumber(CLAMP_FORM_QUESTIONS, 1, 1),
    *_renumber(CLAMP_FLOW_QUESTIONS, 11, 2),
    *_renumber(CLAMP_CLASS_QUESTIONS, 21, 3),
    *_renumber(CLAMP_DIAGRAM_QUESTIONS, 31, 4),
]
