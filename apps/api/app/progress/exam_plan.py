"""Exam-date weekly plan. Pure so it can be tested without the API stack."""

from __future__ import annotations


_QTYPE_DETAILS = {
    "note_completion": "Complete the notes sheet — it is not a boxed form. Copy the last label.",
    "form_completion": "Complete the form. Copy the last name or number you hear.",
    "table_completion": "Complete the table. Write the last time, price, or code.",
    "flowchart_completion": "Follow the flowchart. Write the last stage label.",
    "map_label": "Use the map landmarks. Write the last place you hear.",
    "diagram_label": "Label the diagram from the recording or passage.",
    "matching_information": "Match each paragraph to the information. Scan for unique details.",
    "summary_completion": "Complete the summary from the lecture or passage.",
    "sentence_completion": "Finish each sentence with words from the recording or passage.",
    "short_answer": "Answer in the word limit. Copy the last name or number.",
    "ynng": "Decide Yes / No / Not Given from the writer's claims, not your view.",
    "tfng": "Decide True / False / Not Given from the passage only.",
    "mcq_multi": "Choose TWO letters. Both must be correct for the mark.",
    "matching_headings": "Choose one heading per paragraph. You may use each heading only once.",
    "matching_sentence_endings": "Complete each sentence with an ending. You may use each ending only once.",
    "matching_features": "Match each item. Check whether letters may be reused.",
    "completion": "Finish each sentence with words from the recording or passage.",
}


def _skill_href(skill: str, qtype: str | None = None) -> str:
    if skill not in {"listening", "reading", "writing", "speaking"}:
        return "/app/writing"
    href = f"/app/{skill}"
    if qtype and skill in {"listening", "reading"}:
        return f"{href}?qtype={qtype}"
    return href


def weakest_focus(
    skills: list[dict],
    type_accuracy: dict | None = None,
) -> tuple[str | None, str | None]:
    """Pick the recency-weighted weakest skill, then its weakest question type."""
    scored: list[tuple[str, float]] = []
    for row in skills:
        band = row.get("recency_band")
        if band is None:
            band = row.get("latest_band")
        if band is None:
            continue
        scored.append((str(row.get("skill") or ""), float(band)))
    if not scored:
        return None, None
    skill_name = min(scored, key=lambda item: (item[1], item[0]))[0]
    weakest_qtype = None
    typed = [
        bucket
        for bucket in (type_accuracy or {}).values()
        if isinstance(bucket, dict)
        and bucket.get("skill") == skill_name
        and int(bucket.get("total") or 0) > 0
    ]
    if typed:
        worst = min(typed, key=lambda item: item["correct"] / item["total"])
        weakest_qtype = str(worst.get("qtype") or "") or None
    return skill_name, weakest_qtype


def _repair_detail(skill: str, qtype: str | None = None) -> str:
    if qtype and qtype in _QTYPE_DETAILS:
        return _QTYPE_DETAILS[qtype]
    if skill == "writing":
        return "One Task 2 with a clear position, a conclusion, and at least one example."
    if skill == "speaking":
        return "Three Part 1 topics, a two-minute cue card, then two Part 3 questions."
    return "One focused drill on the weakest latest band."


def exam_week_plan(
    days_to_exam: int,
    weakest: str | None = None,
    weakest_qtype: str | None = None,
) -> list[dict[str, str | int]]:
    skill = weakest or "writing"
    if days_to_exam <= 0:
        return []
    if days_to_exam <= 7:
        return [
            {
                "title": "Full mock",
                "detail": "Sit one unused four-skill mock under exam clocks.",
                "minutes": 170,
                "href": "/app/mock",
                "skill": "mock",
            },
            {
                "title": f"Repair {skill}",
                "detail": _repair_detail(skill, weakest_qtype),
                "minutes": 40,
                "href": _skill_href(skill, weakest_qtype),
                "skill": skill,
            },
            {
                "title": "Cue-card timing",
                "detail": "Part 2 at two minutes, then two Part 3 questions.",
                "minutes": 15,
                "href": "/app/speaking",
                "skill": "speaking",
            },
        ]
    if days_to_exam <= 21:
        return [
            {
                "title": "Timed paper",
                "detail": "Sit one unused Listening or Reading exam paper.",
                "minutes": 60,
                "href": "/app/listening" if skill == "listening" else "/app/reading",
                "skill": "listening" if skill == "listening" else "reading",
            },
            {
                "title": "Writing block",
                "detail": "Task 1 and Task 2 in one 60-minute sitting.",
                "minutes": 60,
                "href": "/app/writing",
                "skill": "writing",
            },
            {
                "title": f"Weakest skill: {skill}",
                "detail": _repair_detail(skill, weakest_qtype),
                "minutes": 40,
                "href": _skill_href(skill, weakest_qtype),
                "skill": skill,
            },
            {
                "title": "Speaking Parts 1–3",
                "detail": "Three Part 1 topics, one cue card, four Part 3 questions.",
                "minutes": 20,
                "href": "/app/speaking",
                "skill": "speaking",
            },
        ]
    return [
        {
            "title": "Timed paper",
            "detail": "Sit one unused Listening or Reading exam paper.",
            "minutes": 60,
            "href": "/app/listening" if skill == "listening" else "/app/reading",
            "skill": "listening" if skill == "listening" else "reading",
        },
        {
            "title": f"Weakest skill: {skill}",
            "detail": _repair_detail(skill, weakest_qtype),
            "minutes": 40,
            "href": _skill_href(skill, weakest_qtype),
            "skill": skill,
        },
        {
            "title": "Writing Task 2",
            "detail": "One essay with a clear position, a conclusion, and at least one example.",
            "minutes": 45,
            "href": "/app/writing",
            "skill": "writing",
        },
        {
            "title": "Vocabulary upgrades",
            "detail": "Review due cards from your Writing/Speaking feedback (weak → stronger).",
            "minutes": 15,
            "href": "/app/vocab",
            "skill": "vocabulary",
        },
        {
            "title": "Speaking Part 2+3",
            "detail": "Full cue card plus four abstract questions.",
            "minutes": 20,
            "href": "/app/speaking",
            "skill": "speaking",
        },
        {
            "title": "Coach strategy lesson",
            "detail": "One focused lesson on your weakest question type or criterion.",
            "minutes": 20,
            "href": "/app/coach",
            "skill": "coach",
        },
    ]
