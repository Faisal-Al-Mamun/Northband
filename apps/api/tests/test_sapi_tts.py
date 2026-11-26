from app.services.sapi_tts import sapi_available, sapi_speak_to_wav, sapi_voice_hint


def test_sapi_voice_hint_splits_clerk_and_visitor() -> None:
    assert sapi_voice_hint("Clerk") != sapi_voice_hint("Lecturer")
    assert sapi_voice_hint("Lecturer").startswith("male")
    assert sapi_voice_hint("Visitor").startswith("female")
    assert sapi_voice_hint("Narrator", "en-GB").endswith("GB")


def test_sapi_available_matches_platform() -> None:
    import os

    if os.name != "nt":
        assert sapi_available() is False
    else:
        assert isinstance(sapi_available(), bool)


def test_sapi_writes_a_playable_wav(tmp_path) -> None:
    if not sapi_available():
        return
    dest = tmp_path / "desk.wav"
    sapi_speak_to_wav("Harbour Visitor Desk. Booking code H619.", dest)
    assert dest.exists()
    assert dest.stat().st_size > 2000
