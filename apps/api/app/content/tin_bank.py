"""Unique IELTS listening paper: tin-stream table, unique map, classification, object diagram."""

from __future__ import annotations

TIN_S1 = """
Narrator: You will hear a streamer and a clerk completing a tin-stream issue table. Look at questions 1 to 10 and the table. You now have some time to look at the questions.

Clerk: East Leat issue desk, this is Idris. Keep the table open. This is a table, not a boxed form, and the times I give you are the last ones you should write. If you rang for the souvenir-tin photograph queue, hang up. That rail is a gift-shop ingot, not a stream week. I will not copy a cafe tag onto this table.

Streamer: First row is East Leat?

Clerk: Yes. That desk opens the first weekday stream at six fifteen in the morning. It does not open on Mondays. Monday is the gift-shop photograph, not a stream. A website scan after twelve hundred is not a booking for East Leat.

Streamer: Six fifteen, closed Monday. I'll spell my name for the table. It's Gwenael — G-W-E-N-A-E-L. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Gwenael. The kit is TS-4. A cafe mug is not a tin shovel. The shovel fee is four pounds forty, not the old three-pound-twenty price. The old price is still on a souvenir ingot by the cafe. Do not copy that ingot.

Streamer: TS-4, four pounds forty. And the last stream?

Clerk: Last stream is sixteen twenty from Sett 9, not Sett 1. Sett 1 is last year's lamp store. If you write Sett 1 you will miss the last stream. Mark the sled with an amber flag. A white flag is a yacht trap.

Streamer: Sixteen twenty, Sett 9, amber. If a sluice is jammed?

Clerk: Services pause. Call zero seven seven zero zero, four one eight, four one eight for the next card. Do not wait at the souvenir tin after sixteen forty-five. Maps are on the sluice board, not at the cafe. Bags stay free if they stay on the shovel shelf. A bag on the buddle is removed.

Streamer: Sluice board, shovel shelf. I'll see you at six fifteen, Idris. I'll keep the souvenir tin off the buddle. If a sluice jams after two hours, log it at Sluice 2 the same night, not on a cafe leaflet. The fee is forty-four pounds if you pay today. Do not wait until Monday; the lantern desk will not take a stream card.
""".strip()

TIN_TABLE = {
    "id": "tin-stream-issue",
    "title": "East Leat — stream times",
    "headers": ["Place", "Detail"],
}

TIN_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_tin_s1",
        "transcript": TIN_S1,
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
    options["table"] = {**TIN_TABLE, "field": field}
    base["qtype"] = "table_completion"
    base["options"] = options
    return base


TIN_TABLE_QUESTIONS = [
    {**_table(_short("East Leat first stream", "6:15", ["6.15", "06:15"], 1, ["table_completion", "section1"]), "East Leat — first stream"), "number": 1, "audio_order": 1},
    {**_table(_short("East Leat closed day", "Monday", ["Mondays", "Mon"], 1, ["table_completion", "section1"]), "East Leat — closed"), "number": 2, "audio_order": 1},
    {**_table(_short("Lead streamer", "Gwenael", ["gwenael"], 1, ["table_completion", "section1", "spelling"]), "Lead"), "number": 3, "audio_order": 1},
    {**_table(_short("Kit code", "TS-4", ["ts-4", "TS4"], 1, ["table_completion", "section1"]), "Kit"), "number": 4, "audio_order": 1},
    {**_table(_short("Shovel fee", "4.40", ["£4.40", "4.40 pounds"], 1, ["table_completion", "section1", "numbers"]), "Shovel fee"), "number": 5, "audio_order": 1},
    {**_table(_short("Last stream", "16:20", ["16.20", "4:20"], 1, ["table_completion", "section1"]), "Last stream"), "number": 6, "audio_order": 1},
    {**_table(_short("Collect the last card from", "Sett 9", ["sett 9", "9"], 2, ["table_completion", "section1"]), "Sett"), "number": 7, "audio_order": 1},
    {**_table(_short("Marker colour", "amber", ["amber flag"], 1, ["table_completion", "section1"]), "Marker"), "number": 8, "audio_order": 1},
    {**_table(_short("Phone number for the next card", "07700418418", ["07700 418418", "07700 418 418"], 1, ["table_completion", "section1", "numbers"]), "Jam — phone"), "number": 9, "audio_order": 1},
    {**_table(_short("Where the maps are", "sluice board", ["the sluice board"], 2, ["table_completion", "section1"]), "Maps"), "number": 10, "audio_order": 1},
]


TIN_S2 = """
Narrator: You will hear a leat lead describing the East Leat yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-tin rail. I'm Idris, East Leat yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop ingot onto this plan, the next streamer will lose a shovel.

You come in from the south, off the tin sled. Immediately on your left, labelled A, is the stream yard. Collect kit TS-4 there. Do not bring a gift-shop ingot; it fools the next count. The yard is where the Wednesday stream starts, not where the cafe photographs a leat. Just inside the fence, at B, is the tally stone. Wait there if you get separated. A bag hung on the stone is how a shovel goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the buddle pit, labelled C. It is a settling pit, not a picnic deck. Children must not climb the buddle pit. A climbed pit is a silent stream. If a child is already on the rim, stop the talk and call the cabin. Do not finish the selfie first.

Halfway up the yard, labelled D, is the dressing shed. It is locked after six. A website scan is not a shed. If you arrive after six, wait at the tally stone; do not lean on the shed door. At the north end, labelled E, is the watch cabin. The log book stays there. Do not leave an ingot on the cabin bench. An ingot on that bench is how a wet log is lost.

On the east corner, labelled F, is the tin sled. Do not take drinks onto that sled. A mug on a sled is how grit stains a vest. If you need water, drink at the cabin, not on the sled. On the west fence, labelled G, is the water launder. Spare shovels stay there, not against the sluice. An ingot on the sluice knocks the first stream.

Students should not write souvenir tin for the stream yard. Today's inspection starts at six fifteen. Children must not climb the buddle pit. The dressing shed is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

TIN_MAP = {
    "id": "tin-stream-yard",
    "title": "East Leat yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Stream yard"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Tally stone"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Buddle pit"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Dressing shed"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch cabin"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Tin sled"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Water launder"},
    ],
}

TIN_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_tin_s2",
        "transcript": TIN_S2,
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
            "map": TIN_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in TIN_MAP["places"]],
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


TIN_MAP_QUESTIONS = [
    {**_map("Collect kit TS-4 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Settling pit children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this sled", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare shovels stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "6:15", ["6.15", "six fifteen"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Tally stone", "B Buddle pit", "C Watch cabin", "D Water launder"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The dressing shed is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


TIN_S3 = """
Narrator: You will hear a tutor and two streamers classifying jobs on a leat week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Gwenael, Tomasz — name the jobs before Wednesday. I write the method. I will not swap that page. Souvenir tin is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Gwenael: I'll take the stream-team list. The stream team streams the gravel. Tomasz maps who dresses the buddle. I will not swap those jobs. If the clock file is late I still keep the leat with the stream team. A late file is not a reason to send streamers to the gift shop.

Tomasz: Yes. The dress team dresses the buddle. I will not swap the buddle. The cabin cook stays at the watch cabin. The dress team also logs form TS-4, not a cafe leaflet. If a sluice is jammed, call extension four one eight.

Tutor: Good. I check the word limit. Gwenael presents first. Students should not write souvenir tin for the first stage. The buddle pit is on the chart, not a postcard. A useful inspection lasts nineteen days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed sluices than form TS-4.

Gwenael: If the sluice is jammed after two hours?

Tutor: Call extension four one eight. Form TS-4 stays with the dress team. The Sunday lantern show is not the inspection. A named officer on Wednesday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed sluice and no named officer.

Tomasz: Who cooks at the cabin?

Tutor: The cabin cook. The stream team does not film a video before the stream is reported. A souvenir-tin count at noon misses the dawn stream, then the mill budget is cut.

Gwenael: Understood. We'll send the outline on Tuesday. Which TWO people may work after 18:30?

Tutor: The stream team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the ingot.

Tomasz: And which TWO things stay at the rope?

Tutor: Tin shovels and spare flags. Coats stay with you. Souvenir tin on the first stage is a trap. Form TS-4 stays with the dress team, not on the rope. Read those names back before you leave, then send the outline on Tuesday.
""".strip()

TIN_ROLES = [
    "A Stream team",
    "B Dress team",
    "C Cabin cook",
    "D Tutor",
]

TIN_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_tin_s3",
        "transcript": TIN_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": TIN_ROLES, "unique": False},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_features", "section3", "classification"],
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


TIN_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who streams the gravel?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who dresses the buddle?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch cabin?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form TS-4?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 18:30?",
        ["A Stream team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Tin shovels", "B Spare flags", "C Souvenir tin", "D Coats", "E Form TS-4"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If a sluice is jammed, call extension", "418", ["four one eight"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


TIN_S4 = """
Narrator: You will hear a lecture on a tin buddle. Look at the diagram and questions 1 to 10.

Lecturer: A tin buddle is a fitted instrument, not souvenir tin left on a cafe rail. I will name the parts from the lip down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a lip. Do not write souvenir tin. An ingot on that lip is how tourist boards photograph East Leat. Immediately below the lip, the gravel leaves through a bowl. That bowl is how we settle the tin across the yard. Beside the bowl sits the rib. Skip the rib and the buddle will not settle after the first wet cut.

Clipped to the rib is a collar. A website scan is not a collar. Above the collar, on the same frame, sits the haft. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the spine. At the base, a kieve lets the gravel stop after a wet cut, not a picnic tap.

Students should not write souvenir tin for the lip. If the bowl is missing, the buddle will not settle. The useful inspection is nineteen days, not a Sunday lantern show. A leat left to an open day had more jammed sluices than form TS-4.

Please read chapter nineteen. Chapter eighteen is last term's slate-quarry paper. Next week we compare this tool to a jammed bowl on East Leat that sat silent after Wednesday. Leave the cafe leaflet on the cabin bench and write the seven labels before you walk to Sett 9. A streamer who arrives at six fifteen still has a dry shelf. A streamer who arrives for the Sunday lantern show finds a photograph queue and a jammed sluice.
""".strip()

TIN_DIAGRAM = {
    "id": "tin-buddle",
    "title": "Tin buddle (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the lip"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the bowl"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the rib"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the collar"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

TIN_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_tin_s4",
        "transcript": TIN_S4,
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
        "options": {"diagram": TIN_DIAGRAM, "unique": False},
    }


TIN_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "lip", ["the lip"]), "number": 1, "audio_order": 1},
    {**_diagram("The gravel leaves through the", "bowl", ["the bowl"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the bowl", "rib", ["the rib"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the rib", "collar", ["the collar"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the collar", "haft", ["the haft"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "spine", ["the spine"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "kieve", ["the kieve"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Lip", "B Souvenir tin", "C Bowl", "D Haft"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the bowl is missing, the buddle will not ______.", "settle", ["not settle"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "19", ["nineteen", "nineteen days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


TIN_AUDIO = [
    {**TIN_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**TIN_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**TIN_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**TIN_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

TIN_QUESTIONS = [
    *_renumber(TIN_TABLE_QUESTIONS, 1, 1),
    *_renumber(TIN_MAP_QUESTIONS, 11, 2),
    *_renumber(TIN_CLASS_QUESTIONS, 21, 3),
    *_renumber(TIN_DIAGRAM_QUESTIONS, 31, 4),
]
