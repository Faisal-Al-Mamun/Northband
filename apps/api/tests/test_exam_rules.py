from app.agents.exam_rules import apply_exam_ceilings, examiner_first_impression
from app.progress.exam_nav import unanswered_from


def test_under_length_caps_task_response():
    criteria = [
        {"criterion": "Task Response", "band": 7.5, "rationale": "ok"},
        {"criterion": "Coherence and Cohesion", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"under_length": True, "word_count": 180, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert warnings
    assert "under minimum length" in warnings[0]


def test_missing_overview_caps_academic_task1():
    criteria = [{"criterion": "Task Achievement", "band": 7.0, "rationale": "clear"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"overview_present": False, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("overview" in w for w in warnings)


def test_first_impression_mentions_length():
    note = examiner_first_impression(
        {"word_count": 120, "expected_min_words": 250, "under_length": True},
        "writing",
        "task2",
    )
    assert "Length" in note


def test_unanswered_from_cycles_from_current_blank():
    questions = [{"id": "a"}, {"id": "b"}, {"id": "c"}, {"id": "d"}]
    unanswered = [{"id": "b"}, {"id": "d"}]
    assert unanswered_from(questions, unanswered, "b", 1)["id"] == "d"
    assert unanswered_from(questions, unanswered, "d", 1)["id"] == "b"
    assert unanswered_from(questions, unanswered, "d", -1)["id"] == "b"
    assert unanswered_from(questions, unanswered, "b", -1)["id"] == "d"
    assert unanswered_from(questions, unanswered, None, 1)["id"] == "b"
    assert unanswered_from(questions, unanswered, "a", 1)["id"] == "b"


def test_rushed_wpm_caps_fluency():
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.0, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"words_per_minute": 210, "word_count": 80, "duration_seconds": 90},
    )
    assert updated[0]["band"] == 6.0
    assert any("rushed" in item for item in warnings)
    note = examiner_first_impression({"words_per_minute": 210, "word_count": 80}, "speaking", "part2")
    assert "rushed" in note


def test_short_part2_caps_fluency():
    criteria = [
        {"criterion": "Fluency and Coherence", "band": 7.0, "rationale": "ok"},
        {"criterion": "Lexical Resource", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"duration_seconds": 18, "words_per_minute": 110},
    )
    assert updated[0]["band"] == 4.0
    assert any("too short" in item for item in warnings)
    assert updated[1]["band"] == 7.0


def test_part2_missed_cue_caps_fluency():
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={
            "duration_seconds": 90,
            "task_coverage": {"coverage_ratio": 0.25, "missing": ["why you want to learn it"]},
        },
    )
    assert updated[0]["band"] == 6.0
    assert any("cue-card" in item for item in warnings)


def test_speaking_first_impression_flags_short_turn():
    note = examiner_first_impression(
        {"duration_seconds": 30, "task_coverage": {"missing": ["how you would learn it"]}},
        "speaking",
        "part2",
    )
    assert "Part 2" in note
    assert "how you would learn it" in note


def test_full_interview_caps_fluency():
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="full",
        tools={"duration_seconds": 120, "words_per_minute": 120},
    )
    assert updated[0]["band"] == 4.0
    assert any("full interview too short" in item for item in warnings)


def test_visual_categories_cap_when_half_missing():
    from app.agents.tools import visual_feature_coverage

    prompt = (
        "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025."
    )
    only_east = (
        "The table compares night-bus passengers and ticket income. Overall, the east corridor grew. "
        "East-corridor passengers rose from 42,000 to 61,000 and income from £0.3 million to £0.5 million. "
        "The table does not mention other routes in this answer."
    )
    coverage = visual_feature_coverage(prompt, only_east)
    assert coverage["label_count"] >= 3
    assert coverage["coverage_ratio"] is not None and coverage["coverage_ratio"] < 0.5
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"visual_coverage": coverage, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 5.5
    assert any("categories" in item for item in warnings)


def test_off_topic_task2_caps_task_response():
    from app.agents.tools import is_off_topic

    prompt = "Some people believe unpaid community service should be compulsory in high school. To what extent do you agree or disagree?"
    off = (
        "A white roof can lower a satellite reading, but people walk at pavement height. "
        "I disagree that cool roofs should take the whole heat budget. "
        "Roofs matter on warehouses that renters cannot alter, yet without trees a reflected roof still cooks the bus stop. "
        "The useful pair is a mandatory cool-roof code for new sheds and a city that plants and waters pits for three years. "
        "A roof that looks white from space is not a cooler night for the person waiting at the kerb."
    )
    assert is_off_topic(prompt, off) is True
    criteria = [{"criterion": "Task Response", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"off_topic": True, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 5.0
    assert any("off-topic" in item for item in warnings)


def test_gold_task2_essays_are_not_off_topic():
    from app.agents.tools import is_off_topic
    from app.eval.gold_set import GOLD_WRITING

    for row in GOLD_WRITING:
        if row.get("task") != "task2":
            continue
        assert is_off_topic(row["prompt"], row["essay"]) is False, row["id"]


def test_part3_personal_caps_fluency():
    from app.agents.tools import part3_too_personal

    personal = (
        "I like my job. My friend and I we always go to my house. I like my city and my family. "
        "We do our thing and I think my weekend is nice. My mother cooks and I watch my TV."
    )
    assert part3_too_personal(personal) is True
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part3",
        tools={"part3_too_personal": True, "duration_seconds": 240},
    )
    assert updated[0]["band"] == 6.0
    assert any("Part 3" in item for item in warnings)


def test_academic_task1_caps_when_opinion_appears():
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"task1_personal_opinion": True, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("personal opinion" in item for item in warnings)
    note = examiner_first_impression(
        {"task1_personal_opinion": True, "word_count": 160, "expected_min_words": 150},
        "writing",
        "task1",
    )
    assert "personal opinion" in note


def test_two_part_coverage_detects_missing_side():
    from app.agents.tools import two_part_covered

    prompt = "Discuss both views and give your own opinion."
    assert two_part_covered(prompt, "I think cars are useful. In my opinion everyone should drive.") is False
    assert (
        two_part_covered(
            prompt,
            "Some people say cars help cities. Others say they cause traffic. I think a mix is best.",
        )
        is True
    )
    assert (
        two_part_covered(
            "Do the advantages of this outweigh the disadvantages?",
            "The main advantage is cheaper travel.",
        )
        is False
    )
    assert (
        two_part_covered(
            "Do the advantages of this outweigh the disadvantages?",
            "The main advantage is cheaper travel. A disadvantage is lost shops.",
        )
        is False
    )
    assert (
        two_part_covered(
            "Do the advantages of this outweigh the disadvantages?",
            "The main advantage is cheaper travel. A disadvantage is lost shops. On balance the advantages outweigh the costs.",
        )
        is True
    )


def test_letter_register_caps_when_tone_mismatches():
    from app.agents.tools import letter_register_ok

    formal_prompt = "Write a letter to the hotel manager about a complaint."
    assert letter_register_ok(formal_prompt, "Hi mate, thanks a lot, can't wait. Love, Ada") is False
    assert (
        letter_register_ok(
            formal_prompt,
            "Dear Sir or Madam, I am writing to complain about the room. Yours faithfully, Ada Okeke",
        )
        is True
    )
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="general",
        task="task1",
        tools={"letter_register_expected": "formal", "letter_register_ok": False, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("register" in item for item in warnings)


def test_opinion_essay_caps_when_position_missing():
    from app.agents.tools import opinion_present, opinion_required

    prompt = "To what extent do you agree or disagree that cities should fund night buses?"
    assert opinion_required(prompt) is True
    assert opinion_present("There are many arguments about night buses. Cities have different budgets.") is False
    assert opinion_present("I agree that night buses should be funded for shift workers.") is True
    criteria = [{"criterion": "Task Response", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"opinion_required": True, "opinion_present": False, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("opinion" in item for item in warnings)
    note = examiner_first_impression(
        {"opinion_required": True, "opinion_present": False, "word_count": 260, "expected_min_words": 250},
        "writing",
        "task2",
    )
    assert "Opinion essay" in note


def test_two_part_task2_caps_when_one_side_missing():
    criteria = [{"criterion": "Task Response", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"two_part_prompt": True, "two_part_covered": False, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("two-part" in item for item in warnings)
    note = examiner_first_impression(
        {"two_part_prompt": True, "two_part_covered": False, "word_count": 260, "expected_min_words": 250},
        "writing",
        "task2",
    )
    assert "Two-part" in note


def test_simple_sentence_task2_caps_grammar():
    criteria = [{"criterion": "Grammatical Range and Accuracy", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"has_complex_syntax": False, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("simple sentences" in item for item in warnings)
    note = examiner_first_impression(
        {"has_complex_syntax": False, "word_count": 260, "expected_min_words": 250},
        "writing",
        "task2",
    )
    assert "simple sentences" in note


def test_part3_canned_caps_fluency():
    criteria = [
        {"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"},
        {"criterion": "Lexical Resource", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part3",
        tools={"canned_essay": True, "word_count": 80},
    )
    assert updated[0]["band"] == 6.0
    assert updated[1]["band"] == 6.0
    assert any("memorised template" in item for item in warnings)
    note = examiner_first_impression({"canned_essay": True, "word_count": 80}, "speaking", "part3")
    assert "memorised" in note


def test_part1_canned_caps_fluency():
    criteria = [
        {"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"},
        {"criterion": "Lexical Resource", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part1",
        tools={"canned_essay": True, "word_count": 50},
    )
    assert updated[0]["band"] == 6.0
    assert updated[1]["band"] == 6.0
    assert any("memorised template" in item for item in warnings)
    note = examiner_first_impression({"canned_essay": True, "word_count": 50}, "speaking", "part1")
    assert "memorised" in note


def test_full_interview_cue_coverage_cap():
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="full",
        tools={
            "duration_seconds": 700,
            "task_coverage": {"coverage_ratio": 0.2, "missing": ["why you want to learn it"]},
        },
    )
    assert updated[0]["band"] == 6.0
    assert any("cue-card" in item for item in warnings)


def test_canned_essay_caps_task_and_lexical():
    from app.agents.tools import is_canned_essay
    from app.eval.gold_set import GOLD_WRITING

    canned = (
        "In this modern era it is a well-known fact that every coin has two sides. "
        "With the rapid development of society, last but not least, as we all know life is a double-edged sword. "
        "To recapitulate, in a nutshell people should think carefully about this important issue of modern life "
        "because it affects everyone in this day and age and students must consider both sides of the argument "
        "before they decide what governments and families ought to do about the problem in general."
    )
    assert is_canned_essay(canned) is True
    for row in GOLD_WRITING:
        if row.get("task") == "task2":
            assert is_canned_essay(row["essay"]) is False, row["id"]
    criteria = [
        {"criterion": "Task Response", "band": 7.5, "rationale": "ok"},
        {"criterion": "Lexical Resource", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"canned_essay": True, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert updated[1]["band"] == 6.0
    assert any("template" in item or "canned" in item for item in warnings)
    note = examiner_first_impression(
        {"canned_essay": True, "word_count": 260, "expected_min_words": 250},
        "writing",
        "task2",
    )
    assert "Memorised" in note


def test_copied_question_caps_task():
    from app.agents.tools import copied_question
    from app.eval.gold_set import GOLD_WRITING

    prompt = (
        "Some people think cities should fund night lockers for shift workers. "
        "Others think bike lanes are enough. Discuss both views and give your opinion."
    )
    copied = (
        "Some people think cities should fund night lockers for shift workers. Others think bike lanes are enough. "
        "Discuss both views and give your opinion. Cities should fund night lockers for shift workers, and others "
        "think bike lanes are enough, so I will discuss both views. Some people think cities should fund night lockers "
        "for shift workers because others think bike lanes are enough in every street. I copy the question: cities "
        "should fund night lockers for shift workers. Others think bike lanes are enough for the whole city tonight."
    )
    assert copied_question(prompt, copied) is True
    for row in GOLD_WRITING:
        if row.get("task") == "task2":
            assert copied_question(row["prompt"], row["essay"]) is False, row["id"]
    criteria = [{"criterion": "Task Response", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"copied_question": True, "word_count": 160, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("copies" in item or "question" in item for item in warnings)
    note = examiner_first_impression({"copied_question": True, "word_count": 160}, "writing", "task2")
    assert "copies the question" in note


def test_weak_paragraphing_caps_coherence():
    from app.agents.tools import weak_paragraphing

    block = " ".join(["Cities need night buses for shift workers."] * 40)
    assert weak_paragraphing(block, task="task2") is True
    criteria = [{"criterion": "Coherence and Cohesion", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"weak_paragraphing": True, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("paragraph" in item for item in warnings)


def test_invented_figures_cap_academic_task1():
    from app.agents.tools import invented_figures
    from app.eval.gold_set import GOLD_WRITING

    prompt = (
        "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.\n\n"
        "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
    )
    invented = invented_figures(prompt, "East corridor rose from 42,000 to 99,000 riders.")
    assert "99,000" in invented
    gold = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-night-bus")
    assert invented_figures(gold["prompt"], gold["essay"]) == []
    rain = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-rain-garden")
    assert invented_figures(rain["prompt"], rain["essay"]) == []
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"invented_figures": ["99,000"], "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("figures" in item for item in warnings)
    note = examiner_first_impression(
        {"invented_figures": ["99,000"], "word_count": 160, "expected_min_words": 150},
        "writing",
        "task1",
    )
    assert "99,000" in note


def test_missing_chart_figures_cap_academic_task1():
    from app.agents.tools import missing_chart_figures
    from app.eval.gold_set import GOLD_WRITING

    prompt = (
        "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.\n\n"
        "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
    )
    qualitative = (
        "Overall, east corridor use grew while west use stayed lower across the period. "
        "The table compares night-bus passengers and ticket income on two corridors. "
        "East corridor became the busier route, and the gap between the two corridors widened. "
        "West corridor remained the quieter option throughout. Ticket income followed the same pattern, "
        "with the busier corridor taking a larger share. The later year shows a clearer contrast than the earlier year. "
        "Passengers concentrated on the east route, and income rose where ridership rose. "
        "The quieter corridor changed little by comparison. The main feature is the growing difference "
        "between the two corridors over the period shown. Staff also noted more late trips on the busier route "
        "and fewer empty seats after the hospital loop, which matches the overall rise in demand."
    )
    assert missing_chart_figures(prompt, qualitative) is True
    gold = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-night-bus")
    assert missing_chart_figures(gold["prompt"], gold["essay"]) is False
    locker = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-night-locker")
    assert missing_chart_figures(locker["prompt"], locker["essay"]) is False
    fridge = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-community-fridge")
    assert missing_chart_figures(fridge["prompt"], fridge["essay"]) is False
    cafe = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-repair-cafe")
    assert missing_chart_figures(cafe["prompt"], cafe["essay"]) is False
    hub = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-cargo-hub")
    assert missing_chart_figures(hub["prompt"], hub["essay"]) is False
    wash = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-wash-house")
    assert missing_chart_figures(wash["prompt"], wash["essay"]) is False
    kiln = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-night-kiln")
    assert missing_chart_figures(kiln["prompt"], kiln["essay"]) is False
    dome = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-night-dome")
    assert missing_chart_figures(dome["prompt"], dome["essay"]) is False
    grass = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-seagrass")
    assert missing_chart_figures(grass["prompt"], grass["essay"]) is False
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"missing_chart_figures": True, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("figures" in item for item in warnings)
    note = examiner_first_impression(
        {"missing_chart_figures": True, "word_count": 160, "expected_min_words": 150},
        "writing",
        "task1",
    )
    assert "chart figures" in note


def test_missing_chart_units_cap_academic_task1():
    from app.agents.tools import missing_chart_units
    from app.eval.gold_set import GOLD_WRITING

    prompt = (
        "The charts below show cloth output and shift hours at four mill sheds in 2024 and 2025.\n\n"
        "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
    )
    bare = (
        "The charts compare cloth output and dawn shifts at four mill sheds. Overall, Shed 4 produced "
        "the most cloth and gained the most dawn work, while the West shed slipped on both measures. "
        "Shed 4 output rose from 28 to 36, and its dawn work from 18 to 24. East rose more slowly, from 19 to 22. "
        "West output fell from 15 to 14 and work from 12 to 11. North stayed smallest. The later year shows "
        "a clearer contrast than the earlier year, and the busiest shed pulled further ahead of the quietest shed. "
        "Staff also noted more late warps on the busiest shed and fewer empty beams after the west dock, "
        "which matches the overall rise in demand. The quietest shed changed little by comparison, "
        "and the gap between first and last place widened across the two years shown on the charts."
    )
    assert missing_chart_units(prompt, bare) is True
    loom = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-hand-loom")
    assert missing_chart_units(loom["prompt"], loom["essay"]) is False
    glacier = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-glacier-stake")
    assert missing_chart_units(glacier["prompt"], glacier["essay"]) is False
    grass = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-seagrass")
    assert missing_chart_units(grass["prompt"], grass["essay"]) is False
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"missing_chart_units": True, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("units" in item for item in warnings)
    note = examiner_first_impression(
        {"missing_chart_units": True, "word_count": 160, "expected_min_words": 150},
        "writing",
        "task1",
    )
    assert "units" in note


def test_missing_process_sequence_caps_academic_task1():
    from app.agents.tools import academic_t1_is_process, has_process_sequence
    from app.eval.gold_set import GOLD_WRITING

    prompt = (
        "The diagram below shows how a street rain garden takes runoff from the kerb and then releases leftover water.\n\n"
        "Summarise the information by selecting and reporting the main features, and make comparisons where relevant."
    )
    assert academic_t1_is_process(prompt) is True
    flat = (
        "The diagram shows a street rain garden that takes runoff from the kerb. "
        "Overall, water enters a kerb inlet, filters through mulch and soil, and leaves by an underdrain or weir. "
        "Runoff drops through the kerb inlet. It passes the mulch layer and the engineered soil. "
        "Water the soil cannot keep enters the underdrain. During a heavier burst the overflow weir returns surplus "
        "water to the gutter so the shade tree is not drowned. A shade tree sits above the drain throughout. "
        "The garden also holds a gravel bed under the soil so leftover water can move toward the street drain."
    )
    assert has_process_sequence(flat) is False
    rain = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-rain-garden")
    assert has_process_sequence(rain["essay"]) is True
    wash = next(row for row in GOLD_WRITING if row["id"] == "ac-t1-wash-house")
    assert academic_t1_is_process(wash["prompt"]) is True
    assert has_process_sequence(wash["essay"]) is True
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"needs_process_sequence": True, "has_process_sequence": False, "word_count": 160},
    )
    assert updated[0]["band"] == 6.0
    assert any("sequence" in item for item in warnings)
    note = examiner_first_impression(
        {"needs_process_sequence": True, "has_process_sequence": False, "word_count": 160},
        "writing",
        "task1",
    )
    assert "sequence" in note


def test_part1_too_short_caps_fluency():
    from app.agents.tools import part1_too_short

    assert part1_too_short("Yes. I like it.") is True
    assert (
        part1_too_short(
            "I usually get up at seven, then walk to the bus stop because the last corridor is still dark, "
            "and I wait under the shade tree until the night bus arrives after the hospital loop."
        )
        is False
    )
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.0, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part1",
        tools={"part1_too_short": True, "word_count": 8},
    )
    assert updated[0]["band"] == 5.5
    assert any("Part 1" in item for item in warnings)
    note = examiner_first_impression({"part1_too_short": True, "word_count": 8}, "speaking", "part1")
    assert "Part 1" in note


def test_part2_too_short_caps_fluency():
    from app.agents.tools import part2_too_short

    assert part2_too_short("I once visited a park.") is True
    assert (
        part2_too_short(
            "I want to talk about a night locker near a hospital loop. The locker sits under a shade tree "
            "beside Window 7, and I used it after a late shift because my helmet would not fit on the bus. "
            "The code lasted six months, the vest was orange, and a named officer checked the bay at 15:50. "
            "I would recommend that locker to a nurse who finishes after dark and still has to cycle home. "
            "The first time I used it, the street lamp was already on, form NL-5 was stamped, and the helmet "
            "sat on a dry shelf instead of the fence. After that week I kept the same code and arrived before "
            "the last corridor light went out, which made the ride home feel planned rather than lucky."
        )
        is False
    )
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.0, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"part2_too_short": True, "word_count": 18},
    )
    assert updated[0]["band"] == 5.5
    assert any("Part 2" in item for item in warnings)
    note = examiner_first_impression({"part2_too_short": True, "word_count": 18}, "speaking", "part2")
    assert "Part 2" in note


def test_part3_too_short_caps_fluency():
    from app.agents.tools import part3_too_short

    assert part3_too_short("I think lockers are good.") is True
    assert (
        part3_too_short(
            "Cities should fund night lockers because a nurse who finishes at 15:50 still has nowhere "
            "to leave a helmet if the only offer is a painted bike lane and a souvenir padlock. "
            "A published bay at Window 7, with form NL-5 and a six-month code, keeps kit off the fence "
            "and lets shift workers cycle after dark without leaving a helmet in the carriageway."
        )
        is False
    )
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.0, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part3",
        tools={"part3_too_short": True, "word_count": 12},
    )
    assert updated[0]["band"] == 5.5
    assert any("Part 3" in item for item in warnings)
    note = examiner_first_impression({"part3_too_short": True, "word_count": 12}, "speaking", "part3")
    assert "Part 3" in note


def test_missing_conclusion_caps_coherence():
    from app.agents.tools import has_conclusion
    from app.eval.gold_set import GOLD_WRITING

    body = " ".join(["Cities should fund rain gardens for flooded kerbs and shade."] * 30)
    assert has_conclusion(body) is False
    assert has_conclusion(body + " In conclusion, I think the contract matters more than the mural.") is True
    for row in GOLD_WRITING:
        if row.get("task") == "task2":
            flag = has_conclusion(row["essay"])
            assert flag is not False, row["id"]
    criteria = [{"criterion": "Coherence and Cohesion", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"has_conclusion": False, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("conclusion" in item for item in warnings)


def test_letter_missing_signoff_caps_task():
    from app.agents.tools import letter_signed_off
    from app.eval.gold_set import GOLD_WRITING

    assert letter_signed_off("Dear Sir, I am writing about the room.") is False
    assert letter_signed_off("Dear Sir, I am writing about the room. Yours faithfully, Ada") is True
    for row in GOLD_WRITING:
        if row.get("module") == "general" and row.get("task") == "task1":
            assert letter_signed_off(row["essay"]) is True, row["id"]
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="general",
        task="task1",
        tools={"letter_signed_off": False, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("sign-off" in item for item in warnings)


def test_letter_missing_greeting_caps_task():
    from app.agents.tools import letter_opened
    from app.eval.gold_set import GOLD_WRITING

    assert letter_opened("I am writing about the room. Yours faithfully, Ada", expected="formal") is False
    assert letter_opened("Dear Sir, I am writing about the room. Yours faithfully, Ada", expected="formal") is True
    assert letter_opened("Hi Mei, thanks for the invite. See you soon.", expected="informal") is True
    for row in GOLD_WRITING:
        if row.get("module") == "general" and row.get("task") == "task1":
            assert letter_opened(row["essay"]) is True, row["id"]
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="general",
        task="task1",
        tools={"letter_opened": False, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("greeting" in item for item in warnings)


def test_part2_canned_caps_fluency_and_lexical():
    from app.agents.tools import is_canned_essay
    from app.eval.gold_set import GOLD_SPEAKING

    canned = (
        "In this modern era it is a well-known fact that every coin has two sides and as we all know "
        "life is a double-edged sword in this day and age with the rapid development of society "
        "so last but not least I want to talk about this important topic in a nutshell."
    )
    assert is_canned_essay(canned, min_words=40) is True
    for row in GOLD_SPEAKING:
        if row.get("task") in {"part2", "full"}:
            assert is_canned_essay(row["transcript"], min_words=40) is False, row["id"]
    criteria = [
        {"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"},
        {"criterion": "Lexical Resource", "band": 7.0, "rationale": "ok"},
    ]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"canned_essay": True, "duration_seconds": 80},
    )
    assert updated[0]["band"] == 6.0
    assert updated[1]["band"] == 6.0
    assert any("memorised" in item or "canned" in item for item in warnings)


def test_missing_comparison_caps_academic_task1():
    from app.agents.tools import academic_t1_is_process, has_comparison_language, word_count
    from app.eval.gold_set import GOLD_WRITING

    dump = (
        "The table shows night-bus passenger numbers and ticket income in 2019 and 2025. "
        "The east corridor had 42,000 passengers in 2019 and 61,000 passengers in 2025. "
        "The hospital loop had 18,000 passengers in 2019 and 33,000 passengers in 2025. "
        "The west corridor had 21,000 passengers in 2019 and 22,000 passengers in 2025. "
        "Ticket income for the east corridor was 0.3 million in 2019 and 0.5 million in 2025. "
        "This is the information from the table without ranking the routes."
    )
    assert has_comparison_language(dump) is False
    prompt = "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025."
    assert academic_t1_is_process(prompt) is False
    for row in GOLD_WRITING:
        if row.get("module") != "academic" or row.get("task") != "task1":
            continue
        if academic_t1_is_process(row["prompt"]):
            continue
        if word_count(row["essay"]) < 80:
            continue
        assert has_comparison_language(row["essay"]) is True, row["id"]
    criteria = [{"criterion": "Task Achievement", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task1",
        tools={"needs_comparison": True, "has_comparison": False, "word_count": 160, "expected_min_words": 150},
    )
    assert updated[0]["band"] == 6.0
    assert any("comparison" in item for item in warnings)
    note = examiner_first_impression(
        {"needs_comparison": True, "has_comparison": False},
        "writing",
        "task1",
    )
    assert "comparison" in note.lower()


def test_part2_off_topic_caps_fluency():
    from app.agents.tools import is_speaking_off_topic
    from app.eval.gold_set import GOLD_SPEAKING

    prompt = (
        "Describe a skill you would like to learn.\n"
        "You should say:\n"
        "- what the skill is\n"
        "- why you want to learn it\n"
        "- how you would learn it\n"
        "- and explain how this skill would help you"
    )
    off = (
        "A white roof can lower a satellite reading, but people walk at pavement height. "
        "Cool roofs should not take the whole heat budget because trees and pits matter. "
        "Cities fund painted drains and then wonder why the nurse still waits in the carriageway. "
        "I talk about heat, not a hobby, because the kerb is the real exam of a city."
    )
    assert is_speaking_off_topic(prompt, off) is True
    for row in GOLD_SPEAKING:
        if row.get("task") in {"part2", "full"}:
            assert is_speaking_off_topic(row["prompt"], row["transcript"]) is False, row["id"]
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"off_topic": True, "duration_seconds": 80},
    )
    assert updated[0]["band"] == 5.5
    assert any("cue-card" in item or "off" in item for item in warnings)
    note = examiner_first_impression({"off_topic": True}, "speaking", "part2")
    assert "cue card" in note.lower() or "off" in note.lower()


def test_colloquial_task2_caps_lexical():
    from app.agents.tools import colloquial_hits

    spoken = (
        "I think cities gonna spend more on trees because you know, cool roofs kinda fail. "
        "I wanna see shade at every stop and I dunno why painted fans are funded first. "
        "Yeah I mean, a nurse still waits if the only tool is a selfie pole."
    )
    assert colloquial_hits(spoken)
    criteria = [{"criterion": "Lexical Resource", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"colloquial_english": True, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("informal" in item or "spoken" in item for item in warnings)


def test_missing_examples_caps_task2():
    from app.agents.tools import has_task2_examples, word_count
    from app.eval.gold_set import GOLD_WRITING

    body = " ".join(["Cities should fund mist kiosks rather than painted fans at hot stops."] * 30)
    assert has_task2_examples(body) is False
    assert has_task2_examples(body + " For example, Stop 16 still cooks after 16:00.") is True
    for row in GOLD_WRITING:
        if row.get("task") != "task2":
            continue
        flag = has_task2_examples(row["essay"])
        assert flag is not False, row["id"]
        assert word_count(row["essay"]) >= 0
    criteria = [{"criterion": "Task Response", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="writing",
        module="academic",
        task="task2",
        tools={"has_examples": False, "word_count": 260, "expected_min_words": 250},
    )
    assert updated[0]["band"] == 6.0
    assert any("example" in item for item in warnings)


def test_high_filler_density_caps_fluency():
    criteria = [{"criterion": "Fluency and Coherence", "band": 7.5, "rationale": "ok"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"filler_per_100_words": 18, "word_count": 80, "duration_seconds": 80},
    )
    assert updated[0]["band"] == 6.0
    assert any("filler" in item for item in warnings)
    note = examiner_first_impression({"filler_per_100_words": 18, "word_count": 80}, "speaking", "part2")
    assert "filler" in note.lower()


def test_audio_pronunciation_is_not_described_as_unheard():
    text_note = examiner_first_impression({"pronunciation_is_proxy": True}, "speaking", "part2")
    assert "not heard" in text_note
    audio_note = examiner_first_impression(
        {"pronunciation_is_proxy": True, "pronunciation_has_audio": True, "acoustic_f0_hz": 180},
        "speaking",
        "part2",
    )
    assert "not heard" not in audio_note
    assert "recording" in audio_note
    criteria = [{"criterion": "Pronunciation", "band": 6.5, "rationale": "clear"}]
    updated, _warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={"pronunciation_is_proxy": True, "pronunciation_has_audio": True},
    )
    assert "recording acoustics" in updated[0]["rationale"]
    assert "text proxy" not in updated[0]["rationale"]


def test_acoustic_silence_caps_pronunciation():
    criteria = [{"criterion": "Pronunciation", "band": 7.0, "rationale": "clear"}]
    updated, warnings = apply_exam_ceilings(
        criteria,
        skill="speaking",
        module="academic",
        task="part2",
        tools={
            "pronunciation_has_audio": True,
            "acoustic_silence_ratio": 0.7,
            "word_count": 80,
        },
    )
    assert updated[0]["band"] == 5.5
    assert any("silence" in item for item in warnings)
