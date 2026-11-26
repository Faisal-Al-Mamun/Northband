"""Unique IELTS listening paper: osier-holt short answers, flowchart, unique matching, cleave diagram."""

from __future__ import annotations

OSIER_S1 = """
Narrator: You will hear a withy-cutter and a clerk answering short questions about an osier-holt week. Look at questions 1 to 10. You now have some time to look at the questions.

Clerk: South Holt hold desk, this is Idris. These are short answers, not a boxed form and not a notes sheet. If you rang for the souvenir-willow photograph queue, hang up. That rail is a gift-shop basket, not a holt week. I will not copy a cafe tag onto this list.

Cutter: I need a Friday osier week, not a cafe basket. I'll spell my name first. It's Wanjiru — W-A-N-J-I-R-U. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Wanjiru, thank you. Which holt should I write? People keep asking me to put souvenir willow on the first line.

Cutter: South Holt, not the souvenir willow by the cafe. The cafe basket is where the tourist display sits. Do not copy that display. I am cutting a dawn load, not posing for a lantern show.

Clerk: South Holt. And the kit? I have a postcard rack if you only want a photograph.

Cutter: The kit code is OS-6. Bring the cleave, not a souvenir postcard. The next cut is Friday at seven fifteen, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Seven fifteen is when the withies still bend.

Clerk: Friday seven fifteen. What colour is the marker? A red flag went out with the yacht club last week.

Cutter: Mark the sled with an indigo flag. A red flag is a yacht trap. If a bed is jammed, call extension three one eight. The fee is twenty-four pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a holt card.

Clerk: Three one eight, twenty-four. Which bed takes the stack? Bed 1 is nearer the cafe.

Cutter: Stack Bed 4, not Bed 1. Bed 1 is last year's lamp store. Do not write souvenir willow for the first stage. Souvenir willow is how the visitor centre photographs a holt. A holt that photographs well can still sit wet.

Clerk: Bed 4. Where does the log book stay? Some crews leave it on the cafe rail.

Cutter: The log book stays at Hatch 5, not in the cafe. The mobile for the next card is zero seven seven zero zero, three one eight, three one eight. Read those answers back before you leave the holt. If a bed jams after two hours, log it at Hatch 5 the same night.

Clerk: Hatch 5. I'll see you Friday, Wanjiru. Bring the cleave, not a cafe leaflet. I will keep the list open until seven fifteen.
""".strip()

OSIER_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_osier_s1",
        "transcript": OSIER_S1,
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


OSIER_SHORT_QUESTIONS = [
    {**_short("Lead cutter", "Wanjiru", ["wanjiru"], 1, ["short_answer", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_short("Holt", "South Holt", ["south holt"], 2, ["short_answer", "section1"]), "number": 2, "audio_order": 1},
    {**_short("Kit code", "OS-6", ["os-6", "OS6"], 1, ["short_answer", "section1"]), "number": 3, "audio_order": 1},
    {**_short("Next cut day", "Friday", ["friday", "Fri"], 1, ["short_answer", "section1"]), "number": 4, "audio_order": 1},
    {**_short("Arrive at", "7:15", ["7.15", "seven fifteen", "07:15"], 2, ["short_answer", "section1"]), "number": 5, "audio_order": 1},
    {**_short("Marker colour", "indigo", ["indigo flag"], 1, ["short_answer", "section1"]), "number": 6, "audio_order": 1},
    {**_short("Jammed bed: extension", "318", ["three one eight"], 1, ["short_answer", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_short("Fee if paid today, in pounds", "24", ["twenty-four", "24 pounds"], 1, ["short_answer", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_short("Stack", "Bed 4", ["bed 4"], 2, ["short_answer", "section1"]), "number": 9, "audio_order": 1},
    {**_short("Mobile for the next card", "07700318318", ["07700 318318", "07700 318 318"], 3, ["short_answer", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


OSIER_S2 = """
Narrator: You will hear a lecture on how a night osier-holt takes a rod from the bed to the hatch. Look at the flow-chart and questions 1 to 10.

Lecturer: An osier path is a fitted sequence, not souvenir willow left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A holt that photographs well can still sit wet. South Holt is a working bed, not a basket shop. If you copy a cafe leaflet into this chart I will send it back.

First the cutter cuts a rod. Do not write souvenir willow. A basket on that bed is how tourist boards photograph South Holt. Then the team sorts withies. That sort should sit in Bed 4. If you skip the sort the rod snaps on the next thaw. A skipped sort looks tidy in a brochure because the camera never waits for the soak.

Next the soak takes the load. After that they stack Hatch 5. Finally they close the cleave gate. Collect the card from Hatch 5. If the rod is missing, the holt will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Friday. Weather is the story tourist boards like. The failure is usually a jammed bed and no named officer on Friday.

Students should not write souvenir willow for the first stage. A useful inspection lasts twelve days, not a Sunday photograph. A holt left to a Sunday lantern show had more jammed beds than form OS-6. Form OS-6 names the rod, the soak, and the hatch. A lantern show names a queue. If a bed jams after two hours, log it at Hatch 5 the same night. A website scan after 20:00 is not a log.

Please read chapter eleven. Chapter ten is last term's cider-press paper. Next week we compare this path to a jammed bed on South Holt that sat wet after Friday. Leave the souvenir basket on the cafe rail and write the stages before you walk to Bed 4. A cutter who arrives at seven fifteen still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed bed.
""".strip()

OSIER_FLOW = {
    "id": "osier-holt-path",
    "title": "How a night osier-holt takes a rod from the bed to Hatch 5",
    "steps": [
        {"id": "s1", "label": "Cut a rod", "blank": True},
        {"id": "s2", "label": "Sort withies", "blank": True},
        {"id": "s3", "label": "Soak the load", "blank": True},
        {"id": "s4", "label": "Stack Hatch 5", "blank": True},
        {"id": "s5", "label": "Close the cleave gate", "blank": True},
        {"id": "s6", "label": "Log at Hatch 5", "blank": False},
    ],
}

OSIER_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_osier_s2",
        "transcript": OSIER_S2,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = OSIER_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


OSIER_FLOW_QUESTIONS = [
    {**_flow(_comp("First, cutters cut a ______.", "rod", ["a rod"], ["flowchart_completion", "section2"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they sort ______.", "withies", ["the withies"], ["flowchart_completion", "section2"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "soak", ["the soak"], ["flowchart_completion", "section2"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 5", ["hatch 5"], ["flowchart_completion", "section2"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "cleave gate", ["the cleave gate", "gate"], 2, ["flowchart_completion", "section2"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Hatch 5", ["hatch 5"], 2, ["flowchart_completion", "section2"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the rod is missing, the holt will not ______.", "keep", ["not keep"], ["flowchart_completion", "section2"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Cut a rod", "B Souvenir willow", "C Sort withies", "D Soak the load"], "B", ["flowchart_completion", "section2"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "12", ["twelve", "twelve days"], 1, ["flowchart_completion", "section2", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter eleven", "C Chapter ten", "D Form OS-6 only"], "B", ["flowchart_completion", "section2"])), "number": 10, "audio_order": 1},
]


OSIER_S3 = """
Narrator: You will hear a tutor and two cutters matching jobs on an osier week. First you have some time to look at questions 1 to 10. Each letter is used only once.

Tutor: Wanjiru, Tomasz — name the jobs before Friday. I write the method. I will not swap that page. Souvenir willow is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Wanjiru: I'll take the holt-team list. The holt team cuts the rods. Tomasz maps who loads the cleave. I will not swap those jobs. If the clock file is late I still keep the bed with the holt team. A late file is not a reason to send cutters to the gift shop.

Tomasz: Yes. The cleave team loads the cleave. I will not swap the cleave. The hut cook stays at the watch hut. The named officer logs form OS-6, not a cafe leaflet. If a bed is jammed, call extension three one eight.

Tutor: Good. I check the word limit. Wanjiru presents first. Students should not write souvenir willow for the first stage. The cleave is on the chart, not a postcard. A useful inspection lasts twelve days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed beds than form OS-6.

Wanjiru: If the bed is jammed after two hours?

Tutor: Call extension three one eight. Form OS-6 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Friday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed bed and no named officer.

Tomasz: Who issues souvenir willow tags?

Tutor: The gift-shop clerk. The Saturday photographer must not film a video before the rod is reported. A souvenir-willow count at noon misses the dawn cut, then the mill budget is cut.

Wanjiru: Understood. We'll send the outline on Thursday. Which TWO people may work after 20:00?

Tutor: The holt team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the basket.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare cleaves and spare flags. Coats stay with you. Souvenir willow on the first stage is a trap. Form OS-6 stays with the named officer, not on the rope. Read those names back before you leave, then send the outline on Thursday.
""".strip()

OSIER_ROLES = [
    "A Holt team",
    "B Cleave team",
    "C Hut cook",
    "D Tutor",
    "E Named officer",
    "F Gift-shop clerk",
    "G Saturday photographer",
]

OSIER_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_osier_s3",
        "transcript": OSIER_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": OSIER_ROLES, "unique": True},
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


OSIER_MATCH_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who cuts the rods?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who loads the cleave?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form OS-6?", "E"), "number": 5, "audio_order": 1},
    {**_match("Who issues souvenir willow tags?", "F"), "number": 6, "audio_order": 1},
    {**_match("Who must not film a video before the rod is reported?", "G"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 20:00?",
        ["A Holt team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare cleaves", "B Spare flags", "C Souvenir willow", "D Coats", "E Form OS-6"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If a bed is jammed, call extension", "318", ["three one eight"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


OSIER_S4 = """
Narrator: You will hear a lecture on a willow cleave. Look at the diagram and questions 1 to 10.

Lecturer: A willow cleave is a fitted instrument, not souvenir willow left on a cafe rail. I will name the parts from the hook down so you can label the diagram, and I will name the traps as I go.

At the mouth sits a hook. Do not write souvenir willow. A basket on that hook is how tourist boards photograph South Holt. Immediately below the hook, the rod leaves through a belly. That belly is how we split the withy across the yard. Beside the belly sits the tang. Skip the tang and the cleave will not split after the first wet cut.

Clipped to the tang is a ferrule. A website scan is not a ferrule. Above the ferrule, on the same frame, sits the heel. It is not a cafe lantern and it is not last year's hut bulb. A painted line on the frame is the spine. At the base, a cleave lets the rod stop after a wet cut, not a picnic tap.

Students should not write souvenir willow for the hook. If the belly is missing, the tool will not split. The useful inspection is twelve days, not a Sunday lantern show. A holt left to an open day had more jammed beds than form OS-6.

Please read chapter eleven. Chapter ten is last term's cider-press paper. Next week we compare this tool to a jammed belly on South Holt that sat silent after Friday. Leave the cafe leaflet on the hut bench and write the seven labels before you walk to Bed 4. A cutter who arrives at seven fifteen still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed bed.
""".strip()

OSIER_DIAGRAM = {
    "id": "willow-cleave",
    "title": "Willow cleave (side view)",
    "parts": [
        {"id": "1", "label": "1", "x": 50, "y": 12, "name": "Mouth"},
        {"id": "2", "label": "2", "x": 50, "y": 28, "name": "Below the hook"},
        {"id": "3", "label": "3", "x": 68, "y": 22, "name": "Beside the belly"},
        {"id": "4", "label": "4", "x": 50, "y": 48, "name": "Clipped to the tang"},
        {"id": "5", "label": "5", "x": 72, "y": 34, "name": "Above the ferrule"},
        {"id": "6", "label": "6", "x": 28, "y": 40, "name": "Painted line"},
        {"id": "7", "label": "7", "x": 50, "y": 72, "name": "Base of frame"},
    ],
}

OSIER_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_osier_s4",
        "transcript": OSIER_S4,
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
        "options": {"diagram": OSIER_DIAGRAM, "unique": False},
    }


OSIER_DIAGRAM_QUESTIONS = [
    {**_diagram("At the mouth", "hook", ["the hook"]), "number": 1, "audio_order": 1},
    {**_diagram("The rod leaves through the", "belly", ["the belly"]), "number": 2, "audio_order": 1},
    {**_diagram("Beside the belly", "tang", ["the tang"]), "number": 3, "audio_order": 1},
    {**_diagram("Clipped to the tang", "ferrule", ["the ferrule"]), "number": 4, "audio_order": 1},
    {**_diagram("Above the ferrule", "heel", ["the heel"]), "number": 5, "audio_order": 1},
    {**_diagram("Painted line on the frame", "spine", ["the spine"]), "number": 6, "audio_order": 1},
    {**_diagram("At the base of the frame", "cleave", ["the cleave"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the mouth?", ["A Hook", "B Souvenir willow", "C Belly", "D Heel"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_comp("If the belly is missing, the tool will not ______.", "split", ["not split"], ["completion", "section4"]), "number": 9, "audio_order": 1},
    {**_short("Useful inspection, in days", "12", ["twelve", "twelve days"], 1, ["short_answer", "section4", "numbers"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


OSIER_AUDIO = [
    {**OSIER_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**OSIER_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**OSIER_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**OSIER_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

OSIER_QUESTIONS = [
    *_renumber(OSIER_SHORT_QUESTIONS, 1, 1),
    *_renumber(OSIER_FLOW_QUESTIONS, 11, 2),
    *_renumber(OSIER_MATCH_QUESTIONS, 21, 3),
    *_renumber(OSIER_DIAGRAM_QUESTIONS, 31, 4),
]
