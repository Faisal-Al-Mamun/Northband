from app.content.validators import ready_to_publish, validate_content_set, validate_question
from app.eval.gold_objective import GOLD_OBJECTIVE
from app.scoring.objective import grade_attempt, grade_item, normalize_answer
from app.scoring.raw_to_band import overall_ielts_band, raw_to_band, table_for_skill


def test_mcq_multi_accepts_either_order():
    key = dict(qtype="mcq_multi", canonical="B,C", marks=2)
    assert grade_item(**key, student_answer="C,B")["correct"] is True
    assert grade_item(**key, student_answer="B C")["earned_marks"] == 2
    partial = grade_item(**key, student_answer="B")
    assert partial["correct"] is False
    assert partial["earned_marks"] == 1
    assert grade_item(**key, student_answer="A,D")["earned_marks"] == 0
    extra = grade_item(**key, student_answer="A,B,C")
    assert extra["correct"] is False
    assert extra["earned_marks"] == 0


def test_tfng_letter_aliases_match_keys():
    assert grade_item(qtype="tfng", student_answer="A", canonical="True")["correct"] is True
    assert grade_item(qtype="tfng", student_answer="B", canonical="False")["correct"] is True
    assert grade_item(qtype="tfng", student_answer="C", canonical="Not Given")["correct"] is True
    assert grade_item(qtype="tfng", student_answer="A", canonical="False")["correct"] is False
    assert grade_item(qtype="ynng", student_answer="A", canonical="Yes")["correct"] is True
    assert grade_item(qtype="ynng", student_answer="B", canonical="No")["correct"] is True
    assert grade_item(qtype="ynng", student_answer="True", canonical="Yes")["correct"] is False


def test_normalize_strips_articles_and_punct():
    assert normalize_answer("The Waggle-Dance!") == "waggle dance"
    assert normalize_answer("9 a.m.") == "9 am"
    assert normalize_answer("9am") == "9 am"
    assert normalize_answer("7,400") == normalize_answer("7400")
    assert normalize_answer("1 000") == normalize_answer("1000")
    assert normalize_answer("11.8") == "11 8"


def test_thousands_separator_matches_the_key():
    marked = grade_item(qtype="short_answer", student_answer="7,400", canonical="7400")
    assert marked["correct"] is True
    spaced = grade_item(qtype="short_answer", student_answer="1 000", canonical="1000", word_limit=1)
    assert spaced["correct"] is True


def test_and_or_a_number_does_not_spend_a_word():
    from app.scoring.objective import ielts_word_count

    assert ielts_word_count("15 pounds", allows_number=True) == 1
    assert ielts_word_count("fifteen pounds", allows_number=True) == 2
    assert ielts_word_count("£15 deposit", allows_number=True) == 1
    assert ielts_word_count("west gate 15", allows_number=True) == 2
    assert ielts_word_count("gate 15 16", allows_number=True) == 2
    accepted = grade_item(
        qtype="note_completion",
        student_answer="15 pounds",
        canonical="15 pounds",
        word_limit=1,
    )
    assert accepted["correct"] is True
    words = grade_item(
        qtype="note_completion",
        student_answer="fifteen pounds",
        canonical="15 pounds",
        word_limit=1,
    )
    assert words["correct"] is False
    assert words["details"]["reason"] == "word_limit"
    extra_figure = grade_item(
        qtype="table_completion",
        student_answer="gate 15 16",
        canonical="gate 15",
        word_limit=1,
    )
    assert extra_figure["correct"] is False
    assert extra_figure["details"]["reason"] == "word_limit"
    sentence = grade_item(
        qtype="completion",
        student_answer="15 pounds",
        canonical="15 pounds",
        word_limit=1,
    )
    assert sentence["correct"] is False
    assert sentence["details"]["reason"] == "word_limit"


def test_answer_box_uses_the_same_number_rule():
    from pathlib import Path

    web = Path(__file__).resolve().parents[2].joinpath("web/src")
    labels = web.joinpath("lib/labels.ts").read_text(encoding="utf-8")
    practice = web.joinpath("components/ObjectivePractice.tsx").read_text(encoding="utf-8")
    assert "export function answerAllowsNumber" in labels
    assert "wordCount(textValue, allowsNumber)" in practice
    assert "AND/OR A NUMBER" in practice
    for qtype in (
        "short_answer",
        "table_completion",
        "note_completion",
        "form_completion",
        "diagram_label",
        "flowchart_completion",
    ):
        assert f'"{qtype}"' in labels


def test_hyphenated_compound_counts_as_one_word():
    from app.scoring.objective import ielts_word_count

    assert ielts_word_count("part-time") == 1
    assert ielts_word_count("a forty-year-old plan") == 3
    marked = grade_item(
        qtype="short_answer",
        student_answer="part-time",
        canonical="part time",
        word_limit=1,
    )
    assert marked["correct"] is True
    over = grade_item(
        qtype="short_answer",
        student_answer="part time",
        canonical="part time",
        word_limit=1,
    )
    assert over["correct"] is False
    assert over["details"]["reason"] == "word_limit"


def test_gold_objective_marking():
    for case in GOLD_OBJECTIVE:
        if case["id"] == "multi-blank":
            good = grade_item(
                qtype="multi_blank",
                student_answer=case["answers"]["good"],
                canonical="",
                multi_blank=case["multi_blank"],
            )
            assert good["correct"] is True
            assert good["earned_marks"] == 2
            partial = grade_item(
                qtype="multi_blank",
                student_answer=case["answers"]["partial"],
                canonical="",
                multi_blank=case["multi_blank"],
            )
            assert partial["earned_marks"] == 1
            continue
        if case["id"] == "short-word-limit":
            over = grade_item(
                qtype="short_answer",
                student_answer=case["answers"]["over"],
                canonical=case["canonical"],
                variants=case["variants"],
                word_limit=case["word_limit"],
            )
            assert over["correct"] is False
            assert over["details"]["reason"] == "word_limit"
            good = grade_item(
                qtype=case["qtype"],
                student_answer=case["answers"]["good"],
                canonical=case["canonical"],
                variants=case.get("variants") or [],
                word_limit=case.get("word_limit"),
            )
            assert good["correct"] is True
            continue
        good = grade_item(
            qtype=case["qtype"],
            student_answer=case["answers"]["good"],
            canonical=case["canonical"],
            variants=case.get("variants") or [],
            word_limit=case.get("word_limit"),
        )
        assert good["correct"] is True, case["id"]
        if "also" in case["answers"]:
            also = grade_item(
                qtype=case["qtype"],
                student_answer=case["answers"]["also"],
                canonical=case["canonical"],
                variants=case.get("variants") or [],
            )
            assert also["correct"] is True
        bad = grade_item(
            qtype=case["qtype"],
            student_answer=case["answers"]["bad"],
            canonical=case["canonical"],
            variants=case.get("variants") or [],
            word_limit=case.get("word_limit"),
        )
        assert bad["correct"] is False, case["id"]


def test_matching_headings_roman_keys():
    assert grade_item(qtype="matching_headings", student_answer="ii", canonical="ii")["correct"] is True
    assert grade_item(qtype="matching_headings", student_answer="ii", canonical="iii")["correct"] is False


def test_grade_attempt_aggregates():
    questions = [
        {
            "id": "q1",
            "number": 1,
            "qtype": "mcq",
            "marks": 1,
            "answer_key": {"canonical": "B", "acceptable_variants": []},
        },
        {
            "id": "q2",
            "number": 2,
            "qtype": "tfng",
            "marks": 1,
            "answer_key": {"canonical": "True", "acceptable_variants": []},
        },
    ]
    result = grade_attempt(questions, {"q1": "B", "q2": "False"})
    assert result["earned_marks"] == 1
    assert result["max_marks"] == 2
    assert len(result["misses"]) == 1
    assert result["by_type"]["mcq"]["correct"] == 1


def test_raw_to_band_tables():
    assert raw_to_band(39, table_id="listening_v1") == 9.0
    assert raw_to_band(30, table_id="reading_academic_v1") == 7.0
    assert table_for_skill("listening", "academic") == "listening_v1"
    assert table_for_skill("reading", "general") == "reading_general_v1"


def test_raw_to_band_skips_drills():
    from app.scoring.raw_to_band import is_full_paper

    assert raw_to_band(6, table_id="reading_academic_v1", max_marks=6) is None
    assert raw_to_band(6, table_id="listening_v1", max_marks=4) is None
    assert is_full_paper(6) is False
    assert is_full_paper(40) is True
    assert raw_to_band(30, table_id="reading_academic_v1", max_marks=40) == 7.0


def test_overall_ielts_band_confidence():
    full = overall_ielts_band({"listening": 6.5, "reading": 7.0, "writing": 6.0, "speaking": 6.5})
    assert full["overall_band"] == 6.5
    assert full["confidence"] == 1.0
    assert full["missing_skills"] == []
    partial = overall_ielts_band({"listening": 6.5, "reading": 7.0})
    assert partial["estimated"] is True
    assert partial["confidence"] == 0.5
    assert "writing" in partial["missing_skills"]
    single = overall_ielts_band({"listening": 6.5})
    assert single["overall_band"] is None


def test_content_validators():
    bad = validate_question({"qtype": "mcq", "stem": "x", "canonical": ""})
    assert bad
    good_set = {
        "skill": "reading",
        "module": "academic",
        "title": "Bees",
        "passages": [{"body": "text"}],
        "questions": [
            {
                "qtype": "tfng",
                "stem": "A colony always contains many queens.",
                "canonical": "False",
                "options": {"choices": ["True", "False", "Not Given"]},
            }
        ],
    }
    assert validate_content_set(good_set) == []
    assert ready_to_publish(good_set) is True
    heading = validate_question(
        {
            "qtype": "matching_headings",
            "stem": "Paragraph A",
            "canonical": "ii",
            "options": {"choices": ["i One", "ii Two", "iii Three"]},
        }
    )
    assert heading == []
