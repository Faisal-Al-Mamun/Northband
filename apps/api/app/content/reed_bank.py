"""Unique IELTS listening paper: reed-fen table, flowchart, classification, lecture summary."""

from __future__ import annotations

REED_S1 = """
Narrator: You will hear a cutter and a clerk completing a reed-fen issue table. Look at questions 1 to 10 and the table. You now have some time to look at the questions.

Clerk: North Fen issue desk, this is Idris. Keep the table open. This is a table, not a boxed form, and the times I give you are the last ones you should write. If you rang for the souvenir-reed photograph queue, hang up. That rail is a gift-shop sheaf, not a fen week. I will not copy a cafe tag onto this table.

Cutter: First row is Cut 6?

Clerk: Yes. That desk opens the first weekday cut at three twenty in the afternoon. It does not open on Mondays. Monday is the gift-shop photograph, not a cut. A website scan after twelve hundred is not a booking for Cut 6.

Cutter: Three twenty, closed Monday. I'll spell my name for the table. It's Bodil — B-O-D-I-L. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Bodil. The kit is RF-9. A weft cone is not a reed knife. The bound sheaf is two pounds eighty, not the old two-pound-forty price. The old price is still on a souvenir sheaf by the cafe. Do not copy that sheaf.

Cutter: RF-9, two pounds eighty. And the fen floor?

Clerk: Last cut is twelve ten from Cut 6, not Cut 1. Cut 1 is last year's lamp store. If you write Cut 1 you will miss the last cut. Mark the punt with a russet flag. A white flag is a yacht trap.

Cutter: Twelve ten, Cut 6, russet. If a sheaf is jammed?

Clerk: Services pause. Call zero seven seven zero zero, four zero nine, four zero nine for the next card. Do not wait at the souvenir reed after twelve fifteen. Maps are on the fen board, not at the cafe. Bags stay free if they stay on the sheaf shelf. A bag on the knife is removed.

Cutter: Fen board, sheaf shelf. I'll see you at three twenty, Idris. I'll keep the souvenir reed off the knife. If a sheaf jams after two hours, log it at Hatch 7 the same night, not on a cafe leaflet.
""".strip()

REED_TABLE = {
    "id": "reed-fen-issue",
    "title": "North Fen — issue times",
    "headers": ["Place", "Detail"],
}

REED_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_reed_s1",
        "transcript": REED_S1,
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


def _table(base: dict, field: str) -> dict:
    options = dict(base.get("options") or {})
    options["table"] = {**REED_TABLE, "field": field}
    base["qtype"] = "table_completion"
    base["options"] = options
    return base


REED_TABLE_QUESTIONS = [
    {**_table(_short("Cut 6 first cut", "3:20", ["3.20", "03:20"], 1, ["table_completion", "section1"]), "Cut 6 — first cut"), "number": 1, "audio_order": 1},
    {**_table(_short("Cut 6 closed day", "Monday", ["Mondays", "Mon"], 1, ["table_completion", "section1"]), "Cut 6 — closed"), "number": 2, "audio_order": 1},
    {**_table(_short("Lead cutter", "Bodil", ["bodil"], 1, ["table_completion", "section1", "spelling"]), "Lead"), "number": 3, "audio_order": 1},
    {**_table(_short("Kit code", "RF-9", ["rf-9", "RF9"], 1, ["table_completion", "section1"]), "Kit"), "number": 4, "audio_order": 1},
    {**_table(_short("Bound sheaf price", "2.80", ["£2.80", "2.80 pounds"], 1, ["table_completion", "section1", "numbers"]), "Bound sheaf"), "number": 5, "audio_order": 1},
    {**_table(_short("Fen floor last cut", "12:10", ["12.10"], 1, ["table_completion", "section1"]), "Fen floor — last cut"), "number": 6, "audio_order": 1},
    {**_table(_short("Collect the last card from", "Cut 6", ["cut 6", "6"], 2, ["table_completion", "section1"]), "Fen floor — cut"), "number": 7, "audio_order": 1},
    {**_table(_short("Marker colour", "russet", ["russet flag"], 1, ["table_completion", "section1"]), "Marker"), "number": 8, "audio_order": 1},
    {**_table(_short("Phone number for the next card", "07700409409", ["07700 409409", "07700 409 409"], 1, ["table_completion", "section1", "numbers"]), "Jam — phone"), "number": 9, "audio_order": 1},
    {**_table(_short("Where the maps are", "fen board", ["the fen board"], 2, ["table_completion", "section1"]), "Maps"), "number": 10, "audio_order": 1},
]


REED_S2 = """
Narrator: You will hear a lecture on how a night reed-fen takes a reed from the cut to the hatch. Look at the flow-chart and questions 1 to 10.

Lecturer: A reed path is a fitted sequence, not souvenir reed left on a cafe rail. I will name the stages in order so you can complete the chart, and I will name the traps as I go. A fen that photographs well can still sit wet. North Fen is a working cut, not a sheaf shop. If you copy a cafe leaflet into this chart I will send it back.

First the cutter cuts a reed. Do not write souvenir reed. A sheaf on that cut is how tourist boards photograph North Fen. Then the team binds sheaves. That bind should sit in Cut 6. If you skip the bind the reed snaps on the next thaw. A skipped bind looks tidy in a brochure because the camera never waits for the soak.

Next the soak takes the load. After that they stack Hatch 7. Finally they close the fen gate. Collect the card from Hatch 7. If the reed is missing, the fen will not keep. A closed gate is not theatre. It is the last object that still holds a wet night after Tuesday. Weather is the story tourist boards like. The failure is usually a jammed sheaf and no named officer on Tuesday.

Students should not write souvenir reed for the first stage. A useful inspection lasts sixteen days, not a Sunday photograph. A fen left to a Sunday lantern show had more jammed sheaves than form RF-9. Form RF-9 names the reed, the soak, and the hatch. A lantern show names a queue. If a sheaf jams after two hours, log it at Hatch 7 the same night. A website scan after 20:00 is not a log.

Please read chapter thirteen. Chapter twelve is last term's lime-kiln paper. Next week we compare this path to a jammed sheaf on North Fen that sat wet after Tuesday. Leave the souvenir sheaf on the cafe rail and write the stages before you walk to Cut 6. A cutter who arrives at three twenty still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed sheaf.
""".strip()

REED_FLOW = {
    "id": "reed-fen-path",
    "title": "How a night reed-fen takes a reed from the cut to Hatch 7",
    "steps": [
        {"id": "s1", "label": "Cut a reed", "blank": True},
        {"id": "s2", "label": "Bind sheaves", "blank": True},
        {"id": "s3", "label": "Soak the load", "blank": True},
        {"id": "s4", "label": "Stack Hatch 7", "blank": True},
        {"id": "s5", "label": "Close the fen gate", "blank": True},
        {"id": "s6", "label": "Log at Hatch 7", "blank": False},
    ],
}

REED_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_reed_s2",
        "transcript": REED_S2,
    }
]


def _flow(base: dict) -> dict:
    options = dict(base.get("options") or {})
    options["flowchart"] = REED_FLOW
    base["qtype"] = "flowchart_completion"
    base["options"] = options
    return base


REED_FLOW_QUESTIONS = [
    {**_flow(_comp("First, cutters cut a ______.", "reed", ["a reed"], ["flowchart_completion", "section2"])), "number": 1, "audio_order": 1},
    {**_flow(_comp("Then they bind ______.", "sheaves", ["the sheaves"], ["flowchart_completion", "section2"])), "number": 2, "audio_order": 1},
    {**_flow(_comp("Next the ______ takes the load.", "soak", ["the soak"], ["flowchart_completion", "section2"])), "number": 3, "audio_order": 1},
    {**_flow(_comp("After that they stack ______.", "Hatch 7", ["hatch 7"], ["flowchart_completion", "section2"])), "number": 4, "audio_order": 1},
    {**_flow(_short("Finally they close the", "fen gate", ["the fen gate", "gate"], 2, ["flowchart_completion", "section2"])), "number": 5, "audio_order": 1},
    {**_flow(_short("Collect the card from", "Hatch 7", ["hatch 7"], 2, ["flowchart_completion", "section2"])), "number": 6, "audio_order": 1},
    {**_flow(_comp("If the reed is missing, the fen will not ______.", "keep", ["not keep"], ["flowchart_completion", "section2"])), "number": 7, "audio_order": 1},
    {**_flow(_mcq("Students should not write which label for the first stage?", ["A Cut a reed", "B Souvenir reed", "C Bind sheaves", "D Soak the load"], "B", ["flowchart_completion", "section2"])), "number": 8, "audio_order": 1},
    {**_flow(_short("Useful inspection, in days", "16", ["sixteen", "sixteen days"], 1, ["flowchart_completion", "section2", "numbers"])), "number": 9, "audio_order": 1},
    {**_flow(_mcq("Students should read:", ["A A brochure", "B Chapter thirteen", "C Chapter twelve", "D Form RF-9 only"], "B", ["flowchart_completion", "section2"])), "number": 10, "audio_order": 1},
]


REED_S3 = """
Narrator: You will hear a tutor and two cutters classifying jobs on a fen week. First you have some time to look at questions 1 to 10. You may use any letter more than once.

Tutor: Bodil, Tomasz — name the jobs before Tuesday. I write the method. I will not swap that page. Souvenir reed is not a method section.

Bodil: I'll take the fen-team list. The fen team cuts the reeds. Tomasz maps who binds the sheaf. I will not swap those jobs. If the clock file is late I still keep the cut with the fen team.

Tomasz: Yes. The sheaf team binds the sheaf. I will not swap the sheaf. The hut cook stays at the watch hut. The sheaf team also logs form RF-9, not a cafe leaflet.

Tutor: Good. I check the word limit. Bodil presents first. Do not write souvenir reed for the first stage. The knife is on the chart, not a postcard.

Bodil: If the sheaf is jammed?

Tutor: Call extension four zero nine. Form RF-9 stays with the sheaf team. The Sunday lantern show is not the inspection. A named officer on Tuesday is the inspection.

Tomasz: Who cooks at the hut?

Tutor: The hut cook. The fen team does not film a video before the reed is reported. A souvenir-reed count at noon misses the afternoon cut. If you copy a cafe leaflet into this outline I will send it back. A late clock file is not a reason to send cutters to the gift shop.

Bodil: Understood. We'll send the outline on Monday. Which TWO people may work after 19:00?

Tutor: The fen team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. A website scan after 20:00 is not a named officer. If the sheaf jams after two hours, log it at Hatch 7 the same night, not on a cafe leaflet.

Tomasz: And which TWO things stay at the rope?

Tutor: Knives and spare flags. Coats stay with you. Souvenir reed on the first stage is a trap. Form RF-9 stays with the sheaf team even if the hut cook is late. Read those names back before you leave, then send the outline on Monday. Next week we compare this rota to a jammed sheaf on North Fen after Tuesday. Leave the souvenir sheaf on Hatch 1.
""".strip()

REED_ROLES = [
    "A Fen team",
    "B Sheaf team",
    "C Hut cook",
    "D Tutor",
]

REED_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_reed_s3",
        "transcript": REED_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": REED_ROLES, "unique": False},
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


REED_CLASS_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who cuts the reeds?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who binds the sheaf?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch hut?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form RF-9?", "B"), "number": 5, "audio_order": 1},
    {**_match("Who presents first?", "A"), "number": 6, "audio_order": 1},
    {**_match("Who checks the word limit?", "D"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 19:00?",
        ["A Fen team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Knives", "B Spare flags", "C Souvenir reed", "D Coats", "E Form RF-9"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If the sheaf is jammed, call extension", "409", ["four zero nine"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


REED_S4 = """
Narrator: You will hear a lecture on how a night reed-fen keeps a knife. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night reed-fen is a fitted store, not souvenir reed left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from North Fen. The first fitting at the cut is the reed knife. Do not write souvenir reed. A sheaf on that cut is how tourist boards photograph the house. Immediately after the cut the team packs sheaves. That pack is how a soak keeps until Cut 6. Surplus sheaves leave through the overflow crate only after the card is stamped. The crate is not a picnic box.

A fen punt carries the load. Cities that omit the punt on north fens discover a wet week after the first clear morning. Cut 6 takes the stack. The last fitting is Hatch 7. A website scan after five hundred is not a card. Form RF-9 is stamped at Hatch 7.

A house that stays unread after two hours has failed the reed contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed sheaf and no named officer on Tuesday. The useful inspection is sixteen days, not a Sunday photograph. A house left to a Sunday open day had more jammed sheaves than form RF-9.

Students should not write souvenir reed for the first fitting. A cafe-rail count at noon misses the afternoon cut, then the mill budget is cut. Extension four zero nine helps only if someone answers the same day.

Please read chapter thirteen. Chapter twelve is last term's lime-kiln paper. Next week we compare this fen to a jammed sheaf on North Fen after Tuesday. Leave the souvenir sheaf on Hatch 1. A cutter who arrives at three twenty still has a dry shelf. A cutter who arrives for the Sunday lantern show finds a photograph queue and a jammed sheaf. Weather is the story tourist boards like. The failure is usually a jammed sheaf and no named officer on Tuesday. A house that photographs well can still sit wet. North Fen is a working cut, not a sheaf shop. If you copy a cafe leaflet into this summary I will send it back.
""".strip()

REED_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_reed_s4",
        "transcript": REED_S4,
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


REED_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the cut is the ______.", "reed knife", ["the reed knife", "knife"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the cut the team packs ______.", "sheaves", ["the sheaves"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "fen punt", ["the fen punt", "punt"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Cut 6", ["cut 6"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form RF-9 is stamped at ______.", "Hatch 7", ["hatch 7"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "reed contract", ["the reed contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "16", ["sixteen", "sixteen days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Reed knife", "B Souvenir reed", "C Sheaves", "D Fen punt"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed sheaf: call extension", "409", ["four zero nine"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter thirteen", "C Chapter twelve", "D Form RF-9 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


REED_AUDIO = [
    {**REED_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**REED_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**REED_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**REED_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

REED_QUESTIONS = [
    *_renumber(REED_TABLE_QUESTIONS, 1, 1),
    *_renumber(REED_FLOW_QUESTIONS, 11, 2),
    *_renumber(REED_CLASS_QUESTIONS, 21, 3),
    *_renumber(REED_SUMMARY_QUESTIONS, 31, 4),
]
