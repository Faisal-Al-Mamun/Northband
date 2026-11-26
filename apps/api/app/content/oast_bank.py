"""Unique IELTS listening paper: oast-house form, unique map, classification, lecture summary."""

from __future__ import annotations

OAST_S1 = """
Narrator: You will hear a picker and a clerk completing an oast-house booking form. Look at questions 1 to 10 and the form. You now have some time to look at the questions.

Clerk: North Oast hold desk, this is Sian. This is a boxed booking form, not a notes sheet. If you rang for the souvenir-hops photograph queue, hang up. That rail is a gift-shop wreath, not an oast week. I will not copy a cafe tag onto this form.

Picker: I need a Thursday oast week, not a cafe wreath. I'll spell my name first. It's Farouk — F-A-R-O-U-K. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Farouk, thank you. Which oast should I write? People keep asking me to put souvenir hops on the first line.

Picker: North Oast, not the souvenir hops by the cafe. The cafe wreath is where the tourist display sits. Do not copy that display. I am picking a dawn load, not posing for a lantern show.

Clerk: North Oast. And the kit? I have a postcard rack if you only want a photograph.

Picker: Book it on form OH-4. Bring the hop rake, not a souvenir postcard. The next pick is Thursday at six fifty, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Six fifty is when the kiln still holds.

Clerk: Thursday six fifty. What colour is the marker? A red flag went out with the yacht club last week.

Picker: Mark the press with a gold flag. A red flag is a yacht trap. If the kiln is jammed, call extension one five four. The fee is twenty-seven pounds if you pay today. Do not wait until Sunday; the lantern desk will not take an oast card.

Clerk: One five four, twenty-seven. Which cowl takes the stack? Cowl 1 is nearer the cafe.

Picker: Stack Cowl 2, not Cowl 1. Cowl 1 is last year's lamp store. Do not write souvenir hops for the first stage. Souvenir hops is how the visitor centre photographs an oast. An oast that photographs well can still sit wet.

Clerk: Cowl 2. Where does the log book stay? Some crews leave it on the cafe rail.

Picker: The log book stays at Hatch 6, not in the cafe. The mobile for the next card is zero seven seven zero zero, one five four, one five four. Read that form back before you leave the garden. If a kiln jams after two hours, log it at Hatch 6 the same night.

Clerk: Hatch 6. I'll see you Thursday, Farouk. Bring the rake, not a cafe leaflet. I will keep the form open until six fifty.
""".strip()

OAST_FORM = {"id": "oast-house-booking", "title": "Oast-house booking form"}

OAST_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_oast_s1",
        "transcript": OAST_S1,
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
        "options": {"form": {**OAST_FORM, "field": field}},
    }


OAST_FORM_QUESTIONS = [
    {**_form("Surname", "Farouk", ["farouk"], "Surname", 1, ["note_completion", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_form("Form", "OH-4", ["oh-4", "OH4", "form OH-4"], "Form", 1), "number": 2, "audio_order": 1},
    {**_form("Oast", "North Oast", ["north oast"], "Oast", 2), "number": 3, "audio_order": 1},
    {**_form("Week day", "Thursday", ["thursday", "Thu"], "Day", 1), "number": 4, "audio_order": 1},
    {**_form("Arrive at", "6:50", ["6.50", "six fifty", "06:50"], "Time", 2), "number": 5, "audio_order": 1},
    {**_form("Marker colour", "gold", ["gold flag"], "Marker", 1), "number": 6, "audio_order": 1},
    {**_form("Jammed kiln: extension", "154", ["one five four"], "Extension", 1, ["note_completion", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_form("Fee if paid today, in pounds", "27", ["twenty-seven", "27 pounds"], "Fee", 1, ["note_completion", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_form("Stack", "Cowl 2", ["cowl 2"], "Cowl", 2), "number": 9, "audio_order": 1},
    {**_form("Mobile for the next card", "07700154154", ["07700 154154", "07700 154 154"], "Mobile", 3, ["note_completion", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


OAST_S2 = """
Narrator: You will hear an oast lead describing the North Oast yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-hops rail. I'm Sian, North Oast yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop wreath onto this plan, the next picker will lose a rake.

You come in from the south, off the hop press. Immediately on your left, labelled A, is the hop garden. Collect kit OH-4 there. Do not bring a gift-shop wreath; it fools the next count. The garden is where the Thursday pick starts, not where the cafe photographs an oast. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a rake goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the kiln floor, labelled C. It is a drying floor, not a picnic deck. Children must not climb the kiln. A climbed kiln is a silent night. If a child is already on the rim, stop the talk and call the hut. Do not finish the selfie first.

Halfway up the yard, labelled D, is the cooling loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the notice board; do not lean on the loft door. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a wreath on the hut bench. A wreath on that bench is how a wet log is lost.

On the east corner, labelled F, is the hop press. Do not take drinks onto that press. A mug on a press is how hops stain a vest. If you need water, drink at the hut, not on the press. On the west fence, labelled G, is the cowl vane. Spare slats stay there, not against the kiln. A wreath on the kiln knocks the first pick.

Students should not write souvenir hops for the hop garden. Today's inspection starts at six fifty. Children must not climb the kiln floor. The cooling loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

OAST_MAP = {
    "id": "oast-house-yard",
    "title": "North Oast yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Hop garden"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Kiln floor"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Cooling loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Hop press"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Cowl vane"},
    ],
}

OAST_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_oast_s2",
        "transcript": OAST_S2,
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
            "map": OAST_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in OAST_MAP["places"]],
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


OAST_MAP_QUESTIONS = [
    {**_map("Collect kit OH-4 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Drying floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this press", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare slats stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "6:50", ["6.50", "six fifty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Kiln floor", "C Watch hut", "D Cowl vane"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The cooling loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


OAST_S3 = """
Narrator: You will hear a tutor and two pickers classifying jobs on an oast week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Farouk, Tomasz — name the jobs before Thursday. I write the method. I will not swap that page. Souvenir hops is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Farouk: I'll take the kiln-team list. The kiln team rakes the floor. Tomasz maps who loads the hop press. I will not swap those jobs. If the clock file is late I still keep the garden with the kiln team. A late file is not a reason to send pickers to the gift shop.

Tomasz: Yes. The press team loads the hop press. I will not swap the press. The hut cook stays at the watch hut. The press team also logs form OH-4, not a cafe leaflet. If a kiln is jammed, call extension one five four.

Tutor: Good. I check the word limit. Farouk presents first. Students should not write souvenir hops for the first stage. The rake is on the chart, not a postcard. A useful inspection lasts fourteen days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed kilns than form OH-4.

Farouk: If the kiln is jammed after two hours?

Tutor: Call extension one five four. Form OH-4 stays with the press team. The Sunday lantern show is not the inspection. A named officer on Thursday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed kiln and no named officer.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The kiln team does not film a video before the rake is reported. A souvenir-hops count at noon misses the dawn pick, then the mill budget is cut.

Farouk: Understood. We'll send the outline on Wednesday. Which TWO people may work after 20:00?

Tutor: The kiln team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the wreath.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare slats and spare flags. Coats stay with you. Souvenir hops on the first stage is a trap. Form OH-4 stays with the press team, not on the rope. Read those names back before you leave, then send the outline on Wednesday.
""".strip()

OAST_ROLES = [
    "A Kiln team",
    "B Press team",
    "C Hut cook",
    "D Tutor",
]

OAST_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_oast_s3",
        "transcript": OAST_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": OAST_ROLES, "unique": False},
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


OAST_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who rakes the floor?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who loads the hop press?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form OH-4?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 20:00?",
        ["A Kiln team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare slats", "B Spare flags", "C Souvenir hops", "D Coats", "E Form OH-4"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the kiln is jammed, call extension", "154", ["one five four"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


OAST_S4 = """
Narrator: You will hear a lecture on how a night oast-house keeps a rake. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night oast-house is a fitted store, not souvenir hops left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go. An oast that photographs well can still sit wet.

You come in from North Oast. The first fitting at the oast is the hop rake. Do not write souvenir hops. A wreath on that floor is how tourist boards photograph the house. Immediately after the pick the team packs hops. That pack is how a kiln keeps until Cowl 2. Surplus wreaths leave through the overflow crate only after the card is stamped. The crate is not a picnic box.

A hop press carries the load. Cities that omit the press on west oasts discover a wet week after the first clear morning. Cowl 2 takes the stack. The last fitting is Hatch 6. A website scan after five hundred is not a card. Form OH-4 is stamped at Hatch 6.

A house that stays unread after two hours has failed the hop contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed kiln and no named officer on Thursday. The useful inspection is fourteen days, not a Sunday photograph. A house left to a Sunday open day had more jammed kilns than form OH-4.

Students should not write souvenir hops for the first fitting. A cafe-rail count at noon misses the dawn pick, then the mill budget is cut. Extension one five four helps only if someone answers the same day. A locked first-aid lid in the watch hut is a maintenance ticket, not a reason to leave the kiln jammed.

Please read chapter nine. Chapter eight is last term's tide-mill paper. Next week we compare this oast to a jammed kiln on North Oast after Thursday. Leave the souvenir wreath on Hatch 1.
""".strip()

OAST_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_oast_s4",
        "transcript": OAST_S4,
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


OAST_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the oast is the ______.", "hop rake", ["the hop rake", "rake"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the pick the team packs ______.", "hops", ["the hops"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "hop press", ["the hop press", "press"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Cowl 2", ["cowl 2"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form OH-4 is stamped at ______.", "Hatch 6", ["hatch 6"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "hop contract", ["the hop contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "14", ["fourteen", "fourteen days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Hop rake", "B Souvenir hops", "C Hops", "D Hop press"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed kiln: call extension", "154", ["one five four"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter nine", "C Chapter eight", "D Form OH-4 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


OAST_AUDIO = [
    {**OAST_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**OAST_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**OAST_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**OAST_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

OAST_QUESTIONS = [
    *_renumber(OAST_FORM_QUESTIONS, 1, 1),
    *_renumber(OAST_MAP_QUESTIONS, 11, 2),
    *_renumber(OAST_CLASS_QUESTIONS, 21, 3),
    *_renumber(OAST_SUMMARY_QUESTIONS, 31, 4),
]
