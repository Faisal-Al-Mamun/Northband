"""Next/previous unanswered blank from the current question, wrapping at the ends."""

from __future__ import annotations


def unanswered_from(
    questions: list[dict],
    unanswered: list[dict],
    from_id: str | None,
    direction: int,
) -> dict | None:
    if not questions or not unanswered:
        return None
    ids = [str(item.get("id")) for item in questions]
    start = ids.index(from_id) if from_id in ids else -1
    if start < 0:
        return unanswered[0] if direction == 1 else unanswered[-1]
    if direction == 1:
        for item in unanswered:
            if ids.index(str(item.get("id"))) > start:
                return item
        return unanswered[0]
    before = [item for item in unanswered if ids.index(str(item.get("id"))) < start]
    return before[-1] if before else unanswered[-1]
