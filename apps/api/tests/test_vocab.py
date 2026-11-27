from app.agents.memory import update_coach_profile
from app.progress.vocab import list_vocab_cards, parse_upgrade, review_vocab_card, upsert_vocab_cards, vocab_summary


def test_parse_upgrade_arrows():
    assert parse_upgrade("important → significant") == ("important", "significant")
    assert parse_upgrade("get better -> improve") == ("get better", "improve")


def test_upsert_and_review_schedule():
    profile = upsert_vocab_cards(
        None,
        upgrades=["good → beneficial", "a lot of → numerous"],
        patterns=["subject-verb agreement"],
        skill="writing",
    )
    cards = list_vocab_cards(profile)
    assert len(cards) == 3
    summary = vocab_summary(profile)
    assert summary["due"] == 3

    first = cards[0]
    profile = review_vocab_card(profile, first["id"], "good")
    updated = next(item for item in list_vocab_cards(profile) if item["id"] == first["id"])
    assert updated["reps"] == 1
    assert updated["interval_days"] >= 1
    assert updated["last_grade"] == "good"

    profile = review_vocab_card(profile, first["id"], "again")
    updated = next(item for item in list_vocab_cards(profile) if item["id"] == first["id"])
    assert updated["reps"] == 0
    assert updated["lapses"] >= 1


def test_update_coach_profile_feeds_vocab_deck():
    profile = update_coach_profile(
        None,
        recurring_patterns=["article misuse"],
        next_focus="lexical resource",
        criteria=[{"criterion": "Lexical Resource", "band": 6.0}],
        skill="writing",
        skill_band=6.0,
        vocabulary_upgrades=["big → substantial"],
    )
    assert any(card["front"] == "big" for card in profile["vocab_deck"])
    assert "article misuse" in profile["weak_patterns"]
