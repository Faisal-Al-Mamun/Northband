import asyncio
from pathlib import Path

from app.services.listening_audio import prepare_set_audio


class FakeAsset:
    def __init__(self, asset_id: str, uri: str, section: str):
        self.id = asset_id
        self.uri = uri
        self.section_label = section
        self.duration_sec = 0.0
        self.transcript = "Narrator: Hello."
        self.accent = "en-GB"
        self.content_set_id = "set-1"


class FakeScalars:
    def __init__(self, assets):
        self._assets = assets

    def all(self):
        return self._assets


class FakeDB:
    def __init__(self, assets):
        self._assets = assets

    async def scalars(self, _query):
        return FakeScalars(self._assets)

    async def commit(self):
        return None

    async def rollback(self):
        return None

    async def get(self, _model, asset_id):
        return next(item for item in self._assets if item.id == asset_id)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_args):
        return False


def test_prepare_set_audio_shape_is_resumable(monkeypatch):
    """Contract: prepare returns ready_count/total so the studio can resume mid-set."""
    assets = [
        FakeAsset("a1", "content/audio/s1.wav", "Section 1"),
        FakeAsset("a2", "content/audio/s2.wav", "Section 2"),
    ]
    for asset in assets:
        asset.duration_sec = 12.0

    monkeypatch.setattr("app.services.listening_audio.SessionLocal", lambda: FakeDB(assets))
    monkeypatch.setattr("app.services.listening_audio.wav_is_playable", lambda *_a, **_k: True)
    monkeypatch.setattr("app.services.listening_audio.audio_duration_seconds", lambda *_a, **_k: 12.0)

    async def fake_ensure(_asset):
        return 12.0

    monkeypatch.setattr("app.services.listening_audio.ensure_asset_audio", fake_ensure)

    payload = asyncio.run(prepare_set_audio("set-1"))
    assert payload["total"] == 2
    assert payload["ready_count"] == 2
    assert payload["partial"] is False
    assert payload["preparing"] is False
    assert payload["assets"][0]["section"] == "Section 1"
    assert payload["assets"][0]["ready"] is True


def test_prepare_set_audio_synthesizes_one_missing_section(monkeypatch):
    """Each call renders at most one missing section so slow TTS can be polled safely."""
    assets = [
        FakeAsset("a1", "content/audio/s1.wav", "Section 1"),
        FakeAsset("a2", "content/audio/s2.wav", "Section 2"),
    ]
    ready_ids: set[str] = set()
    ensure_calls: list[str] = []

    monkeypatch.setattr("app.services.listening_audio.SessionLocal", lambda: FakeDB(assets))
    monkeypatch.setattr(
        "app.services.listening_audio.wav_is_playable",
        lambda path, *_a, **_k: ("s1.wav" in str(path) and "a1" in ready_ids)
        or ("s2.wav" in str(path) and "a2" in ready_ids),
    )
    monkeypatch.setattr("app.services.listening_audio.audio_duration_seconds", lambda *_a, **_k: 12.0)
    monkeypatch.setattr(
        "app.services.listening_audio.asset_file",
        lambda uri: Path("/tmp") / Path(uri).name,
    )

    async def fake_ensure(asset):
        ensure_calls.append(asset.id)
        ready_ids.add(asset.id)
        asset.duration_sec = 12.0
        return 12.0

    monkeypatch.setattr("app.services.listening_audio.ensure_asset_audio", fake_ensure)

    first = asyncio.run(prepare_set_audio("set-1"))
    assert ensure_calls == ["a1"]
    assert first["ready_count"] == 1
    assert first["partial"] is True
    assert first["assets"][0]["ready"] is True
    assert first["assets"][1]["ready"] is False

    second = asyncio.run(prepare_set_audio("set-1"))
    assert ensure_calls == ["a1", "a2"]
    assert second["ready_count"] == 2
    assert second["partial"] is False
