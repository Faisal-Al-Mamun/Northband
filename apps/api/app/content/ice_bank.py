"""Unique IELTS listening paper: ice-house notes, packing flow, classification, lecture summary."""

from __future__ import annotations

ICE_S1 = """
Narrator: You will hear a fisher and a clerk completing ice-house field notes. Look at questions 1 to 10 and the notes. You now have some time to look at the questions.

Clerk: North Ice hold desk, this is Amina. These are field notes, not a boxed booking form. If you rang for the souvenir-ice photograph queue, hang up. That rail is a gift-shop block, not a hold week.

Fisher: I need a Tuesday ice week, not a cafe cube. I'll spell my name first. It's Ndongo — N-D-O-N-G-O.

Clerk: Ndongo, thank you. Write that spelling, not the visitor tag on the gift-shop door. Which pond should I write?

Fisher: Pond 3, not the souvenir ice by the cafe. The cafe cube is where the tourist display sits. Do not copy that display.

Clerk: Pond 3. And the kit?

Fisher: The kit code is IH-9. Bring the ice saw, not a souvenir postcard. The next cut is Tuesday at five ten, on the freeze, not the Sunday lantern show at ten.

Clerk: Tuesday five ten. What colour is the marker?

Fisher: Mark the sled with a green flag. A white flag is a yacht trap. Each block you cut should be forty centimetres. Pack sawdust to eight centimetres. A thinner pack melts on the next thaw.

Clerk: Forty centimetres, eight centimetres. Which hold?

Fisher: Stack Hold 2, not Hold 1. Hold 1 is last year's lamp store. Do not write souvenir ice for the first stage. Souvenir ice is how the visitor centre photographs a house.

Clerk: Hold 2. Where does the log book stay?

Fisher: The log book stays at Window 7, not in the cafe. If a block is missing, the hold will not keep. Read those notes back before you leave the pond.

Clerk: Window 7. I'll see you Tuesday, Ndongo. Bring the saw, not a cafe leaflet.
""".strip()

ICE_NOTES = {"id": "ice-house-notes", "title": "Ice-house week — field notes"}

ICE_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_ice_s1",
        "transcript": ICE_S1,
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
        "options": {"notes": {**ICE_NOTES, "field": field}},
    }


ICE_NOTES_QUESTIONS = [
    {**_notes("Lead fisher", "Ndongo", ["ndongo"], "Lead", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_notes("Pond", "Pond 3", ["pond 3"], "Pond", 2), "number": 2, "audio_order": 1},
    {**_notes("Kit code", "IH-9", ["ih-9", "IH9"], "Kit", 1), "number": 3, "audio_order": 1},
    {**_notes("Next cut day and time", "Tuesday 5:10", ["Tuesday at 5:10", "Tue 5:10", "Tuesday 5.10"], 3), "number": 4, "audio_order": 1},
    {**_notes("Marker colour", "green", ["green flag"], "Marker", 1), "number": 5, "audio_order": 1},
    {**_notes("Block size", "40 cm", ["40 centimetres", "forty centimetres"], "Block", 2, ["note_completion", "section1", "numbers"]), "number": 6, "audio_order": 1},
    {**_notes("Sawdust depth", "8 cm", ["8 centimetres", "eight centimetres"], "Sawdust", 2, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_notes("Stack", "Hold 2", ["hold 2"], "Hold", 2), "number": 8, "audio_order": 1},
    {**_notes("Do not write this for the first stage", "souvenir ice", ["souvenir"], "Trap", 2), "number": 9, "audio_order": 1},
    {**_notes("The log book stays at", "Window 7", ["window 7"], "Log", 2), "number": 10, "audio_order": 1},
]


ICE_S2 = """
Narrator: You will hear a lecture on how a night ice-house takes a block from the pond to the hold. Look at the flow-chart and questions 1 to 10.

Lecturer: An ice-house path is a fitted sequence, not souvenir ice left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go.

First the fisher cuts a block. Do not write souvenir ice. A cube on that pond is how tourist boards photograph Pond 3. Then the team packs sawdust. That pack should be eight centimetres. If you skip the pack the block melts on the next thaw.

Next the sled takes the load. Cities that omit the sled on west ponds discover a wet week after the first clear morning. After that the team stacks Hold 2. Hold 1 is last year's lamp store. Finally they close the hatch. A website scan is not a hatch.

Students should not write souvenir ice for the first stage. If the block is missing, the hold will not keep. Collect the card from Window 7, not Window 1. The useful inspection is eighteen days, not a Sunday photograph. A souvenir-ice count at noon misses the dawn cut, then the mill budget is cut.

Please read chapter two. Chapter nine is last term's fog-signal paper. Next week we compare this path to a jammed hatch on Hold 2 that sat wet after Tuesday. Leave the souvenir cube on the cafe rail.
""".strip()

ICE_FLOW = {
    "id": "ice-house-path",
    "title": "How a night ice-house takes a block from the pond to the hold",
    "steps": [
        {"id": "s1", "label": "Cut a block", "blank": True},
        {"id": "s2", "label": "Pack sawdust", "blank": True},
        {"id": "s3", "label": "Load the sled", "blank": True},
        {"id": "s4", "label": "Stack Hold 2", "blank": True},
        {"id": "s5", "label": "Close the hatch", "blank": True},
        {"id": "s6", "label": "Log at Window 7", "blank": False},
    ],
}

ICE_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_ice_s2",
        "transcript": ICE_S2,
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
    options["flowchart"] = ICE_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


ICE_FLOW_QUESTIONS = [
    {**_flow(_comp("First, fishers cut a ______.", "block", ["a block"], ["flowchart_completion", "section2"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they pack ______.", "sawdust", ["the sawdust"], ["flowchart_completion", "section2"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "sled", ["the sled"], ["flowchart_completion", "section2"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hold 2", ["hold 2"], ["flowchart_completion", "section2"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "hatch", ["the hatch"], 2, ["flowchart_completion", "section2"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Window 7", ["window 7"], 2, ["flowchart_completion", "section2"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the block is missing, the hold will not ______.", "keep", ["not keep"], ["flowchart_completion", "section2"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Cut a block", "B Souvenir ice", "C Pack sawdust", "D Load the sled"], "B", ["flowchart_completion", "section2"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "18", ["eighteen", "eighteen days"], 1, ["flowchart_completion", "section2", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter two", "C Chapter nine", "D Form IH-9 only"], "B", ["flowchart_completion", "section2"])), "number": 10, "audio_order": 1},
]


ICE_S3 = """
Narrator: You will hear a tutor and two fishers classifying jobs on an ice week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Ndongo, Tomasz — name the jobs before Tuesday. I write the method. I will not swap that page. Souvenir ice is not a method section.

Ndongo: I'll take the ice-team list. The ice team cuts the block. Tomasz maps who loads the sled. I will not swap those jobs. If the clock file is late I still keep the pond with the ice team.

Tomasz: Yes. The sled team loads the sled. I will not swap the sled. The hut cook stays at the watch hut. The sled team also logs form IH-9, not a cafe leaflet.

Tutor: Good. I check the word limit. Ndongo presents first. Do not write souvenir ice for the first stage. The block is on the chart, not a postcard.

Ndongo: If the hatch is jammed?

Tutor: Call extension five zero eight. Form IH-9 stays with the sled team. The Sunday lantern show is not the inspection. A named officer on Tuesday is the inspection.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The ice team does not film a video before the block is reported. A souvenir-ice count at noon misses the dawn cut.

Ndongo: Understood. We'll send the outline on Monday. Which TWO people may work after 21:00?

Tutor: The ice team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count.

Tomasz: And which TWO things stay at the rope?

Tutor: Saws and spare flags. Coats stay with you. Souvenir ice on the first stage is a trap. Read those names back before you leave, then send the outline on Monday.
""".strip()

ICE_ROLES = [
    "A Ice team",
    "B Sled team",
    "C Hut cook",
    "D Tutor",
]

ICE_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_ice_s3",
        "transcript": ICE_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": ICE_ROLES, "unique": False},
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


ICE_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who cuts the block?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who loads the sled?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form IH-9?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 21:00?",
        ["A Ice team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Saws", "B Spare flags", "C Souvenir ice", "D Coats", "E Form IH-9"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the hatch is jammed, call extension", "508", ["five zero eight"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


ICE_S4 = """
Narrator: You will hear a lecture on how a night ice-house keeps a catch. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night ice-house is a fitted store, not souvenir ice left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from Pond 3. The first fitting at the ice is the ice saw. Do not write souvenir ice. A cube on that pond is how tourist boards photograph the house. Immediately after the cut the team packs sawdust. That pack is how a forty-centimetre block keeps until Hold 2. Surplus cubes leave through the overflow crate only after the card is stamped. The crate is not a picnic box.

A sled carries the load. Cities that omit the sled on west ponds discover a wet week after the first clear morning. Hold 2 takes the stack. The last fitting is the hatch. A website scan after five hundred is not a card. Form IH-9 is stamped at Window 7.

A house that stays unread after two hours has failed the ice contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed hatch and no named officer on Tuesday. The useful inspection is eighteen days, not a Sunday photograph. A house left to a Sunday open day had more melted blocks than form IH-9.

Students should not write souvenir ice for the first fitting. A cafe-rail count at noon misses the dawn cut, then the mill budget is cut. Extension five zero eight helps only if someone answers the same day.

Please read chapter two. Chapter seven is last term's fog-signal paper. Next week we compare this house to a jammed hatch on Hold 2 after Tuesday. Leave the souvenir cube on Window 1.
""".strip()

ICE_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_ice_s4",
        "transcript": ICE_S4,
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


ICE_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the ice is the ______.", "ice saw", ["the ice saw", "saw"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the cut the team packs ______.", "sawdust", ["the sawdust"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "sled", ["the sled"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Hold 2", ["hold 2"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form IH-9 is stamped at ______.", "Window 7", ["window 7"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "ice contract", ["the ice contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "18", ["eighteen", "eighteen days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Ice saw", "B Souvenir ice", "C Sawdust", "D Sled"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed hatch: call extension", "508", ["five zero eight"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter two", "C Chapter seven", "D Form IH-9 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


ICE_AUDIO = [
    {**ICE_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**ICE_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**ICE_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**ICE_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

ICE_QUESTIONS = [
    *_renumber(ICE_NOTES_QUESTIONS, 1, 1),
    *_renumber(ICE_FLOW_QUESTIONS, 11, 2),
    *_renumber(ICE_CLASS_QUESTIONS, 21, 3),
    *_renumber(ICE_SUMMARY_QUESTIONS, 31, 4),
]
