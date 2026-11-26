"""Unique IELTS listening paper: salt-pan short answers, unique map, classification, lecture summary."""

from __future__ import annotations

SALT_S1 = """
Narrator: You will hear a walker and a clerk answering short questions about a salt-pan week. Look at questions 1 to 10. You now have some time to look at the questions.

Clerk: West Pan hold desk, this is Amina. These are short answers, not a boxed form and not a notes sheet. If you rang for the souvenir-salt photograph queue, hang up. That rail is a gift-shop cake, not a pan week.

Walker: I need a Monday salt week, not a cafe cake. I'll spell my name first. It's Quispe — Q-U-I-S-P-E.

Clerk: Quispe, thank you. Write that spelling, not the visitor tag on the gift-shop door. Which pan should I write?

Walker: West Pan, not the souvenir salt by the cafe. The cafe cake is where the tourist display sits. Do not copy that display.

Clerk: West Pan. And the kit?

Walker: The kit code is SP-8. Bring the brine rake, not a souvenir postcard. The next cut is Monday at eight forty, on the freeze, not the Sunday lantern show at ten.

Clerk: Monday eight forty. What colour is the marker?

Walker: Mark the cart with a red flag. A white flag is a yacht trap. If the crystalliser is jammed, call extension two four eight. The fee is nineteen pounds if you pay today.

Clerk: Two four eight, nineteen. Which pan takes the stack?

Walker: Stack Pan 2, not Pan 1. Pan 1 is last year's lamp store. Do not write souvenir salt for the first stage. Souvenir salt is how the visitor centre photographs a house.

Clerk: Pan 2. Where does the log book stay?

Walker: The log book stays at Hatch 8, not in the cafe. The mobile for the next card is zero seven seven zero zero, two four eight, one nine one. Read those answers back before you leave the pan.

Clerk: Hatch 8. I'll see you Monday, Quispe. Bring the rake, not a cafe leaflet.
""".strip()

SALT_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_salt_s1",
        "transcript": SALT_S1,
    }
]


def _short(stem: str, answer: str, variants: list[str], limit: int, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "short_answer",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["short_answer", "section1"],
    }


SALT_SHORT_QUESTIONS = [
    {**_short("Lead walker", "Quispe", ["quispe"], 1, ["short_answer", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_short("Pan", "West Pan", ["west pan"], 2), "number": 2, "audio_order": 1},
    {**_short("Kit code", "SP-8", ["sp-8", "SP8"], 1), "number": 3, "audio_order": 1},
    {**_short("Next cut day", "Monday", ["monday", "Mon"], 1), "number": 4, "audio_order": 1},
    {**_short("Arrive at", "8:40", ["8.40", "eight forty", "08:40"], 2), "number": 5, "audio_order": 1},
    {**_short("Marker colour", "red", ["red flag"], 1), "number": 6, "audio_order": 1},
    {**_short("Jammed crystalliser: extension", "248", ["two four eight"], 1, ["short_answer", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_short("Fee if paid today, in pounds", "19", ["nineteen", "19 pounds"], 1, ["short_answer", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_short("Stack", "Pan 2", ["pan 2"], 2), "number": 9, "audio_order": 1},
    {**_short("Mobile for the next card", "07700248191", ["07700 248191", "07700 248 191"], 3, ["short_answer", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


SALT_S2 = """
Narrator: You will hear a pan lead describing the West Pan yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-salt rail. I'm Amina, West Pan yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once.

You come in from the south, off the salt cart. Immediately on your left, labelled A, is the brine shed. Collect kit SP-8 there. Do not bring a gift-shop cake; it fools the next count. Just inside the fence, at B, is the notice board. Wait there if you get separated. A bag hung on the board is how a rake goes missing.

The east edge, on your right as you come in, is the crystalliser, labelled C. It is a laying floor, not a picnic deck. Children must not climb the crystalliser. A climbed pan is a silent night.

Halfway up the yard, labelled D, is the coal store. It is locked after six. A website scan is not a store. At the north end, labelled E, is the watch hut. The log book stays there. Do not leave a cake on the hut bench.

On the east corner, labelled F, is the salt cart. Do not take drinks onto that cart. A mug on a cart is how tar stains a vest. On the west fence, labelled G, is the wind pump. Spare brine stays there, not against the crystalliser. A cake on the pan knocks the first rake.

Students should not write souvenir salt for the brine shed. Today's inspection starts at eight forty. Children must not climb the crystalliser. The coal store is locked after six. Read those letters back before you leave.
""".strip()

SALT_MAP = {
    "id": "salt-pan-yard",
    "title": "West Pan yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Brine shed"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Notice board"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Crystalliser"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Coal store"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch hut"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Salt cart"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Wind pump"},
    ],
}

SALT_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_salt_s2",
        "transcript": SALT_S2,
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
            "map": SALT_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in SALT_MAP["places"]],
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


SALT_MAP_QUESTIONS = [
    {**_map("Collect kit SP-8 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Laying floor children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this cart", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare brine stays here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "8:40", ["8.40", "eight forty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Notice board", "B Crystalliser", "C Watch hut", "D Wind pump"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The coal store is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


SALT_S3 = """
Narrator: You will hear a tutor and two walkers classifying jobs on a salt week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Quispe, Tomasz — name the jobs before Monday. I write the method. I will not swap that page. Souvenir salt is not a method section.

Quispe: I'll take the brine-team list. The brine team rakes the pan. Tomasz maps who loads the salt cart. I will not swap those jobs. If the clock file is late I still keep the pan with the brine team.

Tomasz: Yes. The cart team loads the salt cart. I will not swap the cart. The hut cook stays at the watch hut. The cart team also logs form SP-8, not a cafe leaflet.

Tutor: Good. I check the word limit. Quispe presents first. Do not write souvenir salt for the first stage. The rake is on the chart, not a postcard.

Quispe: If the crystalliser is jammed?

Tutor: Call extension two four eight. Form SP-8 stays with the cart team. The Sunday lantern show is not the inspection. A named officer on Monday is the inspection.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The brine team does not film a video before the rake is reported. A souvenir-salt count at noon misses the dawn cut.

Quispe: Understood. We'll send the outline on Sunday. Which TWO people may work after 20:00?

Tutor: The brine team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count.

Tomasz: And which TWO things stay at the rope?

Tutor: Rakes and spare flags. Coats stay with you. Souvenir salt on the first stage is a trap. Read those names back before you leave, then send the outline on Sunday.
""".strip()

SALT_ROLES = [
    "A Brine team",
    "B Cart team",
    "C Hut cook",
    "D Tutor",
]

SALT_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_salt_s3",
        "transcript": SALT_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": SALT_ROLES, "unique": False},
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


SALT_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who rakes the pan?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who loads the salt cart?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form SP-8?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 20:00?",
        ["A Brine team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Rakes", "B Spare flags", "C Souvenir salt", "D Coats", "E Form SP-8"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the crystalliser is jammed, call extension", "248", ["two four eight"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


SALT_S4 = """
Narrator: You will hear a lecture on how a night salt-pan keeps a rake. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night salt-pan is a fitted store, not souvenir salt left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from West Pan. The first fitting at the pan is the brine rake. Do not write souvenir salt. A cake on that pan is how tourist boards photograph the house. Immediately after the cut the team packs brine. That pack is how a crystalliser keeps until Pan 2. Surplus cakes leave through the overflow crate only after the card is stamped. The crate is not a picnic box.

A salt cart carries the load. Cities that omit the cart on west pans discover a wet week after the first clear morning. Pan 2 takes the stack. The last fitting is Hatch 8. A website scan after five hundred is not a card. Form SP-8 is stamped at Hatch 8.

A house that stays unread after two hours has failed the salt contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed crystalliser and no named officer on Monday. The useful inspection is eleven days, not a Sunday photograph. A house left to a Sunday open day had more jammed pans than form SP-8.

Students should not write souvenir salt for the first fitting. A cafe-rail count at noon misses the dawn cut, then the mill budget is cut. Extension two four eight helps only if someone answers the same day.

Please read chapter six. Chapter seven is last term's oyster-bed paper. Next week we compare this pan to a jammed crystalliser on West Pan after Monday. Leave the souvenir cake on Hatch 1.
""".strip()

SALT_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_salt_s4",
        "transcript": SALT_S4,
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


SALT_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the pan is the ______.", "brine rake", ["the brine rake", "rake"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the cut the team packs ______.", "brine", ["the brine"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "salt cart", ["the salt cart", "cart"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Pan 2", ["pan 2"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form SP-8 is stamped at ______.", "Hatch 8", ["hatch 8"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "salt contract", ["the salt contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "11", ["eleven", "eleven days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Brine rake", "B Souvenir salt", "C Brine", "D Salt cart"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed crystalliser: call extension", "248", ["two four eight"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter six", "C Chapter seven", "D Form SP-8 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


SALT_AUDIO = [
    {**SALT_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**SALT_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**SALT_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**SALT_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

SALT_QUESTIONS = [
    *_renumber(SALT_SHORT_QUESTIONS, 1, 1),
    *_renumber(SALT_MAP_QUESTIONS, 11, 2),
    *_renumber(SALT_CLASS_QUESTIONS, 21, 3),
    *_renumber(SALT_SUMMARY_QUESTIONS, 31, 4),
]
