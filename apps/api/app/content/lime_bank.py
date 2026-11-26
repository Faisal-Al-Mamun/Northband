"""Unique IELTS listening paper: lime-kiln notes, unique map, unique matching, kiln diagram."""

from __future__ import annotations

LIME_S1 = """
Narrator: You will hear a burner and a clerk completing lime-kiln field notes. Look at questions 1 to 10 and the notes. You now have some time to look at the questions.

Clerk: East Quay hold desk, this is Idris. These are field notes, not a boxed booking form. If you rang for the souvenir-lime photograph queue, hang up. That rail is a gift-shop chalk, not a kiln week. I will not copy a cafe tag onto this sheet.

Burner: I need a Wednesday kiln week, not a cafe chalk. I'll spell my name first. It's Saskia — S-A-S-K-I-A. Please write that spelling, not the visitor tag on the gift-shop door.

Clerk: Saskia, thank you. Which kiln should I write? People keep asking me to put souvenir lime on the first line.

Burner: East Quay, not the souvenir lime by the cafe. The cafe chalk is where the tourist display sits. Do not copy that display. I am drawing a dawn charge, not posing for a lantern show.

Clerk: East Quay. And the kit? I have a postcard rack if you only want a photograph.

Burner: The kit code is LK-2. Bring the draw bar, not a souvenir postcard. The next burn is Wednesday at five oh five, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Five oh five is when the stone still holds.

Clerk: Wednesday five oh five. What colour is the marker? A red flag went out with the yacht club last week.

Burner: Mark the barrow with an ochre flag. A red flag is a yacht trap. If a chamber is jammed, call extension two six one. The fee is twenty-one pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a kiln card.

Clerk: Two six one, twenty-one. Which chamber takes the charge? Chamber 1 is nearer the cafe.

Burner: Stack Chamber 3, not Chamber 1. Chamber 1 is last year's lamp store. Do not write souvenir lime for the first stage. Souvenir lime is how the visitor centre photographs a kiln. A kiln that photographs well can still sit wet.

Clerk: Chamber 3. Where does the log book stay? Some crews leave it on the cafe rail.

Burner: The log book stays at Hatch 2, not in the cafe. The mobile for the next card is zero seven seven zero zero, two six one, two six one. Read those notes back before you leave the quay. If a chamber jams after two hours, log it at Hatch 2 the same night.

Clerk: Hatch 2. I'll see you Wednesday, Saskia. Bring the draw bar, not a cafe leaflet. I will keep the notes open until five oh five.
""".strip()

LIME_NOTES = {"id": "lime-kiln-notes", "title": "Lime-kiln week — field notes"}

LIME_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_lime_s1",
        "transcript": LIME_S1,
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
        "options": {"notes": {**LIME_NOTES, "field": field}},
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


LIME_NOTES_QUESTIONS = [
    {**_notes("Lead burner", "Saskia", ["saskia"], "Lead", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_notes("Kiln", "East Quay", ["east quay"], "Kiln", 2), "number": 2, "audio_order": 1},
    {**_notes("Kit code", "LK-2", ["lk-2", "LK2"], "Kit", 1), "number": 3, "audio_order": 1},
    {**_notes("Next burn day", "Wednesday", ["wednesday", "Wed"], "Day", 1), "number": 4, "audio_order": 1},
    {**_notes("Arrive at", "5:05", ["5.05", "five oh five", "05:05"], "Time", 2), "number": 5, "audio_order": 1},
    {**_notes("Marker colour", "ochre", ["ochre flag", "ocher"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_notes("Jammed chamber: extension", "261", ["two six one"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_notes("Fee if paid today, in pounds", "21", ["twenty-one", "21 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_notes("Stack", "Chamber 3", ["chamber 3"], "Chamber", 2), "number": 9, "audio_order": 1},
    {**_notes("Mobile for the next card", "07700261261", ["07700 261261", "07700 261 261"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


LIME_S2 = """
Narrator: You will hear a kiln lead describing the East Quay yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-lime rail. I'm Idris, East Quay yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop chalk onto this plan, the next burner will lose a bar.

You come in from the south, off the lime punt. Immediately on your left, labelled A, is the stone yard. Collect kit LK-2 there. Do not bring a gift-shop chalk; it fools the next count. The yard is where the Wednesday burn starts, not where the cafe photographs a kiln. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a bar goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the draw hole, labelled C. It is a drawing floor, not a picnic deck. Children must not climb the draw hole. A climbed hole is a silent night. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the charge loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a chalk on the hut bench. A chalk on that bench is how a wet log is lost.

On the east corner, labelled F, is the lime punt. Do not take drinks onto that punt. A mug on a punt is how lime stains a vest. If you need water, drink at the hut, not on the punt. On the west fence, labelled G, is the flue stack. Spare bars stay there, not against the hole. A chalk on the hole knocks the first charge.

Students should not write souvenir lime for the stone yard. Today's inspection starts at five oh five. Children must not climb the draw hole. The charge loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

LIME_MAP = {
    "id": "lime-kiln-yard",
    "title": "East Quay yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Stone yard"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Draw hole"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Charge loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Lime punt"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Flue stack"},
    ],
}

LIME_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_lime_s2",
        "transcript": LIME_S2,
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
            "map": LIME_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in LIME_MAP["places"]],
            "unique": True,
        },
    }


LIME_MAP_QUESTIONS = [
    {**_map("Collect kit LK-2 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Drawing floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this punt", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare bars stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "5:05", ["5.05", "five oh five"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Draw hole", "C Watch hut", "D Flue stack"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The charge loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


LIME_S3 = """
Narrator: You will hear a tutor and two burners matching jobs on a kiln week. First you have some time to look at questions 1 to 10. Each letter is used only once.

Tutor: Saskia, Tomasz — name the jobs before Wednesday. I write the method. I will not swap that page. Souvenir lime is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Saskia: I'll take the kiln-team list. The kiln team charges the hopper. Tomasz maps who draws the hole. I will not swap those jobs. If the clock file is late I still keep the chamber with the kiln team. A late file is not a reason to send burners to the gift shop.

Tomasz: Yes. The draw team draws the hole. I will not swap the hole. The hut cook stays at the watch hut. The named officer logs form LK-2, not a cafe leaflet. If a chamber is jammed, call extension two six one.

Tutor: Good. I check the word limit. Saskia presents first. Students should not write souvenir lime for the first stage. The hopper is on the chart, not a postcard. A useful inspection lasts fifteen days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed chambers than form LK-2.

Saskia: If the chamber is jammed after two hours?

Tutor: Call extension two six one. Form LK-2 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Wednesday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed chamber and no named officer.

Tomasz: Who issues souvenir lime tags?

Tutor: The gift-shop clerk. The Saturday photographer must not film a video before the charge is reported. A souvenir-lime count at noon misses the dawn burn, then the mill budget is cut.

Saskia: Understood. We'll send the outline on Tuesday. Which TWO people may work after 21:00?

Tutor: The kiln team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the chalk.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare bars and spare flags. Coats stay with you. Souvenir lime on the first stage is a trap. Form LK-2 stays with the named officer, not on the rope. Read those names back before you leave, then send the outline on Tuesday.
""".strip()

LIME_ROLES = [
    "A Kiln team",
    "B Draw team",
    "C Hut cook",
    "D Tutor",
    "E Named officer",
    "F Gift-shop clerk",
    "G Saturday photographer",
]

LIME_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_lime_s3",
        "transcript": LIME_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": LIME_ROLES, "unique": True},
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


LIME_MATCH_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who charges the hopper?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who draws the hole?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form LK-2?", "E"), "number": 5, "audio_order": 1},
    {**_match("Who issues souvenir lime tags?", "F"), "number": 6, "audio_order": 1},
    {**_match("Who must not film a video before the charge is reported?", "G"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 21:00?",
        ["A Kiln team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare bars", "B Spare flags", "C Souvenir lime", "D Coats", "E Form LK-2"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If a chamber is jammed, call extension", "261", ["two six one"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


LIME_S4 = """
Narrator: You will hear a lecture on a lime kiln. Look at the diagram and questions 1 to 10.

Lecturer: A lime kiln is a fitted instrument, not souvenir lime left on a cafe rail. I will name the parts from the hopper down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a hopper. Do not write souvenir lime. A chalk on that hopper is how tourist boards photograph East Quay. Immediately below the hopper, the stone leaves through a lining. That lining is how we hold the charge across the yard. Beside the lining sits the fire-eye. Skip the fire-eye and the kiln will not draw after the first wet night.

Clipped to the fire-eye is a grate. A website scan is not a grate. Above the grate, on the same frame, sits the flue. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the pot. At the base, a draw hole lets the lime stop after a wet night, not a picnic tap.

Students should not write souvenir lime for the hopper. If the lining is missing, the kiln will not draw. The useful inspection is fifteen days, not a Sunday lantern show. A quay left to an open day had more jammed chambers than form LK-2.

Please read chapter twelve. Chapter eleven is last term's osier-holt paper. Next week we compare this tool to a jammed lining on East Quay that sat silent after Wednesday. Leave the cafe leaflet on the hut bench and write the seven labels before you walk to Chamber 3. A burner who arrives at five oh five still has a dry shelf. A burner who arrives for the Sunday lantern show finds a photograph queue and a jammed chamber.
""".strip()

LIME_DIAGRAM = {
    "id": "lime-kiln",
    "title": "Lime kiln (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the hopper"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the lining"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the fire-eye"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the grate"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

LIME_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_lime_s4",
        "transcript": LIME_S4,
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
        "options": {"diagram": LIME_DIAGRAM, "unique": False},
    }


LIME_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "hopper", ["the hopper"]), "number": 1, "audio_order": 1},
    {**_diagram("The stone leaves through the", "lining", ["the lining"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the lining", "fire-eye", ["the fire-eye", "fire eye"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the fire-eye", "grate", ["the grate"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the grate", "flue", ["the flue"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "pot", ["the pot"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "draw hole", ["the draw hole", "drawhole"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Hopper", "B Souvenir lime", "C Lining", "D Flue"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the lining is missing, the kiln will not ______.", "draw", ["not draw"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "15", ["fifteen", "fifteen days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


LIME_AUDIO = [
    {**LIME_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**LIME_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**LIME_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**LIME_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

LIME_QUESTIONS = [
    *_renumber(LIME_NOTES_QUESTIONS, 1, 1),
    *_renumber(LIME_MAP_QUESTIONS, 11, 2),
    *_renumber(LIME_MATCH_QUESTIONS, 21, 3),
    *_renumber(LIME_DIAGRAM_QUESTIONS, 31, 4),
]
