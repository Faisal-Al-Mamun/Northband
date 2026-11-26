"""Deterministic IELTS Reading/Listening answer grading — no LLM."""

from __future__ import annotations

import re
from typing import Any


# Question types whose rubric is "NO MORE THAN n WORDS AND/OR A NUMBER".
# A figure does not use one of those word slots. A number written in words does.
_NUMBER_AND_WORDS = {
    "short_answer",
    "table_completion",
    "note_completion",
    "form_completion",
    "diagram_label",
    "flowchart_completion",
}
_NUMBER_TOKEN = re.compile(r"^[£$€]?\d+(?:[.:]\d+)?(?:st|nd|rd|th|%|p)?$", re.IGNORECASE)


def _is_number_token(token: str) -> bool:
    bare = token.strip().strip(".,;:()[]")
    return bool(_NUMBER_TOKEN.fullmatch(bare))


def ielts_word_count(value: str, *, allows_number: bool = False) -> int:
    """Count words the way a Listening/Reading completion is marked.

    Hyphenated compounds count as one word. A thousands separator does not
    split a number into extra words. When the rubric allows a number, one
    figure (15, £15, 15th, 9.30) does not use a word slot. A second figure
    does, and a number written in words ("fifteen") always counts as a word.
    """
    text = str(value or "").strip().lower().replace("\u00a0", " ")
    text = re.sub(r"(?<=\d)[, ](?=\d{3}\b)", "", text)
    words = [word for word in text.split() if re.search(r"[a-z0-9]", word)]
    if not allows_number:
        return len(words)
    skipped = False
    count = 0
    for word in words:
        if not skipped and _is_number_token(word):
            skipped = True
            continue
        count += 1
    return count


def normalize_answer(value: Any, *, strip_articles: bool = True) -> str:
    text = str(value or "").strip().lower().replace("\u00a0", " ")
    text = text.replace("’", "'").replace("`", "'")
    text = re.sub(r"(?<=\d)[, ](?=\d{3}\b)", "", text)
    text = re.sub(r"\ba\.?\s*m\.?\b", "am", text)
    text = re.sub(r"\bp\.?\s*m\.?\b", "pm", text)
    text = re.sub(r"[^\w\s'\-/]", " ", text)
    text = re.sub(r"(\d)([a-z])", r"\1 \2", text)
    text = re.sub(r"([a-z])(\d)", r"\1 \2", text)
    text = re.sub(r"\s+", " ", text).strip()
    if strip_articles:
        text = re.sub(r"^(a|an|the)\s+", "", text)
    text = text.replace("-", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _letter_aliases(qtype: str, canonical: str) -> list[str]:
    """Map A/B/C radio letters to TFNG / YNNG keys (computer-delivered UI)."""
    key = normalize_answer(canonical, strip_articles=False)
    if qtype == "tfng":
        if key == "true":
            return ["A", "T", "TRUE"]
        if key == "false":
            return ["B", "F", "FALSE"]
        if key == "not given":
            return ["C", "NG", "NOT GIVEN"]
    if qtype == "ynng":
        if key == "yes":
            return ["A", "Y", "YES"]
        if key == "no":
            return ["B", "N", "NO"]
        if key == "not given":
            return ["C", "NG", "NOT GIVEN"]
    return []


def _letter_set(value: Any) -> set[str]:
    if isinstance(value, (list, tuple, set)):
        parts = [str(item) for item in value]
    else:
        parts = re.split(r"[,/;|\s]+", str(value or ""))
    letters = set()
    for part in parts:
        token = part.strip().upper()
        if re.fullmatch(r"[A-H]", token):
            letters.add(token)
        elif token:
            match = re.match(r"^([A-H])\b", token)
            if match:
                letters.add(match.group(1))
    return letters


def _matches(candidate: str, canonical: str, variants: list[str], norms: dict[str, Any]) -> bool:
    strip_articles = bool(norms.get("strip_articles", True))
    left = normalize_answer(candidate, strip_articles=strip_articles)
    pool = [canonical, *variants]
    return left in {normalize_answer(item, strip_articles=strip_articles) for item in pool if item is not None}


def grade_item(
    *,
    qtype: str,
    student_answer: Any,
    canonical: str,
    variants: list[str] | None = None,
    normalization: dict[str, Any] | None = None,
    multi_blank: dict[str, Any] | None = None,
    word_limit: int | None = None,
    marks: int = 1,
) -> dict[str, Any]:
    variants = variants or []
    norms = normalization or {}
    multi = multi_blank or {}

    if qtype in {"multi_blank", "table_completion"} and multi.get("blanks"):
        blanks = multi["blanks"]
        answers = student_answer if isinstance(student_answer, dict) else {}
        earned = 0
        details = []
        for blank in blanks:
            key = str(blank.get("id") or blank.get("key") or "")
            got = answers.get(key, "")
            ok = _matches(got, blank.get("canonical", ""), blank.get("variants") or [], norms)
            if ok:
                earned += int(blank.get("marks") or 1)
            details.append({"blank": key, "correct": ok, "given": got})
        total = sum(int(b.get("marks") or 1) for b in blanks) or marks
        return {
            "correct": earned == total,
            "earned_marks": earned,
            "max_marks": total,
            "details": details,
        }

    if qtype.startswith("matching") and isinstance(student_answer, dict) and multi.get("pairs"):
        pairs = multi["pairs"]
        earned = 0
        details = []
        for pair in pairs:
            key = str(pair.get("id") or pair.get("left") or "")
            got = student_answer.get(key, "")
            ok = _matches(got, pair.get("canonical", ""), pair.get("variants") or [], norms)
            if ok:
                earned += int(pair.get("marks") or 1)
            details.append({"pair": key, "correct": ok, "given": got})
        total = sum(int(p.get("marks") or 1) for p in pairs) or marks
        return {
            "correct": earned == total,
            "earned_marks": earned,
            "max_marks": total,
            "details": details,
        }

    if word_limit and isinstance(student_answer, str):
        allows_number = qtype in _NUMBER_AND_WORDS
        if ielts_word_count(student_answer, allows_number=allows_number) > word_limit:
            return {
                "correct": False,
                "earned_marks": 0,
                "max_marks": marks,
                "details": {"reason": "word_limit", "limit": word_limit},
            }

    if qtype == "mcq_multi":
        need = _letter_set(canonical)
        if not need:
            for item in variants:
                need |= _letter_set(item)
        got = _letter_set(student_answer)
        total = max(len(need), marks, 2)
        # One mark per correct letter. An extra letter makes the whole item wrong,
        # which is how a "choose TWO" box is marked when three letters are given.
        if not need or len(got) > len(need):
            earned = 0
        else:
            earned = len(need & got)
        return {
            "correct": bool(need) and got == need,
            "earned_marks": earned,
            "max_marks": total,
            "details": {"need": sorted(need), "got": sorted(got)},
        }

    extra = _letter_aliases(qtype, canonical)
    ok = _matches(student_answer, canonical, [*variants, *extra], norms)
    return {
        "correct": ok,
        "earned_marks": marks if ok else 0,
        "max_marks": marks,
        "details": {},
    }


def grade_attempt(
    questions: list[dict[str, Any]],
    answers: dict[str, Any],
) -> dict[str, Any]:
    """questions: list of dicts with id, qtype, marks, word_limit, answer_key fields."""
    per_item: list[dict[str, Any]] = []
    earned = 0
    maximum = 0
    by_type: dict[str, dict[str, int]] = {}

    for question in questions:
        qid = str(question["id"])
        key = question.get("answer_key") or {}
        result = grade_item(
            qtype=question.get("qtype", "short_answer"),
            student_answer=answers.get(qid, answers.get(str(question.get("number")), "")),
            canonical=str(key.get("canonical", "")),
            variants=list(key.get("acceptable_variants") or []),
            normalization=dict(key.get("normalization") or {}),
            multi_blank=dict(key.get("multi_blank") or {}),
            word_limit=question.get("word_limit"),
            marks=int(question.get("marks") or 1),
        )
        earned += result["earned_marks"]
        maximum += result["max_marks"]
        qtype = question.get("qtype", "unknown")
        bucket = by_type.setdefault(qtype, {"correct": 0, "total": 0})
        bucket["total"] += 1
        if result["correct"]:
            bucket["correct"] += 1
        per_item.append(
            {
                "question_id": qid,
                "number": question.get("number"),
                "qtype": qtype,
                "skill_tags": question.get("skill_tags") or [],
                "stem": question.get("stem"),
                "given": answers.get(qid, answers.get(str(question.get("number")), "")),
                "canonical": key.get("canonical"),
                "key_version": key.get("key_version", 1),
                **result,
            }
        )

    misses = [item for item in per_item if not item["correct"]]
    return {
        "earned_marks": earned,
        "max_marks": maximum or 40,
        "raw_correct": sum(1 for item in per_item if item["correct"]),
        "question_count": len(per_item),
        "by_type": by_type,
        "per_item": per_item,
        "misses": misses,
    }
