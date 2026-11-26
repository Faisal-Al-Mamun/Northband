"""Unique IELTS listening paper: slate-quarry short answers, unique map, unique matching, lecture summary."""

from __future__ import annotations

SLATE_S1 = """
Narrator: You will hear a splitter and a clerk answering short questions about a slate-quarry week. Look at questions 1 to 10. You now have some time to look at the questions.

Clerk: North Gallery hold desk, this is Idris. These are short answers, not a boxed form and not a notes sheet. If you rang for the souvenir-slate photograph queue, hang up. That rail is a gift-shop tile, not a quarry week. I will not copy a cafe tag onto this list.

Splitter: I need a Friday quarry week, not a cafe tile. I'll spell my name first. It's Iorwerth — I-O-R-W-E-R-T-H. Write that spelling, not the visitor tag on the gift-shop door.

Clerk: Iorwerth, thank you. Which gallery should I write? People keep asking me to put souvenir slate on the first line.

Splitter: North Gallery, not the souvenir slate by the cafe. The cafe tile is where the tourist display sits. Do not copy that display. I am splitting a dawn load, not posing for a lantern show.

Clerk: North Gallery. And the kit? I have a postcard rack if you only want a photograph.

Splitter: The kit code is SQ-3. Bring the slate chisel, not a souvenir postcard. The next split is Friday at two forty, on the dry, not the Sunday lantern show at ten. Ten is when families arrive. Two forty is when the adit still holds.

Clerk: Friday two forty. What colour is the marker? A red flag went out with the yacht club last week.

Splitter: Mark the sled with a pewter flag. A red flag is a yacht trap. If an adit is jammed, call extension five nine three. The fee is thirty-eight pounds if you pay today. Do not wait until Sunday; the lantern desk will not take a quarry card.

Clerk: Five nine three, thirty-eight. Which face takes the stack? Face 1 is nearer the cafe.

Splitter: Stack Face 6, not Face 1. Face 1 is last year's lamp store. Do not write souvenir slate for the first stage. Souvenir slate is how the visitor centre photographs a quarry. A quarry that photographs well can still sit wet.

Clerk: Face 6. Where does the log book stay? Some crews leave it on the cafe rail.

Splitter: The log book stays at Adit 4, not in the cafe. The mobile for the next card is zero seven seven zero zero, five nine three, five nine three. Read those answers back before you leave the gallery. If an adit jams after two hours, log it at Adit 4 the same night.

Clerk: Adit 4. I'll see you Friday, Iorwerth. Bring the chisel, not a cafe leaflet. I will keep the list open until two forty.
""".strip()

SLATE_S1_AUDIO = [
    {
        "order": 1,
        "section_label": "section1",
        "accent": "en-GB",
        "stem": "listening_slate_s1",
        "transcript": SLATE_S1,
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


SLATE_SHORT_QUESTIONS = [
    {**_short("Lead splitter", "Iorwerth", ["iorwerth"], 1, ["short_answer", "section1", "spelling"]), "number": 1, "audio_order": 1},
    {**_short("Gallery", "North Gallery", ["north gallery"], 2, ["short_answer", "section1"]), "number": 2, "audio_order": 1},
    {**_short("Kit code", "SQ-3", ["sq-3", "SQ3"], 1, ["short_answer", "section1"]), "number": 3, "audio_order": 1},
    {**_short("Next split day", "Friday", ["friday", "Fri"], 1, ["short_answer", "section1"]), "number": 4, "audio_order": 1},
    {**_short("Arrive at", "2:40", ["2.40", "two forty", "14:40"], 2, ["short_answer", "section1"]), "number": 5, "audio_order": 1},
    {**_short("Marker colour", "pewter", ["pewter flag"], 1, ["short_answer", "section1"]), "number": 6, "audio_order": 1},
    {**_short("Jammed adit: extension", "593", ["five nine three"], 1, ["short_answer", "section1", "numbers"]), "number": 7, "audio_order": 1},
    {**_short("Fee if paid today, in pounds", "38", ["thirty-eight", "38 pounds"], 1, ["short_answer", "section1", "numbers"]), "number": 8, "audio_order": 1},
    {**_short("Stack", "Face 6", ["face 6"], 2, ["short_answer", "section1"]), "number": 9, "audio_order": 1},
    {**_short("Mobile for the next card", "07700593593", ["07700 593593", "07700 593 593"], 3, ["short_answer", "section1", "numbers"]), "number": 10, "audio_order": 1},
]


SLATE_S2 = """
Narrator: You will hear a gallery lead describing the North Gallery yard. Look at questions 1 to 10 and the plan. You now have some time to look at the questions.

Guide: Stay off the souvenir-slate rail. I'm Idris, North Gallery yard walk. A lantern selfie is not a sitting. Keep the plan open. Each letter is used once. If you copy a gift-shop tile onto this plan, the next splitter will lose a chisel.

You come in from the south, off the slate sled. Immediately on your left, labelled A, is the split yard. Collect kit SQ-3 there. Do not bring a gift-shop tile; it fools the next count. The yard is where the Friday split starts, not where the cafe photographs a quarry. Just inside the fence, at B, is the tally post. Wait there if you get separated. A bag hung on the post is how a chisel goes missing. Do not pin a leaflet over the map.

The east edge, on your right as you come in, is the cutting face, labelled C. It is a working face, not a picnic deck. Children must not climb the cutting face. A climbed face is a silent night. If a child is already on the rim, stop the talk and call the cabin. Do not finish the selfie first.

Halfway up the yard, labelled D, is the dressing loft. It is locked after six. A website scan is not a loft. If you arrive after six, wait at the tally post; do not lean on the loft door. At the north end, labelled E, is the watch cabin. The log book stays there. Do not leave a tile on the cabin bench. A tile on that bench is how a wet log is lost.

On the east corner, labelled F, is the slate sled. Do not take drinks onto that sled. A mug on a sled is how dust stains a vest. If you need water, drink at the cabin, not on the sled. On the west fence, labelled G, is the water wheel. Spare chisels stay there, not against the adit. A tile on the adit knocks the first split.

Students should not write souvenir slate for the split yard. Today's inspection starts at two forty. Children must not climb the cutting face. The dressing loft is locked after six. Read those letters back before you leave. If you lose the plan, wait at B, not at the cafe rail.
""".strip()

SLATE_MAP = {
    "id": "slate-quarry-yard",
    "title": "North Gallery yard",
    "places": [
        {"id": "A", "label": "A", "x": 18, "y": 62, "name": "Split yard"},
        {"id": "B", "label": "B", "x": 38, "y": 58, "name": "Tally post"},
        {"id": "C", "label": "C", "x": 72, "y": 48, "name": "Cutting face"},
        {"id": "D", "label": "D", "x": 50, "y": 36, "name": "Dressing loft"},
        {"id": "E", "label": "E", "x": 42, "y": 16, "name": "Watch cabin"},
        {"id": "F", "label": "F", "x": 68, "y": 16, "name": "Slate sled"},
        {"id": "G", "label": "G", "x": 18, "y": 30, "name": "Water wheel"},
    ],
}

SLATE_S2_AUDIO = [
    {
        "order": 1,
        "section_label": "section2",
        "accent": "en-GB",
        "stem": "listening_slate_s2",
        "transcript": SLATE_S2,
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
            "map": SLATE_MAP,
            "choices": [f"{p['id']} {p['name']}" for p in SLATE_MAP["places"]],
            "unique": True,
        },
    }


SLATE_MAP_QUESTIONS = [
    {**_map("Collect kit SQ-3 here", "A"), "number": 1, "audio_order": 1},
    {**_map("Wait here if you get separated", "B"), "number": 2, "audio_order": 1},
    {**_map("Working face children must not climb", "C"), "number": 3, "audio_order": 1},
    {**_map("Locked after six", "D"), "number": 4, "audio_order": 1},
    {**_map("The log book stays here", "E"), "number": 5, "audio_order": 1},
    {**_map("Do not take drinks onto this sled", "F"), "number": 6, "audio_order": 1},
    {**_map("Spare chisels stay here", "G"), "number": 7, "audio_order": 1},
    {**_short("Today's inspection starts at", "2:40", ["2.40", "two forty"], 2, ["short_answer", "section2"]), "number": 8, "audio_order": 1},
    {**_mcq("Children must not climb the:", ["A Tally post", "B Cutting face", "C Watch cabin", "D Water wheel"], "B", ["mcq", "section2"]), "number": 9, "audio_order": 1},
    {**_comp("The dressing loft is locked after ______.", "six", ["6", "6 o'clock"], ["completion", "section2"]), "number": 10, "audio_order": 1},
]


SLATE_S3 = """
Narrator: You will hear a tutor and two splitters matching jobs on a quarry week. First you have some time to look at questions 1 to 10. Each letter is used only once.

Tutor: Iorwerth, Tomasz — name the jobs before Friday. I write the method. I will not swap that page. Souvenir slate is not a method section. If you copy a cafe leaflet into this outline I will send it back.

Iorwerth: I'll take the gallery-team list. The gallery team splits the block. Tomasz maps who dresses the face. I will not swap those jobs. If the clock file is late I still keep the face with the gallery team. A late file is not a reason to send splitters to the gift shop.

Tomasz: Yes. The dress team dresses the face. I will not swap the face. The cabin cook stays at the watch cabin. The named officer logs form SQ-3, not a cafe leaflet. If an adit is jammed, call extension five nine three.

Tutor: Good. I check the word limit. Iorwerth presents first. Students should not write souvenir slate for the first stage. The split yard is on the chart, not a postcard. A useful inspection lasts twenty-three days, not a Sunday photograph. A house left to a Sunday lantern show had more jammed adits than form SQ-3.

Iorwerth: If the adit is jammed after two hours?

Tutor: Call extension five nine three. Form SQ-3 stays with the named officer. The Sunday lantern show is not the inspection. A named officer on Friday is the inspection. Weather is the story tourist boards like. The failure is usually a jammed adit and no named officer.

Tomasz: Who issues souvenir slate tags?

Tutor: The gift-shop clerk. The Saturday photographer must not film a video before the split is reported. A souvenir-slate count at noon misses the dawn split, then the mill budget is cut.

Iorwerth: Understood. We'll send the outline on Thursday. Which TWO people may work after 21:00?

Tutor: The gallery team and a named officer. Tourists with a leaflet cannot. A Sunday lantern show does not count. Gift-shop clerks stay with the tile.

Tomasz: And which TWO things stay at the rope?

Tutor: Spare chisels and spare flags. Coats stay with you. Souvenir slate on the first stage is a trap. Form SQ-3 stays with the named officer, not on the rope. Read those names back before you leave, then send the outline on Thursday.
""".strip()

SLATE_ROLES = [
    "A Gallery team",
    "B Dress team",
    "C Cabin cook",
    "D Tutor",
    "E Named officer",
    "F Gift-shop clerk",
    "G Saturday photographer",
]

SLATE_S3_AUDIO = [
    {
        "order": 1,
        "section_label": "section3",
        "accent": "en-AU",
        "stem": "listening_slate_s3",
        "transcript": SLATE_S3,
    }
]


def _match(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": SLATE_ROLES, "unique": True},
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


SLATE_MATCH_QUESTIONS = [
    {**_match("Who writes the method?", "D"), "number": 1, "audio_order": 1},
    {**_match("Who splits the block?", "A"), "number": 2, "audio_order": 1},
    {**_match("Who dresses the face?", "B"), "number": 3, "audio_order": 1},
    {**_match("Who stays at the watch cabin?", "C"), "number": 4, "audio_order": 1},
    {**_match("Who logs form SQ-3?", "E"), "number": 5, "audio_order": 1},
    {**_match("Who issues souvenir slate tags?", "F"), "number": 6, "audio_order": 1},
    {**_match("Who must not film a video before the split is reported?", "G"), "number": 7, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO people may work after 21:00?",
        ["A Gallery team", "B A named officer", "C Tourists with a leaflet", "D Saturday photographers", "E Gift-shop clerks"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 8, "audio_order": 1},
    {**_mcq_multi(
        "Which TWO things stay at the rope?",
        ["A Spare chisels", "B Spare flags", "C Souvenir slate", "D Coats", "E Form SQ-3"],
        ["A", "B"],
        ["mcq_multi", "section3"],
    ), "number": 9, "audio_order": 1},
    {**_short("If an adit is jammed, call extension", "593", ["five nine three"], 1, ["short_answer", "section3", "numbers"]), "number": 10, "audio_order": 1},
]


SLATE_S4 = """
Narrator: You will hear a lecture on how a night slate-quarry keeps a chisel. Look at the summary and questions 1 to 10. You now have some time to look at the questions.

Lecturer: A night slate-quarry is a fitted store, not souvenir slate left on a cafe rail. I am going to walk the fittings in order so you can complete the summary, and I will name the traps as I go.

You come in from North Gallery. The first fitting at the adit is the slate chisel. Do not write souvenir slate. A tile on that adit is how tourist boards photograph the house. Immediately after the adit the team packs a dressing bench. That pack is how a split keeps until Face 6. Surplus dust leaves through the overflow crate only after the card is stamped. The crate is not a picnic box.

A slate sled carries the load. Cities that omit the sled on north galleries discover a wet week after the first clear morning. Face 6 takes the stack. The last fitting is Adit 4. A website scan after five hundred is not a card. Form SQ-3 is stamped at Adit 4.

A house that stays unread after two hours has failed the slate contract, not the planting list. Weather is the story tourist boards like. The failure is usually a jammed adit and no named officer on Friday. The useful inspection is twenty-three days, not a Sunday photograph. A house left to a Sunday open day had more jammed adits than form SQ-3.

Students should not write souvenir slate for the first fitting. A cafe-rail count at noon misses the afternoon split, then the mill budget is cut. Extension five nine three helps only if someone answers the same day.

Please read chapter eighteen. Chapter seventeen is last term's pilchard-palace paper. Next week we compare this quarry to a jammed adit on North Gallery after Friday. Leave the souvenir tile on Hatch 2. A splitter who arrives at two forty still has a dry shelf. A splitter who arrives for the Sunday lantern show finds a photograph queue and a jammed adit. Weather is the story tourist boards like. The failure is usually a jammed adit and no named officer on Friday. A house that photographs well can still sit wet. North Gallery is a working face, not a tile shop. If you copy a cafe leaflet into this summary I will send it back.
""".strip()

SLATE_S4_AUDIO = [
    {
        "order": 1,
        "section_label": "section4",
        "accent": "en-IE",
        "stem": "listening_slate_s4",
        "transcript": SLATE_S4,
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


SLATE_SUMMARY_QUESTIONS = [
    {**_summary("The first fitting at the adit is the ______.", "slate chisel", ["the slate chisel", "chisel"], ["summary_completion", "section4"]), "number": 1, "audio_order": 1},
    {**_summary("After the adit the team packs a ______.", "dressing bench", ["the dressing bench", "bench"], ["summary_completion", "section4"]), "number": 2, "audio_order": 1},
    {**_summary("A ______ carries the load.", "slate sled", ["the slate sled", "sled"], ["summary_completion", "section4"]), "number": 3, "audio_order": 1},
    {**_summary("The stack sits in ______.", "Face 6", ["face 6"], ["summary_completion", "section4"]), "number": 4, "audio_order": 1},
    {**_summary("Form SQ-3 is stamped at ______.", "Adit 4", ["adit 4"], ["summary_completion", "section4"]), "number": 5, "audio_order": 1},
    {**_summary("A house closed after two hours has failed the ______.", "slate contract", ["the slate contract", "contract"], ["summary_completion", "section4"]), "number": 6, "audio_order": 1},
    {**_short("Useful inspection, in days", "23", ["twenty-three", "twenty-three days"], 1, ["summary_completion", "section4", "numbers"]), "number": 7, "audio_order": 1},
    {**_mcq("Students should not write which label for the first fitting?", ["A Slate chisel", "B Souvenir slate", "C Dressing bench", "D Slate sled"], "B", ["mcq", "section4"]), "number": 8, "audio_order": 1},
    {**_short("Jammed adit: call extension", "593", ["five nine three"], 1, ["short_answer", "section4", "numbers"]), "number": 9, "audio_order": 1},
    {**_mcq("Students should read:", ["A A brochure", "B Chapter eighteen", "C Chapter seventeen", "D Form SQ-3 only"], "B", ["mcq", "section4"]), "number": 10, "audio_order": 1},
]


def _renumber(items: list[dict], start: int, audio_order: int) -> list[dict]:
    out = []
    for offset, item in enumerate(items):
        row = dict(item)
        row["number"] = start + offset
        row["audio_order"] = audio_order
        out.append(row)
    return out


SLATE_AUDIO = [
    {**SLATE_S1_AUDIO[0], "order": 1, "section_label": "section1"},
    {**SLATE_S2_AUDIO[0], "order": 2, "section_label": "section2"},
    {**SLATE_S3_AUDIO[0], "order": 3, "section_label": "section3"},
    {**SLATE_S4_AUDIO[0], "order": 4, "section_label": "section4"},
]

SLATE_QUESTIONS = [
    *_renumber(SLATE_SHORT_QUESTIONS, 1, 1),
    *_renumber(SLATE_MAP_QUESTIONS, 11, 2),
    *_renumber(SLATE_MATCH_QUESTIONS, 21, 3),
    *_renumber(SLATE_SUMMARY_QUESTIONS, 31, 4),
]
