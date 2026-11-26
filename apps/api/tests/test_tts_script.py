from app.content.listening_bank import CAMPUS_S1, CAMPUS_QUESTIONS, DESK_S1, MUSEUM_S1, WHARF_S2
from app.services.sapi_tts import sapi_voice_hint
from app.services.tts import parse_script, pocket_voice_for, script_fingerprint


def test_parse_script_splits_speakers():
    turns = parse_script(CAMPUS_S1)
    roles = {role for role, _text in turns}
    assert "Narrator" in roles
    assert "Advisor" in roles
    assert "Student" in roles
    assert all(text.strip() for _role, text in turns)
    spoken = " ".join(text for _role, text in turns)
    assert "M724" in spoken or "seven two four" in spoken.lower()
    assert "Door B" in spoken or "door B" in spoken.lower()


def test_plain_text_becomes_narrator():
    turns = parse_script("Please wait at door B.")
    assert turns == [("Narrator", "Please wait at door B.")]


def test_voice_map_and_fingerprint_are_stable():
    assert pocket_voice_for("Advisor") == "alba"
    assert pocket_voice_for("Student") == "jean"
    first = script_fingerprint("hello", "en-GB")
    second = script_fingerprint("hello", "en-GB")
    assert first == second
    assert first != script_fingerprint("hello", "en-AU")


def test_campus_paper_has_forty_questions():
    assert len(CAMPUS_QUESTIONS) == 40
    numbers = [item["number"] for item in CAMPUS_QUESTIONS]
    assert numbers == list(range(1, 41))


def test_desk_script_splits_speakers():
    turns = parse_script(DESK_S1)
    roles = {role for role, _text in turns}
    assert "Narrator" in roles
    assert "Clerk" in roles
    assert "Visitor" in roles
    spoken = " ".join(text for _role, text in turns)
    assert "Vogt" in spoken
    assert "H619" in spoken or "six one nine" in spoken.lower()


def test_museum_script_splits_speakers():
    turns = parse_script(MUSEUM_S1)
    roles = {role for role, _text in turns}
    assert "Narrator" in roles
    assert "Clerk" in roles
    assert "Visitor" in roles
    spoken = " ".join(text for _role, text in turns)
    assert "Okeke" in spoken
    assert "G402" in spoken or "four zero two" in spoken.lower()


def test_wharf_script_is_a_map_talk():
    turns = parse_script(WHARF_S2)
    spoken = " ".join(text for _role, text in turns)
    assert "Ice house" in spoken or "ice house" in spoken.lower()
    assert "weigh shed" in spoken.lower()


def test_sapi_voice_hint_splits_clerk_and_visitor():
    assert sapi_voice_hint("Clerk") != sapi_voice_hint("Lecturer")
    assert sapi_voice_hint("Lecturer").startswith("male")
    assert sapi_voice_hint("Visitor").startswith("female")
