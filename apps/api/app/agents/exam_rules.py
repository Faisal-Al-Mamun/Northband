"""IELTS exam-condition rules applied after specialist analysis (deterministic)."""

from __future__ import annotations

from typing import Any


def apply_exam_ceilings(
    criteria: list[dict[str, Any]],
    *,
    skill: str,
    module: str,
    task: str,
    tools: dict[str, Any] | None,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Cap bands the way an examiner would under hard exam rules.

    Returns updated criteria rows and human-readable warnings.
    """
    tools = tools or {}
    warnings: list[str] = []
    rows = [dict(item) for item in criteria]

    def _cap(name_substr: str, ceiling: float, reason: str) -> None:
        for row in rows:
            name = str(row.get("criterion") or "")
            if name_substr.lower() not in name.lower():
                continue
            try:
                band = float(row.get("band"))
            except (TypeError, ValueError):
                continue
            if band > ceiling:
                row["band"] = ceiling
                note = str(row.get("rationale") or "")
                row["rationale"] = f"{note} [Exam ceiling {ceiling}: {reason}]".strip()
                warnings.append(f"{name} capped at {ceiling} — {reason}")

    if skill == "writing":
        if tools.get("under_length"):
            expected = tools.get("expected_min_words") or (150 if task == "task1" else 250)
            words = tools.get("word_count")
            # Official-style: under length typically prevents 7+ on Task Response/Achievement.
            _cap(
                "Task",
                6.0,
                f"under minimum length ({words}/{expected} words)",
            )
        coverage = tools.get("task_coverage") or {}
        ratio = coverage.get("coverage_ratio")
        if task == "task1" and ratio is not None and ratio < 0.5:
            _cap("Task", 5.5, "fewer than half of the bullet/key features covered")
        if module == "academic" and task == "task1" and tools.get("overview_present") is False:
            _cap("Task", 6.0, "Academic Task 1 missing a clear overview")
        if module == "general" and task == "task1" and tools.get("overview_present") is False:
            # For GT letters, overview_present encodes purpose/tone markers.
            _cap("Task", 6.0, "General Training letter missing clear purpose/tone markers")
        if task == "task2" and tools.get("two_part_prompt") and tools.get("two_part_covered") is False:
            _cap("Task", 6.0, "two-part question: one side or task is missing")
        if module == "general" and task == "task1" and tools.get("letter_register_expected") and tools.get("letter_register_ok") is False:
            _cap("Task", 6.0, "letter register does not match the reader (formal/informal)")
        if module == "general" and task == "task1" and tools.get("letter_signed_off") is False:
            _cap("Task", 6.0, "letter is missing a clear sign-off")
        if module == "general" and task == "task1" and tools.get("letter_opened") is False:
            _cap("Task", 6.0, "letter is missing a clear opening greeting")
        if task == "task2" and tools.get("opinion_required") and tools.get("opinion_present") is False:
            _cap("Task", 6.0, "opinion essay missing a clear personal position")
        if module == "academic" and task == "task1" and tools.get("task1_personal_opinion"):
            _cap("Task", 6.0, "Academic Task 1 includes personal opinion")
        visual_ratio = (tools.get("visual_coverage") or {}).get("coverage_ratio")
        if module == "academic" and task == "task1" and visual_ratio is not None and visual_ratio < 0.5:
            _cap("Task", 5.5, "fewer than half of the chart categories or stages are mentioned")
        if task == "task2" and tools.get("off_topic"):
            _cap("Task", 5.0, "response looks off-topic for the question")
        if task == "task2" and tools.get("copied_question"):
            _cap("Task", 6.0, "the essay copies the question instead of developing a view")
        if task == "task2" and tools.get("canned_essay"):
            _cap("Task", 6.0, "memorised template language with little topic development")
            _cap("Lexical", 6.0, "canned essay phrases instead of topic-specific vocabulary")
        if tools.get("weak_paragraphing"):
            _cap("Coherence", 6.0, "exam-length response is not divided into clear paragraphs")
        if task == "task2" and tools.get("has_conclusion") is False:
            _cap("Coherence", 6.0, "exam-length Task 2 has no clear conclusion")
        invented = tools.get("invented_figures") or []
        if module == "academic" and task == "task1" and invented:
            _cap("Task", 6.0, "figures appear that are not in the chart or diagram")
        if module == "academic" and task == "task1" and tools.get("missing_chart_figures"):
            _cap("Task", 6.0, "Academic Task 1 does not use figures from the chart or table")
        if module == "academic" and task == "task1" and tools.get("missing_chart_units"):
            _cap("Task", 6.0, "Academic Task 1 uses figures without the units shown on the chart")
        if module == "academic" and task == "task1" and tools.get("needs_comparison") and tools.get("has_comparison") is False:
            _cap("Task", 6.0, "Academic Task 1 does not make comparisons where relevant")
        if module == "academic" and task == "task1" and tools.get("needs_process_sequence") and tools.get("has_process_sequence") is False:
            _cap("Task", 6.0, "process diagram does not describe the sequence of stages")
        if task == "task2" and tools.get("colloquial_english"):
            _cap("Lexical", 6.0, "spoken or informal English in an exam-length Task 2")
        if task == "task2" and tools.get("has_examples") is False:
            _cap("Task", 6.0, "exam-length Task 2 has no clear example")
        if task == "task2" and tools.get("has_complex_syntax") is False:
            _cap("Grammatical", 6.0, "exam-length Task 2 uses only simple sentences")

    if skill == "speaking":
        duration = tools.get("duration_seconds")
        wpm = tools.get("words_per_minute")
        # Extremely slow delivery usually cannot sustain band 7+ fluency.
        if isinstance(wpm, (int, float)) and 0 < wpm < 70:
            _cap("Fluency", 6.0, f"very slow delivery (~{wpm:.0f} WPM)")
        if isinstance(wpm, (int, float)) and wpm >= 190 and (tools.get("word_count") or 0) >= 40:
            _cap("Fluency", 6.0, f"rushed delivery (~{wpm:.0f} WPM)")
        if task == "part2" and isinstance(duration, (int, float)):
            if duration < 20:
                _cap("Fluency", 4.0, f"Part 2 long turn too short ({duration:.0f}s)")
            elif duration < 45:
                _cap("Fluency", 5.5, f"Part 2 long turn well under 1–2 minutes ({duration:.0f}s)")
        if task == "full" and isinstance(duration, (int, float)):
            if duration < 180:
                _cap("Fluency", 4.0, f"full interview too short ({duration:.0f}s)")
            elif duration < 360:
                _cap("Fluency", 5.5, f"full interview well under 11–14 minutes ({duration:.0f}s)")
        coverage = tools.get("task_coverage") or {}
        ratio = coverage.get("coverage_ratio")
        if task in {"part2", "full"} and ratio is not None and ratio < 0.5:
            _cap("Fluency", 6.0, "fewer than half of the cue-card points covered")
        if task == "part1" and tools.get("part1_too_short"):
            _cap("Fluency", 5.5, "Part 1 answers are too short to extend")
        if task == "part2" and tools.get("part2_too_short"):
            _cap("Fluency", 5.5, "Part 2 long turn is too short to cover the cue card")
        if task == "part1" and tools.get("canned_essay"):
            _cap("Fluency", 6.0, "Part 1 sounds like a memorised template")
            _cap("Lexical", 6.0, "canned phrases instead of topic-specific vocabulary")
        if task in {"part3", "full"} and tools.get("part3_too_short"):
            _cap("Fluency", 5.5, "Part 3 answers are too short to justify a view")
        if task == "part3" and tools.get("canned_essay"):
            _cap("Fluency", 6.0, "Part 3 sounds like a memorised template")
            _cap("Lexical", 6.0, "canned phrases instead of topic-specific vocabulary")
        if task in {"part2", "full"} and tools.get("canned_essay"):
            _cap("Fluency", 6.0, "Part 2 sounds like a memorised template")
            _cap("Lexical", 6.0, "canned phrases instead of topic-specific vocabulary")
        if task in {"part3", "full"} and tools.get("part3_too_personal"):
            _cap("Fluency", 6.0, "Part 3 stays personal instead of discussing the issue in general")
        if task in {"part2", "full"} and tools.get("off_topic"):
            _cap("Fluency", 5.5, "Part 2 looks off the cue-card topic")
        filler_rate = tools.get("filler_per_100_words")
        if isinstance(filler_rate, (int, float)) and filler_rate >= 12 and (tools.get("word_count") or 0) >= 40:
            _cap("Fluency", 6.0, f"very high filler density ({filler_rate:.0f} per 100 words)")
        if tools.get("pronunciation_is_proxy") or tools.get("pronunciation_has_audio"):
            heard = bool(tools.get("pronunciation_has_audio"))
            suffix = (
                " [Pronunciation uses recording acoustics and a grapheme phone proxy, not a trained examiner.]"
                if heard
                else " [Pronunciation is a text proxy, not a live examiner score.]"
            )
            for row in rows:
                if "pronunciation" in str(row.get("criterion") or "").lower():
                    row["rationale"] = (str(row.get("rationale") or "") + suffix).strip()

        # Acoustic ceilings: still a proxy, but hard-cap when the WAV evidence is weak.
        if tools.get("pronunciation_has_audio"):
            silence = tools.get("acoustic_silence_ratio")
            voiced = tools.get("acoustic_voiced_ratio")
            phone_cov = tools.get("phone_coverage")
            long_pauses = tools.get("acoustic_long_pause_count")
            if isinstance(silence, (int, float)) and silence >= 0.55:
                _cap("Pronunciation", 5.5, f"recording is mostly silence ({silence:.0%})")
            if isinstance(voiced, (int, float)) and voiced > 0 and voiced < 0.25:
                _cap("Pronunciation", 5.5, f"very low voiced ratio ({voiced:.0%})")
            if isinstance(phone_cov, (int, float)) and phone_cov < 0.35 and (tools.get("word_count") or 0) >= 30:
                _cap("Pronunciation", 6.0, f"low prompt-phone coverage ({phone_cov:.0%})")
            if isinstance(long_pauses, (int, float)) and long_pauses >= 8 and (tools.get("word_count") or 0) >= 40:
                _cap("Pronunciation", 6.0, f"many long pauses ({int(long_pauses)})")

    return rows, warnings


def examiner_first_impression(tools: dict[str, Any] | None, skill: str, task: str) -> str:
    """What a trained examiner typically notices in the first half-minute."""
    tools = tools or {}
    notes: list[str] = []
    if skill == "writing":
        words = tools.get("word_count")
        expected = tools.get("expected_min_words")
        if words is not None and expected and words < expected:
            notes.append(f"Length first: {words} words vs {expected}+ expected — Task Response will be limited.")
        elif words is not None:
            notes.append(f"Length looks exam-plausible ({words} words).")
        if task == "task1" and tools.get("overview_present") is False:
            notes.append("No overview / letter purpose markers spotted in the opening.")
        if task == "task1" and (tools.get("task_coverage") or {}).get("missing"):
            missing = (tools.get("task_coverage") or {}).get("missing") or []
            notes.append(f"Possible uncovered bullets: {', '.join(missing[:3])}.")
        if task == "task2" and tools.get("two_part_prompt") and tools.get("two_part_covered") is False:
            notes.append(
                "Two-part question: one side, task, or outweigh verdict looks missing — Task Response will be limited."
            )
        if task == "task1" and tools.get("letter_register_expected") and tools.get("letter_register_ok") is False:
            notes.append("Letter register looks wrong for the reader — Task Achievement will be limited.")
        if task == "task1" and tools.get("letter_signed_off") is False:
            notes.append("The letter has no sign-off — Task Achievement will be limited.")
        if task == "task1" and tools.get("letter_opened") is False:
            notes.append("The letter has no greeting — Task Achievement will be limited.")
        if task == "task2" and tools.get("opinion_required") and tools.get("opinion_present") is False:
            notes.append("Opinion essay: no clear personal position — Task Response will be limited.")
        if task == "task1" and tools.get("task1_personal_opinion"):
            notes.append("Academic Task 1 includes personal opinion — describe the data only.")
        missing_visual = (tools.get("visual_coverage") or {}).get("missing") or []
        if task == "task1" and missing_visual:
            notes.append(f"Chart categories may be missing: {', '.join(str(item) for item in missing_visual[:3])}.")
        if task == "task2" and tools.get("off_topic"):
            notes.append("The essay looks off-topic — Task Response will be limited.")
        if task == "task2" and tools.get("copied_question"):
            notes.append("The essay copies the question — Task Response will be limited.")
        if task == "task2" and tools.get("canned_essay"):
            notes.append("Memorised template phrases spotted — Task Response and Lexical Resource will be limited.")
        if tools.get("weak_paragraphing"):
            notes.append("Paragraphing is missing on an exam-length script — Coherence will be limited.")
        if task == "task2" and tools.get("has_conclusion") is False:
            notes.append("No conclusion spotted — Coherence will be limited.")
        invented = tools.get("invented_figures") or []
        if task == "task1" and invented:
            notes.append(f"Numbers not in the visual: {', '.join(str(item) for item in invented[:3])}.")
        if task == "task1" and tools.get("missing_chart_figures"):
            notes.append("No chart figures used — Academic Task 1 should select and report the main numbers.")
        if task == "task1" and tools.get("missing_chart_units"):
            notes.append("Numbers without units — Academic Task 1 should keep centimetres, hours, or percent with the figures.")
        if task == "task1" and tools.get("needs_comparison") and tools.get("has_comparison") is False:
            notes.append("No comparison language — Academic Task 1 should contrast the main features.")
        if task == "task1" and tools.get("needs_process_sequence") and tools.get("has_process_sequence") is False:
            notes.append("No sequence language — a process diagram should say what happens first, then, and finally.")
        if task == "task2" and tools.get("colloquial_english"):
            notes.append("Spoken or informal English spotted — Lexical Resource will be limited.")
        if task == "task2" and tools.get("has_examples") is False:
            notes.append("No example spotted — Task Response will be limited on an exam-length script.")
        if task == "task2" and tools.get("has_complex_syntax") is False:
            notes.append("Only simple sentences spotted — Grammatical Range will be limited.")
        linkers = tools.get("linker_count")
        if isinstance(linkers, int) and linkers == 0:
            notes.append("Few/no linking phrases — coherence may feel list-like.")
    if skill == "speaking":
        fillers = tools.get("filler_count")
        if isinstance(fillers, int) and fillers >= 6:
            notes.append(f"High filler density ({fillers}) — fluency may sound hesitant.")
        if tools.get("pronunciation_has_audio"):
            notes.append(
                "Pronunciation uses the recording (pitch, voicing, pauses) plus a grapheme phone proxy, not a trained examiner."
            )
        elif tools.get("pronunciation_is_proxy"):
            notes.append("Text-only mode: pronunciation is estimated, not heard.")
        duration = tools.get("duration_seconds")
        if task == "part2" and isinstance(duration, (int, float)) and duration < 45:
            notes.append(f"Part 2 long turn is short ({duration:.0f}s vs 1–2 minutes expected).")
        if task == "full" and isinstance(duration, (int, float)) and duration < 360:
            notes.append(f"Full interview is short ({duration:.0f}s vs 11–14 minutes expected).")
        missing = (tools.get("task_coverage") or {}).get("missing") or []
        if task in {"part2", "full"} and missing:
            notes.append(f"Cue-card points may be missing: {', '.join(missing[:3])}.")
        if task == "part1" and tools.get("part1_too_short"):
            notes.append("Part 1 answers are very short — extend with a reason or example.")
        if task == "part2" and tools.get("part2_too_short"):
            notes.append("Part 2 long turn is very short — speak for 1–2 minutes and cover the cue card.")
        if task == "part1" and tools.get("canned_essay"):
            notes.append("Part 1 sounds memorised — Fluency and Lexical Resource will be limited.")
        if task in {"part3", "full"} and tools.get("part3_too_short"):
            notes.append("Part 3 answers are very short — justify the view with a reason or example.")
        if task == "part3" and tools.get("canned_essay"):
            notes.append("Part 3 sounds memorised — Fluency and Lexical Resource will be limited.")
        if task in {"part2", "full"} and tools.get("canned_essay"):
            notes.append("Part 2 sounds memorised — Fluency and Lexical Resource will be limited.")
        if task in {"part3", "full"} and tools.get("part3_too_personal"):
            notes.append("Part 3 sounds like Part 1 — discuss the issue in general, not only your life.")
        if task in {"part2", "full"} and tools.get("off_topic"):
            notes.append("Part 2 looks off the cue card — answer this topic, not a different one.")
        filler_rate = tools.get("filler_per_100_words")
        if isinstance(filler_rate, (int, float)) and filler_rate >= 12:
            notes.append(f"High filler density ({filler_rate:.0f} per 100 words) — fluency may sound hesitant.")
        wpm = tools.get("words_per_minute")
        if isinstance(wpm, (int, float)) and 0 < wpm < 70:
            notes.append(f"Delivery is very slow (~{wpm:.0f} WPM) — Fluency will be limited.")
        if isinstance(wpm, (int, float)) and wpm >= 190:
            notes.append(f"Delivery is rushed (~{wpm:.0f} WPM) — Fluency will be limited.")
    return " ".join(notes) if notes else "No hard exam-condition flags from tools."
