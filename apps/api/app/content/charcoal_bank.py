"""Unique IELTS listening paper: charcoal-hearth notes, unique map, flowchart, lecture summary."""

from __future__ import annotations

CHARCOAL_S1 = """
Narrator: You will hear a collier and a clerk completing charcoal-hearth field notes. Look at questions 1 to 10 and the notes. You now have some time to look at the questions.

Clerk: East Hearth hold desk, this is Idris. These are field notes, not a boxed booking form. If you rang for the souvenir-charcoal photograph queue, hang up. That rail is a gift-shop chalk, not a hearth week. I will not copy a cafe tag onto this sheet.

Collier: I need a Saturday hearth week, not a cafe chalk. I'll spell my name first. It's Tove — T-O-V-E. Please write that spelling, not the visitor tag on the gift-shop door.

Clerk: Tove, thank you. Which hearth should I write? People keep asking me to put souvenir charcoal on the first line.

Collier: East Hearth, not the souvenir charcoal by the cafe. The cafe chalk is where the tourist display sits. Do not copy that display. I am drawing a dawn charge, not posing for a lantern show.

Clerk: East Hearth. And the kit? I have a postcard rack if you only want a photograph.

Collier: The kit code is CH-8. Bring the charcoal rake, not a souvenir postcard. The next fire is Saturday at eleven thirty, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Eleven thirty is when the ring still holds.

Clerk: Saturday eleven thirty. What colour is the marker? A red flag went out with the yacht club last week.

Collier: Mark the sled with a slate flag. A red flag is a yacht trap. If a ring is jammed, call extension seven four one. The fee is thirty-three pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a hearth card.

Clerk: Seven four one, thirty-three. Which ring takes the charge? Ring 1 is nearer the cafe.

Collier: Stack Ring 5, not Ring 1. Ring 1 is last year's lamp store. Do not write souvenir charcoal for the first stage. Souvenir charcoal is how the visitor centre photographs a hearth. A hearth that photographs well can still sit wet.

Clerk: Ring 5. Where does the log book stay? Some crews leave it on the cafe rail.

Collier: The log book stays at Hatch 1, not in the cafe. The mobile for the next card is zero seven seven zero zero, seven four one, seven four one. Read those notes back before you leave the quay. If a ring jams after two hours, log it at Hatch 1 the same night.

Clerk: Hatch 1. I'll see you Saturday, Tove. Bring the rake, not a cafe leaflet. I will keep the notes open until eleven thirty.
""".strip()

CHARCOAL_NOTES = {"id": "charcoal-hearth-notes", "title": "Charcoal-hearth week — field notes"}

CHARCOAL_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_charcoal_s1",
        "transcript": CHARCOAL_S1,
    }
]


def _notes(stem: str, answer: str, variants: list[str], field: str, limit: int = 3, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "note_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["note_completion", "section1"],
        "options": {"notes": {**CHARCOAL_NOTES, "field": field}},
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


CHARCOAL_NOTES_QUESTIONS = [
    {**_notes("Lead collier", "Tove", ["tove"], "Lead", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_notes("Hearth", "East Hearth", ["east hearth"], "Hearth", 2), "number": 2, "audio_order": 1},
    {**_notes("Kit code", "CH-8", ["ch-8", "CH8"], "Kit", 1), "number": 3, "audio_order": 1},
    {**_notes("Next fire day", "Saturday", ["saturday", "Sat"], "Day", 1), "number": 4, "audio_order": 1},
    {**_notes("Arrive at", "11:30", ["11.30", "eleven thirty"], "Time", 2), "number": 5, "audio_order": 1},
    {**_notes("Marker colour", "slate", ["slate flag"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_notes("Jammed ring: extension", "741", ["seven four one"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_notes("Fee if paid today, in pounds", "33", ["thirty-three", "33 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_notes("Stack", "Ring 5", ["ring 5"], "Ring", 2), "number": 9, "audio_order": 1},
    {**_notes("Mobile for the next card", "07700741741", ["07700 741741", "07700 741 741"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


CHARCOAL_S2 = """
Narrator: You will hear a hearth lead describing the East Hearth yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-charcoal rail. I'm Idris, East Hearth yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop chalk onto this plan, the next collier will lose a rake.

You come in from the south, off the charcoal sled. Immediately on your left, labelled A, is the wood yard. Collect kit CH-8 there. Do not bring a gift-shop chalk; it fools the next count. The yard is where the Saturday fire starts, not where the cafe photographs a hearth. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a rake goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the turf ring, labelled C. It is a firing floor, not a picnic deck. Children must not climb the turf ring. A climbed ring is a silent night. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the cover loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a chalk on the hut bench. A chalk on that bench is how a wet log is lost.

On the east corner, labelled F, is the charcoal sled. Do not take drinks onto that sled. A mug on a sled is how charcoal stains a vest. If you need water, drink at the hut, not on the sled. On the west fence, labelled G, is the smoke stack. Spare rakes stay there, not against the ring. A chalk on the ring knocks the first charge.

Students should not write souvenir charcoal for the wood yard. Today's inspection starts at eleven thirty. Children must not climb the turf ring. The cover loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

CHARCOAL_MAP = {
    "id": "charcoal-hearth-yard",
    "title": "East Hearth yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Wood yard"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Turf ring"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Cover loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Charcoal sled"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Smoke stack"},
    ],
}

CHARCOAL_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_charcoal_s2",
        "transcript": CHARCOAL_S2,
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
            "map": CHARCOAL_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in CHARCOAL_MAP["places"]],
            "unique": True,
        },
    }


CHARCOAL_MAP_QUESTIONS = [
    {**_map("Collect kit CH-8 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Firing floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this sled", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare rakes stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "11:30", ["11.30", "eleven thirty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Turf ring", "C Watch hut", "D Smoke stack"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The cover loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


CHARCOAL_S3 = """
Narrator: You will hear a lecture on how a night charcoal-hearth takes wood from the yard to the hatch. Look at the flow-chart and questions 1 to 10.

Lecturer: A charcoal path is a fitted sequence, not souvenir charcoal left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A hearth that photographs well can still sit wet. East Hearth is a working ring, not a chalk shop. If you copy a cafe leaflet into this chart I will send it back.

First the collier stacks wood. Do not write souvenir charcoal. A chalk on that ring is how tourist boards photograph East Hearth. Then the team covers turf. That cover should sit in Ring 5. If you skip the cover the wood snaps on the next thaw. A skipped cover looks tidy in a brochure because the camera never waits for the fire.

Next the fire takes the load. After that they stack Hatch 1. Finally they close the hearth gate. Collect the card from Hatch 1. If the wood is missing, the hearth will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Saturday. Weather is the story tourist boards like. The failure is usually a jammed ring and no named officer on Saturday.

Students should not write souvenir charcoal for the first stage. A useful inspection lasts twenty-one days, not a Sunday photograph. A hearth left to a Sunday lantern show had more jammed rings than form CH-8. Form CH-8 names the wood, the fire, and the hatch. A lantern show names a queue. If a ring jams after two hours, log it at Hatch 1 the same night. A website scan after 20:00 is not a log.

Please read chapter sixteen. Chapter fifteen is last term's peat-bog paper. Next week we compare this path to a jammed ring on East Hearth that sat wet after Saturday. Leave the souvenir chalk on the cafe rail and write the stages before you walk to Ring 5. A collier who arrives at eleven thirty still has a dry shelf. A collier who arrives for the Sunday lantern show finds a photograph queue and a jammed ring.
""".strip()

CHARCOAL_FLOW = {
    "id": "charcoal-hearth-path",
    "title": "How a night charcoal-hearth takes wood from the yard to Hatch 1",
    "steps": [
        {"id": "s1", "label": "Stack wood", "blank": True},
        {"id": "s2", "label": "Cover turf", "blank": True},
        {"id": "s3", "label": "Light the fire", "blank": True},
        {"id": "s4", "label": "Stack Hatch 1", "blank": True},
        {"id": "s5", "label": "Close the hearth gate", "blank": True},
        {"id": "s6", "label": "Log at Hatch 1", "blank": False},
    ],
}

CHARCOAL_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_charcoal_s3",
        "transcript": CHARCOAL_S3,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = CHARCOAL_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


CHARCOAL_FLOW_QUESTIONS = [
    {**_flow(_comp("First, colliers stack ______.", "wood", ["the wood"], ["flowchart_completion", "section3"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they cover ______.", "turf", ["the turf"], ["flowchart_completion", "section3"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "fire", ["the fire"], ["flowchart_completion", "section3"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 1", ["hatch 1"], ["flowchart_completion", "section3"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "hearth gate", ["the hearth gate", "gate"], 2, ["flowchart_completion", "section3"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Hatch 1", ["hatch 1"], 2, ["flowchart_completion", "section3"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the wood is missing, the hearth will not ______.", "keep", ["not keep"], ["flowchart_completion", "section3"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Stack wood", "B Souvenir charcoal", "C Cover turf", "D Light the fire"], "B", ["flowchart_completion", "section3"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "21", ["twenty-one", "twenty-one days"], 1, ["flowchart_completion", "section3", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter sixteen", "C Chapter fifteen", "D Form CH-8 only"], "B", ["flowchart_completion", "section3"])), "number": 10, "audio_order": 1},
]


CHARCOAL_S4 = """
Narrator: You will hear a lecture on how a night charcoal-hearth keeps a rake. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night charcoal-hearth is a fitted store, not souvenir charcoal left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from East Hearth. The first fitting at the ring is the charcoal rake. Do not write souvenir charcoal. A chalk on that ring is how tourist boards photograph the house. Immediately after the ring the team packs turf. That pack is how a fire keeps until Ring 5. Surplus turf leaves through the overflow crate only after the card is stamped. The crate is not a picnic box.

A charcoal sled carries the load. Cities that omit the sled on east hearths discover a wet week after the first clear morning. Ring 5 takes the stack. The last fitting is Hatch 1. A website scan after five hundred is not a card. Form CH-8 is stamped at Hatch 1.

A house that stays unread after two hours has failed the charcoal contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed ring and no named officer on Saturday. The useful inspection is twenty-one days, not a Sunday photograph. A house left to a Sunday open day had more jammed rings than form CH-8.

Students should not write souvenir charcoal for the first fitting. A cafe-rail count at noon misses the afternoon fire, then the mill budget is cut. Extension seven four one helps only if someone answers the same day.

Please read chapter sixteen. Chapter fifteen is last term's peat-bog paper. Next week we compare this hearth to a jammed ring on East Hearth after Saturday. Leave the souvenir chalk on Hatch 2. A collier who arrives at eleven thirty still has a dry shelf. A collier who arrives for the Sunday lantern show finds a photograph queue and a jammed ring. Weather is the story tourist boards like. The failure is usually a jammed ring and no named officer on Saturday. A house that photographs well can still sit wet. East Hearth is a working ring, not a chalk shop. If you copy a cafe leaflet into this summary I will send it back.
""".strip()

CHARCOAL_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_charcoal_s4",
        "transcript": CHARCOAL_S4,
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


CHARCOAL_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the ring is the ______.", "charcoal rake", ["the charcoal rake", "rake"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the ring the team packs ______.", "turf", ["the turf"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "charcoal sled", ["the charcoal sled", "sled"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Ring 5", ["ring 5"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form CH-8 is stamped at ______.", "Hatch 1", ["hatch 1"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "charcoal contract", ["the charcoal contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "21", ["twenty-one", "twenty-one days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Charcoal rake", "B Souvenir charcoal", "C Turf", "D Charcoal sled"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed ring: call extension", "741", ["seven four one"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter sixteen", "C Chapter fifteen", "D Form CH-8 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


CHARCOAL_AUDIO = [
    {**CHARCOAL_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**CHARCOAL_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**CHARCOAL_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**CHARCOAL_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

CHARCOAL_QUESTIONS = [
    *_renumber(CHARCOAL_NOTES_QUESTIONS, 1, 1),
    *_renumber(CHARCOAL_MAP_QUESTIONS, 11, 2),
    *_renumber(CHARCOAL_FLOW_QUESTIONS, 21, 3),
    *_renumber(CHARCOAL_SUMMARY_QUESTIONS, 31, 4),
]
