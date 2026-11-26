"""Unique IELTS listening paper: peat-bog short answers, unique map, flowchart, lecture summary."""

from __future__ import annotations

PEAT_S1 = """
Narrator: You will hear a cutter and a clerk answering short questions about a peat-bog week. Look at questions 1 to 10. You now have some time to look at the questions.

Clerk: West Bog hold desk, this is Idris. These are short answers, not a boxed form and not a notes sheet. If you rang for the souvenir-peat photograph queue, hang up. That rail is a gift-shop wreath, not a bog week. I will not copy a cafe tag onto this list.

Cutter: I need a Monday peat week, not a cafe wreath. I'll spell my name first. It's Eilidh — E-I-L-I-D-H. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Eilidh, thank you. Which bog should I write? People keep asking me to put souvenir peat on the first line.

Cutter: West Bog, not the souvenir peat by the cafe. The cafe wreath is where the tourist display sits. Do not copy that display. I am cutting a dawn load, not posing for a lantern show.

Clerk: West Bog. And the kit? I have a postcard rack if you only want a photograph.

Cutter: The kit code is PB-5. Bring the peat iron, not a souvenir postcard. The next cut is Monday at ten forty-five, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Ten forty-five is when the bank still holds.

Clerk: Monday ten forty-five. What colour is the marker? A red flag went out with the yacht club last week.

Cutter: Mark the sled with a tawny flag. A red flag is a yacht trap. If a bank is jammed, call extension six three eight. The fee is twenty-nine pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a bog card.

Clerk: Six three eight, twenty-nine. Which bank takes the stack? Bank 1 is nearer the cafe.

Cutter: Stack Bank 2, not Bank 1. Bank 1 is last year's lamp store. Do not write souvenir peat for the first stage. Souvenir peat is how the visitor centre photographs a bog. A bog that photographs well can still sit wet.

Clerk: Bank 2. Where does the log book stay? Some crews leave it on the cafe rail.

Cutter: The log book stays at Hatch 9, not in the cafe. The mobile for the next card is zero seven seven zero zero, six three eight, six three eight. Read those answers back before you leave the bog. If a bank jams after two hours, log it at Hatch 9 the same night.

Clerk: Hatch 9. I'll see you Monday, Eilidh. Bring the iron, not a cafe leaflet. I will keep the list open until ten forty-five.
""".strip()

PEAT_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_peat_s1",
        "transcript": PEAT_S1,
    }
]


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


PEAT_SHORT_QUESTIONS = [
    {**_short("Lead cutter", "Eilidh", ["eilidh"], 1, ["short_answer", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_short("Bog", "West Bog", ["west bog"], 2, ["short_answer", "section1"]), "number": 2, "audio_order": 1},
    {**_short("Kit code", "PB-5", ["pb-5", "PB5"], 1, ["short_answer", "section1"]), "number": 3, "audio_order": 1},
    {**_short("Next cut day", "Monday", ["monday", "Mon"], 1, ["short_answer", "section1"]), "number": 4, "audio_order": 1},
    {**_short("Arrive at", "10:45", ["10.45", "ten forty-five", "10:45"], 2, ["short_answer", "section1"]), "number": 5, "audio_order": 1},
    {**_short("Marker colour", "tawny", ["tawny flag"], 1, ["short_answer", "section1"]), "number": 6, "audio_order": 1},
    {**_short("Jammed bank: extension", "638", ["six three eight"], 1, ["short_answer", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_short("Fee if paid today, in pounds", "29", ["twenty-nine", "29 pounds"], 1, ["short_answer", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_short("Stack", "Bank 2", ["bank 2"], 2, ["short_answer", "section1"]), "number": 9, "audio_order": 1},
    {**_short("Mobile for the next card", "07700638638", ["07700 638638", "07700 638 638"], 3, ["short_answer", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


PEAT_S2 = """
Narrator: You will hear a bog lead describing the West Bog yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-peat rail. I'm Idris, West Bog yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop wreath onto this plan, the next cutter will lose an iron.

You come in from the south, off the turf sled. Immediately on your left, labelled A, is the peat bank. Collect kit PB-5 there. Do not bring a gift-shop wreath; it fools the next count. The bank is where the Monday cut starts, not where the cafe photographs a bog. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how an iron goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the cutting face, labelled C. It is a cutting floor, not a picnic deck. Children must not climb the cutting face. A climbed face is a silent night. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the drying loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a wreath on the hut bench. A wreath on that bench is how a wet log is lost.

On the east corner, labelled F, is the turf sled. Do not take drinks onto that sled. A mug on a sled is how peat stains a vest. If you need water, drink at the hut, not on the sled. On the west fence, labelled G, is the wind pump. Spare irons stay there, not against the face. A wreath on the face knocks the first cut.

Students should not write souvenir peat for the peat bank. Today's inspection starts at ten forty-five. Children must not climb the cutting face. The drying loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

PEAT_MAP = {
    "id": "peat-bog-yard",
    "title": "West Bog yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Peat bank"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Cutting face"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Drying loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Turf sled"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Wind pump"},
    ],
}

PEAT_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_peat_s2",
        "transcript": PEAT_S2,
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
            "map": PEAT_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in PEAT_MAP["places"]],
            "unique": True,
        },
    }


PEAT_MAP_QUESTIONS = [
    {**_map("Collect kit PB-5 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Cutting floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this sled", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare irons stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "10:45", ["10.45", "ten forty-five"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Cutting face", "C Watch hut", "D Wind pump"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The drying loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


PEAT_S3 = """
Narrator: You will hear a lecture on how a night peat-bog takes a turf from the bank to the hatch. Look at the flow-chart and questions 1 to 10.

Lecturer: A peat path is a fitted sequence, not souvenir peat left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A bog that photographs well can still sit wet. West Bog is a working bank, not a wreath shop. If you copy a cafe leaflet into this chart I will send it back.

First the cutter cuts a turf. Do not write souvenir peat. A wreath on that bank is how tourist boards photograph West Bog. Then the team stacks sods. That stack should sit in Bank 2. If you skip the stack the turf snaps on the next thaw. A skipped stack looks tidy in a brochure because the camera never waits for the dry.

Next the dry takes the load. After that they stack Hatch 9. Finally they close the bog gate. Collect the card from Hatch 9. If the turf is missing, the bog will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Monday. Weather is the story tourist boards like. The failure is usually a jammed bank and no named officer on Monday.

Students should not write souvenir peat for the first stage. A useful inspection lasts nineteen days, not a Sunday photograph. A bog left to a Sunday lantern show had more jammed banks than form PB-5. Form PB-5 names the turf, the dry, and the hatch. A lantern show names a queue. If a bank jams after two hours, log it at Hatch 9 the same night. A website scan after 20:00 is not a log.

Please read chapter fifteen. Chapter fourteen is last term's brick-clamp paper. Next week we compare this path to a jammed bank on West Bog that sat wet after Monday. Leave the souvenir wreath on the cafe rail and write the stages before you walk to Bank 2. A cutter who arrives at ten forty-five still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed bank.
""".strip()

PEAT_FLOW = {
    "id": "peat-bog-path",
    "title": "How a night peat-bog takes a turf from the bank to Hatch 9",
    "steps": [
        {"id": "s1", "label": "Cut a turf", "blank": True},
        {"id": "s2", "label": "Stack sods", "blank": True},
        {"id": "s3", "label": "Dry the load", "blank": True},
        {"id": "s4", "label": "Stack Hatch 9", "blank": True},
        {"id": "s5", "label": "Close the bog gate", "blank": True},
        {"id": "s6", "label": "Log at Hatch 9", "blank": False},
    ],
}

PEAT_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_peat_s3",
        "transcript": PEAT_S3,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = PEAT_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


PEAT_FLOW_QUESTIONS = [
    {**_flow(_comp("First, cutters cut a ______.", "turf", ["a turf"], ["flowchart_completion", "section3"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they stack ______.", "sods", ["the sods"], ["flowchart_completion", "section3"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "dry", ["the dry"], ["flowchart_completion", "section3"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 9", ["hatch 9"], ["flowchart_completion", "section3"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "bog gate", ["the bog gate", "gate"], 2, ["flowchart_completion", "section3"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Hatch 9", ["hatch 9"], 2, ["flowchart_completion", "section3"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the turf is missing, the bog will not ______.", "keep", ["not keep"], ["flowchart_completion", "section3"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Cut a turf", "B Souvenir peat", "C Stack sods", "D Dry the load"], "B", ["flowchart_completion", "section3"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "19", ["nineteen", "nineteen days"], 1, ["flowchart_completion", "section3", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter fifteen", "C Chapter fourteen", "D Form PB-5 only"], "B", ["flowchart_completion", "section3"])), "number": 10, "audio_order": 1},
]


PEAT_S4 = """
Narrator: You will hear a lecture on how a night peat-bog keeps an iron. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night peat-bog is a fitted store, not souvenir peat left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from West Bog. The first fitting at the bank is the peat iron. Do not write souvenir peat. A wreath on that bank is how tourist boards photograph the house. Immediately after the bank the team packs sods. That pack is how a dry keeps until Bank 2. Surplus sods leave through the overflow crate only after the card is stamped. The crate is not a picnic box.

A turf sled carries the load. Cities that omit the sled on west bogs discover a wet week after the first clear morning. Bank 2 takes the stack. The last fitting is Hatch 9. A website scan after five hundred is not a card. Form PB-5 is stamped at Hatch 9.

A house that stays unread after two hours has failed the peat contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed bank and no named officer on Monday. The useful inspection is nineteen days, not a Sunday photograph. A house left to a Sunday open day had more jammed banks than form PB-5.

Students should not write souvenir peat for the first fitting. A cafe-rail count at noon misses the afternoon cut, then the mill budget is cut. Extension six three eight helps only if someone answers the same day.

Please read chapter fifteen. Chapter fourteen is last term's brick-clamp paper. Next week we compare this bog to a jammed bank on West Bog after Monday. Leave the souvenir wreath on Hatch 1. A cutter who arrives at ten forty-five still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed bank. Weather is the story tourist boards like. The failure is usually a jammed bank and no named officer on Monday. A house that photographs well can still sit wet. West Bog is a working bank, not a wreath shop. If you copy a cafe leaflet into this summary I will send it back.
""".strip()

PEAT_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_peat_s4",
        "transcript": PEAT_S4,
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


PEAT_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the bank is the ______.", "peat iron", ["the peat iron", "iron"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the bank the team packs ______.", "sods", ["the sods"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "turf sled", ["the turf sled", "sled"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Bank 2", ["bank 2"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form PB-5 is stamped at ______.", "Hatch 9", ["hatch 9"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "peat contract", ["the peat contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "19", ["nineteen", "nineteen days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Peat iron", "B Souvenir peat", "C Sods", "D Turf sled"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed bank: call extension", "638", ["six three eight"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter fifteen", "C Chapter fourteen", "D Form PB-5 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


PEAT_AUDIO = [
    {**PEAT_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**PEAT_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**PEAT_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**PEAT_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

PEAT_QUESTIONS = [
    *_renumber(PEAT_SHORT_QUESTIONS, 1, 1),
    *_renumber(PEAT_MAP_QUESTIONS, 11, 2),
    *_renumber(PEAT_FLOW_QUESTIONS, 21, 3),
    *_renumber(PEAT_SUMMARY_QUESTIONS, 31, 4),
]
