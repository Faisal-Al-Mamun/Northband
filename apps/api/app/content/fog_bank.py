"""Unique IELTS listening paper: fog-signal form, yard map, unique matching, horn diagram."""

from __future__ import annotations

FOG_S1 = """
Narrator: You will hear a keeper booking a fog-watch night. First you have some time to look at questions 1 to 10.

Clerk: East Horn watch desk, Sian speaking. If you rang for the gift-shop lighthouse photograph queue, hang up. That queue is a souvenir rail, not a fog-watch.

Keeper: I need a Thursday fog-watch, not a lighthouse mug. My surname is Quaye — Q-U-A-Y-E.

Clerk: Quaye. Write that spelling, not the visitor tag on the gift-shop door. Book the night on form FH-7. A website scan after twenty-two hundred is not enough.

Keeper: FH-7. Which horn still has a wet-watch shelf a night keeper can use?

Clerk: East Horn, not the souvenir lighthouse by the cafe. Weekend watches are a tourist photograph. Arrive at four oh five, not the Sunday lantern show at ten.

Keeper: Four oh five is fine. I finish a harbour rota at three, so I can walk from the quay without a cafe stop.

Clerk: I'll flag the harbour rota. The vest colour is yellow. Do not wear a cafe apron on the trumpet deck. A painted vest from the souvenir rail is not yellow.

Keeper: Yellow. If the compressor is jammed?

Clerk: Call extension six one four. Do not post a video before you report the reed. The fee is twenty-eight pounds if you pay today. A later transfer is not today's fee.

Keeper: Six one four, twenty-eight. Where do I collect the card?

Clerk: Hatch 4, not Hatch 1. Hatch 1 is last year's lamp store. The mobile for the next card is zero seven seven zero zero, six six one, four two eight. See you Thursday, and bring the form, not a cafe leaflet.

Keeper: Hatch 4. I'll keep the vest visible.
""".strip()

FOG_FORM = {"id": "fog-watch-booking", "title": "Fog-watch booking form"}

FOG_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_fog_s1",
        "transcript": FOG_S1,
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
        "options": {"form": {**FOG_FORM, "field": field}},
    }


FOG_FORM_QUESTIONS = [
    {**_form("Surname", "Quaye", ["quaye"], "Surname", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_form("Form", "FH-7", ["fh-7", "FH7", "form FH-7"], "Form", 1), "number": 2, "audio_order": 1},
    {**_form("Station", "East Horn", ["east horn"], "Station", 2), "number": 3, "audio_order": 1},
    {**_form("Watch day", "Thursday", ["thursday", "Thu"], "Day", 1), "number": 4, "audio_order": 1},
    {**_form("Arrive at", "4:05", ["4.05", "four oh five", "04:05"], "Time", 2), "number": 5, "audio_order": 1},
    {**_form("Vest colour", "yellow", ["Yellow"], "Vest", 1), "number": 6, "audio_order": 1},
    {**_form("Jammed compressor: extension", "614", ["six one four"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_form("Fee if paid today, in pounds", "28", ["twenty-eight", "28 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_form("Collect the card from", "Hatch 4", ["hatch 4", "4"], "Hatch", 2), "number": 9, "audio_order": 1},
    {**_form("Mobile for the next card", "07700661428", ["07700 661428", "07700 661 428"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


FOG_S2 = """
Narrator: You will hear a station lead describing the fog-signal yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir lighthouse rail. I'm Sian, East Horn yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once.

You come in from the south, off the rescue dinghy. Immediately on your left, labelled A, is the compressor shed. Collect form FH-7 there. Do not bring a gift-shop lighthouse; it fools the next count. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a reed goes missing.

The east edge, on your right as you come in, is the trumpet deck, labelled C. It is a sounding floor, not a picnic deck. Children must not climb the trumpet. A climbed trumpet is a silent night.

The central path leads to the fuel store, D. The store is locked after six. Do not leave oil cans on the bird perch. Go past the store to the north end. E is the watch hut. The log book stays there. Next to it, F is the rescue dinghy. Today's inspection starts at four oh five. Do not take drinks onto F.

The west fence, G, is the bird perch. Birds stay there. Cans stay with you. If you get separated, wait at the notice board, not by the souvenir lighthouse. A white lamp on the trumpet is a yacht trap. The board is the meeting point a dawn keeper can still find after four oh five.
""".strip()

FOG_MAP = {
    "id": "east-horn-yard",
    "title": "East Horn fog-signal yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Compressor shed"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Trumpet deck"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Fuel store"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Rescue dinghy"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Bird perch"},
    ],
}

FOG_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_fog_s2",
        "transcript": FOG_S2,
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
            "map": FOG_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in FOG_MAP["places"]],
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


FOG_MAP_QUESTIONS = [
    {**_map("Collect form FH-7 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Sounding floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this boat", "F"), "number": 6, "audio_order": 1},
    {**_map("Birds stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "4:05", ["4.05", "four oh five"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Trumpet deck", "C Watch hut", "D Bird perch"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The fuel store is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


FOG_S3 = """
Narrator: You will hear a tutor and two keepers classifying jobs on a fog-watch. First you have some time to look at questions 1 to 10. Use each letter only once.

Tutor: Quaye, Tomasz — name the jobs before Thursday. I write the method. I will not swap that page. A souvenir lighthouse is not a method section.

Quaye: I'll take the horn-team list. The horn team primes the compressor. Tomasz maps who resets lamp 3. I will not swap those jobs. If the clock file is late I still keep the compressor with the horn team.

Tomasz: Yes. The radio team resets lamp 3. I will not swap the lamp. The hut cook stays at the watch hut. The named officer logs form FH-7, not a cafe leaflet.

Tutor: Good. I check the word limit. Quaye presents first. Do not write souvenir lighthouse for the reed plate. The plate is on the diagram, not a postcard.

Quaye: If the compressor is jammed?

Tutor: Call extension six one four. Form FH-7 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Thursday is the inspection.

Tomasz: Who issues souvenir lighthouse tags?

Tutor: The gift-shop clerk. The Saturday photographer must not film a video before the reed is reported. A gift-shop count at noon misses the dawn watch.

Quaye: Understood. We'll send the outline on Tuesday. Which TWO people may work after 22:00?

Tutor: The horn team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count.

Tomasz: And which TWO things stay at the rope?

Tutor: Oil cans and spare reeds. Coats stay with you. A souvenir lighthouse on the reed plate is a trap. Read those names back before you leave, then send the outline on Tuesday.
""".strip()

FOG_ROLES = [
    "A Horn team",
    "B Radio team",
    "C Hut cook",
    "D Tutor",
    "E Named officer",
    "F Gift-shop clerk",
    "G Saturday photographer",
]

FOG_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_fog_s3",
        "transcript": FOG_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": FOG_ROLES, "unique": True},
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


FOG_MATCH_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who primes the compressor?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who resets lamp 3?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form FH-7?", "E"), "number": 5, "audio_order": 1},
    {**_match("Who issues souvenir lighthouse tags?", "F"), "number": 6, "audio_order": 1},
    {**_match("Who must not film a video before the reed is reported?", "G"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 22:00?",
        ["A Horn team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Oil cans", "B Spare reeds", "C A souvenir lighthouse", "D Coats", "E Form FH-7"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the compressor is jammed, call extension", "614", ["six one four"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


FOG_S4 = """
Narrator: You will hear a lecture on a fog horn. Look at the diagram and questions 1 to 10.

Lecturer: A fog horn is a fitted instrument, not a souvenir lighthouse left on a cafe rail. I will name the parts from the reed down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a reed plate. Do not write souvenir lighthouse. A lighthouse mug on that plate is how tourist boards photograph East Horn. Immediately below the plate, the sound leaves through a trumpet bell. That bell is how we throw the note across the channel. Beside the bell sits compressor valve. Skip the valve and the night is silent after the first bank of fog.

Clipped to the valve is an oil cup. A website scan is not a cup. Above the cup, on the same frame, sits lamp 3. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the pressure gauge. At the base, a drain cock lets water leave after a wet watch, not a picnic tap.

Students should not write souvenir lighthouse for the reed plate. If the reed is missing, the horn will not sound. The useful inspection is sixteen days, not a Sunday lantern show. A station left to an open day had more jammed compressors than form FH-7.

Please read chapter seven. Next week we compare this horn to a jammed compressor on East Horn that sat silent after Thursday. Leave the cafe leaflet on the hut bench and write the seven labels before you walk to Hatch 4.
""".strip()

FOG_DIAGRAM = {
    "id": "fog-horn",
    "title": "Fog horn (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the plate"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the bell"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the valve"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the cup"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

FOG_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_fog_s4",
        "transcript": FOG_S4,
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
        "options": {"diagram": FOG_DIAGRAM, "unique": False},
    }


FOG_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "reed plate", ["the reed plate", "plate"]), "number": 1, "audio_order": 1},
    {**_diagram("Sound leaves through the", "trumpet bell", ["the trumpet bell", "bell"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the bell", "compressor valve", ["the compressor valve", "valve"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the valve", "oil cup", ["the oil cup", "cup"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the cup", "lamp 3", ["lamp3", "the lamp"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "pressure gauge", ["the pressure gauge", "gauge"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "drain cock", ["the drain cock", "cock"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Reed plate", "B Souvenir lighthouse", "C Trumpet bell", "D Oil cup"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the reed is missing, the horn will not ______.", "sound", ["not sound"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "16", ["sixteen", "sixteen days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


FOG_AUDIO = [
    {**FOG_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**FOG_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**FOG_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**FOG_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

FOG_QUESTIONS = [
    *_renumber(FOG_FORM_QUESTIONS, 1, 1),
    *_renumber(FOG_MAP_QUESTIONS, 11, 2),
    *_renumber(FOG_MATCH_QUESTIONS, 21, 3),
    *_renumber(FOG_DIAGRAM_QUESTIONS, 31, 4),
]
