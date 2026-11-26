"""Unique IELTS listening paper: cider-press table, unique map, flowchart, lecture MCQs."""

from __future__ import annotations

CIDER_S1 = """
Narrator: You will hear a presser and a clerk completing a cider-press issue table. Look at questions 1 to 10 and the table. You now have some time to look at the questions.

Clerk: West Press issue desk, this is Idris. Keep the table open. This is a table, not a boxed form, and the times I give you are the last ones you should write. If you rang for the souvenir-cider photograph queue, hang up. That rail is a gift-shop bottle, not a press week. I will not copy a cafe tag onto this table.

Presser: First row is Press 7?

Clerk: Yes. That desk opens the first weekday mill at four forty in the morning. It does not open on Sundays. Sunday is the gift-shop photograph, not a mill. A website scan after twelve hundred is not a booking for Press 7.

Presser: Four forty, closed Sunday. I'll spell my name for the table. It's Keiko — K-E-I-K-O. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Keiko. The kit is CP-7. A weft cone is not a mill stone. The juice keg is three pounds ten, not the old two-pound-eighty price. The old price is still on a souvenir bottle by the cafe. Do not copy that bottle.

Presser: CP-7, three pounds ten. And the beam floor?

Clerk: Last mill is eleven forty from Rack 5, not Rack 1. Rack 1 is last year's lamp store. If you write Rack 1 you will miss the last mill. Mark the sled with a copper flag. A white flag is a yacht trap.

Presser: Eleven forty, Rack 5, copper. If a beam is jammed?

Clerk: Services pause. Call zero seven seven zero zero, two zero seven, two zero seven for the next card. Do not wait at the souvenir cider after eleven forty-five. Maps are on the mill board, not at the cafe. Bags stay free if they stay on the keg shelf. A bag on the beam is removed.

Presser: Mill board, keg shelf. I'll see you at four forty, Idris. I'll keep the souvenir cider off the beam. If a beam jams after two hours, log it at Hatch 8 the same night, not on a cafe leaflet.
""".strip()

CIDER_TABLE = {
    "id": "cider-press-issue",
    "title": "West Press — issue times",
    "headers": ["Place", "Detail"],
}

CIDER_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_cider_s1",
        "transcript": CIDER_S1,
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
    options["table"] = {**CIDER_TABLE, "field": field}
    base["qtype"] = "table_completion"
    base["options"] = options
    return base


CIDER_TABLE_QUESTIONS = [
    {**_table(_short("Press 7 first mill", "4:40", ["4.40", "04:40"], 1, ["table_completion", "section1"]), "Press 7 — first mill"), "number": 1, "audio_order": 1},
    {**_table(_short("Press 7 closed day", "Sunday", ["Sundays", "Sun"], 1, ["table_completion", "section1"]), "Press 7 — closed"), "number": 2, "audio_order": 1},
    {**_table(_short("Lead presser", "Keiko", ["keiko"], 1, ["table_completion", "section1", "spelling"]), "Lead"), "number": 3, "audio_order": 1},
    {**_table(_short("Kit code", "CP-7", ["cp-7", "CP7"], 1, ["table_completion", "section1"]), "Kit"), "number": 4, "audio_order": 1},
    {**_table(_short("Juice keg price", "3.10", ["£3.10", "3.10 pounds"], 1, ["table_completion", "section1", "numbers"]), "Juice keg"), "number": 5, "audio_order": 1},
    {**_table(_short("Beam floor last mill", "11:40", ["11.40"], 1, ["table_completion", "section1"]), "Beam floor — last mill"), "number": 6, "audio_order": 1},
    {**_table(_short("Collect the last card from", "Rack 5", ["rack 5", "5"], 2, ["table_completion", "section1"]), "Beam floor — rack"), "number": 7, "audio_order": 1},
    {**_table(_short("Marker colour", "copper", ["copper flag"], 1, ["table_completion", "section1"]), "Marker"), "number": 8, "audio_order": 1},
    {**_table(_short("Phone number for the next card", "07700207207", ["07700 207207", "07700 207 207"], 1, ["table_completion", "section1", "numbers"]), "Jam — phone"), "number": 9, "audio_order": 1},
    {**_table(_short("Where the maps are", "mill board", ["the mill board"], 2, ["table_completion", "section1"]), "Maps"), "number": 10, "audio_order": 1},
]


CIDER_S2 = """
Narrator: You will hear a press lead describing the West Press yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-cider rail. I'm Idris, West Press yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop bottle onto this plan, the next presser will lose a mill stone.

You come in from the south, off the press beam. Immediately on your left, labelled A, is the orchard. Collect kit CP-7 there. Do not bring a gift-shop bottle; it fools the next count. The orchard is where the Tuesday mill starts, not where the cafe photographs a press. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a mill stone goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the mill stone, labelled C. It is a grinding floor, not a picnic deck. Children must not climb the stone. A climbed stone is a silent mill. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the rack loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a bottle on the hut bench. A bottle on that bench is how a wet log is lost.

On the east corner, labelled F, is the press beam. Do not take drinks onto that beam. A mug on a beam is how juice stains a vest. If you need water, drink at the hut, not on the beam. On the west fence, labelled G, is the copper vane. Spare mill stones stay there, not against the beam. A bottle on the beam knocks the first mill.

Students should not write souvenir cider for the orchard. Today's inspection starts at four forty. Children must not climb the mill stone. The rack loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

CIDER_MAP = {
    "id": "cider-press-yard",
    "title": "West Press yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Orchard"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Mill stone"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Rack loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Press beam"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Copper vane"},
    ],
}

CIDER_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_cider_s2",
        "transcript": CIDER_S2,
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
            "map": CIDER_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in CIDER_MAP["places"]],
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


CIDER_MAP_QUESTIONS = [
    {**_map("Collect kit CP-7 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Grinding floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this beam", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare mill stones stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "4:40", ["4.40", "four forty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Mill stone", "C Watch hut", "D Copper vane"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The rack loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


CIDER_S3 = """
Narrator: You will hear a tutor and two pressers completing a flow-chart about a cider week. First you have some time to look at questions 1 to 10.

Tutor: Keiko, Tomasz — finish the chart before Tuesday. I write the method. I will not swap that page. Souvenir cider is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Keiko: I'll take the press-team list. First we mill apples. Tomasz maps who loads the press beam. I will not swap those jobs. If the clock file is late I still keep the orchard with the press team. A late file is not a reason to send pressers to the gift shop.

Tomasz: Yes. After the mill the team packs juice. That pack should sit in Rack 5. Next the press beam takes the load. After that they stack Hatch 8. Finally they close the copper vane. The named officer logs form CP-7, not a cafe leaflet. If a beam is jammed, call extension two zero seven.

Tutor: Good. I check the word limit. Keiko presents first. Students should not write souvenir cider for the first stage. The mill stone is on the chart, not a postcard. A useful inspection lasts eleven days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed beams than form CP-7.

Keiko: If the beam is jammed after two hours?

Tutor: Call extension two zero seven. Form CP-7 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Tuesday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed beam and no named officer.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The press team does not film a video before the mill is reported. A souvenir-cider count at noon misses the dawn mill, then the mill budget is cut.

Keiko: Understood. We'll send the outline on Monday. Which TWO people may work after 20:00?

Tutor: The press team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the bottle.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare mill stones and spare flags. Coats stay with you. Souvenir cider on the first stage is a trap. Form CP-7 stays with the named officer, not on the rope. Read those stages back before you leave, then send the outline on Monday.
""".strip()

CIDER_FLOW = {
    "id": "cider-press-path",
    "title": "How a night cider-press takes apples from the orchard to Hatch 8",
    "steps": [
        {"id": "s1", "label": "Mill apples", "blank": True},
        {"id": "s2", "label": "Pack juice", "blank": True},
        {"id": "s3", "label": "Load the press beam", "blank": True},
        {"id": "s4", "label": "Stack Hatch 8", "blank": True},
        {"id": "s5", "label": "Close the copper vane", "blank": True},
        {"id": "s6", "label": "Log at Hatch 8", "blank": False},
    ],
}

CIDER_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_cider_s3",
        "transcript": CIDER_S3,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = CIDER_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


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


CIDER_FLOW_QUESTIONS = [
    {**_flow(_comp("First, pressers mill ______.", "apples", ["the apples"], ["flowchart_completion", "section3"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they pack ______.", "juice", ["the juice"], ["flowchart_completion", "section3"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "press beam", ["the press beam", "beam"], ["flowchart_completion", "section3"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 8", ["hatch 8"], ["flowchart_completion", "section3"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "copper vane", ["the copper vane", "vane"], 2, ["flowchart_completion", "section3"])), "number": 5, "audio_order": 1},
    {**_flow(_comp("The named officer logs form ______.", "CP-7", ["cp-7", "CP7"], ["flowchart_completion", "section3"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If a beam is jammed, call extension ______.", "207", ["two zero seven"], ["flowchart_completion", "section3", "numbers"])), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 20:00?",
        ["A Press team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare mill stones", "B Spare flags", "C Souvenir cider", "D Coats", "E Form CP-7"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("A useful inspection lasts how many days", "11", ["eleven", "eleven days"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


CIDER_S4 = """
Narrator: You will hear a lecture on night cider-presses. Look at questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night cider-press is a fitted store, not souvenir cider left on a cafe rail. I will ask you to choose from the options as I go, and I will name the traps as I go. A press that photographs well can still sit wet.

The first useful object on the yard is form CP-7. Houses that received only a decorative bottle looked tidy for a brochure week and then sat wet. West Press still has a wet-mill shelf if you arrive at four forty. Walkers who arrive for the Sunday lantern show find a photograph queue and a jammed beam. Ten o’clock is when families fill the rail. Four forty is when the presser can still seat a mill stone.

A review of 19 mid-size presses found that nights sold as open heritage were the nights when souvenir cider stood by a jammed beam. The brochure photograph was taken at ten. The jammed beam had been logged at four forty and then ignored because the visitor book looked full. Open, in that sense, meant open to tickets, not open to a mill. A cafe-rail count at noon misses the dawn mill, then the mill budget is cut.

Students should not write souvenir cider for the first fitting. A press that stays unread after two hours has failed the cider contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed beam and no named officer on Tuesday. A press left to a Sunday open day had more jammed beams than form CP-7.

The useful inspection is eleven days, not a Sunday photograph. Extension two zero seven helps only if someone answers the same day. A locked first-aid lid in the watch hut is a maintenance ticket, not a reason to leave the beam jammed. Please read chapter ten. Chapter nine is last term's oast-house paper. Next week we compare this press to a jammed beam on West Press after Tuesday. Leave the souvenir bottle on Hatch 1.
""".strip()

CIDER_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_cider_s4",
        "transcript": CIDER_S4,
    }
]


CIDER_MCQ_QUESTIONS = [
    {**_mcq("The first useful object on the yard is:", ["A Form CP-7", "B A souvenir cider bottle", "C A cafe leaflet", "D Chapter nine"], "A", ["mcq", "section4"]), "number": 1, "audio_order": 1},
    {**_mcq("A decorative bottle left the press:", ["A Tidy then wet", "B Dry through winter", "C Funded for 11 days", "D Logged at Hatch 8"], "A", ["mcq", "section4"]), "number": 2, "audio_order": 1},
    {**_mcq("Arrive at West Press at:", ["A Ten o’clock", "B 4:40", "C Dawn photographs", "D The Sunday show"], "B", ["mcq", "section4"]), "number": 3, "audio_order": 1},
    {**_mcq("The Sunday lantern show leaves a presser with:", ["A A wet-mill shelf", "B A jammed beam", "C Form CP-7", "D Hatch 8"], "B", ["mcq", "section4"]), "number": 4, "audio_order": 1},
    {**_mcq("How many mid-size presses were reviewed?", ["A 11", "B 16", "C 19", "D 21"], "C", ["mcq", "section4"]), "number": 5, "audio_order": 1},
    {**_mcq("Open-heritage nights left souvenir cider by:", ["A A named officer", "B A jammed beam", "C Hatch 8", "D Rack 5"], "B", ["mcq", "section4"]), "number": 6, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Mill stone", "B Souvenir cider", "C Juice", "D Press beam"], "B", ["mcq", "section4"]), "number": 7, "audio_order": 1},
    {**_mcq("A press closed after two hours has failed the:", ["A Planting list", "B Cider contract", "C Visitor mural", "D Cafe queue"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Useful inspection, in days", "11", ["eleven", "eleven days"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter ten", "C Chapter nine", "D Form CP-7 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


CIDER_AUDIO = [
    {**CIDER_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**CIDER_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**CIDER_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**CIDER_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

CIDER_QUESTIONS = [
    *_renumber(CIDER_TABLE_QUESTIONS, 1, 1),
    *_renumber(CIDER_MAP_QUESTIONS, 11, 2),
    *_renumber(CIDER_FLOW_QUESTIONS, 21, 3),
    *_renumber(CIDER_MCQ_QUESTIONS, 31, 4),
]
