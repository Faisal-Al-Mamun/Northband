"""Unique IELTS listening paper: pilchard-palace form, unique map, flowchart, lecture summary."""

from __future__ import annotations

PILCHARD_S1 = """
Narrator: You will hear a curer and a clerk completing a pilchard-palace booking form. Look at questions 1 to 10 and the form. You now have some time to look at the questions.

Clerk: South Palace hold desk, this is Idris. This is a boxed booking form, not a notes sheet. If you rang for the souvenir-pilchard photograph queue, hang up. That rail is a gift-shop tin, not a palace week. I will not copy a cafe tag onto this form.

Curer: I need a Tuesday palace week, not a cafe tin. I'll spell my name first. It's Nerys — N-E-R-Y-S. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Nerys, thank you. Which palace should I write? People keep asking me to put souvenir pilchard on the first line.

Curer: South Palace, not the souvenir pilchard by the cafe. The cafe tin is where the tourist display sits. Do not copy that display. I am pressing a dawn load, not posing for a lantern show.

Clerk: South Palace. And the kit? I have a postcard rack if you only want a photograph.

Curer: Book it on form PP-9. Bring the pilchard press, not a souvenir postcard. The next press is Tuesday at eight fifty-five, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Eight fifty-five is when the bulkhead still holds.

Clerk: Tuesday eight fifty-five. What colour is the marker? A red flag went out with the yacht club last week.

Curer: Mark the sled with a crimson flag. A red flag is a yacht trap. If a bulkhead is jammed, call extension eight six two. The fee is forty-one pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a palace card.

Clerk: Eight six two, forty-one. Which cell takes the stack? Cell 1 is nearer the cafe.

Curer: Stack Cell 7, not Cell 1. Cell 1 is last year's lamp store. Do not write souvenir pilchard for the first stage. Souvenir pilchard is how the visitor centre photographs a palace. A palace that photographs well can still sit wet.

Clerk: Cell 7. Where does the log book stay? Some crews leave it on the cafe rail.

Curer: The log book stays at Bulkhead 8, not in the cafe. The mobile for the next card is zero seven seven zero zero, eight six two, eight six two. Read that form back before you leave the quay. If a bulkhead jams after two hours, log it at Bulkhead 8 the same night.

Clerk: Bulkhead 8. I'll see you Tuesday, Nerys. Bring the press, not a cafe leaflet. I will keep the form open until eight fifty-five.
""".strip()

PILCHARD_FORM = {"id": "pilchard-palace-booking", "title": "Pilchard-palace booking form"}

PILCHARD_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_pilchard_s1",
        "transcript": PILCHARD_S1,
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
        "options": {"form": {**PILCHARD_FORM, "field": field}},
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


PILCHARD_FORM_QUESTIONS = [
    {**_form("Surname", "Nerys", ["nerys"], "Surname", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_form("Form", "PP-9", ["pp-9", "PP9", "form PP-9"], "Form", 1), "number": 2, "audio_order": 1},
    {**_form("Palace", "South Palace", ["south palace"], "Palace", 2), "number": 3, "audio_order": 1},
    {**_form("Week day", "Tuesday", ["tuesday", "Tue"], "Day", 1), "number": 4, "audio_order": 1},
    {**_form("Arrive at", "8:55", ["8.55", "eight fifty-five", "08:55"], "Time", 2), "number": 5, "audio_order": 1},
    {**_form("Marker colour", "crimson", ["crimson flag"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_form("Jammed bulkhead: extension", "862", ["eight six two"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_form("Fee if paid today, in pounds", "41", ["forty-one", "41 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_form("Stack", "Cell 7", ["cell 7"], "Cell", 2), "number": 9, "audio_order": 1},
    {**_form("Mobile for the next card", "07700862862", ["07700 862862", "07700 862 862"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


PILCHARD_S2 = """
Narrator: You will hear a palace lead describing the South Palace yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-pilchard rail. I'm Idris, South Palace yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop tin onto this plan, the next curer will lose a press.

You come in from the south, off the pilchard sled. Immediately on your left, labelled A, is the press court. Collect kit PP-9 there. Do not bring a gift-shop tin; it fools the next count. The court is where the Tuesday press starts, not where the cafe photographs a palace. Just inside the fence, at B, is the tally board. Wait there if you get separated. A bag hung on the board is how a press goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the press floor, labelled C. It is a packing floor, not a picnic deck. Children must not climb the press floor. A climbed floor is a silent night. If a child is already on the rim, stop the talk and call the porch. Do not finish the selfie first.

Halfway up the yard, labelled D, is the salt loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the tally board; do not lean on the loft door. At the north end, labelled E, is the lookout porch. The log book stays there. Do not leave a tin on the porch bench. A tin on that bench is how a wet log is lost.

On the east corner, labelled F, is the pilchard sled. Do not take drinks onto that sled. A mug on a sled is how oil stains a vest. If you need water, drink at the porch, not on the sled. On the west fence, labelled G, is the salt mill. Spare presses stay there, not against the bulkhead. A tin on the bulkhead knocks the first press.

Students should not write souvenir pilchard for the press court. Today's inspection starts at eight fifty-five. Children must not climb the press floor. The salt loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

PILCHARD_MAP = {
    "id": "pilchard-palace-yard",
    "title": "South Palace yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Press court"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Tally board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Press floor"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Salt loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Lookout porch"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Pilchard sled"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Salt mill"},
    ],
}

PILCHARD_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_pilchard_s2",
        "transcript": PILCHARD_S2,
    }
]


def _map(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "diagram_label",
        "stem": stem,
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["diagram_label", "section2", "map"],
        "options": {
            "map": PILCHARD_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in PILCHARD_MAP["places"]],
            "unique": True,
        },
    }


PILCHARD_MAP_QUESTIONS = [
    {**_map("Collect kit PP-9 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Packing floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this sled", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare presses stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "8:55", ["8.55", "eight fifty-five"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Tally board", "B Press floor", "C Lookout porch", "D Salt mill"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The salt loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


PILCHARD_S3 = """
Narrator: You will hear a lecture on how a night pilchard-palace takes a fish from the court to the bulkhead. Look at the flow-chart and questions 1 to 10.

Lecturer: A pilchard path is a fitted sequence, not souvenir pilchard left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A palace that photographs well can still sit wet. South Palace is a working cell, not a tin shop. If you copy a cafe leaflet into this chart I will send it back.

First the curer stacks fish. Do not write souvenir pilchard. A tin on that bulkhead is how tourist boards photograph South Palace. Then the team salts layers. That salt should sit in Cell 7. If you skip the salt the fish spoils on the next thaw. A skipped salt looks tidy in a brochure because the camera never waits for the press.

Next the press takes the load. After that they stack Bulkhead 8. Finally they close the palace gate. Collect the card from Bulkhead 8. If the fish is missing, the palace will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Tuesday. Weather is the story tourist boards like. The failure is usually a jammed bulkhead and no named officer on Tuesday.

Students should not write souvenir pilchard for the first stage. A useful inspection lasts eighteen days, not a Sunday photograph. A palace left to a Sunday lantern show had more jammed bulkheads than form PP-9. Form PP-9 names the fish, the salt, and the bulkhead. A lantern show names a queue. If a bulkhead jams after two hours, log it at Bulkhead 8 the same night. A website scan after 20:00 is not a log.

Please read chapter seventeen. Chapter sixteen is last term's charcoal-hearth paper. Next week we compare this path to a jammed bulkhead on South Palace that sat wet after Tuesday. Leave the souvenir tin on the cafe rail and write the stages before you walk to Cell 7. A curer who arrives at eight fifty-five still has a dry shelf. A curer who arrives for the Sunday lantern show finds a photograph queue and a jammed bulkhead.
""".strip()

PILCHARD_FLOW = {
    "id": "pilchard-palace-path",
    "title": "How a night pilchard-palace takes a fish from the court to Bulkhead 8",
    "steps": [
        {"id": "s1", "label": "Stack fish", "blank": True},
        {"id": "s2", "label": "Salt the layers", "blank": True},
        {"id": "s3", "label": "Press the load", "blank": True},
        {"id": "s4", "label": "Stack Bulkhead 8", "blank": True},
        {"id": "s5", "label": "Close the palace gate", "blank": True},
        {"id": "s6", "label": "Log at Bulkhead 8", "blank": False},
    ],
}

PILCHARD_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_pilchard_s3",
        "transcript": PILCHARD_S3,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = PILCHARD_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


PILCHARD_FLOW_QUESTIONS = [
    {**_flow(_comp("First, curers stack ______.", "fish", ["the fish"], ["flowchart_completion", "section3"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they salt ______.", "layers", ["the layers", "salt"], ["flowchart_completion", "section3"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "press", ["the press"], ["flowchart_completion", "section3"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Bulkhead 8", ["bulkhead 8"], ["flowchart_completion", "section3"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "palace gate", ["the palace gate", "gate"], 2, ["flowchart_completion", "section3"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Bulkhead 8", ["bulkhead 8"], 2, ["flowchart_completion", "section3"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the fish is missing, the palace will not ______.", "keep", ["not keep"], ["flowchart_completion", "section3"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Stack fish", "B Souvenir pilchard", "C Salt layers", "D Press the load"], "B", ["flowchart_completion", "section3"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "18", ["eighteen", "eighteen days"], 1, ["flowchart_completion", "section3", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter seventeen", "C Chapter sixteen", "D Form PP-9 only"], "B", ["flowchart_completion", "section3"])), "number": 10, "audio_order": 1},
]


PILCHARD_S4 = """
Narrator: You will hear a lecture on how a night pilchard-palace keeps a press. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night pilchard-palace is a fitted store, not souvenir pilchard left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from South Palace. The first fitting at the bulkhead is the pilchard press. Do not write souvenir pilchard. A tin on that bulkhead is how tourist boards photograph the house. Immediately after the bulkhead the team packs salt. That pack is how a press keeps until Cell 7. Surplus salt leaves through the overflow crate only after the card is stamped. The crate is not a picnic box.

A pilchard sled carries the load. Cities that omit the sled on south palaces discover a wet week after the first clear morning. Cell 7 takes the stack. The last fitting is Bulkhead 8. A website scan after five hundred is not a card. Form PP-9 is stamped at Bulkhead 8.

A house that stays unread after two hours has failed the pilchard contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed bulkhead and no named officer on Tuesday. The useful inspection is eighteen days, not a Sunday photograph. A house left to a Sunday open day had more jammed bulkheads than form PP-9.

Students should not write souvenir pilchard for the first fitting. A cafe-rail count at noon misses the afternoon press, then the mill budget is cut. Extension eight six two helps only if someone answers the same day.

Please read chapter seventeen. Chapter sixteen is last term's charcoal-hearth paper. Next week we compare this palace to a jammed bulkhead on South Palace after Tuesday. Leave the souvenir tin on Hatch 2. A curer who arrives at eight fifty-five still has a dry shelf. A curer who arrives for the Sunday lantern show finds a photograph queue and a jammed bulkhead. Weather is the story tourist boards like. The failure is usually a jammed bulkhead and no named officer on Tuesday. A house that photographs well can still sit wet. South Palace is a working cell, not a tin shop. If you copy a cafe leaflet into this summary I will send it back.
""".strip()

PILCHARD_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_pilchard_s4",
        "transcript": PILCHARD_S4,
    }
]


def _summary(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "summary_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["summary_completion"],
        "word_limit": 2,
    }


PILCHARD_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the bulkhead is the ______.", "pilchard press", ["the pilchard press", "press"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the bulkhead the team packs ______.", "salt", ["the salt"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "pilchard sled", ["the pilchard sled", "sled"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Cell 7", ["cell 7"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form PP-9 is stamped at ______.", "Bulkhead 8", ["bulkhead 8"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "pilchard contract", ["the pilchard contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "18", ["eighteen", "eighteen days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Pilchard press", "B Souvenir pilchard", "C Salt", "D Pilchard sled"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed bulkhead: call extension", "862", ["eight six two"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter seventeen", "C Chapter sixteen", "D Form PP-9 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


PILCHARD_AUDIO = [
    {**PILCHARD_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**PILCHARD_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**PILCHARD_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**PILCHARD_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

PILCHARD_QUESTIONS = [
    *_renumber(PILCHARD_FORM_QUESTIONS, 1, 1),
    *_renumber(PILCHARD_MAP_QUESTIONS, 11, 2),
    *_renumber(PILCHARD_FLOW_QUESTIONS, 21, 3),
    *_renumber(PILCHARD_SUMMARY_QUESTIONS, 31, 4),
]
