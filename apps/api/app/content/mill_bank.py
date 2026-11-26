"""Unique IELTS listening paper: tide-mill notes, unique map, sentence completion, lecture MCQs."""

from __future__ import annotations

MILL_S1 = """
Narrator: You will hear a miller and a clerk completing tide-mill field notes. Look at questions 1 to 10 and the notes. You now have some time to look at the questions.

Clerk: East Mill hold desk, this is Sian. These are field notes, not a boxed booking form. If you rang for the souvenir-flour photograph queue, hang up. That rail is a gift-shop sack, not a mill week. I will not copy a cafe tag onto this sheet.

Miller: I need a Saturday mill week, not a cafe sack. I'll spell my name first. It's Adebayo — A-D-E-B-A-Y-O. Please write that spelling, not the visitor tag on the gift-shop door.

Clerk: Adebayo, thank you. Which mill should I write? People keep asking me to put souvenir flour on the first line.

Miller: East Mill, not the souvenir flour by the cafe. The cafe sack is where the tourist display sits. Do not copy that display. I am grinding a flood, not posing for a lantern show.

Clerk: East Mill. And the kit? I have a postcard rack if you only want a photograph.

Miller: The kit code is TM-3. Bring the sluice pin, not a souvenir postcard. The next grind is Saturday at nine twenty-five, on the flood, not the Sunday lantern show at ten. Ten is when families arrive. Nine twenty-five is when the wheel still turns.

Clerk: Saturday nine twenty-five. What colour is the marker? A red flag went out with the yacht club last week.

Miller: Mark the punt with a white flag. A red flag is a yacht trap. If the wheel is jammed, call extension one seven six. The fee is twenty-two pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a mill card.

Clerk: One seven six, twenty-two. Which sluice takes the grind? Sluice 1 is nearer the cafe.

Miller: Stack Sluice 4, not Sluice 1. Sluice 1 is last year's lamp store. Do not write souvenir flour for the first stage. Souvenir flour is how the visitor centre photographs a mill. A mill that photographs well can still sit wet.

Clerk: Sluice 4. Where does the log book stay? Some crews leave it on the cafe rail.

Miller: The log book stays at Hatch 3, not in the cafe. The mobile for the next card is zero seven seven zero zero, one seven six, one seven six. Read those notes back before you leave the pond. If a wheel jams after two hours, log it at Hatch 3 the same night.

Clerk: Hatch 3. I'll see you Saturday, Adebayo. Bring the pin, not a cafe leaflet. I will keep the notes open until nine twenty-five.
""".strip()

MILL_NOTES = {"id": "tide-mill-notes", "title": "Tide-mill week — field notes"}

MILL_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_mill_s1",
        "transcript": MILL_S1,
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
        "options": {"notes": {**MILL_NOTES, "field": field}},
    }


MILL_NOTES_QUESTIONS = [
    {**_notes("Lead miller", "Adebayo", ["adebayo"], "Lead", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_notes("Mill", "East Mill", ["east mill"], "Mill", 2), "number": 2, "audio_order": 1},
    {**_notes("Kit code", "TM-3", ["tm-3", "TM3"], "Kit", 1), "number": 3, "audio_order": 1},
    {**_notes("Next grind day", "Saturday", ["saturday", "Sat"], "Day", 1), "number": 4, "audio_order": 1},
    {**_notes("Arrive at", "9:25", ["9.25", "nine twenty-five", "09:25"], "Time", 2), "number": 5, "audio_order": 1},
    {**_notes("Marker colour", "white", ["white flag"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_notes("Jammed wheel: extension", "176", ["one seven six"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_notes("Fee if paid today, in pounds", "22", ["twenty-two", "22 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_notes("Stack", "Sluice 4", ["sluice 4"], "Sluice", 2), "number": 9, "audio_order": 1},
    {**_notes("Mobile for the next card", "07700176176", ["07700 176176", "07700 176 176"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


MILL_S2 = """
Narrator: You will hear a mill lead describing the East Mill yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-flour rail. I'm Sian, East Mill yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop sack onto this plan, the next miller will lose a pin.

You come in from the south, off the rescue punt. Immediately on your left, labelled A, is the mill pond. Collect kit TM-3 there. Do not bring a gift-shop sack; it fools the next count. The pond is where the Saturday grind starts, not where the cafe photographs a mill. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a pin goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the wheel pit, labelled C. It is a grinding floor, not a picnic deck. Children must not climb the wheel. A climbed wheel is a silent tide. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the grain loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a sack on the hut bench. A sack on that bench is how a wet log is lost.

On the east corner, labelled F, is the rescue punt. Do not take drinks onto that punt. A mug on a punt is how flour stains a vest. If you need water, drink at the hut, not on the punt. On the west fence, labelled G, is the sluice gate. Spare pins stay there, not against the wheel. A sack on the wheel knocks the first grind.

Students should not write souvenir flour for the mill pond. Today's inspection starts at nine twenty-five. Children must not climb the wheel pit. The grain loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

MILL_MAP = {
    "id": "tide-mill-yard",
    "title": "East Mill yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Mill pond"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Wheel pit"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Grain loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Rescue punt"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Sluice gate"},
    ],
}

MILL_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_mill_s2",
        "transcript": MILL_S2,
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
            "map": MILL_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in MILL_MAP["places"]],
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


MILL_MAP_QUESTIONS = [
    {**_map("Collect kit TM-3 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Grinding floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this punt", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare pins stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "9:25", ["9.25", "nine twenty-five"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Wheel pit", "C Watch hut", "D Sluice gate"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The grain loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


MILL_S3 = """
Narrator: You will hear a tutor and two millers completing sentences about a mill week. First you have some time to look at questions 1 to 10.

Tutor: Adebayo, Tomasz — finish the sentences before Saturday. I write the method. I will not swap that page. Souvenir flour is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Adebayo: I'll take the mill-team list. The mill team primes the wheel. Tomasz maps who stays at the watch hut. I will not swap those jobs. If the clock file is late I still keep the pond with the mill team. A late file is not a reason to send millers to the gift shop.

Tomasz: Yes. The hut cook stays at the watch hut. The named officer logs form TM-3, not a cafe leaflet. If a wheel is jammed, call extension one seven six. Do not film a video before the wheel is reported.

Tutor: Good. I check the word limit. Adebayo presents first. Students should not write souvenir flour for the first stage. The pin is on the chart, not a postcard. A useful inspection lasts thirteen days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed wheels than form TM-3.

Adebayo: If the wheel is jammed after two hours?

Tutor: Call extension one seven six. Form TM-3 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Saturday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed wheel and no named officer.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The mill team does not film a video before the wheel is reported. A souvenir-flour count at noon misses the dawn grind, then the mill budget is cut.

Adebayo: Understood. We'll send the outline on Friday. Which TWO people may work after 20:00?

Tutor: The mill team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the sack.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare pins and spare flags. Coats stay with you. Souvenir flour on the first stage is a trap. Form TM-3 stays with the named officer, not on the rope. Read those sentences back before you leave, then send the outline on Friday.
""".strip()

MILL_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_mill_s3",
        "transcript": MILL_S3,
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


MILL_SENTENCE_QUESTIONS = [
    {**_comp("The tutor writes the ______.", "method", ["the method"], ["completion", "section3"]), "number": 1, "audio_order": 1},
    {**_comp("The mill team primes the ______.", "wheel", ["the wheel"], ["completion", "section3"]), "number": 2, "audio_order": 1},
    {**_comp("The hut cook stays at the ______.", "watch hut", ["the watch hut", "hut"], ["completion", "section3"]), "number": 3, "audio_order": 1},
    {**_comp("The named officer logs form ______.", "TM-3", ["tm-3", "TM3"], ["completion", "section3"]), "number": 4, "audio_order": 1},
    {**_comp("If a wheel is jammed, call extension ______.", "176", ["one seven six"], ["completion", "section3", "numbers"]), "number": 5, "audio_order": 1},
    {**_comp("Students should not write ______ for the first stage.", "souvenir flour", ["souvenir"], ["completion", "section3"]), "number": 6, "audio_order": 1},
    {**_comp("A useful inspection lasts ______ days.", "13", ["thirteen", "thirteen days"], ["completion", "section3", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 20:00?",
        ["A Mill team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare pins", "B Spare flags", "C Souvenir flour", "D Coats", "E Form TM-3"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If a wheel is jammed, call extension", "176", ["one seven six"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


MILL_S4 = """
Narrator: You will hear a lecture on night tide-mills. Look at questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night tide-mill is a fitted store, not souvenir flour left on a cafe rail. I will ask you to choose from the options as I go, and I will name the traps as I go. A mill that photographs well can still sit wet.

The first useful object on the yard is form TM-3. Houses that received only a decorative sack looked tidy for a brochure week and then sat wet. East Mill still has a wet-grind shelf if you arrive at nine twenty-five. Walkers who arrive for the Sunday lantern show find a photograph queue and a jammed wheel. Ten o’clock is when families fill the rail. Nine twenty-five is when the miller can still seat a pin.

A review of 16 mid-size mills found that nights sold as open heritage were the nights when souvenir flour stood by a jammed wheel. The brochure photograph was taken at ten. The jammed wheel had been logged at nine twenty-five and then ignored because the visitor book looked full. Open, in that sense, meant open to tickets, not open to a grind. A cafe-rail count at noon misses the dawn grind, then the mill budget is cut.

Students should not write souvenir flour for the first fitting. A mill that stays unread after two hours has failed the mill contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed wheel and no named officer on Saturday. A mill left to a Sunday open day had more jammed wheels than form TM-3.

The useful inspection is thirteen days, not a Sunday photograph. Extension one seven six helps only if someone answers the same day. A locked first-aid lid in the watch hut is a maintenance ticket, not a reason to leave the wheel jammed. Please read chapter eight. Chapter seven is last term's salt-pan paper. Next week we compare this mill to a jammed wheel on East Mill after Saturday. Leave the souvenir sack on Hatch 1.
""".strip()

MILL_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_mill_s4",
        "transcript": MILL_S4,
    }
]


MILL_MCQ_QUESTIONS = [
    {**_mcq("The first useful object on the yard is:", ["A Form TM-3", "B A souvenir flour sack", "C A cafe leaflet", "D Chapter seven"], "A", ["mcq", "section4"]), "number": 1, "audio_order": 1},
    {**_mcq("A decorative sack left the mill:", ["A Tidy then wet", "B Dry through winter", "C Funded for 13 days", "D Logged at Hatch 3"], "A", ["mcq", "section4"]), "number": 2, "audio_order": 1},
    {**_mcq("Arrive at East Mill at:", ["A Ten o’clock", "B 9:25", "C Dawn photographs", "D The Sunday show"], "B", ["mcq", "section4"]), "number": 3, "audio_order": 1},
    {**_mcq("The Sunday lantern show leaves a miller with:", ["A A wet-grind shelf", "B A jammed wheel", "C Form TM-3", "D Hatch 3"], "B", ["mcq", "section4"]), "number": 4, "audio_order": 1},
    {**_mcq("How many mid-size mills were reviewed?", ["A 13", "B 16", "C 19", "D 21"], "B", ["mcq", "section4"]), "number": 5, "audio_order": 1},
    {**_mcq("Open-heritage nights left souvenir flour by:", ["A A named officer", "B A jammed wheel", "C Hatch 3", "D Sluice 4"], "B", ["mcq", "section4"]), "number": 6, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Sluice pin", "B Souvenir flour", "C Wheel", "D Mill pond"], "B", ["mcq", "section4"]), "number": 7, "audio_order": 1},
    {**_mcq("A mill closed after two hours has failed the:", ["A Planting list", "B Mill contract", "C Visitor mural", "D Cafe queue"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Useful inspection, in days", "13", ["thirteen", "thirteen days"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter eight", "C Chapter seven", "D Form TM-3 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


MILL_AUDIO = [
    {**MILL_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**MILL_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**MILL_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**MILL_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

MILL_QUESTIONS = [
    *_renumber(MILL_NOTES_QUESTIONS, 1, 1),
    *_renumber(MILL_MAP_QUESTIONS, 11, 2),
    *_renumber(MILL_SENTENCE_QUESTIONS, 21, 3),
    *_renumber(MILL_MCQ_QUESTIONS, 31, 4),
]
