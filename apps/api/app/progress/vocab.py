"""Spaced-repetition vocab deck derived from coach feedback and weak patterns."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def parse_upgrade(raw: str) -> tuple[str, str] | None:
    text = (raw or "").strip()
    if not text:
        return None
    for sep in ("→", "->", "⇒", ":"):
        if sep in text:
            left, right = text.split(sep, 1)
            weak = left.strip()
            strong = right.strip()
            if weak and strong:
                return weak[:120], strong[:160]
    return text[:120], text[:160]


def upsert_vocab_cards(
    profile: dict[str, Any] | None,
    *,
    upgrades: list[str] | None = None,
    patterns: list[str] | None = None,
    skill: str | None = None,
) -> dict[str, Any]:
    data = dict(profile or {})
    deck: list[dict[str, Any]] = list(data.get("vocab_deck") or [])
    by_key = {str(card.get("key") or "").lower(): card for card in deck if card.get("key")}

    def touch(key: str, front: str, back: str, kind: str) -> None:
        existing = by_key.get(key.lower())
        if existing:
            existing["front"] = front
            existing["back"] = back
            existing["kind"] = kind
            if skill:
                existing["skill"] = skill
            existing["updated_at"] = _now().isoformat()
            return
        card = {
            "id": str(uuid4()),
            "key": key[:160],
            "front": front[:160],
            "back": back[:200],
            "kind": kind,
            "skill": skill or "writing",
            "ease": 2.5,
            "interval_days": 0,
            "reps": 0,
            "lapses": 0,
            "due_at": _now().isoformat(),
            "created_at": _now().isoformat(),
            "updated_at": _now().isoformat(),
        }
        deck.insert(0, card)
        by_key[key.lower()] = card

    for raw in upgrades or []:
        parsed = parse_upgrade(raw)
        if not parsed:
            continue
        weak, strong = parsed
        touch(f"upgrade:{weak.lower()}->{strong.lower()}", weak, strong, "upgrade")

    for pattern in patterns or []:
        cleaned = (pattern or "").strip()
        if not cleaned:
            continue
        touch(f"pattern:{cleaned.lower()}", cleaned, "Fix this pattern in your next answer.", "pattern")

    data["vocab_deck"] = deck[:80]
    return data


def list_vocab_cards(profile: dict[str, Any] | None) -> list[dict[str, Any]]:
    deck = list((profile or {}).get("vocab_deck") or [])
    now = _now()

    def sort_key(card: dict[str, Any]) -> tuple[int, float, str]:
        due = _parse_iso(str(card.get("due_at") or "")) or now
        overdue = 0 if due <= now else 1
        return (overdue, due.timestamp(), str(card.get("id") or ""))

    return sorted(deck, key=sort_key)


def review_vocab_card(profile: dict[str, Any] | None, card_id: str, grade: str) -> dict[str, Any]:
    """SM-2-lite: again / hard / good / easy."""
    data = dict(profile or {})
    deck = list(data.get("vocab_deck") or [])
    card = next((item for item in deck if str(item.get("id")) == card_id), None)
    if card is None:
        raise KeyError(card_id)

    ease = float(card.get("ease") or 2.5)
    interval = int(card.get("interval_days") or 0)
    reps = int(card.get("reps") or 0)
    lapses = int(card.get("lapses") or 0)
    g = (grade or "good").lower().strip()

    if g == "again":
        reps = 0
        lapses += 1
        interval = 0
        ease = max(1.3, ease - 0.2)
        due_days = 0
    elif g == "hard":
        reps += 1
        ease = max(1.3, ease - 0.15)
        interval = 1 if interval <= 0 else max(1, int(round(interval * 1.2)))
        due_days = interval
    elif g == "easy":
        reps += 1
        ease = min(3.0, ease + 0.15)
        interval = 1 if interval <= 0 else max(1, int(round(interval * ease * 1.3)))
        due_days = interval
    else:  # good
        reps += 1
        if interval <= 0:
            interval = 1
        elif interval == 1:
            interval = 3
        else:
            interval = max(1, int(round(interval * ease)))
        due_days = interval

    due = _now()
    # due_days == 0 → due again in ~10 minutes for same-session retry
    from datetime import timedelta

    due = due + (timedelta(minutes=10) if due_days <= 0 else timedelta(days=due_days))
    card["ease"] = round(ease, 2)
    card["interval_days"] = interval
    card["reps"] = reps
    card["lapses"] = lapses
    card["due_at"] = due.isoformat()
    card["updated_at"] = _now().isoformat()
    card["last_grade"] = g
    data["vocab_deck"] = deck
    return data


def vocab_summary(profile: dict[str, Any] | None) -> dict[str, Any]:
    cards = list_vocab_cards(profile)
    now = _now()
    due = 0
    for card in cards:
        stamp = _parse_iso(str(card.get("due_at") or "")) or now
        if stamp <= now:
            due += 1
    return {
        "total": len(cards),
        "due": due,
        "cards": cards,
    }
