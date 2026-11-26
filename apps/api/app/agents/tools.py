from __future__ import annotations

import re
from typing import Any

WORD_RE = re.compile(r"\b[\w']+\b", re.UNICODE)
SENTENCE_RE = re.compile(r"[^.!?]+[.!?]|[^.!?]+$")
FILLERS = {
    "um",
    "uh",
    "er",
    "erm",
    "like",
    "you know",
    "i mean",
    "kind of",
    "sort of",
    "basically",
}
LINKERS = (
    "however",
    "therefore",
    "although",
    "furthermore",
    "moreover",
    "whereas",
    "consequently",
    "in addition",
    "on the other hand",
    "for example",
    "for instance",
    "firstly",
    "secondly",
    "in conclusion",
    "overall",
    "in contrast",
    "as a result",
    "nevertheless",
)
OVERVIEW_MARKERS = (
    "overall",
    "in general",
    "it is clear",
    "the most",
    "the least",
    "increased",
    "decreased",
    "remained",
    "the highest",
    "the lowest",
)


def word_count(text: str) -> int:
    return len(WORD_RE.findall(text or ""))


def sentence_count(text: str) -> int:
    parts = [part.strip() for part in SENTENCE_RE.findall(text or "") if part.strip()]
    return max(1, len(parts)) if (text or "").strip() else 0


def paragraph_count(text: str) -> int:
    parts = [part for part in re.split(r"\n\s*\n", text or "") if part.strip()]
    return len(parts) or (1 if (text or "").strip() else 0)


def linker_hits(text: str) -> list[str]:
    lowered = (text or "").lower()
    found = [item for item in LINKERS if item in lowered]
    return found


def filler_count(text: str) -> int:
    lowered = f" {(text or "").lower()} "
    total = 0
    for filler in FILLERS:
        total += lowered.count(f" {filler} ")
    return total


def overview_present(text: str, *, module: str = "academic", prompt: str = "") -> bool:
    lower = (text or "").lower()
    # GT Task 1 is a letter — look for purpose / tone markers instead of chart overview.
    if module == "general" or "in your letter" in (prompt or "").lower():
        return any(
            marker in lower
            for marker in ("i am writing", "i'm writing", "dear ", "yours ", "regarding")
        )
    markers = list(OVERVIEW_MARKERS) + [
        "the chart shows",
        "the graph shows",
        "the table shows",
        "the map shows",
        "the diagram shows",
    ]
    return any(marker in lower for marker in markers)


def _prompt_bullets(prompt: str) -> list[str]:
    bullets: list[str] = []
    for raw in re.split(r"(?:•|- |\n)", prompt or ""):
        item = raw.strip(" :.")
        if 12 <= len(item) <= 180:
            bullets.append(item)
    if "in your letter" in (prompt or "").lower():
        clauses = re.split(r",| and ", (prompt or "").split("in your letter", 1)[-1], flags=re.I)
        for clause in clauses:
            cleaned = clause.strip(" :.")
            if 8 <= len(cleaned) <= 120:
                bullets.append(cleaned)
    # de-dupe while preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for item in bullets:
        key = item.lower()
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique[:8]


TWO_PART_RE = re.compile(
    r"discuss both|what problems|what measures|how can they be solved|advantages of this outweigh|advantages and disadvantages",
    re.I,
)


def two_part_kind(prompt: str) -> str | None:
    text = prompt or ""
    if not TWO_PART_RE.search(text):
        return None
    if re.search(r"discuss both", text, re.I):
        return "discuss"
    if re.search(r"advantages|outweigh", text, re.I):
        return "advantage"
    return "problem"


INFORMAL_PROMPT_RE = re.compile(r"\bfriend\b|write to a friend", re.I)
FORMAL_PROMPT_RE = re.compile(
    r"manager|council|company|college|hotel|landlord|employer|organiser|organizer|authority|complaint|application|sir or madam|nursery",
    re.I,
)
INFORMAL_MARKERS_RE = re.compile(
    r"\b(hi |hey |cheers|love,|lots of love|can't wait|thanks a lot|mate\b|see you soon)",
    re.I,
)
FORMAL_MARKERS_RE = re.compile(
    r"dear sir|dear madam|yours faithfully|yours sincerely|i am writing to|i am writing about",
    re.I,
)
OPINION_PROMPT_RE = re.compile(
    r"to what extent|do you agree|give your (own )?opinion|what is your opinion|discuss both",
    re.I,
)
OPINION_RESPONSE_RE = re.compile(
    r"\bi (agree|disagree|think|believe|feel)\b|in my (view|opinion)|from my perspective",
    re.I,
)


def letter_register_expected(prompt: str) -> str | None:
    text = prompt or ""
    if INFORMAL_PROMPT_RE.search(text):
        return "informal"
    if FORMAL_PROMPT_RE.search(text):
        return "formal"
    return None


SIGN_OFF_RE = re.compile(
    r"yours (sincerely|faithfully)|love,|lots of love|cheers|see you soon|best wishes|kind regards|\bbest,",
    re.I,
)


def letter_signed_off(text: str) -> bool:
    return bool(SIGN_OFF_RE.search(text or ""))


LETTER_OPEN_RE = re.compile(r"\b(dear |hi |hello |hey )\b", re.I)
FORMAL_OPEN_RE = re.compile(r"\bdear\b", re.I)


def letter_opened(text: str, expected: str | None = None) -> bool:
    if expected == "formal":
        return bool(FORMAL_OPEN_RE.search(text or ""))
    return bool(LETTER_OPEN_RE.search(text or ""))


def letter_register_ok(prompt: str, response: str) -> bool | None:
    expected = letter_register_expected(prompt)
    if not expected:
        return None
    text = response or ""
    informal = bool(INFORMAL_MARKERS_RE.search(text))
    formal = bool(FORMAL_MARKERS_RE.search(text))
    if expected == "formal":
        return formal and not informal
    return informal or (not formal and bool(re.search(r"dear ", text, re.I)))


def opinion_required(prompt: str) -> bool:
    return bool(OPINION_PROMPT_RE.search(prompt or ""))


def opinion_present(response: str) -> bool:
    return bool(OPINION_RESPONSE_RE.search(response or ""))


TASK1_OPINION_RE = re.compile(
    r"\bi (think|believe|agree|feel|disagree)\b|in my (view|opinion)|personally",
    re.I,
)


def academic_task1_has_opinion(text: str) -> bool:
    return bool(TASK1_OPINION_RE.search(text or ""))


TOPIC_BOILERPLATE = {
    "should",
    "would",
    "could",
    "people",
    "think",
    "extent",
    "agree",
    "disagree",
    "reasons",
    "examples",
    "knowledge",
    "experience",
    "include",
    "relevant",
    "answer",
    "write",
    "words",
    "least",
    "below",
    "following",
    "about",
    "their",
    "there",
    "which",
    "where",
    "these",
    "those",
    "other",
    "others",
    "some",
    "many",
    "more",
    "most",
    "than",
    "that",
    "this",
    "with",
    "from",
    "have",
    "been",
    "being",
    "they",
    "them",
    "your",
    "give",
    "own",
    "both",
    "views",
    "opinion",
    "discuss",
    "what",
    "measures",
    "problems",
    "advantages",
    "disadvantages",
    "outweigh",
    "whether",
    "because",
}


def prompt_content_tokens(prompt: str) -> list[str]:
    tokens = [tok.lower() for tok in WORD_RE.findall(prompt or "") if len(tok) > 5]
    return [tok for tok in tokens if tok not in TOPIC_BOILERPLATE][:12]


def topic_overlap(prompt: str, response: str) -> float | None:
    keys = prompt_content_tokens(prompt)
    if not keys:
        return None
    lowered = (response or "").lower()
    words = [tok.lower() for tok in WORD_RE.findall(response or "")]
    hits = 0
    for tok in keys:
        if tok in lowered:
            hits += 1
            continue
        stem = tok[:4]
        if any(item.startswith(stem) or stem in item for item in words if len(item) >= 4):
            hits += 1
    return round(hits / len(keys), 2)


def is_off_topic(prompt: str, response: str, *, min_words: int = 80) -> bool:
    if word_count(response) < min_words:
        return False
    keys = prompt_content_tokens(prompt)
    if len(keys) < 3:
        return False
    overlap = topic_overlap(prompt, response)
    return overlap is not None and overlap < 0.2


def distinctive_prompt_words(prompt: str) -> list[str]:
    return [
        tok.lower()
        for tok in WORD_RE.findall(prompt or "")
        if len(tok) > 4 and tok.lower() not in TOPIC_BOILERPLATE
    ]


def copied_question(prompt: str, response: str, *, min_words: int = 80) -> bool:
    if word_count(response) < min_words:
        return False
    words = distinctive_prompt_words(prompt)
    if len(words) < 6:
        return False
    essay = " ".join(distinctive_prompt_words(response))
    window = 6
    hits = 0
    total = 0
    for index in range(len(words) - window + 1):
        gram = " ".join(words[index : index + window])
        total += 1
        if gram in essay:
            hits += 1
    return total > 0 and hits / total >= 0.4


SPEAK_BOILERPLATE = TOPIC_BOILERPLATE | {"describe", "explain", "include", "following"}
COMPARE_RE = re.compile(
    r"\b(whereas|while|whilst|compared|higher|lower|more|less|greater|fewer|"
    r"rose|fell|grew|declined|increased|decreased|doubled|halved|similar|"
    r"difference|contrast|however|respectively|than|stayed|dropped|slipped|"
    r"went up|went down|larger|smaller|the same as|as opposed|in contrast)\b",
    re.I,
)
PROCESS_PROMPT_RE = re.compile(
    r"\b(how .+ (is |are |was |were )?(produced|made|closed|reopened|takes|works)|"
    r"diagram shows how|process|stages in)\b",
    re.I,
)
PROCESS_SEQUENCE_RE = re.compile(
    r"\b(first(?:ly)?|then|next|after that|afterwards|subsequently|finally|lastly|"
    r"following this|in the following stage|the next (?:stage|step))\b",
    re.I,
)


def speaking_topic_tokens(prompt: str) -> list[str]:
    tokens = [tok.lower() for tok in WORD_RE.findall(prompt or "") if len(tok) > 3]
    return [tok for tok in tokens if tok not in SPEAK_BOILERPLATE][:12]


def is_speaking_off_topic(prompt: str, response: str, *, min_words: int = 40) -> bool:
    if word_count(response) < min_words:
        return False
    keys = speaking_topic_tokens(prompt)
    if len(keys) < 3:
        return False
    lowered = (response or "").lower()
    words = [tok.lower() for tok in WORD_RE.findall(response or "")]
    hits = 0
    for tok in keys:
        if tok in lowered:
            hits += 1
            continue
        stem = tok[:4]
        if any(item.startswith(stem) or stem in item for item in words if len(item) >= 4):
            hits += 1
    return hits / len(keys) < 0.2


def academic_t1_is_process(prompt: str, visual: dict[str, Any] | None = None) -> bool:
    spec = visual or lookup_visual_for_prompt(prompt)
    if spec and str(spec.get("kind") or "") == "process":
        return True
    return bool(PROCESS_PROMPT_RE.search(prompt or ""))


def has_comparison_language(text: str) -> bool:
    return bool(COMPARE_RE.search(text or ""))


def has_process_sequence(text: str) -> bool:
    return bool(PROCESS_SEQUENCE_RE.search(text or ""))


COLLOQUIAL_RE = re.compile(
    r"\b(gonna|wanna|kinda|gimme|dunno|ain't|yeah|ok so|you know,|i mean,)\b",
    re.I,
)
EXAMPLE_RE = re.compile(
    r"\b(for example|for instance|such as|a study|research (shows|found)|"
    r"in my (own )?(city|hometown|country|school|experience))\b",
    re.I,
)


def colloquial_hits(text: str) -> list[str]:
    return sorted({match.group(0).lower() for match in COLLOQUIAL_RE.finditer(text or "")})


def has_task2_examples(text: str, *, min_words: int = 220) -> bool | None:
    if word_count(text) < min_words:
        return None
    return bool(EXAMPLE_RE.search(text or ""))


def visual_feature_labels(visual: dict[str, Any] | None) -> list[str]:
    if not visual:
        return []
    kind = str(visual.get("kind") or "")
    if kind == "combo":
        labels: list[str] = []
        for panel in visual.get("panels") or []:
            if isinstance(panel, dict):
                labels.extend(visual_feature_labels(panel))
        return labels
    if kind == "process":
        return [str(step.get("label")) for step in visual.get("steps") or [] if step.get("label")]
    if kind == "map":
        places = list(visual.get("before") or visual.get("locations") or []) + list(visual.get("after") or [])
        return [str(place.get("label")) for place in places if place.get("label")]
    x_key = visual.get("xKey") or visual.get("x_key")
    labels = []
    for row in visual.get("rows") or []:
        if not isinstance(row, dict) or not x_key:
            continue
        value = row.get(x_key)
        if value is not None and str(value).strip():
            labels.append(str(value).strip())
    return labels


LOOKUP_BOILERPLATE = TOPIC_BOILERPLATE | {
    "summarise",
    "summarize",
    "information",
    "selecting",
    "reporting",
    "features",
    "comparisons",
    "relevant",
    "below",
    "shows",
    "table",
    "chart",
    "graph",
    "figure",
    "diagram",
    "least",
    "words",
    "write",
    "main",
}


def lookup_visual_for_prompt(prompt: str) -> dict[str, Any] | None:
    text = (prompt or "").lower()
    if not text:
        return None
    try:
        from app.content.prompt_bank import CURATED_WRITING
    except Exception:
        return None
    best: dict[str, Any] | None = None
    best_hits = 0
    for row in CURATED_WRITING:
        if row.get("module") != "academic" or row.get("task") != "task1":
            continue
        visual = (row.get("payload") or {}).get("visual")
        if not isinstance(visual, dict):
            continue
        hay = " ".join(
            [str(row.get("title") or ""), str(row.get("prompt") or ""), str(visual.get("title") or "")]
        ).lower()
        tokens = [tok for tok in WORD_RE.findall(hay) if len(tok) > 4 and tok not in LOOKUP_BOILERPLATE]
        hits = sum(1 for tok in tokens if tok in text)
        if hits > best_hits and hits >= 2:
            best = visual
            best_hits = hits
    return best


def visual_feature_coverage(prompt: str, response: str, visual: dict[str, Any] | None = None) -> dict[str, Any]:
    spec = visual or lookup_visual_for_prompt(prompt)
    labels = visual_feature_labels(spec)
    lowered = (response or "").lower()
    covered = []
    missing = []
    generic = {"corridor", "loop", "route", "line", "group", "total", "year", "source", "stage", "step"}
    for label in labels:
        tokens = [tok for tok in WORD_RE.findall(label.lower()) if len(tok) > 3]
        core = [tok for tok in tokens if tok not in generic] or tokens
        hit = bool(core) and all(tok in lowered for tok in core[:2])
        (covered if hit else missing).append(label)
    return {
        "label_count": len(labels),
        "covered": covered,
        "missing": missing,
        "coverage_ratio": (len(covered) / len(labels)) if labels else None,
    }


CONCLUSION_RE = re.compile(
    r"\b(in conclusion|to conclude|to sum up|in summary|all in all|to summarise|to summarize)\b",
    re.I,
)


def has_conclusion(text: str, *, min_words: int = 220) -> bool | None:
    if word_count(text) < min_words:
        return None
    tail = (text or "")[-500:]
    return bool(CONCLUSION_RE.search(tail))


def part1_too_short(text: str, *, min_words: int = 30) -> bool:
    words = word_count(text)
    return 0 < words < min_words


def part3_too_short(text: str, *, min_words: int = 40) -> bool:
    words = word_count(text)
    return 0 < words < min_words


def part2_too_short(text: str, *, min_words: int = 80) -> bool:
    words = word_count(text)
    return 0 < words < min_words


def part3_too_personal(text: str) -> bool:
    if word_count(text) < 40:
        return False
    lowered = (text or "").lower()
    personal = len(re.findall(r"\b(i|my|me|we|our)\b", lowered))
    abstract = bool(re.search(r"people|society|government|generally|in general|countries|communities", lowered))
    return personal >= 6 and not abstract


CANNED_PHRASES = (
    "in this modern era",
    "in this day and age",
    "double-edged sword",
    "every coin has two sides",
    "it is a well-known fact",
    "with the rapid development",
    "to recapitulate",
    "in a nutshell",
    "last but not least",
    "as we all know",
)

NUMBER_TOKEN_RE = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)")


def canned_phrases(text: str) -> list[str]:
    lowered = (text or "").lower()
    return [phrase for phrase in CANNED_PHRASES if phrase in lowered]


def is_canned_essay(text: str, *, min_words: int = 80) -> bool:
    return word_count(text) >= min_words and len(canned_phrases(text)) >= 2


def weak_paragraphing(text: str, *, task: str, min_words: int | None = None) -> bool:
    words = word_count(text)
    paras = paragraph_count(text)
    if task == "task2":
        return words >= (min_words or 220) and paras < 3
    if task == "task1":
        return words >= (min_words or 160) and paras < 2
    return False


def _as_number_key(value: float) -> str:
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.4f}".rstrip("0").rstrip(".")


def extract_numbers(value: Any) -> list[float]:
    found: list[float] = []
    if isinstance(value, dict):
        for item in value.values():
            found.extend(extract_numbers(item))
    elif isinstance(value, (list, tuple)):
        for item in value:
            found.extend(extract_numbers(item))
    elif isinstance(value, bool):
        return found
    elif isinstance(value, (int, float)):
        found.append(float(value))
    elif isinstance(value, str):
        for match in NUMBER_TOKEN_RE.finditer(value):
            try:
                found.append(float(match.group(1).replace(",", "")))
            except ValueError:
                continue
    return found


def allowed_visual_numbers(prompt: str, visual: dict[str, Any] | None = None) -> set[str]:
    spec = visual or lookup_visual_for_prompt(prompt)
    raw = extract_numbers(prompt) + extract_numbers(spec)
    allowed: set[str] = set()
    for number in raw:
        allowed.add(_as_number_key(number))
        allowed.add(_as_number_key(number * 1000))
        allowed.add(_as_number_key(number * 1_000_000))
        if number >= 1000:
            allowed.add(_as_number_key(number / 1000.0))
    return allowed


def invented_figures(prompt: str, response: str, visual: dict[str, Any] | None = None) -> list[str]:
    allowed = allowed_visual_numbers(prompt, visual)
    invented: list[str] = []
    for match in NUMBER_TOKEN_RE.finditer(response or ""):
        raw = match.group(1)
        try:
            number = float(raw.replace(",", ""))
        except ValueError:
            continue
        if number < 10 and abs(number - round(number)) < 1e-9:
            continue
        if _as_number_key(number) not in allowed:
            invented.append(raw)
    return invented


def chart_figure_keys(prompt: str, visual: dict[str, Any] | None = None) -> set[str]:
    keys: set[str] = set()
    for key in allowed_visual_numbers(prompt, visual):
        try:
            value = float(key)
        except ValueError:
            continue
        if 1500 <= value <= 2100:
            continue
        if value < 10:
            continue
        keys.add(key)
    return keys


def missing_chart_figures(
    prompt: str,
    response: str,
    visual: dict[str, Any] | None = None,
    *,
    min_words: int = 120,
) -> bool:
    chart = chart_figure_keys(prompt, visual)
    if len(chart) < 3 or word_count(response) < min_words:
        return False
    mentioned = 0
    for match in NUMBER_TOKEN_RE.finditer(response or ""):
        try:
            number = float(match.group(1).replace(",", ""))
        except ValueError:
            continue
        if _as_number_key(number) in chart:
            mentioned += 1
    return mentioned < 2


CHART_UNIT_RE = re.compile(
    r"\b(cm|mm|km|centimetres?|centimeters?|kilometres?|kilometers?|percent|per cent|%|"
    r"million|hours?|pounds?|£)\b",
    re.I,
)


def missing_chart_units(
    prompt: str,
    response: str,
    *,
    min_words: int = 120,
) -> bool:
    """True when the prompt names units and an exam-length T1 uses figures without them."""
    if word_count(response) < min_words:
        return False
    if not CHART_UNIT_RE.search(prompt or ""):
        return False
    if not NUMBER_TOKEN_RE.search(response or ""):
        return False
    return not CHART_UNIT_RE.search(response or "")


ADVANTAGE_VERDICT_RE = re.compile(
    r"outweigh|on balance|more important|greater than|the (advantages|benefits) (are|do)|"
    r"i (think|believe) .{0,60}(advantage|benefit)|prefer the",
    re.I,
)
COMPLEX_CLAUSE_RE = re.compile(
    r"\b(although|though|because|since|while|whereas|which|who |if |unless|despite|"
    r"however|therefore|moreover|whereas)\b",
    re.I,
)


def two_part_covered(prompt: str, response: str) -> bool | None:
    kind = two_part_kind(prompt)
    if not kind:
        return None
    lowered = (response or "").lower()
    if kind == "discuss":
        return bool(
            re.search(r"others|on the other|both views|both sides", lowered)
            and re.search(r"i (agree|think|believe|disagree)|in my (view|opinion)", lowered)
        )
    if kind == "advantage":
        sides = bool(
            re.search(r"advantage|benefit", lowered) and re.search(r"disadvantage|drawback|cost|harm", lowered)
        )
        return sides and bool(ADVANTAGE_VERDICT_RE.search(response or ""))
    return bool(
        re.search(r"problem|cause|pressure|strain", lowered)
        and re.search(r"measure|solution|should|can reduce|need", lowered)
    )


def has_complex_syntax(text: str, *, min_words: int = 220) -> bool | None:
    if word_count(text) < min_words:
        return None
    return bool(COMPLEX_CLAUSE_RE.search(text or ""))


def bullet_coverage(prompt: str, response: str) -> dict[str, Any]:
    bullets = _prompt_bullets(prompt)
    lowered = (response or "").lower()
    covered = []
    missing = []
    for bullet in bullets:
        tokens = [tok for tok in WORD_RE.findall(bullet.lower()) if len(tok) > 4][:6]
        hit = bool(tokens) and sum(1 for tok in tokens if tok in lowered) >= max(1, len(tokens) // 2)
        (covered if hit else missing).append(bullet)
    return {
        "bullet_count": len(bullets),
        "covered": covered,
        "missing": missing,
        "coverage_ratio": (len(covered) / len(bullets)) if bullets else None,
    }


def analyze_text(*, text: str, skill: str, module: str, task: str, prompt: str) -> dict[str, Any]:
    words = word_count(text)
    sentences = sentence_count(text)
    avg = round(words / sentences, 1) if sentences else 0.0
    linkers = linker_hits(text)
    expected = 150 if task == "task1" else 250 if skill == "writing" else None
    speaking_coverage = bullet_coverage(prompt, text) if skill == "speaking" and task in {"part2", "full"} else None
    payload: dict[str, Any] = {
        "word_count": words,
        "sentence_count": sentences,
        "paragraph_count": paragraph_count(text),
        "avg_sentence_length": avg,
        "linkers_found": linkers,
        "linker_count": len(linkers),
        "expected_min_words": expected,
        "under_length": bool(expected and words < expected),
        "filler_count": filler_count(text) if skill == "speaking" else 0,
        "filler_per_100_words": round((filler_count(text) / words) * 100, 1) if skill == "speaking" and words else 0,
        "pause_markers": (text or "").count("...") + (text or "").count("—") if skill == "speaking" else 0,
        "overview_present": overview_present(text, module=module, prompt=prompt)
        if skill == "writing" and task == "task1"
        else None,
        "task_coverage": bullet_coverage(prompt, text) if skill == "writing" and task == "task1" else speaking_coverage,
        "module": module,
        "task": task,
        "skill": skill,
        "two_part_prompt": bool(two_part_kind(prompt)) if skill == "writing" and task == "task2" else False,
        "two_part_covered": two_part_covered(prompt, text) if skill == "writing" and task == "task2" else None,
        "letter_register_expected": letter_register_expected(prompt)
        if skill == "writing" and module == "general" and task == "task1"
        else None,
        "letter_register_ok": letter_register_ok(prompt, text)
        if skill == "writing" and module == "general" and task == "task1"
        else None,
        "letter_signed_off": letter_signed_off(text)
        if skill == "writing" and module == "general" and task == "task1" and word_count(text) >= 80
        else None,
        "letter_opened": letter_opened(text, letter_register_expected(prompt))
        if skill == "writing" and module == "general" and task == "task1" and word_count(text) >= 80
        else None,
        "opinion_required": opinion_required(prompt) if skill == "writing" and task == "task2" else False,
        "opinion_present": opinion_present(text)
        if skill == "writing" and task == "task2" and opinion_required(prompt)
        else None,
        "task1_personal_opinion": academic_task1_has_opinion(text)
        if skill == "writing" and module == "academic" and task == "task1"
        else False,
        "topic_overlap": topic_overlap(prompt, text) if skill == "writing" and task == "task2" else None,
        "off_topic": (
            is_off_topic(prompt, text)
            if skill == "writing" and task == "task2"
            else is_speaking_off_topic(prompt, text)
            if skill == "speaking" and task in {"part2", "full"}
            else False
        ),
        "copied_question": copied_question(prompt, text) if skill == "writing" and task == "task2" else False,
        "needs_comparison": (
            skill == "writing"
            and module == "academic"
            and task == "task1"
            and words >= 80
            and not academic_t1_is_process(prompt)
        ),
        "has_comparison": (
            has_comparison_language(text)
            if skill == "writing"
            and module == "academic"
            and task == "task1"
            and words >= 80
            and not academic_t1_is_process(prompt)
            else None
        ),
        "needs_process_sequence": (
            skill == "writing"
            and module == "academic"
            and task == "task1"
            and words >= 80
            and academic_t1_is_process(prompt)
        ),
        "has_process_sequence": (
            has_process_sequence(text)
            if skill == "writing"
            and module == "academic"
            and task == "task1"
            and words >= 80
            and academic_t1_is_process(prompt)
            else None
        ),
        "part1_too_short": part1_too_short(text) if skill == "speaking" and task == "part1" else False,
        "part2_too_short": part2_too_short(text) if skill == "speaking" and task == "part2" else False,
        "part3_too_short": part3_too_short(text) if skill == "speaking" and task in {"part3", "full"} else False,
        "part3_too_personal": part3_too_personal(text) if skill == "speaking" and task in {"part3", "full"} else False,
        "visual_coverage": visual_feature_coverage(prompt, text)
        if skill == "writing" and module == "academic" and task == "task1"
        else None,
        "canned_phrases": canned_phrases(text)
        if (skill == "writing" and task == "task2") or (skill == "speaking" and task in {"part1", "part2", "part3", "full"})
        else [],
        "canned_essay": is_canned_essay(text)
        if skill == "writing" and task == "task2"
        else is_canned_essay(text, min_words=40)
        if skill == "speaking" and task in {"part1", "part2", "part3", "full"}
        else False,
        "has_conclusion": has_conclusion(text) if skill == "writing" and task == "task2" else None,
        "colloquial_hits": colloquial_hits(text) if skill == "writing" and task == "task2" else [],
        "colloquial_english": bool(colloquial_hits(text))
        if skill == "writing" and task == "task2" and words >= 80
        else False,
        "has_examples": has_task2_examples(text) if skill == "writing" and task == "task2" else None,
        "weak_paragraphing": weak_paragraphing(text, task=task) if skill == "writing" else False,
        "invented_figures": invented_figures(prompt, text)
        if skill == "writing" and module == "academic" and task == "task1"
        else [],
        "missing_chart_figures": missing_chart_figures(prompt, text)
        if skill == "writing" and module == "academic" and task == "task1"
        else False,
        "missing_chart_units": missing_chart_units(prompt, text)
        if skill == "writing" and module == "academic" and task == "task1"
        else False,
        "has_complex_syntax": has_complex_syntax(text) if skill == "writing" and task == "task2" else None,
    }
    return payload
