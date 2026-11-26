"""Unique IELTS listening paper: rope-walk table, unique map, sentence completion, jack diagram."""

from __future__ import annotations

ROPE_S1 = """
Narrator: You will hear a walker and a clerk completing a rope-walk issue table. Look at questions 1 to 10 and the table. You now have some time to look at the questions.

Clerk: East Walk issue desk, this is Idris. Keep the table open. This is a table, not a boxed form, and the times I give you are the last ones you should write. If you rang for the souvenir-rope photograph queue, hang up. That rail is a gift-shop coil, not a walk week.

Walker: First row is Walk 4?

Clerk: Yes. That desk opens the first weekday lay at six twenty in the morning. It does not open on Sundays. Sunday is the gift-shop photograph, not a lay. A website scan after twelve hundred is not a booking for Walk 4.

Walker: Six twenty, closed Sunday. I'll spell my name for the table. It's Kalu — K-A-L-U.

Clerk: Kalu. Write that spelling, not the visitor tag on the gift-shop door. The kit is RW-4. A weft cone is not a rope. The hemp coil is two pounds forty, not the old one-pound-eighty price. The old price is still on a souvenir rope by the cafe. Do not copy that rope.

Walker: RW-4, two pounds forty. And the jack floor?

Clerk: Last lay is twelve twenty from Bay 5, not Bay 1. Bay 1 is last year's tar store. If you write Bay 1 you will miss the last lay. Mark the sled with an orange flag. A white flag is a yacht trap.

Walker: Twelve twenty, Bay 5, orange. If a flyer is jammed?

Clerk: Services pause. Call 0300 551 4175 for the next card. Do not wait at the souvenir rope after twelve twenty-five. Maps are on the hemp board, not at the cafe. Bags stay free if they stay on the coil shelf. A bag on the jack is removed.

Walker: Hemp board, coil shelf. I'll see you at six twenty, Idris. I'll keep the souvenir rope off the jack.
""".strip()

ROPE_TABLE = {
    "id": "rope-walk-issue",
    "title": "East Walk — issue times",
    "headers": ["Place", "Detail"],
}

ROPE_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_rope_s1",
        "transcript": ROPE_S1,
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


def _table(base: dict, field: str) -> dict:
    options = dict(base.get("options") or {})
    options["table"] = {**ROPE_TABLE, "field": field}
    base["qtype"] = "table_completion"
    base["options"] = options
    return base


ROPE_TABLE_QUESTIONS = [
    {**_table(_short("Walk 4 first lay", "6:20", ["6.20", "06:20"], 1, ["table_completion", "section1"]), "Walk 4 — first lay"), "number": 1, "audio_order": 1},
    {**_table(_short("Walk 4 closed day", "Sunday", ["Sundays", "Sun"], 1, ["table_completion", "section1"]), "Walk 4 — closed"), "number": 2, "audio_order": 1},
    {**_table(_short("Lead walker", "Kalu", ["kalu"], 1, ["table_completion", "section1", "spelling"]), "Lead"), "number": 3, "audio_order": 1},
    {**_table(_short("Kit code", "RW-4", ["rw-4", "RW4"], 1, ["table_completion", "section1"]), "Kit"), "number": 4, "audio_order": 1},
    {**_table(_short("Hemp coil price", "2.40", ["£2.40", "2.40 pounds"], 1, ["table_completion", "section1", "numbers"]), "Hemp coil"), "number": 5, "audio_order": 1},
    {**_table(_short("Jack floor last lay", "12:20", ["12.20"], 1, ["table_completion", "section1"]), "Jack floor — last lay"), "number": 6, "audio_order": 1},
    {**_table(_short("Collect the last card from", "Bay 5", ["bay 5", "5"], 2, ["table_completion", "section1"]), "Jack floor — bay"), "number": 7, "audio_order": 1},
    {**_table(_short("Marker colour", "orange", ["orange flag"], 1, ["table_completion", "section1"]), "Marker"), "number": 8, "audio_order": 1},
    {**_table(_short("Phone number for the next card", "03005514175", ["0300 551 4175"], 1, ["table_completion", "section1", "numbers"]), "Jam — phone"), "number": 9, "audio_order": 1},
    {**_table(_short("Where the maps are", "hemp board", ["the hemp board"], 2, ["table_completion", "section1"]), "Maps"), "number": 10, "audio_order": 1},
]


ROPE_S2 = """
Narrator: You will hear a walk lead describing the East Walk yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-rope rail. I'm Idris, East Walk yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once.

You come in from the south, off the rescue cart. Immediately on your left, labelled A, is the hemp shed. Collect kit RW-4 there. Do not bring a gift-shop coil; it fools the next count. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a flyer goes missing.

The east edge, on your right as you come in, is the jack floor, labelled C. It is a laying floor, not a picnic deck. Children must not climb the jack. A climbed jack is a silent night.

Halfway up the yard, labelled D, is the tar kettle. It is locked after six. A website scan is not a kettle. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a coil on the hut bench.

On the east corner, labelled F, is the rescue cart. Do not take drinks onto that cart. A mug on a cart is how tar stains a vest. On the west fence, labelled G, is the fibre loft. Spare hemp stays there, not against the jack. A coil on the jack knocks the first lay.

Students should not write souvenir rope for the hemp shed. Today's inspection starts at six twenty. Children must not climb the jack floor. The tar kettle is locked after six. Read those letters back before you leave.
""".strip()

ROPE_MAP = {
    "id": "rope-walk-yard",
    "title": "East Walk yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Hemp shed"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Jack floor"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Tar kettle"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Rescue cart"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Fibre loft"},
    ],
}

ROPE_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_rope_s2",
        "transcript": ROPE_S2,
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
            "map": ROPE_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in ROPE_MAP["places"]],
            "unique": True,
        },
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


ROPE_MAP_QUESTIONS = [
    {**_map("Collect kit RW-4 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Laying floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this cart", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare hemp stays here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "6:20", ["6.20", "six twenty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Jack floor", "C Watch hut", "D Fibre loft"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The tar kettle is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


ROPE_S3 = """
Narrator: You will hear a tutor and two walkers completing sentences about a rope week. First you have some time to look at questions 1 to 10.

Tutor: Kalu, Tomasz — finish the sentences before Wednesday. I write the method. I will not swap that page. Souvenir rope is not a method section.

Kalu: I'll take the walk-team list. The walk team primes the jack. Tomasz maps who stays at the watch hut. I will not swap those jobs. If the clock file is late I still keep the yard with the walk team.

Tomasz: Yes. The hut cook stays at the watch hut. The named officer logs form RW-4, not a cafe leaflet. If a flyer is jammed, call extension four one seven.

Tutor: Good. Students should not write souvenir rope for the first stage. The hook is on the chart, not a postcard. A useful inspection lasts fourteen days, not a Sunday photograph.

Kalu: If the flyer is jammed?

Tutor: Four one seven. Form RW-4 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Wednesday is the inspection.

Tomasz: Which TWO people may work after 21:00?

Tutor: The walk team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count.

Kalu: And which TWO things stay at the rope?

Tutor: Spare hemp and spare flyers. Coats stay with you. Souvenir rope on the first stage is a trap. Read those sentences back before you leave, then send the outline on Monday.
""".strip()

ROPE_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_rope_s3",
        "transcript": ROPE_S3,
    }
]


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


ROPE_SENTENCE_QUESTIONS = [
    {**_comp("The tutor writes the ______.", "method", ["the method"], ["completion", "section3"]), "number": 1, "audio_order": 1},
    {**_comp("The walk team primes the ______.", "jack", ["the jack"], ["completion", "section3"]), "number": 2, "audio_order": 1},
    {**_comp("The hut cook stays at the ______.", "watch hut", ["the watch hut", "hut"], ["completion", "section3"]), "number": 3, "audio_order": 1},
    {**_comp("The named officer logs form ______.", "RW-4", ["rw-4", "RW4"], ["completion", "section3"]), "number": 4, "audio_order": 1},
    {**_comp("If a flyer is jammed, call extension ______.", "417", ["four one seven"], ["completion", "section3", "numbers"]), "number": 5, "audio_order": 1},
    {**_comp("Students should not write ______ for the first stage.", "souvenir rope", ["souvenir"], ["completion", "section3"]), "number": 6, "audio_order": 1},
    {**_comp("A useful inspection lasts ______ days.", "14", ["fourteen", "fourteen days"], ["completion", "section3", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 21:00?",
        ["A Walk team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare hemp", "B Spare flyers", "C Souvenir rope", "D Coats", "E Form RW-4"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If a flyer is jammed, call extension", "417", ["four one seven"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


ROPE_S4 = """
Narrator: You will hear a lecture on a rope jack. Look at the diagram and questions 1 to 10.

Lecturer: A rope jack is a fitted instrument, not souvenir rope left on a cafe rail. I will name the parts from the hook down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a hook. Do not write souvenir rope. A coil on that hook is how tourist boards photograph East Walk. Immediately below the hook, the lay leaves through a flyer. That flyer is how we throw the yarn across the yard. Beside the flyer sits the top. Skip the top and the lay will not spin after the first wet walk.

Clipped to the top is a treadle. A website scan is not a treadle. Above the treadle, on the same frame, sits the bobbin. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the traveller. At the base, a brake lets the lay stop after a wet walk, not a picnic tap.

Students should not write souvenir rope for the hook. If the flyer is missing, the jack will not spin. The useful inspection is fourteen days, not a Sunday lantern show. A walk left to an open day had more jammed flyers than form RW-4.

Please read chapter four. Next week we compare this jack to a jammed flyer on East Walk that sat silent after Wednesday. Leave the cafe leaflet on the hut bench and write the seven labels before you walk to Bay 5.
""".strip()

ROPE_DIAGRAM = {
    "id": "rope-jack",
    "title": "Rope jack (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the hook"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the flyer"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the top"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the treadle"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

ROPE_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_rope_s4",
        "transcript": ROPE_S4,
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
        "options": {"diagram": ROPE_DIAGRAM, "unique": False},
    }


ROPE_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "hook", ["the hook"]), "number": 1, "audio_order": 1},
    {**_diagram("The lay leaves through the", "flyer", ["the flyer"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the flyer", "top", ["the top"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the top", "treadle", ["the treadle"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the treadle", "bobbin", ["the bobbin"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "traveller", ["the traveller", "traveler"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "brake", ["the brake"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Hook", "B Souvenir rope", "C Flyer", "D Bobbin"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the flyer is missing, the jack will not ______.", "spin", ["not spin"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "14", ["fourteen", "fourteen days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


ROPE_AUDIO = [
    {**ROPE_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**ROPE_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**ROPE_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**ROPE_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

ROPE_QUESTIONS = [
    *_renumber(ROPE_TABLE_QUESTIONS, 1, 1),
    *_renumber(ROPE_MAP_QUESTIONS, 11, 2),
    *_renumber(ROPE_SENTENCE_QUESTIONS, 21, 3),
    *_renumber(ROPE_DIAGRAM_QUESTIONS, 31, 4),
]
