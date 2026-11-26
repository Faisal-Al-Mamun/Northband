from app.services.phonemes import phoneme_coverage, word_to_phones


def test_same_word_shares_phones() -> None:
    assert word_to_phones("skill")
    assert set(word_to_phones("skill")) <= set(word_to_phones("skills"))


def test_prompt_phones_are_covered_by_a_full_answer() -> None:
    report = phoneme_coverage(
        "I would like to learn pottery because it is relaxing after work.",
        "Describe a skill you would like to learn. what the skill is why you want to learn it",
    )
    assert report["expected_phone_count"] > 0
    assert report["phone_coverage"] >= 0.4
    assert report["method"] == "grapheme_to_phoneme_proxy"


def test_empty_transcript_has_no_phone_coverage() -> None:
    report = phoneme_coverage("", "Describe a skill you would like to learn")
    assert report["phone_coverage"] == 0
    assert report["matched_phone_count"] == 0
