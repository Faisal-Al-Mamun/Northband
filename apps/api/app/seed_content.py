"""Seed curated Reading/Listening practice sets. Run: python -m app.seed_content

Versioned: bump SEED_BANK_VERSION to refresh published seed packs in place.
"""

from __future__ import annotations

import asyncio

from sqlalchemy import delete, select
from sqlalchemy.orm import selectinload

from app.content.clinic_bank import CLINIC_AUDIO, CLINIC_QUESTIONS
from app.content.fog_bank import (
    FOG_AUDIO,
    FOG_DIAGRAM_QUESTIONS,
    FOG_FORM_QUESTIONS,
    FOG_MAP_QUESTIONS,
    FOG_MATCH_QUESTIONS,
    FOG_QUESTIONS,
    FOG_S1_AUDIO,
    FOG_S2_AUDIO,
    FOG_S3_AUDIO,
    FOG_S4_AUDIO,
)
from app.content.ice_bank import (
    ICE_AUDIO,
    ICE_CLASS_QUESTIONS,
    ICE_FLOW_QUESTIONS,
    ICE_NOTES_QUESTIONS,
    ICE_QUESTIONS,
    ICE_S1_AUDIO,
    ICE_S2_AUDIO,
    ICE_S3_AUDIO,
    ICE_S4_AUDIO,
    ICE_SUMMARY_QUESTIONS,
)
from app.content.rope_bank import (
    ROPE_AUDIO,
    ROPE_DIAGRAM_QUESTIONS,
    ROPE_MAP_QUESTIONS,
    ROPE_QUESTIONS,
    ROPE_S1_AUDIO,
    ROPE_S2_AUDIO,
    ROPE_S3_AUDIO,
    ROPE_S4_AUDIO,
    ROPE_SENTENCE_QUESTIONS,
    ROPE_TABLE_QUESTIONS,
)
from app.content.oyster_bank import (
    OYSTER_AUDIO,
    OYSTER_FLOW_QUESTIONS,
    OYSTER_FORM_QUESTIONS,
    OYSTER_MATCH_QUESTIONS,
    OYSTER_MCQ_QUESTIONS,
    OYSTER_QUESTIONS,
    OYSTER_S1_AUDIO,
    OYSTER_S2_AUDIO,
    OYSTER_S3_AUDIO,
    OYSTER_S4_AUDIO,
)
from app.content.salt_bank import (
    SALT_AUDIO,
    SALT_CLASS_QUESTIONS,
    SALT_MAP_QUESTIONS,
    SALT_QUESTIONS,
    SALT_S1_AUDIO,
    SALT_S2_AUDIO,
    SALT_S3_AUDIO,
    SALT_S4_AUDIO,
    SALT_SHORT_QUESTIONS,
    SALT_SUMMARY_QUESTIONS,
)
from app.content.mill_bank import (
    MILL_AUDIO,
    MILL_MAP_QUESTIONS,
    MILL_MCQ_QUESTIONS,
    MILL_NOTES_QUESTIONS,
    MILL_QUESTIONS,
    MILL_S1_AUDIO,
    MILL_S2_AUDIO,
    MILL_S3_AUDIO,
    MILL_S4_AUDIO,
    MILL_SENTENCE_QUESTIONS,
)
from app.content.oast_bank import (
    OAST_AUDIO,
    OAST_CLASS_QUESTIONS,
    OAST_FORM_QUESTIONS,
    OAST_MAP_QUESTIONS,
    OAST_QUESTIONS,
    OAST_S1_AUDIO,
    OAST_S2_AUDIO,
    OAST_S3_AUDIO,
    OAST_S4_AUDIO,
    OAST_SUMMARY_QUESTIONS,
)
from app.content.cider_bank import (
    CIDER_AUDIO,
    CIDER_FLOW_QUESTIONS,
    CIDER_MAP_QUESTIONS,
    CIDER_MCQ_QUESTIONS,
    CIDER_QUESTIONS,
    CIDER_S1_AUDIO,
    CIDER_S2_AUDIO,
    CIDER_S3_AUDIO,
    CIDER_S4_AUDIO,
    CIDER_TABLE_QUESTIONS,
)
from app.content.osier_bank import (
    OSIER_AUDIO,
    OSIER_DIAGRAM_QUESTIONS,
    OSIER_FLOW_QUESTIONS,
    OSIER_MATCH_QUESTIONS,
    OSIER_QUESTIONS,
    OSIER_S1_AUDIO,
    OSIER_S2_AUDIO,
    OSIER_S3_AUDIO,
    OSIER_S4_AUDIO,
    OSIER_SHORT_QUESTIONS,
)
from app.content.lime_bank import (
    LIME_AUDIO,
    LIME_DIAGRAM_QUESTIONS,
    LIME_MAP_QUESTIONS,
    LIME_MATCH_QUESTIONS,
    LIME_NOTES_QUESTIONS,
    LIME_QUESTIONS,
    LIME_S1_AUDIO,
    LIME_S2_AUDIO,
    LIME_S3_AUDIO,
    LIME_S4_AUDIO,
)
from app.content.reed_bank import (
    REED_AUDIO,
    REED_CLASS_QUESTIONS,
    REED_FLOW_QUESTIONS,
    REED_QUESTIONS,
    REED_S1_AUDIO,
    REED_S2_AUDIO,
    REED_S3_AUDIO,
    REED_S4_AUDIO,
    REED_SUMMARY_QUESTIONS,
    REED_TABLE_QUESTIONS,
)
from app.content.clamp_bank import (
    CLAMP_AUDIO,
    CLAMP_CLASS_QUESTIONS,
    CLAMP_DIAGRAM_QUESTIONS,
    CLAMP_FLOW_QUESTIONS,
    CLAMP_FORM_QUESTIONS,
    CLAMP_QUESTIONS,
    CLAMP_S1_AUDIO,
    CLAMP_S2_AUDIO,
    CLAMP_S3_AUDIO,
    CLAMP_S4_AUDIO,
)
from app.content.peat_bank import (
    PEAT_AUDIO,
    PEAT_FLOW_QUESTIONS,
    PEAT_MAP_QUESTIONS,
    PEAT_QUESTIONS,
    PEAT_S1_AUDIO,
    PEAT_S2_AUDIO,
    PEAT_S3_AUDIO,
    PEAT_S4_AUDIO,
    PEAT_SHORT_QUESTIONS,
    PEAT_SUMMARY_QUESTIONS,
)
from app.content.charcoal_bank import (
    CHARCOAL_AUDIO,
    CHARCOAL_FLOW_QUESTIONS,
    CHARCOAL_MAP_QUESTIONS,
    CHARCOAL_NOTES_QUESTIONS,
    CHARCOAL_QUESTIONS,
    CHARCOAL_S1_AUDIO,
    CHARCOAL_S2_AUDIO,
    CHARCOAL_S3_AUDIO,
    CHARCOAL_S4_AUDIO,
    CHARCOAL_SUMMARY_QUESTIONS,
)
from app.content.pilchard_bank import (
    PILCHARD_AUDIO,
    PILCHARD_FLOW_QUESTIONS,
    PILCHARD_FORM_QUESTIONS,
    PILCHARD_MAP_QUESTIONS,
    PILCHARD_QUESTIONS,
    PILCHARD_S1_AUDIO,
    PILCHARD_S2_AUDIO,
    PILCHARD_S3_AUDIO,
    PILCHARD_S4_AUDIO,
    PILCHARD_SUMMARY_QUESTIONS,
)
from app.content.slate_bank import (
    SLATE_AUDIO,
    SLATE_MAP_QUESTIONS,
    SLATE_MATCH_QUESTIONS,
    SLATE_QUESTIONS,
    SLATE_S1_AUDIO,
    SLATE_S2_AUDIO,
    SLATE_S3_AUDIO,
    SLATE_S4_AUDIO,
    SLATE_SHORT_QUESTIONS,
    SLATE_SUMMARY_QUESTIONS,
)
from app.content.tin_bank import (
    TIN_AUDIO,
    TIN_CLASS_QUESTIONS,
    TIN_DIAGRAM_QUESTIONS,
    TIN_MAP_QUESTIONS,
    TIN_QUESTIONS,
    TIN_S1_AUDIO,
    TIN_S2_AUDIO,
    TIN_S3_AUDIO,
    TIN_S4_AUDIO,
    TIN_TABLE_QUESTIONS,
)
from app.content.library_bank import LIBRARY_AUDIO, LIBRARY_QUESTIONS
from app.content.listening_bank import (
    CAMPUS_AUDIO,
    CAMPUS_QUESTIONS,
    HOUSING_AUDIO,
    HOUSING_QUESTIONS,
    NUMBERS_AUDIO,
    NUMBERS_QUESTIONS,
    SPORTS_AUDIO,
    SPORTS_QUESTIONS,
    GARDEN_AUDIO,
    GARDEN_QUESTIONS,
    SEMINAR_AUDIO,
    SEMINAR_QUESTIONS,
    LECTURE_AUDIO,
    LECTURE_QUESTIONS,
    RIVERSIDE_AUDIO,
    RIVERSIDE_QUESTIONS,
    CHOOSE_TWO_AUDIO,
    CHOOSE_TWO_QUESTIONS,
    FERRY_AUDIO,
    FERRY_QUESTIONS,
    PASS_AUDIO,
    PASS_QUESTIONS,
    DESK_AUDIO,
    DESK_QUESTIONS,
    HARBOUR_AUDIO,
    HARBOUR_QUESTIONS,
    MATCH_AUDIO,
    MATCH_QUESTIONS,
    QUAY_AUDIO,
    QUAY_QUESTIONS,
    MUSEUM_AUDIO,
    MUSEUM_QUESTIONS,
    WHARF_AUDIO,
    WHARF_QUESTIONS,
    BRIEF_AUDIO,
    BRIEF_QUESTIONS,
    TIDAL_AUDIO,
    TIDAL_QUESTIONS,
    PIER_AUDIO,
    PIER_QUESTIONS,
    KITCHEN_AUDIO,
    KITCHEN_QUESTIONS,
    NURSERY_AUDIO,
    NURSERY_QUESTIONS,
    CLUB_AUDIO,
    CLUB_QUESTIONS,
    LIGHTING_AUDIO,
    LIGHTING_QUESTIONS,
    LANE_AUDIO,
    LANE_QUESTIONS,
    GATE_AUDIO,
    GATE_QUESTIONS,
    DOCK_AUDIO,
    DOCK_QUESTIONS,
    RAIN_AUDIO,
    RAIN_QUESTIONS,
    PIT_AUDIO,
    PIT_QUESTIONS,
    PIT_MAP_AUDIO,
    PIT_MAP_QUESTIONS,
    BASIN_AUDIO,
    BASIN_QUESTIONS,
    MIST_AUDIO,
    MIST_QUESTIONS,
    MIST_MAP_AUDIO,
    MIST_MAP_QUESTIONS,
    MIST_LECTURE_AUDIO,
    MIST_LECTURE_QUESTIONS,
    KIOSK_AUDIO,
    KIOSK_QUESTIONS,
    LOCK_AUDIO,
    LOCK_QUESTIONS,
    BAY_AUDIO,
    BAY_QUESTIONS,
    BAY_MAP_AUDIO,
    BAY_MAP_QUESTIONS,
    YARD_AUDIO,
    YARD_QUESTIONS,
    CODE_AUDIO,
    CODE_QUESTIONS,
    FRIDGE_AUDIO,
    FRIDGE_QUESTIONS,
    FRIDGE_MAP_AUDIO,
    FRIDGE_MAP_QUESTIONS,
    FRIDGE_LECTURE_AUDIO,
    FRIDGE_LECTURE_QUESTIONS,
    PORCH_AUDIO,
    PORCH_QUESTIONS,
    LOFT_S1_AUDIO,
    LOFT_NOTES_QUESTIONS,
    LOFT_MAP_AUDIO,
    LOFT_MAP_QUESTIONS,
    LOFT_LECTURE_AUDIO,
    LOFT_LECTURE_QUESTIONS,
    LOFT_AUDIO,
    LOFT_QUESTIONS,
    HUB_S1_AUDIO,
    HUB_NOTES_QUESTIONS,
    HUB_MAP_AUDIO,
    HUB_MAP_QUESTIONS,
    HUB_LECTURE_AUDIO,
    HUB_LECTURE_QUESTIONS,
    HUB_AUDIO,
    HUB_QUESTIONS,
    WASH_S1_AUDIO,
    WASH_FORM_QUESTIONS,
    WASH_S2_AUDIO,
    WASH_TABLE_QUESTIONS,
    WASH_S3_AUDIO,
    WASH_MATCH_QUESTIONS,
    WASH_S4_AUDIO,
    WASH_FLOW_QUESTIONS,
    STACK_AUDIO,
    STACK_QUESTIONS,
    KILN_S1_AUDIO,
    KILN_NOTES_QUESTIONS,
    KILN_S2_AUDIO,
    KILN_S2_QUESTIONS,
    KILN_S3_AUDIO,
    KILN_S3_QUESTIONS,
    KILN_S4_AUDIO,
    KILN_S4_QUESTIONS,
    KILN_AUDIO,
    KILN_QUESTIONS,
    DOME_S1_AUDIO,
    DOME_FORM_QUESTIONS,
    DOME_S2_AUDIO,
    DOME_MAP_QUESTIONS,
    DOME_S3_AUDIO,
    DOME_BRIEF_QUESTIONS,
    DOME_S4_AUDIO,
    DOME_LECTURE_QUESTIONS,
    DOME_AUDIO,
    DOME_QUESTIONS,
    STAKE_S1_AUDIO,
    STAKE_SHORT_QUESTIONS,
    STAKE_S2_AUDIO,
    STAKE_DIAGRAM_QUESTIONS,
    STAKE_S3_AUDIO,
    STAKE_CLASS_QUESTIONS,
    STAKE_S4_AUDIO,
    STAKE_SENTENCE_QUESTIONS,
    STAKE_AUDIO,
    STAKE_QUESTIONS,
    LOOM_S1_AUDIO,
    LOOM_TABLE_QUESTIONS,
    LOOM_S2_AUDIO,
    LOOM_FLOW_QUESTIONS,
    LOOM_S3_AUDIO,
    LOOM_MATCH_QUESTIONS,
    LOOM_S4_AUDIO,
    LOOM_SUMMARY_QUESTIONS,
    LOOM_AUDIO,
    LOOM_QUESTIONS,
    GRASS_S1_AUDIO,
    GRASS_NOTES_QUESTIONS,
    GRASS_S2_AUDIO,
    GRASS_MAP_QUESTIONS,
    GRASS_S3_AUDIO,
    GRASS_MATCH_QUESTIONS,
    GRASS_S4_AUDIO,
    GRASS_FLOW_QUESTIONS,
    GRASS_AUDIO,
    GRASS_QUESTIONS,
)
from app.content.prompt_bank import CURATED_SPEAKING, PROMPT_BANK_VERSION, all_curated
from app.content.reading_bank import (
    AC_P1,
    AC_P2,
    AC_P3,
    AC_P4,
    AC_P5,
    AC_P6,
    AC_P7,
    AC_P8,
    AC_P9,
    AC_P10,
    AC_P11,
    AC_P12,
    AC_P13,
    AC_P14,
    AC_P15,
    AC_P16,
    AC_P17,
    AC_P18,
    AC_P19,
    AC_P20,
    AC_P21,
    AC_P22,
    AC_P23,
    AC_P24,
    AC_P25,
    AC_P26,
    AC_P27,
    AC_P28,
    AC_P29,
    AC_P30,
    AC_P31,
    AC_P32,
    AC_P33,
    AC_P34,
    AC_P35,
    AC_P36,
    AC_P37,
    AC_P38,
    AC_P39,
    AC_P40,
    AC_P41,
    AC_P42,
    AC_P43,
    AC_P44,
    AC_P45,
    AC_P46,
    AC_P47,
    AC_P48,
    AC_P49,
    AC_P50,
    AC_P51,
    AC_P52,
    AC_P53,
    AC_P54,
    AC_P55,
    AC_P56,
    AC_P57,
    AC_P58,
    AC_P59,
    AC_P60,
    AC_P61,
    AC_P62,
    AC_P63,
    AC_P64,
    AC_P65,
    AC_P66,
    AC_P67,
    AC_P68,
    AC_P69,
    AC_P70,
    AC_P71,
    AC_P72,
    AC_P73,
    AC_P74,
    AC_P75,
    AC_P76,
    AC_P77,
    AC_P78,
    AC_P79,
    AC_P80,
    AC_P81,
    AC_P82,
    AC_P83,
    AC_P84,
    AC_P85,
    AC_P86,
    AC_P87,
    AC_P88,
    AC_P89,
    AC_P90,
    AC_P91,
    AC_P92,
    AC_P93,
    AC_P94,
    AC_P95,
    AC_P96,
    AC_P97,
    AC_P98,
    AC_P99,
    AC_P100,
    AC_P101,
    AC_P102,
    AC_P103,
    AC_P104,
    AC_P105,
    AC_P106,
    AC_P107,
    AC_P108,
    AC_P109,
    AC_P110,
    AC_P111,
    AC_P112,
    GT_S1,
    GT_S2,
    GT_S3,
    GT_S4,
    GT_S5,
    GT_S6,
    GT_S7,
    GT_S8,
    GT_S9,
    GT_S10,
    GT_S11,
    GT_S12,
    GT_S13,
    GT_S14,
    GT_S15,
    GT_S16,
    GT_S17,
    GT_S18,
    GT_S19,
    GT_S20,
    GT_S21,
    GT_S22,
    GT_S23,
    GT_S24,
    GT_S25,
    GT_S26,
    GT_S27,
    GT_S28,
    GT_S29,
    GT_S30,
    GT_S31,
    GT_S32,
    GT_S33,
    GT_S34,
    GT_S35,
    GT_S36,
    GT_S37,
    GT_S38,
    GT_S39,
    GT_S40,
    GT_S41,
    GT_S42,
    GT_S43,
    GT_S44,
    GT_S45,
    GT_S46,
    GT_S47,
    GT_S48,
    GT_S49,
    GT_S50,
    GT_S51,
    GT_S52,
    GT_S53,
    GT_S54,
    GT_S55,
    GT_S56,
    GT_S57,
    GT_S58,
    GT_S59,
    GT_S60,
    GT_S61,
    GT_S62,
    GT_S63,
    GT_S64,
    GT_S65,
    GT_S66,
    GT_S67,
    GT_S68,
    GT_S69,
    GT_S70,
    GT_S71,
    GT_S72,
    GT_S73,
    GT_S74,
    GT_S75,
    GT_S76,
    GT_S77,
    GT_S78,
    GT_S79,
    GT_S80,
    GT_S81,
    GT_S82,
    GT_S83,
    GT_S84,
    GT_S85,
    GT_S86,
    GT_S87,
    GT_S88,
    GT_S89,
    GT_S90,
    GT_S91,
    GT_S92,
    GT_S93,
    GT_S94,
    GT_S95,
    GT_S96,
    GT_S97,
    GT_S98,
    GT_S99,
    GT_S100,
    GT_S101,
    GT_S102,
    GT_S103,
    GT_S104,
    GT_S105,
    GT_S106,
    GT_S107,
    GT_S108,
    GT_S109,
    GT_S110,
    GT_S111,
    GT_S112,
    GT_S113,
    GT_S114,
    GT_S115,
    GT_S116,
    GT_S117,
    GT_S118,
    GT_S119,
    GT_S120,
    GT_S121,
    GT_S122,
    GT_S123,
    GT_S124,
    GT_S125,
    GT_S126,
    GT_S127,
    GT_S128,
    GT_S129,
    GT_S130,
    GT_S131,
    GT_S132,
    GT_S133,
    GT_S134,
    GT_S135,
    GT_S136,
    GT_S137,
    GT_S138,
    GT_S139,
    GT_S140,
    GT_S141,
    GT_S142,
    GT_S143,
    GT_S144,
    GT_S145,
    GT_S146,
    GT_S147,
    GT_S148,
    GT_S149,
    GT_S150,
)
from app.db.models import (
    AnswerKey,
    AudioAsset,
    ContentSet,
    MockBlueprint,
    Passage,
    PromptItem,
    Question,
)
from app.db.session import SessionLocal
from app.services.stt import audio_duration_seconds
from app.services.tts import audio_path_for, wav_is_playable

# Bump to force refresh of seeded packs (questions/passages/audio).
SEED_BANK_VERSION = 99
BANK_STAMP_SLUG = "bank-seed-stamp"


def _audio_seed_items(rows: list[dict]) -> list[dict]:
    from app.services.listening_audio import human_recording_for

    items = []
    for row in rows:
        recorded = human_recording_for(row["stem"], row["accent"])
        path = recorded or audio_path_for(row["stem"], row["transcript"], row["accent"])
        duration = audio_duration_seconds(path) if wav_is_playable(path) else 0.0
        items.append(
            {
                "order": row["order"],
                "section_label": row["section_label"],
                "uri": f"content/audio/{path.name}",
                "duration_sec": duration or 0,
                "accent": row["accent"],
                "transcript": row["transcript"],
            }
        )
    return items


async def _clear_set_children(db, content: ContentSet) -> None:
    qids = (
        await db.scalars(select(Question.id).where(Question.content_set_id == content.id))
    ).all()
    if qids:
        await db.execute(delete(AnswerKey).where(AnswerKey.question_id.in_(qids)))
        await db.execute(delete(Question).where(Question.content_set_id == content.id))
    await db.execute(delete(Passage).where(Passage.content_set_id == content.id))
    await db.execute(delete(AudioAsset).where(AudioAsset.content_set_id == content.id))


async def _ensure_set(
    db,
    *,
    skill: str,
    module: str,
    slug: str,
    title: str,
    time_limit_sec: int,
    passages: list[dict],
    questions: list[dict],
    audio: list[dict] | None = None,
    difficulty: str = "medium",
    kind: str = "exam",
) -> ContentSet:
    existing = await db.scalar(
        select(ContentSet)
        .options(selectinload(ContentSet.questions))
        .where(ContentSet.slug == slug)
    )
    if existing and int(existing.version or 0) >= SEED_BANK_VERSION:
        return existing
    if existing:
        await _clear_set_children(db, existing)
        content = existing
        content.title = title
        content.time_limit_sec = time_limit_sec
        content.difficulty = difficulty
        content.version = SEED_BANK_VERSION
        content.review_status = "published"
        content.meta = {"seed": True, "bank_version": SEED_BANK_VERSION, "kind": kind}
    else:
        content = ContentSet(
            skill=skill,
            module=module,
            slug=slug,
            title=title,
            time_limit_sec=time_limit_sec,
            review_status="published",
            difficulty=difficulty,
            version=SEED_BANK_VERSION,
            meta={"seed": True, "bank_version": SEED_BANK_VERSION, "kind": kind},
        )
        db.add(content)
        await db.flush()

    passage_ids: dict[int, object] = {}
    for item in passages:
        row = Passage(
            content_set_id=content.id,
            order_index=item["order"],
            title=item.get("title", ""),
            body=item["body"],
        )
        db.add(row)
        await db.flush()
        passage_ids[item["order"]] = row.id
    audio_ids: dict[int, object] = {}
    for item in audio or []:
        row = AudioAsset(
            content_set_id=content.id,
            order_index=item["order"],
            section_label=item.get("section_label", f"section{item['order']}"),
            uri=item["uri"],
            duration_sec=item.get("duration_sec", 3),
            accent=item.get("accent", "en-GB"),
            transcript=item.get("transcript", ""),
        )
        db.add(row)
        await db.flush()
        audio_ids[item["order"]] = row.id
    for item in questions:
        q = Question(
            content_set_id=content.id,
            passage_id=passage_ids.get(item.get("passage_order")),
            audio_asset_id=audio_ids.get(item.get("audio_order")),
            order_index=item["number"],
            number=item["number"],
            qtype=item["qtype"],
            stem=item["stem"],
            options=item.get("options") or {},
            skill_tags=item.get("skill_tags") or [],
            marks=item.get("marks", 1),
            word_limit=item.get("word_limit"),
        )
        db.add(q)
        await db.flush()
        db.add(
            AnswerKey(
                question_id=q.id,
                canonical=str(item["canonical"]),
                acceptable_variants=item.get("variants") or [],
                normalization=item.get("normalization") or {"strip_articles": True},
                multi_blank=item.get("multi_blank") or {},
                key_version=1,
            )
        )
    return content



def _matching_info(stem: str, answer: str, choices: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_information",
        "stem": stem,
        "options": {"choices": choices},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_information"],
    }


def _summary(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "summary_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["summary_completion"],
        "word_limit": 2,
    }


def _note(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "note_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["note_completion"],
        "word_limit": 2,
    }


def _tfng(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "tfng",
        "stem": stem,
        "options": {"choices": ["True", "False", "Not Given"]},
        "canonical": answer,
        "skill_tags": tags or ["tfng"],
    }


def _ynng(stem: str, answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "ynng",
        "stem": stem,
        "options": {"choices": ["Yes", "No", "Not Given"]},
        "canonical": answer,
        "skill_tags": tags or ["ynng"],
    }


def _mcq(stem: str, choices: list[str], answer: str, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "mcq",
        "stem": stem,
        "options": {"choices": choices},
        "canonical": answer,
        "variants": [answer.lower()],
        "skill_tags": tags or ["mcq"],
    }


def _mcq_multi(
    stem: str,
    choices: list[str],
    answers: list[str],
    tags: list[str] | None = None,
    select: int = 2,
) -> dict:
    letters = [item.strip().upper()[:1] for item in answers]
    return {
        "qtype": "mcq_multi",
        "stem": stem,
        "options": {"choices": choices, "select": select},
        "canonical": ",".join(sorted(letters)),
        "variants": [",".join(letters), " ".join(sorted(letters))],
        "marks": select,
        "skill_tags": tags or ["mcq_multi"],
    }


def _short(stem: str, answer: str, variants: list[str], limit: int, tags: list[str] | None = None) -> dict:
    return {
        "qtype": "short_answer",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": limit,
        "skill_tags": tags or ["short_answer"],
    }


def _comp(stem: str, answer: str, variants: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "skill_tags": tags or ["completion"],
        "word_limit": 3,
    }


def _headings(stem: str, answer: str, choices: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_headings",
        "stem": stem,
        "options": {"choices": choices, "unique": True},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_headings"],
    }


def _endings(stem: str, answer: str, choices: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_sentence_endings",
        "stem": stem,
        "options": {"choices": choices, "unique": True},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_sentence_endings"],
    }


def _features(stem: str, answer: str, choices: list[str], tags: list[str] | None = None) -> dict:
    return {
        "qtype": "matching_features",
        "stem": stem,
        "options": {"choices": choices, "unique": False},
        "canonical": answer,
        "variants": [answer.lower(), answer.upper()],
        "skill_tags": tags or ["matching_features"],
    }


def _diagram_label(
    stem: str,
    answer: str,
    variants: list[str],
    diagram: dict,
    tags: list[str] | None = None,
) -> dict:
    return {
        "qtype": "diagram_label",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": 2,
        "skill_tags": tags or ["diagram_label"],
        "options": {"diagram": diagram, "unique": False},
    }


def _flowchart(
    stem: str,
    answer: str,
    variants: list[str],
    step_label: str,
    tags: list[str] | None = None,
) -> dict:
    return {
        "qtype": "flowchart_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": 3,
        "skill_tags": tags or ["flowchart_completion"],
        "options": {
            "flowchart": {
                "id": "plastic-recovery",
                "title": "Plastic recovery route",
                "steps": [
                    {"id": "s1", "label": "Household collection"},
                    {"id": "s2", "label": "Optical sorting"},
                    {"id": "s3", "label": "Mechanical recycling or chemical recycling"},
                    {"id": "s4", "label": step_label, "blank": True},
                    {"id": "s5", "label": "New bottles or an honest end-of-life route"},
                ],
            }
        },
    }


def _table(
    stem: str,
    answer: str,
    variants: list[str],
    row_label: str,
    tags: list[str] | None = None,
    table_id: str = "open-science",
    table_title: str = "Open science — notes",
) -> dict:
    return {
        "qtype": "table_completion",
        "stem": stem,
        "canonical": answer,
        "variants": variants,
        "word_limit": 2,
        "skill_tags": tags or ["table_completion"],
        "options": {
            "table": {
                "id": table_id,
                "title": table_title,
                "headers": ["Topic", "Detail"],
                "row_label": row_label,
            }
        },
    }


def _speak(
    title: str,
    part1_topic: str,
    part1_qs: list[str],
    part2_topic: str,
    part2_bullets: list[str],
    part2_explain: str,
    part3_qs: list[str],
) -> dict:
    return {
        "id": title.lower().replace(" ", "-")[:40],
        "title": title,
        "part1": {
            "topic": part1_topic,
            "examiner": "Now, in this first part, I'd like to ask you some questions about yourself.",
            "questions": part1_qs,
        },
        "part2": {
            "topic": part2_topic,
            "examiner": (
                "Now, I'm going to give you a topic and I'd like you to talk about it for one to two minutes. "
                "Before you talk, you will have one minute to think about what you are going to say. "
                "You can make some notes if you wish. Do you understand?"
            ),
            "bullets": part2_bullets,
            "explain": part2_explain,
        },
        "part3": {
            "examiner": "We've been talking about this topic, and I'd like to discuss one or two more general questions related to this.",
            "questions": part3_qs,
        },
    }


async def seed_content() -> None:
    async with SessionLocal() as db:
        stamp = await db.scalar(select(ContentSet).where(ContentSet.slug == BANK_STAMP_SLUG))
        prompt_version = int((stamp.meta or {}).get("prompt_version") or 0) if stamp else 0
        if stamp and int(stamp.version or 0) >= SEED_BANK_VERSION and prompt_version >= PROMPT_BANK_VERSION:
            print(f"Content bank v{SEED_BANK_VERSION} already current.")
            return
        heat_headings = [
            "i Measuring two kinds of urban heat and why they matter for health",
            "ii Why a fashionable single intervention is rarely enough",
            "iii Uneven exposure and who captures the subsidies",
            "iv What early block-level evaluations found",
            "v Co-benefits with energy, flood control and air quality",
            "vi A history of asphalt paving in European capitals",
        ]
        heat_info = ["A", "B", "C", "D", "E"]
        ac_questions = []
        # Passage 1 — Urban heat (Q1–13)
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", heat_headings),
                _headings("Paragraph B", "ii", heat_headings),
                _headings("Paragraph C", "iii", heat_headings),
                _matching_info("a measured range for night-time cooling on treated blocks", "D", heat_info),
                _matching_info("the risk that cool roofs worsen heat for pedestrians", "B", heat_info),
                _mcq(
                    "According to the writer, successful heat mitigation mainly depends on:",
                    [
                        "A importing the most popular international design",
                        "B matching interventions to local constraints",
                        "C replacing all asphalt within five years",
                        "D measuring only surface temperatures",
                    ],
                    "B",
                    ["mcq", "writer_view"],
                ),
                _comp(
                    "Without targeting, cool-roof subsidies may favour owners of large ______ properties.",
                    "commercial",
                    ["commercial properties"],
                    ["completion"],
                ),
                _short(
                    "What night-time cooling range (in °C) did early evaluations report on treated blocks? (e.g. 0.5-1.5)",
                    "0.5-1.5",
                    ["0.5–1.5", "0.5 to 1.5", "0.5 - 1.5"],
                    3,
                    ["short_answer", "numbers"],
                ),
                _tfng(
                    "Heatwaves increase hospital admissions for respiratory and cardiovascular conditions.",
                    "True",
                    ["tfng"],
                ),
                _tfng(
                    "Street trees can be planted in any street regardless of underground utilities.",
                    "False",
                    ["tfng", "absolute_trap"],
                ),
                _comp(
                    "Heat risk maps frequently show higher exposure in ______ neighbourhoods.",
                    "lower-income",
                    ["lower income", "low-income"],
                    ["completion"],
                ),
                _mcq(
                    "Mandatory cool-roof codes mentioned in the passage apply to:",
                    [
                        "A all residential streets",
                        "B new warehouses",
                        "C historic city centres only",
                        "D rural barns",
                    ],
                    "B",
                    ["mcq"],
                ),
                _short(
                    "Besides older residents, which group is especially affected by heatwaves?",
                    "outdoor workers",
                    ["outdoor worker", "outside workers"],
                    3,
                    ["short_answer"],
                ),
            ],
            start=1,
        ):
            ac_questions.append({**q, "number": i, "passage_order": 1})

        # Passage 2 — Bees (Q9–14)
        for i, q in enumerate(
            [
                _summary("A honey-bee colony normally contains a single ______.", "queen", ["the queen"]),
                _summary("The ______ dance encodes distance and direction relative to the sun.", "waggle", ["waggle dance"]),
                _summary("Young workers typically ______ cells.", "clean", ["clean cells"]),
                _mcq(
                    "Conservation programmes emphasise:",
                    [
                        "A increasing hive counts only",
                        "B habitat corridors and lower chemical load",
                        "C replacing queens annually",
                        "D banning all foraging",
                    ],
                    "B",
                    ["mcq"],
                ),
                _short(
                    "What dance encodes distance and direction of food? (max 3 words)",
                    "waggle dance",
                    ["the waggle dance", "waggle-dance"],
                    3,
                    ["short_answer"],
                ),
                _comp(
                    "Pesticide exposure can impair ______ even when acute mortality is low.",
                    "navigation",
                    ["bee navigation"],
                    ["completion"],
                ),
                _tfng("Middle-aged bees typically nurse larvae.", "True", ["tfng"]),
                _tfng("The waggle dance encodes the colour of flowers.", "False", ["tfng"]),
                _comp("Older bees typically ______.", "forage", ["foraging"], ["completion"]),
                _short(
                    "What is the scientific name of the honey bee?",
                    "Apis mellifera",
                    ["apis mellifera"],
                    3,
                    ["short_answer"],
                ),
                _tfng(
                    "Commercial pollination contracts have grown with monoculture agriculture.",
                    "True",
                    ["tfng"],
                ),
                _mcq(
                    "Critics argue that treating bees mainly as livestock overlooks:",
                    [
                        "A hive numbers",
                        "B wild pollinators",
                        "C the waggle dance",
                        "D seasonal drones",
                    ],
                    "B",
                    ["mcq"],
                ),
                _comp(
                    "Conservation programmes should not focus on ______ alone.",
                    "hive numbers",
                    ["hive counts"],
                    ["completion"],
                ),
            ],
            start=14,
        ):
            ac_questions.append({**q, "number": i, "passage_order": 2})

        # Passage 3 — Open science (Q15–20) Yes/No/NG + matching style
        for i, q in enumerate(
            [
                _ynng(
                    "The writer believes subscription journals can block access for under-resourced scholars.",
                    "Yes",
                    ["ynng", "writer_view"],
                ),
                _ynng(
                    "APCs always make publishing cheaper for early-career researchers.",
                    "No",
                    ["ynng", "absolute_trap"],
                ),
                _ynng(
                    "Every scientific field now uses preprint servers as the main publication route.",
                    "No",
                    ["ynng"],
                ),
                _ynng(
                    "Citation advantages from open mandates are identical in every discipline.",
                    "No",
                    ["ynng"],
                ),
                _ynng(
                    "The writer recommends closing all subscription journals next year.",
                    "Not Given",
                    ["ynng", "ng_trap"],
                ),
                _mcq(
                    "Hybrid journals have been criticised for:",
                    [
                        "A refusing APCs",
                        "B double dipping (subscriptions plus APCs)",
                        "C banning preprints",
                        "D ignoring peer review entirely",
                    ],
                    "B",
                    ["mcq"],
                ),
                _ynng(
                    "The writer claims APCs can exclude early-career researchers without grants.",
                    "Yes",
                    ["ynng"],
                ),
                _comp(
                    "Funders in several countries require deposit of accepted manuscripts in ______.",
                    "repositories",
                    ["a repository", "repositories"],
                    ["completion"],
                ),
                _ynng(
                    "Early evidence shows increased downloads after open-access mandates.",
                    "Yes",
                    ["ynng"],
                ),
                _ynng(
                    "Citation advantages from mandates are the same in every language.",
                    "No",
                    ["ynng"],
                ),
                _comp(
                    "Hybrid journals offer both subscription access and optional ______.",
                    "open access",
                    ["OA", "open-access"],
                    ["completion"],
                ),
                _mcq(
                    "Some disciplines remain cautious about preprint servers because of:",
                    [
                        "A library subscription fees only",
                        "B priority disputes and the absence of peer review prior to posting",
                        "C a ban on APCs",
                        "D satellite heat maps",
                    ],
                    "B",
                    ["mcq"],
                ),
                _short(
                    "What charge shifts publication costs to authors or their funders? (abbreviation accepted)",
                    "APCs",
                    ["APC", "article processing charges", "article processing charge"],
                    4,
                    ["short_answer"],
                ),
                _ynng(
                    "The writer says every funder worldwide now requires repository deposit.",
                    "Not Given",
                    ["ynng", "ng_trap"],
                ),
            ],
            start=27,
        ):
            ac_questions.append({**q, "number": i, "passage_order": 3})

        ar1 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v2",
            title="Academic Reading — Heat, bees & open science",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Urban heat islands", "body": AC_P1},
                {"order": 2, "title": "Passage 2 — Honey bees", "body": AC_P2},
                {"order": 3, "title": "Passage 3 — Open science", "body": AC_P3},
            ],
            questions=ac_questions,
        )

        ar2_questions = []
        plastic_headings = [
            "i Why optical sorters reject some packaging",
            "ii Limits of current recycling methods",
            "iii How law is forcing recycled content",
            "iv The invention of Bakelite",
            "v Design choices that affect real recovery",
            "vi Exporting plastic waste overseas",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "ii", plastic_headings),
                _headings("Paragraph B", "iii", plastic_headings),
                _headings("Paragraph C", "v", plastic_headings),
                _tfng("Chemical recycling plants are cheap to run.", "False", ["tfng", "absolute_trap"]),
                _comp("Some audits found that facilities still send a large share of input to ______.", "incineration", ["incineration"]),
                _mcq(
                    "Recycled-content mandates for bottles are described as a shift:",
                    [
                        "A from incineration to landfill",
                        "B from voluntary pledges to legal minimums",
                        "C from food-grade to mixed plastic",
                        "D from design rules to chemical plants only",
                    ],
                    "B",
                    ["mcq"],
                ),
                _short("By which year must some beverage bottles contain a minimum of recycled plastic?", "2030", ["2030"], 1, ["short_answer"]),
                _tfng("Brands say collection systems already supply enough food-grade material.", "False"),
                _ynng("The writer states that design-for-recycling rules may raise actual recovery rates more than new plants.", "Yes", ["ynng"]),
                _tfng("Black plastic trays are always accepted by optical sorters.", "False", ["tfng", "absolute_trap"]),
                _mcq(
                    "What do critics say the design-for-recycling view underestimates?",
                    [
                        "A The cost of chemical plants",
                        "B The volume of existing stock already in circulation",
                        "C Household bin contamination",
                        "D Beverage-bottle colour",
                    ],
                    "B",
                    ["mcq"],
                ),
                _tfng("The writer says tomorrow’s packaging can be simpler while old waste still needs an honest end-of-life route.", "True"),
            ],
            start=1,
        ):
            ar2_questions.append({**q, "number": i, "passage_order": 1})
        remote_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("junior staff receiving less informal mentoring", "B", remote_info),
                _matching_info("a typical split of two or three office days", "C", remote_info),
                _matching_info("uneven access to a spare room and broadband", "D", remote_info),
                _comp("Some people on a hybrid pattern reported higher job ______.", "satisfaction", ["satisfaction"]),
                _tfng("All productivity studies agree that remote work raises output.", "False", ["tfng", "absolute_trap"]),
                _mcq(
                    "A call-centre experiment found that fully remote staff had:",
                    ["A Faster handling times", "B Slower handling times", "C No change", "D Fewer meetings"],
                    "B",
                    ["mcq"],
                ),
                _ynng("The writer says junior staff in some industries received less informal mentoring.", "Yes", ["ynng"]),
                _tfng("Every city saw the same drop in office-lunch footfall.", "Not Given", ["tfng", "ng_trap"]),
                _short("Typical hybrid pattern: how many office days?", "2 or 3", ["two or three", "2-3", "two to three"], 4, ["short_answer"]),
                _mcq(
                    "Employees often keep deep work for:",
                    ["A The office", "B Home", "C Commuter trains", "D Friday only"],
                    "B",
                    ["mcq"],
                ),
                _tfng("Research that treats remote work as a single condition is described as misleading.", "True"),
                _comp("The relevant question is which activities need ______.", "co-location", ["colocation", "co location"]),
            ],
            start=13,
        ):
            ar2_questions.append({**q, "number": i, "passage_order": 2})
        coral_headings = [
            "i Why bleaching has become more frequent",
            "ii What coral gardening can and cannot do",
            "iii Breeding heat-tolerant corals, and the trade-offs",
            "iv How tourism both funds and damages reefs",
            "v Restoration as delay, not a substitute for cooler water",
            "vi The chemistry of coral skeletons",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", coral_headings),
                _headings("Paragraph B", "ii", coral_headings),
                _headings("Paragraph C", "iii", coral_headings),
                _tfng("A bleached coral is always dead immediately.", "False"),
                _tfng("Gardening can keep pace with a basin-scale heatwave.", "False"),
                _comp("Coral gardening grows fragments in ______ before transplanting them.", "nurseries", ["a nursery"]),
                _mcq(
                    "Critics of gardening call it:",
                    ["A A sewage solution", "B A photogenic distraction", "C A replacement for fish", "D An emissions cut"],
                    "B",
                    ["mcq"],
                ),
                _ynng("The writer says introducing a heat-tolerant strain may still reduce genetic diversity.", "Yes", ["ynng"]),
                _tfng("Sewage and sediment can be ignored if breeding programmes succeed.", "False"),
                _short("What do some diver fees fund?", "rangers", ["ranger", "rangers"], 2, ["short_answer"]),
                _mcq(
                    "A resort that advertises a restored reef beside an untreated outfall is described as selling:",
                    ["A A habitat", "B A photograph", "C A fishery", "D An audit"],
                    "B",
                    ["mcq"],
                ),
                _comp("The writer refuses a swap in which a nursery frame excuses postponing sewage, sediment and ______.", "emissions", ["emission cuts"]),
                _tfng("The passage claims gardening is completely useless.", "False"),
                _ynng("The writer believes delay tactics can still have human value if they keep a fishery alive.", "Yes", ["ynng"]),
                _matching_info("certification schemes that travellers rarely read", "D", ["A", "B", "C", "D", "E"]),
                _short("What event is named when corals expel algae and turn white?", "bleaching", ["coral bleaching"], 2, ["short_answer"]),
            ],
            start=25,
        ):
            ar2_questions.append({**q, "number": i, "passage_order": 3})

        ar2 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v3",
            title="Academic Reading — Plastics, remote work & reefs",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Plastic recycling", "body": AC_P4},
                {"order": 2, "title": "Passage 2 — Remote work", "body": AC_P5},
                {"order": 3, "title": "Passage 3 — Coral restoration", "body": AC_P6},
            ],
            questions=ar2_questions,
        )

        ar3_questions = []
        for i, q in enumerate(
            [
                _tfng("Night work will vanish if firms pay more.", "False"),
                _tfng("A 20-minute chair nap can restore alertness better than a second energy drink.", "True"),
                _comp("Caffeine after ______ helps the drive home and then delays sleep.", "04:00", ["4 a.m.", "4am", "04:00"]),
                _mcq(
                    "The lecture distinguishes a night that protects a patient from a night that protects:",
                    ["A A union", "B A delivery slot", "C A weekend", "D A taxi"],
                    "B",
                ),
                _ynng("The writer says only emergency wards have a strong public-health defence for night work.", "No"),
                _tfng("Blue-rich light after midnight helps the sleep that follows the shift.", "False"),
                _short("What do some firms pay for on the last night of a block?", "a taxi", ["taxi"], 2),
                _comp("Many sites still use office-white LEDs because they photograph as “______”.", "modern", ["modern"]),
                _tfng("Unions now treat commute risk as part of the shift.", "True"),
                _mcq(
                    "A rota of four nights, a bright white ceiling, and no bus is described as choosing:",
                    ["A A lifestyle", "B A kind of accident", "C A public-health win", "D A cheaper lamp"],
                    "B",
                ),
                _tfng("Amber task lamps cost more than an extra staff member.", "False"),
                _ynng("The writer claims night work will not vanish.", "Yes"),
                _comp("A chair nap of about ______ minutes can restore alertness.", "20", ["twenty"]),
            ],
            start=1,
        ):
            ar3_questions.append({**q, "number": i, "passage_order": 1})
        heat_pack = [
            "A The outdoor unit brand",
            "B The building envelope",
            "C Timed tariffs and cylinders",
            "D Fan heaters",
        ]
        for i, q in enumerate(
            [
                _features("Should be the first job, according to surveyors", "B", heat_pack),
                _features("Tracked satisfaction more than the box on the wall", "B", heat_pack),
                _features("Can move evening demand if explained", "C", heat_pack),
                _ynng("The writer says heat pumps fail as a technology.", "No"),
                _ynng("Grants that skip radiators can leave rooms cold.", "Yes"),
                _comp("The review looked at ______ installs.", "1200", ["1,200", "one thousand two hundred"]),
                _tfng("Insulation is described as fashionable in a brochure.", "False"),
                _mcq(
                    "Households told “it works like a boiler” were most likely to:",
                    ["A Keep the system on", "B Switch it off and use a fan heater", "C Enlarge radiators", "D Insulate the loft"],
                    "B",
                ),
                _tfng("A street of simultaneous evening boosts can trip a local transformer.", "True"),
                _comp("A leaky house will run a heat pump hard and still feel ______.", "cold", ["colder"]),
                _ynng("The writer wants installers to explain the timer.", "Yes"),
                _short("What is unfashionable because it is invisible in a brochure?", "insulation", ["the envelope", "draught-proofing"], 2),
                _tfng("Satisfaction tracked the brand on the outdoor box most closely.", "False"),
            ],
            start=14,
        ):
            ar3_questions.append({**q, "number": i, "passage_order": 2})
        heritage_pack = [
            "A Festival costumes",
            "B Weekly hours",
            "C A 20-minute reading block",
            "D English delay",
        ]
        for i, q in enumerate(
            [
                _matching_info("Predicted later reading scores more than festival events", "B", heritage_pack),
                _matching_info("Produced larger gains on a cloze test", "C", heritage_pack),
                _ynng("The writer says every community needs a Saturday school.", "No"),
                _ynng("Higher attendance slowed English reading in the review.", "No"),
                _comp("The review looked at ______ programmes.", "60", ["sixty"]),
                _ynng("Unpaid parent teachers can lack literacy training.", "Yes"),
                _tfng("Attendance is described as even across all families.", "False"),
                _mcq(
                    "Families who work weekends often drop out by:",
                    ["A Year one", "B Year three", "C Year ten", "D The first festival"],
                    "B",
                ),
                _comp("Programmes that added a 20-minute ______ block showed larger gains.", "reading", ["literacy"]),
                _tfng("The review showed Saturday schools delay English.", "False"),
                _mcq(
                    "Higher-attendance children were slightly faster at:",
                    ["A Dance rehearsal", "B Switching between languages on a naming task", "C Paying fees", "D Festival cooking"],
                    "B",
                ),
                _ynng("The writer asks funders to count a letter a child can read, not the buffet.", "Yes"),
                _short("Who often teaches unpaid in these schools?", "parents", ["unpaid parents", "parent teachers"], 2),
                _tfng("Grants for a one-off festival are described as more likely to last three years.", "False"),
            ],
            start=27,
        ):
            ar3_questions.append({**q, "number": i, "passage_order": 3})

        ar3 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v4",
            title="Academic Reading — Night shifts, heat pumps & heritage languages",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Night-shift work", "body": AC_P7},
                {"order": 2, "title": "Passage 2 — Heat-pump retrofits", "body": AC_P8},
                {"order": 3, "title": "Passage 3 — Heritage-language schools", "body": AC_P11},
            ],
            questions=ar3_questions,
        )

        ar4_questions = []
        museum_endings = [
            "A recreate a locked cupboard in a new format",
            "B prove that megapixels predict classroom use",
            "C keep a research stack that a successor can open",
            "D replace conservation notes with a homepage tour",
            "E treat a vendor viewer as long-term storage",
            "F stop scanning bronzes altogether",
        ]
        for i, q in enumerate(
            [
                _ynng("The writer says museums should stop scanning objects.", "No"),
                _ynng("Paywalled viewers can recreate a locked cupboard.", "Yes"),
                _comp("The review looked at ______ institutional portals.", "90", ["ninety"]),
                _features(
                    "Predicted whether teachers used the scans",
                    "B",
                    ["A Homepage traffic", "B Download rights", "C Vendor file formats", "D Raking light"],
                ),
                _endings("Paywalled viewers and watermarked images", "A", museum_endings),
                _endings("A programme that only counts objects photographed will fail to", "C", museum_endings),
                _tfng("A pretty homepage file is always useful to a researcher who needs the underside of a rim.", "False"),
                _comp("A 3D scan can miss tool marks that a ______ light would show.", "raking", ["raking light"]),
                _ynng("View-only 4K tours produced many course citations.", "No"),
                _mcq(
                    "The unit of success the writer wants counted is:",
                    [
                        "A Objects photographed",
                        "B Files that can be opened, cited and reused in ten years",
                        "C Homepage traffic",
                        "D Vendor licences sold",
                    ],
                    "B",
                ),
                _tfng("Raw scan stacks are easy to open after a vendor retires a format.", "False"),
                _comp("A rural school with a weak connection cannot stream a ______ tour.", "4K", ["4k"]),
                _ynng("Teachers argue that a locked 4K tour is not a gift.", "Yes"),
            ],
            start=1,
        ):
            ar4_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer says short-trip cities are a fiction.", "No"),
                _ynng("A painted logo moved walking more than a new grocer.", "No"),
                _comp("The review looked at ______ European schemes.", "40", ["forty"]),
                _ynng("Filtered streets can push cars onto the next road.", "Yes"),
                _comp("Travel-time maps that ignore hills can overstate how close a ______ is.", "clinic", ["a clinic"]),
                _ynng("Care trips can stack two geographies in one day.", "Yes"),
                _tfng("Cars vanish as soon as a bakery opens.", "False"),
                _mcq(
                    "Walking rose more when schemes added:",
                    ["A A painted 15-minute logo", "B New crossings and a midday grocer", "C A filter only", "D A ring-road slogan"],
                    "B",
                ),
                _ynng("Night-shift workers and people who carry tools notice displaced traffic first.", "Yes"),
                _comp("Neighbourhoods that already have frequent buses, a grocer and a school within a ______ show higher walking shares.", "kilometre", ["kilometer", "1 km"]),
                _tfng("Retrofitting a 15-minute mix onto an estate built around one arterial road is described as fast.", "False"),
                _mcq(
                    "A campaign measured only by an isochrone, without shops and crossings, will keep producing:",
                    ["A A fair grid", "B A pretty map and an angry meeting", "C Fewer cars everywhere", "D A second map of care trips"],
                    "B",
                ),
                _ynng("The passage asks planners to count the commute after the school run, not only the first short walk.", "Yes"),
            ],
            start=14,
        ):
            ar4_questions.append({**q, "number": i, "passage_order": 2})
        night_bus_headings = [
            "i A service sold as social and costed as leftover",
            "ii Why a 45-minute wait is not a network",
            "iii Safety steps cheaper than a poster",
            "iv What the writer does not demand of every suburb",
            "v Riders the 10 a.m. survey never counts",
            "vi Depot habits that cancel the night vehicle first",
            "vii Festival ticket pricing",
            "viii A plan to close every suburban route",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", night_bus_headings),
                _headings("Paragraph B", "ii", night_bus_headings),
                _headings("Paragraph C", "iii", night_bus_headings),
                _headings("Paragraph D", "iv", night_bus_headings),
                _headings("Paragraph E", "v", night_bus_headings),
                _headings("Paragraph F", "vi", night_bus_headings),
                _comp("The review looked at ______ city networks.", "35", ["thirty-five"]),
                _mcq(
                    "A bus every 45 minutes is described as:",
                    ["A A network", "B A gamble", "C A tourist loop", "D A 24-hour fleet"],
                    "B",
                ),
                _comp("Lit stops and a request-stop policy after midnight can cut ______.", "assaults", ["assault"]),
                _short("Surveys taken at what time miss the cleaner who finishes at 01:15?", "10 a.m.", ["10am", "10:00", "10 am"], 2),
                _mcq(
                    "Depots prefer to wash and fuel:",
                    ["A Between midnight and 04:00", "B At midday", "C Only on Sundays", "D After the morning peak"],
                    "A",
                ),
                _comp("Cities that added a count of hospital and warehouse ______ found riders they had classified as no demand.", "clock-outs", ["clock outs"]),
                _mcq(
                    "Night buses mainly move people whose shifts do not match:",
                    ["A The last train", "B The first taxi", "C A concert", "D A depot wash"],
                    "A",
                ),
                _ynng("Withdrawing night buses and funding a safe-streets leaflet kept the leaflet and lost the corridor.", "Yes"),
            ],
            start=27,
        ):
            ar4_questions.append({**q, "number": i, "passage_order": 3})

        ar4 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v5",
            title="Academic Reading — Digitisation, short-trip cities & night buses",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Museum digitisation", "body": AC_P9},
                {"order": 2, "title": "Passage 2 — The fifteen-minute city", "body": AC_P10},
                {"order": 3, "title": "Passage 3 — Night buses", "body": AC_P12},
            ],
            questions=ar4_questions,
        )

        salt_headings = [
            "i Carbon as a side-effect of a working marsh",
            "ii Why a flat planted field is not a creek",
            "iii Sediment supply and a drowning plain",
            "iv Who midday surveys miss",
            "v Inspection after the opening ceremony",
            "vi A miracle grass that needs no tide",
            "vii Exporting saltmarsh plants",
            "viii Why every seawall must be opened",
        ]
        ar5_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", salt_headings),
                _headings("Paragraph B", "ii", salt_headings),
                _headings("Paragraph C", "iii", salt_headings),
                _headings("Paragraph D", "iv", salt_headings),
                _headings("Paragraph E", "v", salt_headings),
                _comp("The review looked at ______ European managed-realignment sites.", "52", ["fifty-two"]),
                _comp("Open creek sites accreted about ______ millimetres a year.", "6", ["six"]),
                _tfng("Carbon storage is presented as a substitute for a working intertidal plain.", "False"),
                _ynng("The writer says every seawall should be opened.", "No"),
                _mcq(
                    "A field that sits too high becomes:",
                    ["A A mudflat", "B A dry meadow", "C A shipping channel", "D A flood wall"],
                    "B",
                ),
                _comp("Surveys taken at midday on a Saturday miss the wader roost at ______.", "dusk", ["dusk roost"]),
                _ynng("A saltmarsh measured only by a carbon invoice will keep producing glossy reports.", "Yes"),
                _short("Return period mentioned for a standing marsh, in years", "20", ["1-in-20", "1 in 20"], 1),
            ],
            start=1,
        ):
            ar5_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer presents community interpreting as mainly a waiting-room poster.", "No"),
                _comp("The review looked at ______ emergency departments.", "40", ["forty"]),
                _tfng("Using a family member under 16 as an interpreter is described as a service.", "False"),
                _ynng("A twelve-year-old who translates consent is treated as an adequate service.", "No"),
                _comp("A remote interpreter cannot see that a patient is nodding from ______.", "fear", ["fear not understanding"]),
                _ynng("A receptionist who grew up with a home language is a medical interpreter.", "No"),
                _mcq(
                    "Serious incidents clustered where staff used:",
                    [
                        "A A trained night interpreter",
                        "B A family member under 16",
                        "C A speakerphone",
                        "D A three-month booking",
                    ],
                    "B",
                ),
                _tfng("The writer says every clinic needs a booth for every language.", "False"),
                _comp("Clinics that book the same interpreter for a diabetes review saw better ______ movement.", "HbA1c", ["hba1c"]),
                _ynng("Training is described as cheaper than a lawsuit and slower than a leaflet.", "Yes"),
                _mcq(
                    "“No choice” at night is described as:",
                    ["A A law of nature", "B A roster problem", "C A poster gap", "D A video failure only"],
                    "B",
                ),
                _tfng("Video interpreting always works if a telephone line exists.", "False"),
                _short("Age under which a family interpreter is criticised", "16", ["sixteen"], 1),
            ],
            start=14,
        ):
            ar5_questions.append({**q, "number": i, "passage_order": 2})
        fog_features = [
            "A Over-trust in a chart plotter",
            "B A horn with no published bearing",
            "C Gift-shop surveys at 11 a.m.",
            "D Simulator-only training",
        ]
        for i, q in enumerate(
            [
                _features("Can hide a slow drift if nobody looks out of the window", "A", fog_features),
                _features("Is treated as atmosphere by walking-tour visitors", "B", fog_features),
                _features("Misses the 07:15 east-loop commuter", "C", fog_features),
                _features("Leaves officers frozen when the screen and the window disagree", "D", fog_features),
                _comp("The review looked at ______ mid-size ports.", "22", ["twenty-two"]),
                _comp("Ports that kept a named lookout in visibility under ______ metres had fewer close-quarters events.", "500", ["five hundred"]),
                _ynng("The writer says every harbour should keep a 19th-century pattern of blasts.", "No"),
                _tfng("Near-misses clustered on mornings when a lookout had been stood down.", "True"),
                _mcq(
                    "Cities that sell fog as a brand often cancel first:",
                    ["A The gift shop", "B The night boat", "C The chart plotter", "D The museum"],
                    "B",
                ),
                _ynng("A navigation system measured only by screen uptime can still leave a nurse on an open pontoon.", "Yes"),
                _comp("A lookout is taught in the syllabus but cut on night rotas because the screen is “______”.", "good enough", ["good enough"]),
                _tfng("Hours on a quiet sea automatically build the habit of comparing screen and window.", "False"),
                _short("How many mid-size ports were in the review?", "22", ["twenty-two"], 1),
                _mcq(
                    "The writer wants “safety” to describe:",
                    [
                        "A A green dashboard",
                        "B A person watching the water",
                        "C A heritage grant only",
                        "D A walking-tour photograph",
                    ],
                    "B",
                ),
            ],
            start=27,
        ):
            ar5_questions.append({**q, "number": i, "passage_order": 3})

        ar5 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v6",
            title="Academic Reading — Saltmarsh, interpreting & fog signals",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Saltmarsh restoration", "body": AC_P13},
                {"order": 2, "title": "Passage 2 — Community interpreting", "body": AC_P14},
                {"order": 3, "title": "Passage 3 — Acoustic fog signals", "body": AC_P15},
            ],
            questions=ar5_questions,
        )

        surge_headings = [
            "i Why early and late closures both flood",
            "ii The lonely gauge",
            "iii A close-rule that lives in a drawer",
            "iv Who midday surveys miss",
            "v The underpass the brochure forgets",
            "vi A miracle gate that needs no lookout",
            "vii Exporting surplus steel",
            "viii Why every harbour should keep 19th-century chains",
        ]
        ar6_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", surge_headings),
                _headings("Paragraph B", "ii", surge_headings),
                _headings("Paragraph C", "iii", surge_headings),
                _headings("Paragraph D", "iv", surge_headings),
                _headings("Paragraph E", "v", surge_headings),
                _comp("The review looked at ______ mid-size gates.", "30", ["thirty"]),
                _comp("The useful warning window was about ______ minutes.", "90", ["ninety"]),
                _tfng("A single tide gauge is presented as enough.", "False"),
                _ynng("The writer says every harbour should keep a 19th-century pattern of chains.", "No"),
                _mcq(
                    "Closures under 40 minutes left:",
                    ["A Trucks on the inner road", "B A dry postcard", "C A gift shop", "D A mural"],
                    "A",
                ),
                _comp("Surveys taken at midday miss the ______ commuter.", "07:15", ["7:15", "east-loop"]),
                _ynng("A flood system measured only by steel uptime can still leave a truck on an inner road.", "Yes"),
                _short("Close height mentioned for the outer gauge, in metres", "4.2", ["4.2 metres"], 1),
            ],
            start=1,
        ):
            ar6_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer presents community kitchens as mainly a Saturday photograph.", "No"),
                _comp("The review looked at ______ urban programmes.", "36", ["thirty-six"]),
                _tfng("A kitchen that only opens on a festival Saturday feeds the 22:10 shift worker.", "False"),
                _ynng("A website scan of proof of address is presented as better than a nurse’s stamp.", "No"),
                _comp("Kitchens that published a ______ sitting had more repeat meals.", "Tuesday", ["tuesday sitting"]),
                _ynng("A named closer keeps the hygiene score better than “whoever stays”.", "Yes"),
                _mcq(
                    "Surveys at a lunch tasting miss:",
                    ["A The night-boat rider", "B The festival photographer", "C The grant officer", "D The mural"],
                    "A",
                ),
                _tfng("The writer says every hall should become a canteen.", "False"),
                _comp("A form a nurse can stamp in two ______ beats a website scan.", "minutes", ["2 minutes"]),
                _ynng("A kitchen measured only by festival photographs can still leave shift workers at a machine.", "Yes"),
                _mcq(
                    "Work-pass holders were found at the:",
                    ["A 12:00 queue", "B 19:00 sitting", "C Saturday festival", "D Gift shop"],
                    "B",
                ),
                _tfng("The closer can safely be left as whoever stays.", "False"),
                _short("How many urban programmes were reviewed?", "36", ["thirty-six"], 1),
            ],
            start=14,
        ):
            ar6_questions.append({**q, "number": i, "passage_order": 2})
        cross_features = [
            "A An offset zebra",
            "B A cushion a van can take at 35 mph",
            "C A bakery-cafe clipboard at 11 a.m.",
            "D A fence that leaves the loading-bay zebra",
        ]
        for i, q in enumerate(
            [
                _features("Sits 20 metres past the desire line", "A", cross_features),
                _features("Is furniture rather than a speed control", "B", cross_features),
                _features("Misses the 07:15 crossing", "C", cross_features),
                _features("Leaves people stepping out by the bakery", "D", cross_features),
                _comp("The review looked at ______ mid-size streets.", "44", ["forty-four"]),
                _comp("The useful approach speed was ______ miles per hour.", "20", ["twenty"]),
                _ynng("The writer says every side road needs a raised table.", "No"),
                _tfng("Injury falls clustered where the crossing sat on the walking desire line.", "True"),
                _mcq(
                    "Signs without a change in the road were:",
                    ["A Enough", "B Photographed and then ignored", "C Better than a table", "D A close-rule"],
                    "B",
                ),
                _ynng("A street measured only by mural likes can still leave a night-shift walker taking the gap.", "Yes"),
                _comp("Desire lines are the shortest dry path between a bus stop and a ______.", "door", ["a door"]),
                _tfng("A mural that asks drivers to share the space is presented as enough.", "False"),
                _short("How many mid-size streets were in the review?", "44", ["forty-four"], 1),
                _mcq(
                    "The writer wants streets to keep:",
                    [
                        "A Mural likes only",
                        "B A desire-line crossing and a 20-mile-per-hour approach",
                        "C The loading-bay zebra",
                        "D A festival delay",
                    ],
                    "B",
                ),
            ],
            start=27,
        ):
            ar6_questions.append({**q, "number": i, "passage_order": 3})

        ar6 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v7",
            title="Academic Reading — Surge gates, kitchens & raised crossings",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Storm-surge gates", "body": AC_P16},
                {"order": 2, "title": "Passage 2 — Community kitchens", "body": AC_P17},
                {"order": 3, "title": "Passage 3 — Raised crossings", "body": AC_P18},
            ],
            questions=ar6_questions,
        )

        light_headings = [
            "i Festival bulbs versus a published lux level",
            "ii Why facade lamps leave people in the road",
            "iii Replacement that never comes",
            "iv Who midday surveys miss",
            "v What the writer will not demand",
            "vi A floodlight on every side street",
            "vii Exporting surplus lamps",
        ]
        ar7_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", light_headings),
                _headings("Paragraph B", "ii", light_headings),
                _headings("Paragraph C", "iii", light_headings),
                _headings("Paragraph D", "iv", light_headings),
                _headings("Paragraph E", "v", light_headings),
                _comp("The review looked at ______ mid-size corridors.", "41", ["forty-one"]),
                _comp("The last useful stretch of pavement was ______ metres.", "80", ["eighty"]),
                _tfng("A festival string on a facade is presented as enough.", "False"),
                _ynng("The writer says every side street needs a floodlight.", "No"),
                _mcq(
                    "The useful replacement rule was:",
                    ["A A festival photograph", "B A named officer and 48 hours", "C A mural", "D A cafe survey"],
                    "B",
                ),
                _comp("Surveys at 11 a.m. miss the ______ wait.", "22:10", ["22.10", "ten past ten"]),
                _ynng("A night corridor measured only by festival likes can still leave a nurse in a dark kerb.", "Yes"),
                _short("Replacement window mentioned, in hours", "48", ["forty-eight"], 1),
            ],
            start=1,
        ):
            ar7_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer presents night nurseries as mainly a Saturday photograph.", "No"),
                _comp("The review looked at ______ hospital and warehouse sites.", "33", ["thirty-three"]),
                _tfng("A Saturday open-day nursery covers a 19:00–07:00 rota.", "False"),
                _ynng("A website scan at 03:00 is presented as better than a clerk’s stamp.", "No"),
                _comp("Nurseries that published a Tuesday-to-Friday ______ sitting had more repeat bookings.", "night", ["night sitting"]),
                _ynng("A named closer keeps the inspection score better than “whoever stays”.", "Yes"),
                _mcq(
                    "Daytime tasting surveys miss:",
                    ["A The 22:10 starter", "B The Saturday photographer", "C The grant officer", "D The mural"],
                    "A",
                ),
                _tfng("The writer says every workplace should become a nursery.", "False"),
                _comp("A ward clerk can stamp a form in two ______.", "minutes", ["2 minutes"]),
                _ynng("A night-care offer measured only by Saturday photographs can still leave a late-rota parent paying cash.", "Yes"),
                _mcq(
                    "Work-pass holders were found at:",
                    ["A The noon queue", "B 19:00", "C The Saturday open day", "D The gift shop"],
                    "B",
                ),
                _tfng("Closing can safely be left to whoever stays.", "False"),
                _short("How many sites were reviewed?", "33", ["thirty-three"], 1),
            ],
            start=14,
        ):
            ar7_questions.append({**q, "number": i, "passage_order": 2})
        breakfast_endings = [
            "A does not feed the child whose parent finishes at 22:10",
            "B kept the hygiene score",
            "C failed the next inspection",
            "D found eaters classified as no demand",
            "E should turn every hall into a canteen",
            "F cannot complete before dawn",
        ]
        for i, q in enumerate(
            [
                _endings("A club that only opens for a harvest festival", "A", breakfast_endings),
                _endings("Clubs that paired a paid closer with a volunteer cook", "B", breakfast_endings),
                _endings("Clubs that left the closer as whoever stays", "C", breakfast_endings),
                _endings("Schools that counted work-pass households at 07:40", "D", breakfast_endings),
                _ynng("The writer says every hall should become a canteen.", "No"),
                _comp("The review looked at ______ urban schools.", "39", ["thirty-nine"]),
                _tfng("A website scan is presented as easier for a night-shift parent than a nurse’s stamp.", "False"),
                _ynng("A breakfast offer measured only by festival photographs can still leave children eating on the bus.", "Yes"),
                _mcq(
                    "Lunch-tasting surveys miss the child who arrives at:",
                    ["A 07:35 from a night-bus stop", "B Assembly", "C The festival", "D Noon"],
                    "A",
                ),
                _comp("Volunteers pair with a paid closer and a volunteer ______.", "cook", ["volunteer cook"]),
                _tfng("The writer wants every hall to become a canteen.", "False"),
                _short("How many urban schools were reviewed?", "39", ["thirty-nine"], 1),
                _mcq(
                    "The writer wants clubs to keep:",
                    [
                        "A Festival photographs only",
                        "B A Tuesday sitting, a named closer, and a nurse’s stamp",
                        "C A website scan at dawn",
                        "D A harvest-festival queue",
                    ],
                    "B",
                ),
                _ynng("A named closer is presented as optional if the photograph is good.", "No"),
            ],
            start=27,
        ):
            ar7_questions.append({**q, "number": i, "passage_order": 3})

        ar7 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v8",
            title="Academic Reading — Last-mile lighting, night nurseries & breakfast clubs",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Last-mile lighting", "body": AC_P19},
                {"order": 2, "title": "Passage 2 — Night nurseries", "body": AC_P20},
                {"order": 3, "title": "Passage 3 — School breakfast clubs", "body": AC_P21},
            ],
            questions=ar7_questions,
        )

        roof_headings = [
            "i What cool roofs are sold as",
            "ii Heat bounced onto the street",
            "iii Trees that die after the photograph",
            "iv Who the cafe survey misses",
            "v What the writer will not demand",
            "vi A miracle coating for every shed",
            "vii Exporting surplus paint",
        ]
        ar8_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", roof_headings),
                _headings("Paragraph B", "ii", roof_headings),
                _headings("Paragraph C", "iii", roof_headings),
                _headings("Paragraph D", "iv", roof_headings),
                _headings("Paragraph E", "v", roof_headings),
                _comp("The review looked at ______ mid-size blocks.", "47", ["forty-seven"]),
                _comp("The city watered new trees for ______ years.", "3", ["three", "three years"]),
                _tfng("A white roof alone above a treeless lane is presented as enough.", "False"),
                _ynng("The writer says every shed needs a miracle material.", "No"),
                _mcq(
                    "The useful watering rule was:",
                    ["A A satellite photograph", "B A named officer and a three-year contract", "C A voucher left to residents", "D A cafe survey"],
                    "B",
                ),
                _comp("Surveys at 11 a.m. miss the ______ wait.", "16:00", ["16.00", "4 p.m.", "four o'clock"]),
                _ynng("A heat programme measured only by satellite likes can still leave a nurse in a cooked kerb.", "Yes"),
                _short("How many mid-size blocks were reviewed?", "47", ["forty-seven"], 1),
            ],
            start=1,
        ):
            ar8_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer presents warehouse cool-roof programmes as mainly a Saturday photograph.", "No"),
                _comp("The review looked at ______ warehouse roofs.", "28", ["twenty-eight"]),
                _tfng("A coating that is not recoated after ten years stays white.", "False"),
                _ynng("A title-deed scan at 03:00 is presented as better than form CR-4.", "No"),
                _comp("Sites should publish a ______ year.", "recoat", ["recoat year"]),
                _ynng("A named closer keeps the inspection score better than “whoever stays”.", "Yes"),
                _mcq(
                    "Lunch-tasting surveys miss:",
                    ["A The 16:00 loader", "B The Saturday drone", "C The grant officer", "D The mural"],
                    "A",
                ),
                _tfng("The writer says every shed should become a park.", "False"),
                _comp("A facilities clerk can stamp form ______.", "CR-4", ["CR4", "form CR-4"]),
                _ynng("A cool-roof offer measured only by Saturday photographs can still leave a loader in reflected heat.", "Yes"),
                _mcq(
                    "Work-pass holders were found at:",
                    ["A The noon queue", "B 16:00", "C The Saturday open day", "D The gift shop"],
                    "B",
                ),
                _tfng("Closing can safely be left to whoever stays.", "False"),
                _short("How many warehouse roofs were reviewed?", "28", ["twenty-eight"], 1),
            ],
            start=14,
        ):
            ar8_questions.append({**q, "number": i, "passage_order": 2})
        sleep_endings = [
            "A does not become sleepable because a brochure shows a tree",
            "B reported more recovered sleep",
            "C fails when the street is still 28°C at 22:10",
            "D found sleepers classified as no demand",
            "E should leave every guest",
            "F is not a plan",
        ]
        for i, q in enumerate(
            [
                _endings("A west-facing box room that stays hot after 21:00", "A", sleep_endings),
                _endings("Households that could move to a courtyard sofa or a hostel bed", "B", sleep_endings),
                _endings("Advice that says “open a window”", "C", sleep_endings),
                _endings("Households that counted work-pass holders after 21:00", "D", sleep_endings),
                _ynng("The writer says every guest should leave.", "No"),
                _comp("The review looked at ______ night-heat surveys.", "35", ["thirty-five"]),
                _tfng("A mural of a cool roof is presented as a fallback bed.", "False"),
                _ynng("A heatwave leaflet measured only by courtyard photographs can still leave a visitor unable to sleep.", "Yes"),
                _mcq(
                    "Courtyard-cafe surveys at 11 a.m. miss:",
                    ["A The 03:00 waking", "B The courtyard photograph", "C The grant officer", "D Noon"],
                    "A",
                ),
                _comp("A hostel bed two streets down cost £______ in the example.", "18", ["eighteen"]),
                _tfng("The writer wants every guest to leave.", "False"),
                _short("How many night-heat surveys were reviewed?", "35", ["thirty-five"], 1),
                _mcq(
                    "The writer wants leaflets to keep:",
                    [
                        "A Courtyard photographs only",
                        "B A fallback bed and a count of night waking",
                        "C Curtain advice only",
                        "D A west box room as the first offer",
                    ],
                    "B",
                ),
                _ynng("A mural of a cool roof is presented as a plan.", "No"),
            ],
            start=27,
        ):
            ar8_questions.append({**q, "number": i, "passage_order": 3})

        ar8 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v9",
            title="Academic Reading — Cool roofs, warehouse recoats & night heat",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Cool roofs and street trees", "body": AC_P22},
                {"order": 2, "title": "Passage 2 — Warehouse recoats", "body": AC_P23},
                {"order": 3, "title": "Passage 3 — Indoor night heat", "body": AC_P24},
            ],
            questions=ar8_questions,
        )

        surge_paras = ["A", "B", "C", "D", "E"]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-information-v1",
            title="Academic drill — Matching information",
            time_limit_sec=900,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Storm-surge gates", "body": AC_P16}],
            questions=[
                {**_matching_info("False closures when operators trusted a single tide gauge", "A", surge_paras), "number": 1, "passage_order": 1},
                {**_matching_info("A lonely gauge that can hide a slow drift", "B", surge_paras), "number": 2, "passage_order": 1},
                {**_matching_info("A close-rule that lives in a drawer rather than a published minute", "C", surge_paras), "number": 3, "passage_order": 1},
                {**_matching_info("Gift-shop surveys that miss the 07:15 commuter", "D", surge_paras), "number": 4, "passage_order": 1},
                {**_matching_info("A pedestrian underpass a brochure never mentions", "E", surge_paras), "number": 5, "passage_order": 1},
                {**_matching_info("A named lookout in a 90-minute window", "B", surge_paras), "number": 6, "passage_order": 1},
                {**_matching_info("Cities that cancel the night boat first", "C", surge_paras), "number": 7, "passage_order": 1},
                {**_matching_info("A flood system measured only by steel uptime", "D", surge_paras), "number": 8, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-ynng-v1",
            title="Academic drill — Yes / No / Not Given",
            time_limit_sec=900,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Community kitchens", "body": AC_P17}],
            questions=[
                {**_ynng("The writer presents community kitchens as mainly a Saturday photograph.", "No"), "number": 1, "passage_order": 1},
                {**_ynng("A kitchen that only opens on a Saturday festival does not feed a person whose shift ends at 22:10.", "Yes"), "number": 2, "passage_order": 1},
                {**_ynng("A grant that pays a chef for a Saturday photograph also pays a Wednesday cleaner.", "No"), "number": 3, "passage_order": 1},
                {**_ynng("A named closer keeps the hygiene score better than leaving closing to whoever stays.", "Yes"), "number": 4, "passage_order": 1},
                {**_ynng("Lunch-tasting surveys miss the night-boat rider who cannot queue at noon.", "Yes"), "number": 5, "passage_order": 1},
                {**_ynng("A website scan of proof of address is presented as better than a nurse’s stamp.", "No"), "number": 6, "passage_order": 1},
                {**_ynng("The writer says every hall should become a canteen.", "No"), "number": 7, "passage_order": 1},
                {**_ynng("The writer prefers hospital stamps over warehouse desks.", "Not Given", ["ynng", "ng_trap"]), "number": 8, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-summary-v1",
            title="Academic drill — Summary completion",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Raised crossings", "body": AC_P18}],
            questions=[
                {**_summary("Injury falls clustered where the crossing sat on the walking ______.", "desire line", ["desire-line"]), "number": 1, "passage_order": 1},
                {**_summary("The review’s useful approach speed was ______ miles per hour.", "20", ["twenty"]), "number": 2, "passage_order": 1},
                {**_summary("Planners sometimes move a zebra to spare a ______.", "loading bay", ["loading-bay"]), "number": 3, "passage_order": 1},
                {**_summary("A cushion a van can take at 35 miles per hour is ______.", "furniture", ["just furniture"]), "number": 4, "passage_order": 1},
                {**_summary("Streets that used a ______, not only a sign, saw the injury drop.", "raised table", ["raised-table"]), "number": 5, "passage_order": 1},
                {**_summary("Bakery-cafe clipboards at 11 a.m. miss the 07:15 crossing before the east-loop ______.", "boat", ["east-loop boat"]), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-short-v1",
            title="Academic drill — Short answer",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Storm-surge gates", "body": AC_P16}],
            questions=[
                {**_short("How many mid-size gates were reviewed?", "30", ["thirty"], 1), "number": 1, "passage_order": 1},
                {**_short("How long was the useful warning window, in minutes?", "90", ["ninety"], 1), "number": 2, "passage_order": 1},
                {**_short("Closures under how many minutes left trucks on the inner road?", "40", ["forty"], 1), "number": 3, "passage_order": 1},
                {**_short("Close when the outer gauge reads how many metres?", "4.2", ["4.2 metres", "4.2m"], 1), "number": 4, "passage_order": 1},
                {**_short("At what time are gift-shop surveys taken?", "11 a.m.", ["11am", "11:00", "11"], 2), "number": 5, "passage_order": 1},
                {**_short("What kind of underpass can a late closure flood?", "pedestrian", ["pedestrian underpass"], 2), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-table-v1",
            title="Academic drill — Table completion",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Storm-surge gates", "body": AC_P16}],
            questions=[
                {**_table("How many mid-size gates were reviewed?", "30", ["thirty"], "Gates in the review", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 1, "passage_order": 1},
                {**_table("Useful warning window, in minutes", "90", ["ninety"], "Warning window", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 2, "passage_order": 1},
                {**_table("Closures under this many minutes left trucks on the inner road", "40", ["forty"], "Short closure", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 3, "passage_order": 1},
                {**_table("Close when the outer gauge reads this many metres", "4.2", ["4.2 metres"], "Close height", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 4, "passage_order": 1},
                {**_table("Time of gift-shop surveys that miss the commuter", "11 a.m.", ["11am", "11:00"], "Survey time", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 5, "passage_order": 1},
                {**_table("Cities that treat the close-rule as leftover paperwork cancel this first", "night boat", ["the night boat"], "First cut", table_id="surge-notes", table_title="Storm-surge gates — notes"), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-notes-v1",
            title="Academic drill — Note completion",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Community kitchens", "body": AC_P17}],
            questions=[
                {**_note("A kitchen that only opens on a Saturday festival does not feed a 22:10 ______.", "shift", ["shift worker"]), "number": 1, "passage_order": 1},
                {**_note("Kitchens with a Tuesday sitting plus a named ______ had more repeat meals.", "referral", ["named referral"]), "number": 2, "passage_order": 1},
                {**_note("A grant that pays a Saturday chef does not pay a Wednesday ______.", "cleaner", ["a cleaner"]), "number": 3, "passage_order": 1},
                {**_note("Pair a paid closer with a volunteer ______ to keep the hygiene score.", "cook", ["volunteer cook"]), "number": 4, "passage_order": 1},
                {**_note("Lunch tastings miss the night-boat rider who cannot queue at ______.", "12:00", ["noon", "12.00"]), "number": 5, "passage_order": 1},
                {**_note("A nurse can stamp a form in two ______.", "minutes", ["two minutes"]), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-tfng-drill-v2",
            title="Academic drill — TFNG traps",
            time_limit_sec=900,
            difficulty="medium",
            kind="drill",
            passages=[{"order": 1, "title": "Urban heat islands", "body": AC_P1}],
            questions=[
                {**_tfng("Cities can stay warmer at night than nearby rural areas.", "True"), "number": 1, "passage_order": 1},
                {**_tfng("Cool roofs never create problems for pedestrians.", "False", ["tfng", "absolute_trap"]), "number": 2, "passage_order": 1},
                {**_tfng("Heat risk is often higher in lower-income neighbourhoods.", "True"), "number": 3, "passage_order": 1},
                {**_tfng("Every city has banned asphalt roofs.", "Not Given", ["tfng", "ng_trap"]), "number": 4, "passage_order": 1},
                {**_tfng("Green roofs need maintenance budgets.", "True"), "number": 5, "passage_order": 1},
                {**_tfng("Street trees are impossible wherever utilities exist.", "False", ["tfng", "absolute_trap"]), "number": 6, "passage_order": 1},
            ],
        )

        plastic_headings = [
            "i Why optical sorters reject some packaging",
            "ii Limits of current recycling methods",
            "iii How law is forcing recycled content",
            "iv The invention of Bakelite",
            "v Design choices that affect real recovery",
            "vi Exporting plastic waste overseas",
            "vii Why household labels fail residents",
            "viii Calling incineration a recycling plant",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-headings-drill-v1",
            title="Academic drill — Matching headings",
            time_limit_sec=720,
            difficulty="medium",
            kind="drill",
            passages=[{"order": 1, "title": "Plastic recycling", "body": AC_P4}],
            questions=[
                {**_headings("Paragraph A", "ii", plastic_headings), "number": 1, "passage_order": 1},
                {**_headings("Paragraph B", "iii", plastic_headings), "number": 2, "passage_order": 1},
                {**_headings("Paragraph C", "v", plastic_headings), "number": 3, "passage_order": 1},
                {**_headings("Paragraph D", "vii", plastic_headings), "number": 4, "passage_order": 1},
                {**_headings("Paragraph E", "viii", plastic_headings), "number": 5, "passage_order": 1},
            ],
        )

        night_headings = [
            "i Why the third night is more dangerous than the first",
            "ii Night work as a lifestyle brand",
            "iii Light, caffeine and naps that actually help",
            "iv The history of factory lighting",
            "v Which night jobs have a public-health case",
            "vi Commute risk after a block of nights",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-night-shift-v1",
            title="Academic drill — Night-shift work",
            time_limit_sec=900,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Night-shift work", "body": AC_P7}],
            questions=[
                {**_headings("Paragraph A", "i", night_headings), "number": 1, "passage_order": 1},
                {**_headings("Paragraph B", "v", night_headings), "number": 2, "passage_order": 1},
                {**_headings("Paragraph C", "iii", night_headings), "number": 3, "passage_order": 1},
                {**_ynng("The writer says error rates peak on the first night of a block.", "No"), "number": 4, "passage_order": 1},
                {**_ynng("Same-day consumer delivery is presented as a strong public-health reason for night work.", "No"), "number": 5, "passage_order": 1},
                {**_ynng("Amber lamps are said to cost less than hiring an extra staff member.", "Yes"), "number": 6, "passage_order": 1},
                {**_comp("A chair nap of about ______ minutes can restore alertness.", "20", ["twenty"], ["completion"]), "number": 7, "passage_order": 1},
                {**_short("What do some firms pay for on the last night of a block?", "a taxi", ["taxi"], 2), "number": 8, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-language-school-v1",
            title="General Training drill — Language school notice",
            time_limit_sec=600,
            kind="drill",
            difficulty="easy",
            passages=[{"order": 1, "title": "Harbour Language School", "body": GT_S7}],
            questions=[
                {**_mcq("General English classes run on:", ["A Mondays and Wednesdays", "B Tuesdays and Thursdays", "C Wednesdays only", "D Fridays"], "B"), "number": 1, "passage_order": 1},
                {**_comp("The IELTS clinic lasts ______ weeks.", "6", ["six"], ["completion"]), "number": 2, "passage_order": 1},
                {**_tfng("Late joiners are accepted on the General English course after week two.", "False"), "number": 3, "passage_order": 1},
                {**_tfng("Students may use phones in the IELTS Writing clinic.", "False"), "number": 4, "passage_order": 1},
                {**_short("Admin fee kept if you cancel in time?", "£15", ["15", "15 pounds"], 2), "number": 5, "passage_order": 1},
                {**_comp("After 18:00, enter by the ______ door.", "side", ["side door"], ["completion"]), "number": 6, "passage_order": 1},
            ],
        )

        heat_features = [
            "A The outdoor unit brand",
            "B The building envelope",
            "C Timed tariffs and cylinders",
            "D Fan heaters",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-heat-pump-v1",
            title="Academic drill — Heat-pump retrofits",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Heat-pump retrofits", "body": AC_P8}],
            questions=[
                {**_features("Should be the first job, according to surveyors", "B", heat_features), "number": 1, "passage_order": 1},
                {**_features("Tracked satisfaction more than the box on the wall", "B", heat_features), "number": 2, "passage_order": 1},
                {**_features("Can move evening demand if explained", "C", heat_features), "number": 3, "passage_order": 1},
                {**_ynng("The writer says heat pumps fail as a technology.", "No"), "number": 4, "passage_order": 1},
                {**_ynng("Grants that skip radiators can leave rooms cold.", "Yes"), "number": 5, "passage_order": 1},
                {**_comp("The review looked at ______ installs.", "1200", ["1,200", "one thousand two hundred"], ["completion"]), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-bike-hire-v1",
            title="General Training drill — Bike hire notice",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[{"order": 1, "title": "City Bike Hire", "body": GT_S8}],
            questions=[
                {**_comp("Day hire costs ______.", "£8", ["8", "8 pounds"], ["completion"]), "number": 1, "passage_order": 1},
                {**_tfng("Helmets must be paid for separately.", "False"), "number": 2, "passage_order": 1},
                {**_mcq("Return bikes this month to:", ["A Dock A", "B Dock C", "C Any street railing", "D The bakery"], "B"), "number": 3, "passage_order": 1},
                {**_comp("Late return is £2 per ______ minutes.", "15", ["fifteen"], ["completion"]), "number": 4, "passage_order": 1},
                {**_short("Number to report a puncture", "07700441902", ["07700 441902"], 3), "number": 5, "passage_order": 1},
                {**_tfng("Under-18s may pick up a bike alone.", "False"), "number": 6, "passage_order": 1},
            ],
        )

        museum_features = [
            "A Homepage traffic",
            "B Download rights",
            "C Vendor file formats",
            "D Raking light",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-museum-scan-v1",
            title="Academic drill — Museum digitisation",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Museum digitisation", "body": AC_P9}],
            questions=[
                {**_features("Predicted whether teachers used the scans", "B", museum_features), "number": 1, "passage_order": 1},
                {**_features("Can orphan a collection when a company retires a product", "C", museum_features), "number": 2, "passage_order": 1},
                {**_ynng("The writer says museums should stop scanning objects.", "No"), "number": 3, "passage_order": 1},
                {**_ynng("Paywalled viewers can recreate a locked cupboard.", "Yes"), "number": 4, "passage_order": 1},
                {**_comp("The review looked at ______ institutional portals.", "90", ["ninety"], ["completion"]), "number": 5, "passage_order": 1},
                {**_comp("A free low-resolution file should use a ______ licence.", "Creative Commons", ["creative commons"], ["completion"]), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-compost-v1",
            title="General Training drill — Community compost notice",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[{"order": 1, "title": "Riverside Community Compost", "body": GT_S9}],
            questions=[
                {**_comp("Visitors pay ______ per car.", "£4", ["4", "4 pounds"], ["completion"]), "number": 1, "passage_order": 1},
                {**_tfng("Cooked food is accepted if it is in a paper bag.", "False"), "number": 2, "passage_order": 1},
                {**_mcq("Drop green waste this month at:", ["A Bay 1", "B Bay 2", "C The gate", "D The booth"], "B"), "number": 3, "passage_order": 1},
                {**_comp("Residents need form ______ for a green card.", "RC-2", ["RC2"], ["completion"]), "number": 4, "passage_order": 1},
                {**_short("Number to book a trailer", "01632960218", ["01632 960218"], 3), "number": 5, "passage_order": 1},
                {**_tfng("Children may walk on site with an adult.", "False"), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-fifteen-min-v1",
            title="Academic drill — Fifteen-minute city",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "The fifteen-minute city", "body": AC_P10}],
            questions=[
                {**_ynng("The writer says short-trip cities are a fiction.", "No"), "number": 1, "passage_order": 1},
                {**_ynng("A painted logo moved walking more than a new grocer.", "No"), "number": 2, "passage_order": 1},
                {**_comp("The review looked at ______ European schemes.", "40", ["forty"], ["completion"]), "number": 3, "passage_order": 1},
                {**_ynng("Filtered streets can push cars onto the next road.", "Yes"), "number": 4, "passage_order": 1},
                {**_comp("Travel-time maps that ignore hills can overstate how close a ______ is.", "clinic", ["a clinic"], ["completion"]), "number": 5, "passage_order": 1},
                {**_ynng("Care trips can stack two geographies in one day.", "Yes"), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-lost-property-v1",
            title="General Training drill — Lost property notice",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[{"order": 1, "title": "Harbour Lost Property", "body": GT_S10}],
            questions=[
                {**_comp("Items are kept for ______ days.", "28", ["twenty-eight"], ["completion"]), "number": 1, "passage_order": 1},
                {**_tfng("Staff will search bus CCTV for a lost phone.", "False"), "number": 2, "passage_order": 1},
                {**_mcq("Collect this week from:", ["A Window 1", "B Window 2", "C The crate", "D The safe"], "B"), "number": 3, "passage_order": 1},
                {**_comp("Report a loss on form ______.", "LP-4", ["LP4"], ["completion"]), "number": 4, "passage_order": 1},
                {**_tfng("Umbrellas are labelled with the owner’s name.", "False"), "number": 5, "passage_order": 1},
                {**_short("Office closed for lunch between", "13:00-13:30", ["13:00–13:30", "1 and 1:30", "13.00-13.30"], 3), "number": 6, "passage_order": 1},
            ],
        )

        heritage_paras = [
            "A Festival costumes",
            "B Weekly hours",
            "C A 20-minute reading block",
            "D English delay",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-heritage-v1",
            title="Academic drill — Heritage-language schools",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Heritage-language Saturday schools", "body": AC_P11}],
            questions=[
                {**_matching_info("Predicted later reading scores more than festival events", "B", heritage_paras), "number": 1, "passage_order": 1},
                {**_matching_info("Produced larger gains on a cloze test", "C", heritage_paras), "number": 2, "passage_order": 1},
                {**_ynng("The writer says every community needs a Saturday school.", "No"), "number": 3, "passage_order": 1},
                {**_ynng("Higher attendance slowed English reading in the review.", "No"), "number": 4, "passage_order": 1},
                {**_comp("The review looked at ______ programmes.", "60", ["sixty"], ["completion"]), "number": 5, "passage_order": 1},
                {**_ynng("Unpaid parent teachers can lack literacy training.", "Yes"), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-pool-v1",
            title="General Training drill — Leisure pool rules",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[{"order": 1, "title": "Harbour Leisure Pool", "body": GT_S11}],
            questions=[
                {**_comp("Adult swim costs ______.", "£4.50", ["4.50", "4.50 pounds"], ["completion"]), "number": 1, "passage_order": 1},
                {**_tfng("Beginners should use the fast lane.", "False"), "number": 2, "passage_order": 1},
                {**_mcq("Leave during a fire alarm by:", ["A The changing rooms", "B The cafe", "C The east doors", "D Reception"], "C"), "number": 3, "passage_order": 1},
                {**_comp("Book a club lane on form ______.", "PL-6", ["PL6"], ["completion"]), "number": 4, "passage_order": 1},
                {**_tfng("Food is allowed on poolside.", "False"), "number": 5, "passage_order": 1},
                {**_short("Last admission before close", "45 minutes", ["45 min", "45 minutes before close"], 3), "number": 6, "passage_order": 1},
            ],
        )

        gt_questions = []
        for i, q in enumerate(
            [
                _mcq(
                    "What does a standard membership include?",
                    [
                        "A Gym only",
                        "B Gym, pool and group fitness classes",
                        "C Pool and café discounts only",
                        "D Personal training sessions",
                    ],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Monthly fee for standard membership (number only)?", "32", ["£32", "32 pounds"], 2, ["short_answer", "section1"]),
                _comp("Lost membership cards cost £______ to replace.", "5", ["five", "£5"], ["completion", "section1"]),
                _tfng("Towels are provided free at the leisure centre.", "False", ["tfng", "section1"]),
                _short("How many days’ notice is required to cancel?", "30", ["thirty", "30 days"], 2, ["short_answer", "section1"]),
                _mcq(
                    "Induction sessions are held on:",
                    ["A Mondays and Wednesdays", "B Tuesdays and Thursdays", "C Weekends only", "D Fridays at 09:00"],
                    "B",
                    ["mcq", "section1"],
                ),
                _tfng("Standard membership includes the gym, pool and group fitness classes.", "True", ["tfng", "section1"]),
                _short("What form number is used to join?", "LC-12", ["LC12", "form LC-12"], 2, ["short_answer", "section1"]),
                _comp("Peak hours in the evening start at ______.", "17:00", ["5 p.m.", "5pm", "17:00", "5:00"], ["completion", "section1"]),
                _tfng("Pool lanes 3–4 are reserved for members during peak hours.", "False", ["tfng", "section1"]),
                _short("Yearly membership price (number only)?", "340", ["£340", "340 pounds"], 2, ["short_answer", "section1"]),
                _comp("Lockers require a £______ coin deposit.", "1", ["£1", "one"], ["completion", "section1"]),
                _tfng("Under-16s can join without any adult signature.", "False", ["tfng", "section1"]),
            ],
            start=1,
        ):
            gt_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("The chilled bay temperature must stay between 2°C and 5°C.", "True", ["tfng", "section2"]),
                _short("Engineer extension to call if temperature is out of range?", "440", ["ext. 440", "ext 440"], 2, ["short_answer", "section2"]),
                _comp("Near-misses must be reported within ______ hours.", "24", ["twenty-four", "24 hours"], ["completion", "section2"]),
                _tfng("Personal phones are allowed in the picking zone on night shifts.", "False", ["tfng", "section2"]),
                _mcq(
                    "Visitors beyond the yellow line must wear:",
                    ["A Suits", "B High-visibility vests", "C Ear plugs only", "D White coats"],
                    "B",
                    ["mcq", "section2"],
                ),
                _tfng("Outgoing supervisors must complete the digital handover form before leaving.", "True", ["tfng", "section2"]),
                _comp("If the chilled bay is out of range for more than ______ minutes, call the engineer.", "15", ["fifteen", "15 minutes"], ["completion", "section2"]),
                _tfng("Stock may be moved to bay D without any authorisation.", "False", ["tfng", "section2"]),
                _short("Who must authorise a transfer to bay D?", "night manager", ["the night manager"], 3, ["short_answer", "section2"]),
                _mcq(
                    "Visitors must wait:",
                    ["A On the dock", "B In reception", "C In bay C", "D At the yellow line"],
                    "B",
                    ["mcq", "section2"],
                ),
                _comp("Near-miss reports use portal ______.", "RL-SAFE", ["RL SAFE", "rl-safe"], ["completion", "section2"]),
                _tfng("The memo takes effect on Monday.", "True", ["tfng", "section2"]),
                _tfng("High-visibility vests are mandatory past the yellow line.", "True", ["tfng", "section2"]),
            ],
            start=14,
        ):
            gt_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng(
                    "The writer suggests libraries increasingly support digital public services.",
                    "Yes",
                    ["ynng", "section3"],
                ),
                _ynng(
                    "Rising wifi session counts prove print borrowing no longer matters for young children.",
                    "No",
                    ["ynng", "section3"],
                ),
                _ynng(
                    "All rural libraries now open seven days a week.",
                    "Not Given",
                    ["ynng", "ng_trap", "section3"],
                ),
                _mcq(
                    "Campaigners want funders to measure outcomes such as:",
                    [
                        "A wifi hours only",
                        "B successful benefit applications assisted",
                        "C café revenue",
                        "D number of closed banks nearby",
                    ],
                    "B",
                    ["mcq", "section3"],
                ),
                _comp(
                    "Supporters say refusing help with a housing form pushes people toward paid ______.",
                    "intermediaries",
                    ["paid intermediaries"],
                    ["completion", "section3"],
                ),
                _ynng(
                    "The writer presents libraries as sometimes the last free indoor place with wifi in towns that lost banks.",
                    "Yes",
                    ["ynng", "section3"],
                ),
                _ynng(
                    "Rural branches always open seven days a week with full-time staff.",
                    "No",
                    ["ynng", "section3"],
                ),
                _comp(
                    "Well-funded city systems run coding clubs and ______ spaces.",
                    "maker",
                    ["maker spaces", "makerspaces"],
                    ["completion", "section3"],
                ),
                _ynng(
                    "Print borrowing still matters most for children under eight.",
                    "Yes",
                    ["ynng", "section3"],
                ),
                _mcq(
                    "Critics worry that mission creep turns libraries into:",
                    [
                        "A unofficial social-work offices",
                        "B bank branches",
                        "C wifi shops",
                        "D council voting halls",
                    ],
                    "A",
                    ["mcq", "section3"],
                ),
                _short(
                    "How many minutes might staff sit with a confused user?",
                    "20",
                    ["twenty", "20 minutes"],
                    2,
                    ["short_answer", "section3"],
                ),
                _ynng(
                    "The emerging middle path is partnership between librarians and specialist charities.",
                    "Yes",
                    ["ynng", "section3"],
                ),
                _comp(
                    "Rural branches may open only three ______ a week.",
                    "afternoons",
                    ["afternoon"],
                    ["completion", "section3"],
                ),
                _ynng(
                    "Librarians in the partnership model handle navigation and appointments.",
                    "Yes",
                    ["ynng", "section3"],
                ),
            ],
            start=27,
        ):
            gt_questions.append({**q, "number": i, "passage_order": 3})

        gt1 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v2",
            title="GT Reading — Leisure, workplace & libraries",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Section 1 — Leisure centre", "body": GT_S1},
                {"order": 2, "title": "Section 2 — Warehouse memo", "body": GT_S2},
                {"order": 3, "title": "Section 3 — Modern libraries", "body": GT_S3},
            ],
            questions=gt_questions,
        )

        gt2_questions = []
        for i, q in enumerate(
            [
                _mcq("The clinic job is:", ["A Full time nights", "B 20 hours, weekday mornings", "C Saturday only", "D Unpaid"], "B", ["mcq", "section1"]),
                _short("Form number for the clinic job", "WB-04", ["WB04", "form WB-04"], 2, ["short_answer", "section1"]),
                _comp("Warehouse applicants should text NIGHT plus their name to ______.", "07700900882", ["07700 900882"], ["completion", "section1"]),
                _tfng("The warehouse role is open to 16-year-olds.", "False", ["tfng", "section1"]),
                _short("Café interviews are on which date?", "3 March", ["3rd March", "March 3"], 3, ["short_answer", "section1"]),
                _mcq("Café interviews are held:", ["A At the café", "B In the museum education room", "C At Job Club", "D Online only"], "B", ["mcq", "section1"]),
                _tfng("A food-hygiene certificate is required before the café start date.", "True", ["tfng", "section1"]),
                _comp("From 12 May the 14A will not stop at ______.", "Job Club", ["the Job Club"], ["completion", "section1"]),
                _short("Use which stop on Market Square?", "stop C", ["C", "stop C"], 2, ["short_answer", "section1"]),
                _tfng("The shuttle from the square runs at weekends.", "False", ["tfng", "section1"]),
                _comp("A black rucksack was handed in on ______.", "Tuesday", ["tues"], ["completion", "section1"]),
                _short("Uncollected lost property goes to the charity shop after how many days?", "14", ["fourteen", "14 days"], 2, ["short_answer", "section1"]),
                _mcq("Steel-toe boots for the warehouse job are:", ["A Not needed", "B Supplied", "C Bought by staff", "D Optional after month one"], "B", ["mcq", "section1"]),
            ],
            start=1,
        ):
            gt2_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("Front-of-house staff may take uniforms home to wash.", "False", ["tfng", "section2"]),
                _comp("Kitchen whites are changed at the start of each ______.", "shift", ["shifts"], ["completion", "section2"]),
                _short("Where do name badges stay overnight?", "staff desk", ["the staff desk"], 3, ["short_answer", "section2"]),
                _mcq("A shift over six hours includes:", ["A A paid hour", "B A 30-minute unpaid break", "C No break", "D Two paid breaks"], "B", ["mcq", "section2"]),
                _tfng("Phones may be used in guest corridors.", "False", ["tfng", "section2"]),
                _comp("After 23:00, locked-out guests: call night security on extension ______.", "201", ["ext. 201"], ["completion", "section2"]),
                _tfng("A master key may be left in a door during a short errand.", "False", ["tfng", "section2"]),
                _short("Fire assembly point", "Car Park B", ["far end of Car Park B", "car park B"], 4, ["short_answer", "section2"]),
                _comp("Weekly alarm tests are on Tuesdays at ______.", "10:00", ["10 am", "10 a.m.", "ten"], ["completion", "section2"]),
                _mcq("Guest noise complaints go on:", ["A HV-12", "B LC-12", "C WB-04", "D RL-SAFE"], "A", ["mcq", "section2"]),
                _tfng("Maintenance faults should be posted in WhatsApp groups.", "False", ["tfng", "section2"]),
                _comp("Cash tips are recorded in the ______.", "till", ["the till"], ["completion", "section2"]),
                _tfng("Breaks should be taken in the staff room.", "True", ["tfng", "section2"]),
            ],
            start=14,
        ):
            gt2_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer thinks night markets are first a labour market, not only a tourist spectacle.", "Yes", ["ynng"]),
                _ynng("Raising pitch fees always helps the poorest vendors.", "No", ["ynng"]),
                _comp("Hygiene rules are often written for kitchens with sinks and staff ______.", "rotas", ["rota"], ["completion"]),
                _mcq(
                    "Cities that want both safety and survival invent:",
                    ["A Festival rents", "B Intermediate licences", "C A ban on carts", "D Matching awnings only"],
                    "B",
                    ["mcq"],
                ),
                _tfng("A raid that empties a market for a week is presented as the best long-term tool.", "False"),
                _ynng("Resident complaints are sometimes a proxy for who belongs on the pavement after dark.", "Yes", ["ynng"]),
                _short("Until what time might a market stay open on a street of new apartments?", "02:00", ["2 a.m.", "2am", "02:00"], 2, ["short_answer"]),
                _mcq(
                    "Some cities now publish a one-page compact covering hours, waste collection and:",
                    ["A A named officer", "B Ticket prices", "C Hotel ratings", "D Cycle hire"],
                    "A",
                    ["mcq"],
                ),
                _ynng("The writer romanticises every stall, including those with child labour.", "No", ["ynng"]),
                _comp("Night markets are compared to infrastructure like a ______ route.", "bus", ["bus route"], ["completion"]),
                _tfng("Pricing markets as a festival can push out vendors who cannot pay festival rents.", "True"),
                _ynng("The writer says inspections that are only for show can hide overcrowding and counterfeit goods.", "Yes", ["ynng"]),
                _comp("Stallholders rent a few square ______.", "metres", ["meters"], ["completion"]),
                _mcq(
                    "The practical paperwork that 'keeps the lights on' is described as:",
                    ["A Dull", "B Optional", "C A tourist brochure", "D A raid"],
                    "A",
                    ["mcq"],
                ),
            ],
            start=27,
        ):
            gt2_questions.append({**q, "number": i, "passage_order": 3})

        gt2 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v3",
            title="GT Reading — Jobs, hotel handbook & night markets",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Section 1 — Job Club notices", "body": GT_S4},
                {"order": 2, "title": "Section 2 — Hotel handbook", "body": GT_S5},
                {"order": 3, "title": "Section 3 — Night markets", "body": GT_S6},
            ],
            questions=gt2_questions,
        )

        gt3_notices = [
            "A Harbour Language School",
            "B City Bike Hire",
            "C Riverside Community Compost",
        ]
        gt3_questions = []
        for i, q in enumerate(
            [
                _features("Which notice mentions a placement test on the first night?", "A", gt3_notices, ["matching_features", "section1"]),
                _features("Which notice charges visitors £4 per car?", "C", gt3_notices, ["matching_features", "section1"]),
                _features("Which notice asks you to post a key through a slot after 22:00?", "B", gt3_notices, ["matching_features", "section1"]),
                _mcq(
                    "General English classes run on:",
                    ["A Mondays and Wednesdays", "B Tuesdays and Thursdays", "C Weekends only", "D Fridays at 09:00"],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Fee for the twelve-week General English course (number only)?", "180", ["£180", "180 pounds"], 2, ["short_answer", "section1"]),
                _comp("Enrol on form ______.", "HLS-3", ["HLS3", "form HLS-3"], ["completion", "section1"]),
                _tfng("Late joiners are accepted after week two of General English.", "False", ["tfng", "section1"]),
                _short("Maximum students on the IELTS Writing clinic?", "12", ["twelve"], 2, ["short_answer", "section1"]),
                _tfng("The language school provides student parking.", "False", ["tfng", "section1"]),
                _comp("Return hired bikes to Dock ______ on Quay Street.", "C", ["dock C"], ["completion", "section1"]),
                _tfng("Under-18s may collect a hire bike without a parent.", "False", ["tfng", "section1"]),
                _comp("Residents compost for free with a green card from form ______.", "RC-2", ["RC2", "form RC-2"], ["completion", "section1"]),
                _tfng("Cooked food may be left at the compost site.", "False", ["tfng", "section1"]),
            ],
            start=1,
        ):
            gt3_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("Harbour Lost Property is open on Saturdays.", "False", ["tfng", "section2"]),
                _short("Form number to report a loss", "LP-4", ["LP4", "form LP-4"], 2, ["short_answer", "section2"]),
                _comp("Unclaimed items are kept for ______ days, then donated.", "28", ["twenty-eight", "28 days"], ["completion", "section2"]),
                _tfng("Staff will search bus CCTV for a phone left on a bus.", "False", ["tfng", "section2"]),
                _short("Which window do you collect from?", "Window 2", ["window 2", "2"], 2, ["short_answer", "section2"]),
                _comp("Valuables over £______ go in the safe.", "50", ["£50", "fifty"], ["completion", "section2"]),
                _tfng("You may email a photo of your passport instead of bringing ID.", "False", ["tfng", "section2"]),
                _short("Adult swim price (number only)?", "4.50", ["£4.50", "4.50 pounds"], 2, ["short_answer", "section2"]),
                _comp("Book a club lane at least ______ hours ahead.", "48", ["forty-eight", "48 hours"], ["completion", "section2"]),
                _tfng("Food is allowed on poolside if bought from the cafe.", "False", ["tfng", "section2"]),
                _short("Form number to book a club lane", "PL-6", ["PL6", "form PL-6"], 2, ["short_answer", "section2"]),
                _mcq(
                    "If the fire alarm sounds, leave by:",
                    ["A The changing rooms", "B The cafe", "C The east doors", "D Window 2"],
                    "C",
                    ["mcq", "section2"],
                ),
                _tfng("Same-day lane hire is available at reception.", "False", ["tfng", "section2"]),
            ],
            start=14,
        ):
            gt3_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents adult apprenticeships as a normal route, not a consolation prize.", "Yes", ["ynng", "section3"]),
                _ynng("A driving licence can replace the Level 2 maths requirement.", "No", ["ynng", "section3"]),
                _comp("The programme mixes three placement days with two days in ______.", "college", ["the college"], ["completion", "section3"]),
                _short("Application form number", "HAC-9", ["HAC9", "form HAC-9"], 2, ["short_answer", "section3"]),
                _comp("The advertised year-one training wage is £______ an hour.", "7.20", ["£7.20", "7.2"], ["completion", "section3"]),
                _tfng("Travel to campus is refunded for every trainee.", "False", ["tfng", "section3"]),
                _ynng("Late HAC-9 forms are automatically rejected.", "No", ["ynng", "section3"]),
                _short("Which block houses the workshops?", "Block D", ["block D", "D"], 2, ["short_answer", "section3"]),
                _comp("If a placement falls through, the college has ______ weeks to find another.", "6", ["six", "6 weeks"], ["completion", "section3"]),
                _ynng("A trainee may switch to a classroom-only diploma without an interview.", "No", ["ynng", "section3"]),
                _mcq(
                    "A written transfer may be requested:",
                    ["A On day one", "B After the first six months", "C Only in year two", "D Never"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("The writer says paperwork, not the brochure photograph, decides who actually starts.", "Yes", ["ynng", "section3"]),
                _comp("Apply by the last Friday in ______.", "June", ["june"], ["completion", "section3"]),
                _tfng("Safety boots are supplied by the college.", "True", ["tfng", "section3"]),
            ],
            start=27,
        ):
            gt3_questions.append({**q, "number": i, "passage_order": 3})

        gt3 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v4",
            title="GT Reading — Notices, pool rules & adult apprenticeships",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S7}\n\n{GT_S8}\n\n{GT_S9}",
                },
                {
                    "order": 2,
                    "title": "Section 2 — Lost property & leisure pool",
                    "body": f"{GT_S10}\n\n{GT_S11}",
                },
                {"order": 3, "title": "Section 3 — Adult apprenticeships", "body": GT_S12},
            ],
            questions=gt3_questions,
        )

        gt4_notices = [
            "A Harbour Evening Market",
            "B City Hall room hire",
            "C Quay Adult Literacy",
        ]
        gt4_questions = []
        for i, q in enumerate(
            [
                _features("Which notice uses form EM-1?", "A", gt4_notices, ["matching_features", "section1"]),
                _features("Which notice forbids bringing a kettle?", "B", gt4_notices, ["matching_features", "section1"]),
                _features("Which notice supplies laptops?", "C", gt4_notices, ["matching_features", "section1"]),
                _short("Saturday pitch price (number only)?", "22", ["£22", "22 pounds"], 2, ["short_answer", "section1"]),
                _comp("Pay for a market pitch by ______ the day before.", "16:00", ["4 p.m.", "4pm", "16:00"], ["completion", "section1"]),
                _tfng("Generators may run after 19:00 on the market.", "False", ["tfng", "section1"]),
                _comp("Book a City Hall room on form ______.", "CH-8", ["CH8", "form CH-8"], ["completion", "section1"]),
                _tfng("Same-week City Hall bookings are accepted.", "False", ["tfng", "section1"]),
                _short("Oak Room capacity", "40", ["forty"], 2, ["short_answer", "section1"]),
                _mcq(
                    "If the City Hall alarm sounds, leave by:",
                    ["A The main steps", "B The river doors", "C Gate 3", "D Desk B"],
                    "B",
                    ["mcq", "section1"],
                ),
                _comp("Literacy drop-in uses form ______.", "AL-4", ["AL4", "form AL-4"], ["completion", "section1"]),
                _tfng("Children may sit in on the literacy drop-in.", "False", ["tfng", "section1"]),
                _short("Last drop-in before the August break", "23 July", ["23rd July", "July 23"], 3, ["short_answer", "section1"]),
            ],
            start=1,
        ):
            gt4_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("Staff passwords must be changed every 90 days.", "True", ["tfng", "section2"]),
                _comp("Save work to the ______ drive, not the desktop.", "S:", ["S", "S drive"], ["completion", "section2"]),
                _tfng("USB sticks are allowed in workshops.", "False", ["tfng", "section2"]),
                _short("Extension to call if you lose a staff badge", "310", ["ext. 310", "ext 310"], 2, ["short_answer", "section2"]),
                _comp("A replacement badge costs £______.", "8", ["£8", "eight"], ["completion", "section2"]),
                _tfng("Fire assembly is in the quad.", "False", ["tfng", "section2"]),
                _comp("Alarm tests are on Thursdays at ______.", "11:00", ["11 am", "11 a.m.", "eleven"], ["completion", "section2"]),
                _mcq(
                    "Visitors sign in at:",
                    ["A Desk A", "B Desk B", "C The side gate", "D Car Park C"],
                    "B",
                    ["mcq", "section2"],
                ),
                _tfng("After 18:00 staff should use the Ferry Lane door.", "True", ["tfng", "section2"]),
                _tfng("Desktops are wiped every Sunday at 02:00.", "True", ["tfng", "section2"]),
                _short("Minimum password length", "12", ["twelve"], 2, ["short_answer", "section2"]),
                _comp("A shared account is disabled on ______.", "sight", ["on sight"], ["completion", "section2"]),
                _tfng("Desk A is for visitors this term.", "False", ["tfng", "section2"]),
            ],
            start=14,
        ):
            gt4_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents independent shops as mainly a lifestyle choice.", "No", ["ynng", "section3"]),
                _ynng("When the last grocer closed, bus-dependent residents always switched neatly to a distant supermarket.", "No", ["ynng", "section3"]),
                _comp("The review looked at ______ British towns.", "48", ["forty-eight"], ["completion", "section3"]),
                _ynng("A lower rate for food shops and chemists that stay open on Tuesday is described as more useful than a cut only for empty units.", "Yes", ["ynng", "section3"]),
                _tfng("The writer says every boutique should be saved.", "False", ["tfng", "section3"]),
                _comp("A 40-square-metre bakery sits badly under rates designed for a ______ store.", "department", ["department store"], ["completion", "section3"]),
                _ynng("A high street measured only by footfall cameras can report vitality while walkers cannot buy dinner.", "Yes", ["ynng", "section3"]),
                _mcq(
                    "The passage asks councils to count:",
                    ["A The Saturday crowd", "B The Tuesday basket", "C Mural likes", "D Festival tickets"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("Card terminal fees can matter more than looking old-fashioned for a small basket.", "Yes", ["ynng", "section3"]),
                _comp("Night-time deliveries that miss a one-person shop leave stock on the ______.", "pavement", ["sidewalk"], ["completion", "section3"]),
                _tfng("A mural and a festival are presented as better policy than a rate cut for a chemist.", "False", ["tfng", "section3"]),
                _short("Supermarket distance in the model, in kilometres", "5", ["five", "five kilometres"], 1, ["short_answer", "section3"]),
                _mcq_multi(
                    "Which TWO points does the writer make about independent shops?",
                    [
                        "A Every boutique should be saved",
                        "B Rents are the first squeeze",
                        "C A high street can look vital while walkers cannot buy dinner",
                        "D Murals replace a chemist",
                        "E Department-store rates fit a small bakery well",
                    ],
                    ["B", "C"],
                    ["mcq_multi", "section3"],
                ),
            ],
            start=27,
        ):
            gt4_questions.append({**q, "number": i, "passage_order": 3})

        gt4 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v5",
            title="GT Reading — Market, hall hire & the high street",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S13}\n\n{GT_S14}\n\n{GT_S15}",
                },
                {"order": 2, "title": "Section 2 — College IT and fire", "body": GT_S16},
                {"order": 3, "title": "Section 3 — Independent high streets", "body": GT_S17},
            ],
            questions=gt4_questions,
        )

        gt5_notices = [
            "A Harbour Visitor Desk",
            "B Night-bus pass",
            "C Quay Adult Cycling",
        ]
        gt5_questions = []
        for i, q in enumerate(
            [
                _features("Which notice uses form HV-3?", "A", gt5_notices, ["matching_features", "section1"]),
                _features("Which notice uses form NB-2?", "B", gt5_notices, ["matching_features", "section1"]),
                _features("Which notice uses form QC-1?", "C", gt5_notices, ["matching_features", "section1"]),
                _comp("Meet for the lighthouse walk at the red kiosk on Pier ______.", "3", ["pier 3"], ["completion", "section1"]),
                _short("Adult lighthouse-walk fee if paid today (£)", "18", ["£18", "eighteen"], 2, ["short_answer", "section1"]),
                _tfng("Dogs may join the lighthouse walk.", "False", ["tfng", "section1"]),
                _comp("Collect a night-bus pass from Window ______.", "4", ["window 4"], ["completion", "section1"]),
                _tfng("Night-bus applications may be completed online.", "False", ["tfng", "section1"]),
                _short("Night-bus pass validity in months", "12", ["twelve"], 2, ["short_answer", "section1"]),
                _mcq(
                    "If the fog horn sounds, cycling sessions:",
                    ["A Still ride", "B Cancel and add a week", "C Move to the leisure centre", "D Become a classroom talk"],
                    "B",
                    ["mcq", "section1"],
                ),
                _comp("Cycling meets at the blue shelter in ______ Park.", "Ferry", ["Ferry Park"], ["completion", "section1"]),
                _tfng("The cycling course lends bikes.", "False", ["tfng", "section1"]),
                _short("Cycling course fee (£)", "28", ["£28", "twenty-eight"], 2, ["short_answer", "section1"]),
            ],
            start=1,
        ):
            gt5_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("Trainers are allowed on deck after 07:00.", "False", ["tfng", "section2"]),
                _comp("A replacement ferry badge costs £______.", "6", ["£6", "six"], ["completion", "section2"]),
                _short("Extension to call if you lose a ferry badge", "208", ["ext. 208", "ext 208"], 2, ["short_answer", "section2"]),
                _tfng("The east loop runs on Mondays.", "False", ["tfng", "section2"]),
                _comp("The night boat’s last departure is ______ from Pier 2.", "22:10", ["10:10 p.m.", "10.10 pm"], ["completion", "section2"]),
                _tfng("Maps are kept at the kiosk.", "False", ["tfng", "section2"]),
                _mcq(
                    "Dogs travel free:",
                    ["A On any deck", "B On the lower deck only", "C Only on Mondays", "D Only with a pass"],
                    "B",
                    ["mcq", "section2"],
                ),
                _comp("First aid kits are in the ______.", "wheelhouse", ["the wheelhouse"], ["completion", "section2"]),
                _tfng("Staff may serve passengers from the staff kettle.", "False", ["tfng", "section2"]),
                _comp("Staff food is eaten in the mess behind Gate ______.", "4", ["gate 4"], ["completion", "section2"]),
                _short("Fog-horn passenger phone number", "03004412288", ["0300 441 2288"], 1, ["short_answer", "section2"]),
                _tfng("Pier 1 is for passengers this month.", "False", ["tfng", "section2"]),
                _mcq(
                    "After 22:30, staff must not send passengers to:",
                    ["A The yellow board", "B The open pontoon", "C Gate 4", "D The wheelhouse"],
                    "B",
                    ["mcq", "section2"],
                ),
            ],
            start=14,
        ):
            gt5_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents fog mainly as a romance for tourist boards.", "No", ["ynng", "section3"]),
                _comp("The review looked at ______ mid-size ports.", "28", ["twenty-eight"], ["completion", "section3"]),
                _ynng("Desks that may move a ticket once keep more goodwill than desks that only refund a booking fee.", "Yes", ["ynng", "section3"]),
                _tfng("The writer says every foggy morning should run a full timetable.", "False", ["tfng", "section3"]),
                _comp("A 22:10 cancellation leaves ______ workers on the quay.", "shift", ["shift workers"], ["completion", "section3"]),
                _ynng("Surveys in a gift shop at 11 a.m. miss the 07:15 east-loop commuter.", "Yes", ["ynng", "section3"]),
                _mcq(
                    "Cities that treat the night boat as leftover entertainment:",
                    ["A Protect it first", "B Cancel it first", "C Add a second horn", "D Move it to midday"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("A yellow board with a map replaces a clerk.", "No", ["ynng", "section3"]),
                _comp("Ports that counted work passes on the first boat found riders classified as no ______.", "demand", ["no demand"], ["completion", "section3"]),
                _tfng("A fog horn is presented as a reason to keep a tourist loop and cut a nurse’s corridor.", "False", ["tfng", "section3"]),
                _short("How many mid-size ports were reviewed?", "28", ["twenty-eight"], 1, ["short_answer", "section3"]),
                _mcq(
                    "The passage asks harbours to keep:",
                    [
                        "A Brochure photographs only",
                        "B A move-once ticket rule, a protected night boat, and a count of work passes",
                        "C A gift shop survey as the only timetable tool",
                        "D A full timetable every foggy morning",
                    ],
                    "B",
                    ["mcq", "section3"],
                ),
                _mcq_multi(
                    "Which TWO groups are hurt when a night boat is cancelled in fog?",
                    [
                        "A Shift workers on the quay",
                        "B Gift-shop surveyors at 11 a.m.",
                        "C Hospital rotas that then have a gap",
                        "D Postcard printers",
                        "E Heritage-grant officers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A fog horn replaces a plan.", "No", ["ynng", "section3"]),
            ],
            start=27,
        ):
            gt5_questions.append({**q, "number": i, "passage_order": 3})

        gt5 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v6",
            title="GT Reading — Visitor desk, ferry handbook & harbour fog",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S18}\n\n{GT_S19}\n\n{GT_S20}",
                },
                {"order": 2, "title": "Section 2 — Harbour ferry handbook", "body": GT_S21},
                {"order": 3, "title": "Section 3 — Fog as a harbour brand", "body": GT_S22},
            ],
            questions=gt5_questions,
        )

        gt6_notices = [
            "A Pier Gallery",
            "B Tidal-gate handbook",
            "C Quay Community Kitchen",
        ]
        gt6_questions = []
        for i, q in enumerate(
            [
                _features("Which notice uses form PG-4?", "A", gt6_notices, ["matching_features", "section1"]),
                _features("Which notice uses form CK-2?", "C", gt6_notices, ["matching_features", "section1"]),
                _features("Which notice uses extension 214?", "B", gt6_notices, ["matching_features", "section1"]),
                _comp("Meet for the print talk at the bronze door on ______ Lane.", "Wharf", ["Wharf Lane"], ["completion", "section1"]),
                _short("Adult print-talk fee if paid today (£)", "14", ["£14", "fourteen"], 2, ["short_answer", "section1"]),
                _tfng("Arrive on Friday with a Thursday code.", "False", ["tfng", "section1"]),
                _comp("Close the gate when the outer gauge reads ______ metres.", "4.2", ["4.2 metres"], ["completion", "section1"]),
                _tfng("Trainers are allowed on the walkway after 07:00.", "False", ["tfng", "section1"]),
                _short("Tidal-gate lookout window in minutes", "90", ["ninety"], 2, ["short_answer", "section1"]),
                _mcq(
                    "If the fog horn sounds, the kitchen:",
                    ["A Still cooks", "B Cancels and adds a week", "C Moves to the marquee", "D Becomes a festival"],
                    "B",
                    ["mcq", "section1"],
                ),
                _comp("Kitchen volunteers meet at the side door on ______ Lane.", "Net", ["Net Lane"], ["completion", "section1"]),
                _tfng("The kitchen lends closed shoes.", "False", ["tfng", "section1"]),
                _short("Kitchen sitting start time", "19:00", ["7 p.m.", "19:00"], 2, ["short_answer", "section1"]),
            ],
            start=1,
        ):
            gt6_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("A replacement tidal-gate badge costs £7.", "True", ["tfng", "section2"]),
                _comp("Call extension ______ if you lose a badge.", "214", ["ext. 214"], ["completion", "section2"]),
                _short("Fog-horn truck phone number", "03005521199", ["0300 552 1199"], 1, ["short_answer", "section2"]),
                _tfng("The screen is a substitute for the lookout.", "False", ["tfng", "section2"]),
                _comp("First aid kits are in the ______ house.", "gate", ["gate house"], ["completion", "section2"]),
                _tfng("Staff may serve passengers from the staff kettle.", "False", ["tfng", "section2"]),
                _mcq(
                    "Do not close the gate on:",
                    ["A A pair of gauges", "B A single gauge", "C A falling river", "D A named lookout"],
                    "B",
                    ["mcq", "section2"],
                ),
                _comp("Staff food is eaten in the mess behind Gate ______.", "6", ["gate 6"], ["completion", "section2"]),
                _tfng("Incident notes may include a medical guess.", "False", ["tfng", "section2"]),
                _comp("A named person stays on the outer pile for the ______-minute window.", "90", ["ninety"], ["completion", "section2"]),
                _short("Replacement badge cost (£)", "7", ["£7", "seven"], 1, ["short_answer", "section2"]),
                _tfng("The inner road may stay open after the horn if trucks are late.", "False", ["tfng", "section2"]),
                _mcq(
                    "After the horn, staff must not send trucks onto:",
                    ["A The gate house", "B The open pontoon", "C Gate 6", "D Desk B"],
                    "B",
                    ["mcq", "section2"],
                ),
            ],
            start=14,
        ):
            gt6_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents storm-surge gates mainly as a harbour brand for tourist boards.", "No", ["ynng", "section3"]),
                _comp("The review looked at ______ mid-size gates.", "30", ["thirty"], ["completion", "section3"]),
                _ynng("Desks that may move a ticket once keep more goodwill than desks that only refund a booking fee.", "Yes", ["ynng", "section3"]),
                _tfng("The writer says every surge should keep a full timetable.", "False", ["tfng", "section3"]),
                _comp("A 22:10 cancellation leaves ______ workers on the quay.", "shift", ["shift workers"], ["completion", "section3"]),
                _ynng("Surveys in a gift shop at 11 a.m. miss the 07:15 east-loop commuter.", "Yes", ["ynng", "section3"]),
                _mcq(
                    "Cities that treat the night boat as leftover entertainment:",
                    ["A Protect it first", "B Cancel it first", "C Add a second gate", "D Move it to midday"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("A green dashboard replaces a lookout.", "No", ["ynng", "section3"]),
                _comp("Ports that counted work passes on the first boat found riders classified as no ______.", "demand", ["no demand"], ["completion", "section3"]),
                _tfng("A siren is presented as a replacement for a plan.", "False", ["tfng", "section3"]),
                _short("How many mid-size gates were reviewed?", "30", ["thirty"], 1, ["short_answer", "section3"]),
                _mcq(
                    "The passage asks harbours to keep:",
                    [
                        "A Brochure photographs only",
                        "B A move-once ticket rule, a published close-rule, and a count of work passes",
                        "C A gift-shop survey as the only close-rule",
                        "D A full timetable every surge",
                    ],
                    "B",
                    ["mcq", "section3"],
                ),
                _mcq_multi(
                    "Which TWO groups are hurt when a gate closes late?",
                    [
                        "A Shift workers on the quay",
                        "B Gift-shop surveyors at 11 a.m.",
                        "C Hospital rotas that then have a gap",
                        "D Postcard printers",
                        "E Heritage-grant officers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A siren replaces a plan.", "No", ["ynng", "section3"]),
            ],
            start=27,
        ):
            gt6_questions.append({**q, "number": i, "passage_order": 3})

        gt6 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v7",
            title="GT Reading — Gallery, tidal-gate handbook & surge branding",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S23}\n\n{GT_S24}\n\n{GT_S25}",
                },
                {"order": 2, "title": "Section 2 — Tidal-gate handbook", "body": GT_S24},
                {"order": 3, "title": "Section 3 — Gates as a harbour brand", "body": GT_S26},
            ],
            questions=gt6_questions,
        )

        gt7_questions = []
        for i, q in enumerate(
            [
                _short("Night-nursery form number", "NN-3", ["NN3", "form NN-3"], 2, ["short_answer", "section1"]),
                _comp("A booked night costs £______ per child.", "8", ["eight"], ["completion", "section1"]),
                _tfng("Under-12 months are taken if a clerk stamps the form.", "False", ["tfng", "section1"]),
                _short("Breakfast-club form number", "BC-5", ["BC5", "form BC-5"], 2, ["short_answer", "section1"]),
                _comp("Breakfast sitting starts at ______.", "07:20", ["7:20", "7.20"], ["completion", "section1"]),
                _tfng("A website scan is enough for the nursery after 18:00.", "False", ["tfng", "section1"]),
                _mcq(
                    "If a surge-gate drill closes Net Lane, use:",
                    ["A The marquee", "B The back stair by Desk C", "C Gate 4", "D The cafe"],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Lighting replacement form", "LL-2", ["LL2", "form LL-2"], 2, ["short_answer", "section1"]),
                _tfng("The breakfast club cancels if it rains.", "False", ["tfng", "section1"]),
                _comp("Nursery groups are ______ or fewer.", "8", ["eight"], ["completion", "section1"]),
                _mcq(
                    "Who must stamp a nursery referral?",
                    ["A A tourist", "B A ward clerk or shift lead", "C A mural painter", "D A cafe surveyor"],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Breakfast email if you miss two Tuesdays", "breakfast.club@northband.app", ["breakfast.club@northband.app"], 3, ["short_answer", "section1"]),
                _tfng("Helmets are required at the breakfast club.", "False", ["tfng", "section1"]),
            ],
            start=1,
        ):
            gt7_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("A replacement lamp should be fitted within 48 hours.", "True", ["tfng", "section2"]),
                _comp("Call extension ______ if a stop kerb is dark after 21:00.", "309", ["ext. 309"], ["completion", "section2"]),
                _short("Last-mile length that must meet the lux level, in metres", "80", ["eighty"], 1, ["short_answer", "section2"]),
                _tfng("The budget may go to a facade string if the kerb is dark.", "False", ["tfng", "section2"]),
                _comp("Spare bulbs are in the store behind Gate ______.", "4", ["gate 4"], ["completion", "section2"]),
                _tfng("Walkers may be served from the staff kettle.", "False", ["tfng", "section2"]),
                _mcq(
                    "Incident notes must not include:",
                    ["A The time", "B The lamp number", "C A medical guess", "D A work-pass count"],
                    "C",
                    ["mcq", "section2"],
                ),
                _comp("Trainers are allowed on the ______ walk.", "inspection", ["inspection walk"], ["completion", "section2"]),
                _tfng("Staff tea is in the mess behind Gate 4.", "True", ["tfng", "section2"]),
                _comp("Book a lamp on form ______.", "LL-2", ["LL2", "form LL-2"], ["completion", "section2"]),
                _short("Replacement window, in hours", "48", ["forty-eight"], 1, ["short_answer", "section2"]),
                _tfng("A facade string replaces a dark kerb.", "False", ["tfng", "section2"]),
                _mcq(
                    "Call 309 when:",
                    ["A A mural is new", "B A stop kerb is dark after 21:00", "C The cafe is closed", "D A festival starts"],
                    "B",
                    ["mcq", "section2"],
                ),
            ],
            start=14,
        ):
            gt7_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents last-mile lighting mainly as a winter brand for tourist boards.", "No", ["ynng", "section3"]),
                _comp("The review looked at ______ mid-size corridors.", "41", ["forty-one"], ["completion", "section3"]),
                _ynng("Desks that log a lamp on form LL-2 keep more goodwill than desks that only reprint a festival map.", "Yes", ["ynng", "section3"]),
                _tfng("The writer says every side street needs a floodlight.", "False", ["tfng", "section3"]),
                _comp("A 22:10 wait in an unlit last 80 metres leaves ______ workers in the carriageway.", "shift", ["shift workers"], ["completion", "section3"]),
                _ynng("Festival-lane cafe sheets at 11 a.m. miss the 22:10 wait.", "Yes", ["ynng", "section3"]),
                _mcq(
                    "Cities that treat the corridor as leftover decoration:",
                    ["A Protect the replacement contract first", "B Cancel the replacement contract first", "C Add a second mural", "D Move the boat to midday"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("A mural replaces a lamp.", "No", ["ynng", "section3"]),
                _comp("Corridors that counted work passes after 21:00 found walkers classified as no ______.", "demand", ["no demand"], ["completion", "section3"]),
                _tfng("A string of bulbs is presented as a replacement for a plan.", "False", ["tfng", "section3"]),
                _short("How many mid-size corridors were reviewed?", "41", ["forty-one"], 1, ["short_answer", "section3"]),
                _mcq(
                    "The passage asks streets to keep:",
                    [
                        "A Festival photographs only",
                        "B A published lux level, a 48-hour replacement, and a count of work passes",
                        "C A cafe survey as the only lux rule",
                        "D A floodlight on every side street",
                    ],
                    "B",
                    ["mcq", "section3"],
                ),
                _mcq_multi(
                    "Which TWO groups are hurt when the last 80 metres stay dark?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Hospital rotas that then have a gap",
                        "D Postcard printers",
                        "E Festival-map printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A string of bulbs replaces a plan.", "No", ["ynng", "section3"]),
            ],
            start=27,
        ):
            gt7_questions.append({**q, "number": i, "passage_order": 3})

        gt7 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v8",
            title="GT Reading — Night nursery, lighting handbook & last-mile brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S27}\n\n{GT_S28}\n\n{GT_S29}",
                },
                {"order": 2, "title": "Section 2 — Last-mile lighting handbook", "body": GT_S28},
                {"order": 3, "title": "Section 3 — Lighting as a winter brand", "body": GT_S30},
            ],
            questions=gt7_questions,
        )

        gt8_questions = []
        for i, q in enumerate(
            [
                _short("Cool-roof form number", "CR-4", ["CR4", "form CR-4"], 2, ["short_answer", "section1"]),
                _comp("A booked inspection costs £______.", "60", ["sixty"], ["completion", "section1"]),
                _tfng("West-facing box rooms are inspected last.", "False", ["tfng", "section1"]),
                _short("Tree-pit form number", "TP-6", ["TP6", "form TP-6"], 2, ["short_answer", "section1"]),
                _comp("Tree-pit sitting starts at ______.", "07:20", ["7:20", "7.20"], ["completion", "section1"]),
                _tfng("A website scan is enough for the cool-roof grant after 18:00.", "False", ["tfng", "section1"]),
                _mcq(
                    "If the west wall is too hot to stand on, the inspection moves to:",
                    ["A The marquee", "B Thursday", "C Gate 4", "D The cafe"],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Heatwave fallback-bed form", "HW-1", ["HW1", "form HW-1"], 2, ["short_answer", "section1"]),
                _tfng("Tree-pit volunteers cancel if it rains.", "False", ["tfng", "section1"]),
                _comp("Cool-roof groups are ______ roofs or fewer.", "6", ["six"], ["completion", "section1"]),
                _mcq(
                    "Who must stamp a cool-roof referral?",
                    ["A A tourist", "B A facilities clerk or landlord", "C A mural painter", "D A cafe surveyor"],
                    "B",
                    ["mcq", "section1"],
                ),
                _short("Tree-pit email if you miss two Tuesdays", "tree.pit@northband.app", ["tree.pit@northband.app"], 3, ["short_answer", "section1"]),
                _tfng("The city waters tree pits for one year if the form is stamped.", "False", ["tfng", "section1"]),
            ],
            start=1,
        ):
            gt8_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _tfng("A fallback bed should be offered within 24 hours.", "True", ["tfng", "section2"]),
                _comp("Call extension ______ if a west-facing room is still above 26°C after 21:00.", "214", ["ext. 214"], ["completion", "section2"]),
                _short("Temperature mentioned for a hot west room after 21:00, in °C", "26", ["26°C", "twenty-six"], 1, ["short_answer", "section2"]),
                _tfng("The west box room should be offered if the wall is still hot.", "False", ["tfng", "section2"]),
                _comp("Spare fans are in the store behind Gate ______.", "4", ["gate 4"], ["completion", "section2"]),
                _tfng("Guests may be served from the staff kettle.", "False", ["tfng", "section2"]),
                _mcq(
                    "Incident notes must not include:",
                    ["A The time", "B The room", "C A medical guess", "D A work-pass count"],
                    "C",
                    ["mcq", "section2"],
                ),
                _comp("The courtyard ______ may be offered before a hostel bed.", "sofa", ["courtyard sofa"], ["completion", "section2"]),
                _tfng("Trainers are allowed on the inspection walk.", "True", ["tfng", "section2"]),
                _short("Fallback-bed form", "HW-1", ["HW1", "form HW-1"], 2, ["short_answer", "section2"]),
                _mcq(
                    "Staff tea is served:",
                    ["A In the cafe", "B In the mess behind Gate 4", "C In the west box room", "D On the marquee"],
                    "B",
                    ["mcq", "section2"],
                ),
                _tfng("A medical guess belongs in the incident book.", "False", ["tfng", "section2"]),
                _comp("Book a fallback bed on form ______.", "HW-1", ["HW1"], ["completion", "section2"]),
            ],
            start=14,
        ):
            gt8_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents cool roofs mainly as a summer brand for tourist boards.", "No", ["ynng", "section3"]),
                _comp("The review looked at ______ mid-size blocks.", "47", ["forty-seven"], ["completion", "section3"]),
                _ynng("Desks that book form HW-1 keep more goodwill than desks that only reprint a roof photograph.", "Yes", ["ynng", "section3"]),
                _tfng("The writer says every shed needs a miracle coating.", "False", ["tfng", "section3"]),
                _comp("A 16:00 wait in reflected heat leaves ______ workers in the carriageway.", "shift", ["shift workers"], ["completion", "section3"]),
                _ynng("Drone-tour cafe lists at 11 a.m. miss the 16:00 wait.", "Yes", ["ynng", "section3"]),
                _mcq(
                    "Cities that treat the tree pit as leftover decoration:",
                    ["A Protect the watering contract first", "B Cancel the watering contract first", "C Add a second mural", "D Move the boat to midday"],
                    "B",
                    ["mcq", "section3"],
                ),
                _ynng("A white roof replaces a tree.", "No", ["ynng", "section3"]),
                _comp("Blocks that counted work passes after 15:00 found waiters classified as no ______.", "demand", ["no demand"], ["completion", "section3"]),
                _tfng("A drone shot is presented as a replacement for a plan.", "False", ["tfng", "section3"]),
                _short("How many mid-size blocks were reviewed?", "47", ["forty-seven"], 1, ["short_answer", "section3"]),
                _mcq(
                    "The passage asks streets to keep:",
                    [
                        "A Satellite photographs only",
                        "B A three-year watering contract, a year-ten recoat, and a count of work passes",
                        "C A cafe survey as the only heat rule",
                        "D A miracle coating on every shed",
                    ],
                    "B",
                    ["mcq", "section3"],
                ),
                _mcq_multi(
                    "Which TWO groups are hurt when the kerb takes reflected heat?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Hospital rotas that then have a gap",
                        "D Postcard printers",
                        "E Drone-shot printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A drone shot replaces a plan.", "No", ["ynng", "section3"]),
            ],
            start=27,
        ):
            gt8_questions.append({**q, "number": i, "passage_order": 3})

        gt8 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v9",
            title="GT Reading — Cool-roof grant, heatwave handbook & summer brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S31}\n\n{GT_S32}\n\n{GT_S33}",
                },
                {"order": 2, "title": "Section 2 — Heatwave rooms handbook", "body": GT_S33},
                {"order": 3, "title": "Section 3 — Cool roofs as a summer brand", "body": GT_S34},
            ],
            questions=gt8_questions,
        )

        basin_headings = [
            "i What a rain garden is sold as",
            "ii The six labels in the cross-section",
            "iii Soil that becomes a pond",
            "iv Why the shade tree is not an ornament",
            "v What leaflets should show",
            "vi A miracle basin for every street",
            "vii Exporting surplus flowers",
        ]
        ar9_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "i", basin_headings),
                _headings("Paragraph B", "iii", basin_headings),
                _headings("Paragraph C", "iv", basin_headings),
                _headings("Paragraph D", "v", basin_headings),
                _comp("The first opening at pavement height is the ______.", "kerb inlet", ["the kerb inlet"]),
                _comp("A basin that stays a pond after forty-eight hours has failed the ______.", "soil specification", ["specification"]),
                _tfng("Ordinary garden loam is presented as the specified mix.", "False"),
                _ynng("The writer says every street needs a miracle basin.", "No"),
                _mcq(
                    "The useful watering rule was:",
                    ["A A Saturday photograph", "B Three years", "C A voucher left to residents", "D A cafe survey"],
                    "B",
                ),
                _comp("The overflow weir is a slightly lower notch on the ______ kerb.", "downhill", ["downhill kerb"]),
                _ynng("A leaflet that shows only flowers invites a cleaner to lift the grate.", "No"),
                _short("How thick is the mulch layer, in millimetres?", "50", ["fifty"], 1),
                _diagram_label("Opening at pavement height", "kerb inlet", ["the kerb inlet", "inlet"], {
                    "id": "rain-garden-exam",
                    "title": "Street rain garden (cross-section)",
                    "parts": [
                        {"id": "1", "label": "1", "x": 14, "y": 28, "name": "Kerb inlet"},
                        {"id": "2", "label": "2", "x": 36, "y": 22, "name": "Mulch layer"},
                        {"id": "3", "label": "3", "x": 50, "y": 40, "name": "Engineered soil"},
                        {"id": "4", "label": "4", "x": 50, "y": 62, "name": "Underdrain"},
                        {"id": "5", "label": "5", "x": 78, "y": 18, "name": "Overflow weir"},
                        {"id": "6", "label": "6", "x": 86, "y": 8, "name": "Shade tree"},
                    ],
                }),
            ],
            start=1,
        ):
            ar9_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("The writer presents flooded kerbs as mainly bad luck.", "No"),
                _comp("The review looked at ______ mid-size streets.", "29", ["twenty-nine"]),
                _tfng("A painted drain is presented as enough.", "False"),
                _ynng("Noon gift-shop clipboards find the 16:00 nurse.", "No"),
                _comp("A locked rod hatch is a mosquito trench with a ______.", "lid", ["a lid"]),
                _ynng("Extension 214 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-dark walking rose where funding included:",
                    ["A A festival photograph only", "B A published inlet, a rod-able underdrain, and a 15:00 work-pass count", "C A gnome", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every street should become a lake.", "False"),
                _short("How many mid-size streets were reviewed?", "29", ["twenty-nine"], 1),
                _ynng("A flood programme measured only by festival photographs can still leave people in the carriageway.", "Yes"),
                _mcq(
                    "The 16:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A nurse who finishes at 15:50", "C Festival painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A gnome replaces a plan.", "False"),
                _comp("Cities that survey the cafe at 11 a.m. report ______.", "no demand", ["“no demand”", "no-demand"]),
            ],
            start=14,
        ):
            ar9_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents three-year watering as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size pits.", "31", ["thirty-one"]),
                _tfng("A tree left to a Saturday open day had higher survival than form RG-2.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "RG-2", ["form RG-2", "RG2"]),
                _ynng("Noon cafe surveys miss the 07:20 hospital rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release seedling", "B RG-2, a Tuesday sitting, a can, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer streets never water their own trees.", "False"),
                _short("How many mid-size pits were reviewed?", "31", ["thirty-one"], 1),
                _ynng("A pit without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 15:00", "C The Saturday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A shade tree that is not watered through the second summer becomes a ______.", "stump", ["a stump"]),
                _ynng("The contract is presented as the difference between a cooler kerb and a stump.", "Yes"),
            ],
            start=27,
        ):
            ar9_questions.append({**q, "number": i, "passage_order": 3})

        ar9 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v10",
            title="Academic Reading — Rain gardens, flooded kerbs & watering contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Street rain gardens", "body": AC_P25},
                {"order": 2, "title": "Passage 2 — Flooded kerbs", "body": AC_P26},
                {"order": 3, "title": "Passage 3 — Three-year watering", "body": AC_P27},
            ],
            questions=ar9_questions,
        )

        gt9_questions = []
        for i, q in enumerate(
            [
                _features("Book a Tuesday sitting on this form.", "A", ["A RG-2 volunteer notice", "B Blocked inlet notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The East Kerb shade tree is pit ______.", "RG-2", ["RG2"]),
                _tfng("A website scan after 18:00 is accepted.", "False"),
                _short("Blocked inlet: call extension", "214", ["two one four"], 1),
                _features("The overflow weir must stay clear.", "B", ["A RG-2 volunteer notice", "B Blocked inlet notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Drinks are not allowed at:",
                    ["A The tool cage", "B The rod hatch", "C The cafe", "D Gate 4"],
                    "B",
                ),
                _tfng("Saturday photographs water a pit.", "False"),
                _comp("Collect a watering can from the ______.", "tool cage", ["the tool cage"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A RG-2 volunteer notice", "B Blocked inlet notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The mural bed is presented as the watering slot.", "No"),
                _short("Inspection of the rod hatch is at", "11:00", ["11", "eleven"], 1),
                _tfng("Spare cans are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A mural pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt9_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a pit is dry.", "214", ["two one four"]),
                _tfng("The sofa rule applies to rain-garden pits.", "False"),
                _comp("A fallback sitting is booked on form ______.", "RG-2", ["RG2"]),
                _ynng("A volunteer should be sent to the mural bed if RG-2 is free.", "No"),
                _short("Spare grates are stored behind", "Gate 4", ["gate 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, pit, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 18:00 replaces form RG-2 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 16:00, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every pit should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt9_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents rain gardens as mainly a spring flower brand.", "No"),
                _comp("The review looked at ______ mid-size streets.", "29", ["twenty-nine"]),
                _tfng("A gnome in a planter is presented as drainage.", "False"),
                _ynng("Planter-cafe counts at 11 a.m. miss the 16:00 wait.", "Yes"),
                _comp("Desks should book form ______.", "RG-2", ["RG2", "form RG-2"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the kerb ponds?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still wait in a pond",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size streets were reviewed?", "29", ["twenty-nine"], 1),
                _mcq(
                    "The useful basin includes:",
                    ["A Flowers only", "B A kerb inlet, engineered soil, a rod-able underdrain, and a three-year tree", "C A gnome", "D A Saturday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the rod contract first still keep the weir useful.", "False"),
                _ynng("The writer wants every street to become a festival.", "No"),
                _comp("Evenings sold as “drained” still left a nurse in a ______.", "pond", ["a pond"]),
                _tfng("A flower leaflet is presented as better than form RG-2.", "False"),
                _ynng("The writer wants a rod hatch and a count of work passes, not only flowers.", "Yes"),
            ],
            start=27,
        ):
            gt9_questions.append({**q, "number": i, "passage_order": 3})

        gt9 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v10",
            title="GT Reading — Rain-garden notices, pit handbook & spring brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S35}\n\n{GT_S36}\n\n{GT_S37}",
                },
                {"order": 2, "title": "Section 2 — Rain-garden pits handbook", "body": GT_S37},
                {"order": 3, "title": "Section 3 — Rain gardens as a spring brand", "body": GT_S38},
            ],
            questions=gt9_questions,
        )

        ar10_questions = []
        for i, q in enumerate(
            [
                _ynng("The writer presents a mist kiosk as mainly a wellness fountain.", "No"),
                _comp("The first fitting at head height is the ______.", "spray ring", ["the spray ring"]),
                _tfng("A painted fan is presented as enough cooling.", "False"),
                _ynng("Fountain clipboards at 11:00 find the 16:00 nurse.", "No"),
                _comp("The useful form is ______.", "MK-4", ["form MK-4", "MK4"]),
                _ynng("Extension 308 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-dark waiting rose where funding included:",
                    ["A A fountain photograph only", "B Form MK-4, a seven-day inspection, and a 16:00 work-pass count", "C A painted fan", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every stop should become a fountain.", "False"),
                _short("How many mid-size stops were reviewed?", "14", ["fourteen"], 1),
                _ynng("A cooling programme measured only by wellness photographs can still leave people in the sun.", "Yes"),
                _mcq(
                    "The 16:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A nurse who finishes at 15:50", "C Fountain painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A selfie replaces a plan.", "False"),
                _comp("Cities that survey the cafe at 11 a.m. report ______.", "no demand", ["“no demand”", "no-demand"]),
            ],
            start=1,
        ):
            ar10_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Fountain clipboards at 11:00 find the 16:00 nurse.", "No"),
                _comp("A locked first-aid box is a first-aid box with a ______.", "lid", ["a lid"]),
                _ynng("Extension 308 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-dark walking rose where funding included:",
                    ["A A festival photograph only", "B A published spray ring, a shade sail, and a 16:00 work-pass count", "C A gnome", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every street should become a lake.", "False"),
                _short("How many mid-size stops were reviewed?", "14", ["fourteen"], 1),
                _ynng("A flood of heat measured only by empty-bench photographs can still leave people in the carriageway.", "Yes"),
                _mcq(
                    "The 16:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A nurse who finishes at 15:50", "C Festival painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A gnome replaces a plan.", "False"),
                _comp("Cities that survey the cafe report ______.", "no demand", ["“no demand”", "no-demand"]),
                _ynng("The writer’s useful object includes form MK-4.", "Yes"),
                _tfng("A painted fan cools a nurse in the carriageway.", "False"),
                _short("Call extension", "308", ["three zero eight"], 1),
            ],
            start=14,
        ):
            ar10_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents seven-day inspections as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size kiosks.", "16", ["sixteen"]),
                _tfng("A ring left to a Saturday open day had higher uptime than form MK-4.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "MK-4", ["form MK-4", "MK4"]),
                _ynng("Noon cafe surveys miss the 07:20 hospital rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release selfie", "B MK-4, a Wednesday sitting, a cloth, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer streets never inspect their own rings.", "False"),
                _short("How many mid-size kiosks were reviewed?", "16", ["sixteen"], 1),
                _ynng("A kiosk without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 16:00", "C The Saturday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A spray ring that is not rodded becomes a dry ______.", "ornament", ["a dry ornament"]),
                _ynng("The contract is presented as the difference between a cooler stop and a selfie pole.", "Yes"),
            ],
            start=27,
        ):
            ar10_questions.append({**q, "number": i, "passage_order": 3})

        ar10 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v11",
            title="Academic Reading — Mist kiosks, night-shift waits & nozzle contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Mist kiosks", "body": AC_P28},
                {"order": 2, "title": "Passage 2 — Night-shift waiting", "body": AC_P29},
                {"order": 3, "title": "Passage 3 — Seven-day nozzle contracts", "body": AC_P30},
            ],
            questions=ar10_questions,
        )

        gt10_questions = []
        for i, q in enumerate(
            [
                _features("Book a Wednesday sitting on this form.", "A", ["A MK-4 volunteer notice", "B Clogged nozzle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The Civic Square kiosk is ______.", "MK-4", ["MK4"]),
                _tfng("A website scan after 17:00 is accepted.", "False"),
                _short("Blocked nozzle: call extension", "308", ["three zero eight"], 1),
                _features("The drip tray must stay clear.", "B", ["A MK-4 volunteer notice", "B Clogged nozzle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Drinks are not mentioned as forbidden at:",
                    ["A The first-aid box on the plan talk", "B The cafe", "C Gate 6", "D The fountain bed"],
                    "B",
                ),
                _tfng("Saturday photographs inspect a ring.", "False"),
                _comp("Collect a cloth from the ______.", "pump cage", ["the pump cage"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A MK-4 volunteer notice", "B Clogged nozzle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The fountain bed is presented as the inspection slot.", "No"),
                _short("Inspection of the first-aid box is at", "10:00", ["10", "ten"], 1),
                _tfng("Spare cloths are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A fountain pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt10_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a kiosk is dry.", "308", ["three zero eight"]),
                _tfng("The sofa rule applies to mist kiosks.", "False"),
                _comp("A fallback sitting is booked on form ______.", "MK-4", ["MK4"]),
                _ynng("A volunteer should be sent to the fountain bed if MK-4 is free.", "No"),
                _short("Spare rings are stored behind", "Gate 6", ["gate 6"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, kiosk, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 17:00 replaces form MK-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 16:00, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every stop should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt10_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents mist kiosks as mainly a wellness fountain brand.", "No"),
                _comp("The review looked at ______ mid-size stops.", "14", ["fourteen"]),
                _tfng("A selfie pole is presented as cooling.", "False"),
                _ynng("Wellness-cafe books at 11 a.m. miss the 16:00 wait.", "Yes"),
                _comp("Desks should book form ______.", "MK-4", ["MK4", "form MK-4"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the ring stays dry?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still wait in the sun",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size stops were reviewed?", "14", ["fourteen"], 1),
                _mcq(
                    "The useful kiosk includes:",
                    ["A A fountain only", "B A spray ring, header tank, rod-able nozzle, drip tray, and seven-day sail", "C A selfie", "D A Saturday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the pump contract first still keep the sail useful.", "False"),
                _ynng("The writer wants every stop to become a festival.", "No"),
                _comp("Evenings sold as “cooled” still left a nurse in the ______.", "sun", ["the sun"]),
                _tfng("A fountain leaflet is presented as better than form MK-4.", "False"),
                _ynng("The writer wants a drip tray and a count of work passes, not only a fountain.", "Yes"),
            ],
            start=27,
        ):
            gt10_questions.append({**q, "number": i, "passage_order": 3})

        gt10 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v11",
            title="GT Reading — Mist-kiosk notices, kiosk handbook & wellness brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S39}\n\n{GT_S40}\n\n{GT_S41}",
                },
                {"order": 2, "title": "Section 2 — Mist-kiosk handbook", "body": GT_S41},
                {"order": 3, "title": "Section 3 — Mist kiosks as a wellness brand", "body": GT_S42},
            ],
            questions=gt10_questions,
        )

        ar11_questions = []
        for i, q in enumerate(
            [
                _ynng("The writer presents a night locker as mainly a padlock photograph.", "No"),
                _comp("The first fitting at the desk is form ______.", "NL-5", ["form NL-5", "NL5"]),
                _tfng("A souvenir padlock is presented as a booking.", "False"),
                _ynng("Tourist-rack counts at 11:00 find the 15:50 nurse.", "No"),
                _comp("The useful form is ______.", "NL-5", ["form NL-5", "NL5"]),
                _ynng("Extension 441 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-dark cycling rose where funding included:",
                    ["A A painted bike lane only", "B Form NL-5, Window 7, and a 16:00 work-pass count", "C A souvenir padlock", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every fence should become a locker wall.", "False"),
                _short("How many mid-size yards were reviewed?", "11", ["eleven"], 1),
                _ynng("A locker programme measured only by padlock photographs can still leave people without a bay.", "Yes"),
                _mcq(
                    "The 16:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A nurse who finishes at 15:50", "C Padlock painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A selfie replaces a plan.", "False"),
                _comp("Cities that survey the cafe at 11 a.m. report ______.", "no demand", ["“no demand”", "no-demand"]),
            ],
            start=1,
        ):
            ar11_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Tourist-rack counts at 11:00 find the 15:50 nurse.", "No"),
                _comp("A locked first-aid box is a first-aid box with a ______.", "lid", ["a lid"]),
                _ynng("Extension 441 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-dark cycling rose where funding included:",
                    ["A A souvenir padlock only", "B A published tray, Window 7, and a 16:00 work-pass count", "C A gnome", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every yard should become a park.", "False"),
                _short("How many mid-size yards were reviewed?", "11", ["eleven"], 1),
                _ynng("A flood of theft measured only by empty-fence photographs can still leave people in the carriageway.", "Yes"),
                _mcq(
                    "The 16:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A nurse who finishes at 15:50", "C Festival painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A gnome replaces a plan.", "False"),
                _comp("Cities that survey the cafe report ______.", "no demand", ["“no demand”", "no-demand"]),
                _ynng("The writer’s useful object includes form NL-5.", "Yes"),
                _tfng("A souvenir padlock keeps a helmet for a nurse in the carriageway.", "False"),
                _short("Call extension", "441", ["four four one"], 1),
            ],
            start=14,
        ):
            ar11_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents six-month contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size depots.", "18", ["eighteen"]),
                _tfng("A locker left to a Saturday padlock open day had fewer lost codes than form NL-5.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "NL-5", ["form NL-5", "NL5"]),
                _ynng("Noon cafe surveys miss the 07:10 hospital rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release selfie", "B NL-5, a Thursday sitting, a tray, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer yards never inspect their own bays.", "False"),
                _short("How many mid-size depots were reviewed?", "18", ["eighteen"], 1),
                _ynng("A locker without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 16:00", "C The Saturday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A locker that is not inspected becomes a jammed ______.", "ornament", ["a jammed ornament"]),
                _ynng("The contract is presented as the difference between a helmet on a hook and a selfie pole.", "Yes"),
            ],
            start=27,
        ):
            ar11_questions.append({**q, "number": i, "passage_order": 3})

        ar11 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v12",
            title="Academic Reading — Night lockers, helmet waits & six-month contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Night lockers", "body": AC_P32},
                {"order": 2, "title": "Passage 2 — Helmet theft after 16:00", "body": AC_P33},
                {"order": 3, "title": "Passage 3 — Six-month locker contracts", "body": AC_P34},
            ],
            questions=ar11_questions,
        )

        gt11_questions = []
        for i, q in enumerate(
            [
                _features("Book a Thursday sitting on this form.", "A", ["A NL-5 volunteer notice", "B Jammed locker notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The Night Depot bay is locker ______.", "12B", ["12b", "locker 12B"]),
                _tfng("A website scan after 16:00 is accepted.", "False"),
                _short("Jammed locker: call extension", "441", ["four four one"], 1),
                _features("The tray must stay clear.", "B", ["A NL-5 volunteer notice", "B Jammed locker notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare codes are not kept in:",
                    ["A The store behind Gate 8", "B The cafe", "C Window 7", "D The tool cage"],
                    "B",
                ),
                _tfng("Saturday photographs inspect a bay.", "False"),
                _comp("Collect a cloth from the ______.", "tool cage", ["the tool cage"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A NL-5 volunteer notice", "B Jammed locker notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The tourist rack is presented as the inspection slot.", "No"),
                _short("Inspection of the first-aid box is at", "09:00", ["9", "nine", "9:00"], 1),
                _tfng("Spare codes are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A padlock pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt11_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a locker is jammed.", "441", ["four four one"]),
                _tfng("The sofa rule applies to night lockers.", "False"),
                _comp("A fallback sitting is booked on form ______.", "NL-5", ["NL5"]),
                _ynng("A volunteer should be sent to the tourist rack if NL-5 is free.", "No"),
                _short("Spare codes are stored behind", "Gate 8", ["gate 8"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, bay, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 16:00 replaces form NL-5 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 16:00, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every yard should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt11_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents night lockers as mainly a padlock brand.", "No"),
                _comp("The review looked at ______ mid-size yards.", "11", ["eleven"]),
                _tfng("A selfie pole is presented as security.", "False"),
                _ynng("Padlock-cafe sheets at 11 a.m. miss the 16:00 wait.", "Yes"),
                _comp("Desks should book form ______.", "NL-5", ["NL5", "form NL-5"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the bay stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still have nowhere to leave a helmet",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size yards were reviewed?", "11", ["eleven"], 1),
                _mcq(
                    "The useful locker includes:",
                    ["A A padlock only", "B Form NL-5, a stamped rota, Window 7, a tray, and a Thursday inspection", "C A selfie", "D A Saturday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the locker contract first still keep Window 7 useful.", "False"),
                _ynng("The writer wants every fence to become a festival.", "No"),
                _comp("Evenings sold as “secured” still left a nurse without a ______.", "helmet", ["a helmet"]),
                _tfng("A padlock leaflet is presented as better than form NL-5.", "False"),
                _ynng("The writer wants a tray and a count of work passes, not only a padlock.", "Yes"),
            ],
            start=27,
        ):
            gt11_questions.append({**q, "number": i, "passage_order": 3})

        gt11 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v12",
            title="GT Reading — Night-locker notices, locker handbook & padlock brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S43}\n\n{GT_S44}\n\n{GT_S45}",
                },
                {"order": 2, "title": "Section 2 — Night-locker handbook", "body": GT_S45},
                {"order": 3, "title": "Section 3 — Night lockers as a padlock brand", "body": GT_S46},
            ],
            questions=gt11_questions,
        )

        ar12_questions = []
        for i, q in enumerate(
            [
                _ynng("The writer presents a community fridge as mainly a harvest photograph.", "No"),
                _comp("The first fitting at the desk is form ______.", "FS-3", ["form FS-3", "FS3"]),
                _tfng("A harvest box is presented as a booking.", "False"),
                _ynng("Harvest-box polls at 11:00 find the 18:00 baker.", "No"),
                _comp("The useful form is ______.", "FS-3", ["form FS-3", "FS3"]),
                _ynng("Extension 552 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-work drops rose where funding included:",
                    ["A A painted crate only", "B Form FS-3, Hatch 2, and a 17:00 work-pass count", "C A harvest box", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every rail should become a fridge wall.", "False"),
                _short("How many mid-size porches were reviewed?", "13", ["thirteen"], 1),
                _ynng("A fridge programme measured only by harvest photographs can still leave people without a shelf.", "Yes"),
                _mcq(
                    "The 17:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A baker who finishes at 18:00", "C Harvest painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A selfie replaces a plan.", "False"),
                _comp("Cities that survey the cafe at 11 a.m. report ______.", "no demand", ["“no demand”", "no-demand"]),
            ],
            start=1,
        ):
            ar12_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Harvest-box polls at 11:00 find the 18:00 baker.", "No"),
                _comp("A locked first-aid box is a first-aid box with a ______.", "lid", ["a lid"]),
                _ynng("Extension 552 helps only if someone answers the same day.", "Yes"),
                _mcq(
                    "After-work drops rose where funding included:",
                    ["A A harvest box only", "B A published chill tray, Hatch 2, and a 17:00 work-pass count", "C A gnome", "D A cafe survey"],
                    "B",
                ),
                _tfng("The writer says every porch should become a park.", "False"),
                _short("How many mid-size porches were reviewed?", "13", ["thirteen"], 1),
                _ynng("A flood of waste measured only by empty-crate photographs can still leave people in the carriageway.", "Yes"),
                _mcq(
                    "The 17:00 wait is mainly a problem for:",
                    ["A Cafe surveyors", "B A baker who finishes at 18:00", "C Festival painters", "D Tourist boards"],
                    "B",
                ),
                _tfng("A gnome replaces a plan.", "False"),
                _comp("Cities that survey the cafe report ______.", "no demand", ["“no demand”", "no-demand"]),
                _ynng("The writer’s useful object includes form FS-3.", "Yes"),
                _tfng("A harvest box keeps bread for a baker in the carriageway.", "False"),
                _short("Call extension", "552", ["five five two"], 1),
            ],
            start=14,
        ):
            ar12_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents seven-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size fridges.", "17", ["seventeen"]),
                _tfng("A fridge left to a Saturday harvest open day had fewer spoiled drops than form FS-3.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "FS-3", ["form FS-3", "FS3"]),
                _ynng("Noon cafe surveys miss the 07:05 bakery rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release selfie", "B FS-3, a Friday sitting, a chill tray, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer porches never inspect their own shelves.", "False"),
                _short("How many mid-size fridges were reviewed?", "17", ["seventeen"], 1),
                _ynng("A fridge without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 17:00", "C The Saturday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A fridge that is not inspected becomes a warm ______.", "ornament", ["a warm ornament"]),
                _ynng("The contract is presented as the difference between bread on a tray and a selfie pole.", "Yes"),
            ],
            start=27,
        ):
            ar12_questions.append({**q, "number": i, "passage_order": 3})

        ar12 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v13",
            title="Academic Reading — Community fridges, empty shelves & seven-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Community fridges", "body": AC_P35},
                {"order": 2, "title": "Passage 2 — Empty shelves after 17:00", "body": AC_P36},
                {"order": 3, "title": "Passage 3 — Seven-day fridge contracts", "body": AC_P37},
            ],
            questions=ar12_questions,
        )

        gt12_questions = []
        for i, q in enumerate(
            [
                _features("Book a Friday sitting on this form.", "A", ["A FS-3 volunteer notice", "B Jammed latch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The East Porch fridge is ______.", "CF-8", ["cf-8", "fridge CF-8"]),
                _tfng("A website scan after 17:00 is accepted.", "False"),
                _short("Jammed latch: call extension", "552", ["five five two"], 1),
                _features("The chill tray must stay clear.", "B", ["A FS-3 volunteer notice", "B Jammed latch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 9", "B The cafe", "C Hatch 2", "D The crate bay"],
                    "B",
                ),
                _tfng("Saturday photographs inspect a shelf.", "False"),
                _comp("Collect a cloth from the ______.", "crate bay", ["the crate bay"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A FS-3 volunteer notice", "B Jammed latch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The tourist rack is presented as the inspection slot.", "No"),
                _short("Inspection of the first-aid box is at", "08:00", ["8", "eight", "8:00"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A harvest pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt12_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a latch is jammed.", "552", ["five five two"]),
                _tfng("The sofa rule applies to community fridges.", "False"),
                _comp("A fallback sitting is booked on form ______.", "FS-3", ["FS3"]),
                _ynng("A volunteer should be sent to the tourist rack if FS-3 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 9", ["gate 9"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, porch, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 17:00 replaces form FS-3 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a baker is waiting at 17:00, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every porch should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt12_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents community fridges as mainly a harvest brand.", "No"),
                _comp("The review looked at ______ mid-size porches.", "13", ["thirteen"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Harvest-box polls at 11:00 miss the 17:00 wait.", "Yes"),
                _comp("Desks should book form ______.", "FS-3", ["FS3", "form FS-3"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the latch stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Bakers who still have nowhere to leave bread",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size porches were reviewed?", "13", ["thirteen"], 1),
                _mcq(
                    "The useful fridge includes:",
                    ["A A harvest box only", "B Form FS-3, a chill tray, Hatch 2, a shade cloth, and a Friday inspection", "C A selfie", "D A Saturday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the fridge contract first still keep Hatch 2 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Evenings sold as “stocked” still left a baker without ______.", "bread", ["surplus bread"]),
                _tfng("A harvest leaflet is presented as better than form FS-3.", "False"),
                _ynng("The writer wants a chill tray and a count of work passes, not only a harvest box.", "Yes"),
            ],
            start=27,
        ):
            gt12_questions.append({**q, "number": i, "passage_order": 3})

        gt12 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v13",
            title="GT Reading — Fridge notices, fridge handbook & harvest brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S47}\n\n{GT_S48}\n\n{GT_S49}",
                },
                {"order": 2, "title": "Section 2 — Community-fridge handbook", "body": GT_S49},
                {"order": 3, "title": "Section 3 — Community fridges as a harvest brand", "body": GT_S50},
            ],
            questions=gt12_questions,
        )

        ar13_questions = []
        for i, q in enumerate(
            [
                _ynng("The writer presents repair cafés as mainly a craft photograph.", "No"),
                _comp("The review looked at ______ mid-size workshops.", "14", ["fourteen"]),
                _tfng("A souvenir kit is presented as a booking.", "False"),
                _ynng("Souvenir-kit counts at 11:00 miss the nurse who finishes at 08:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "RC-9", ["form RC-9", "RC9"]),
                _tfng("A website scan after 18:00 is enough.", "False"),
                _mcq(
                    "Extension 663 helps only if:",
                    ["A The mural is new", "B Someone answers the same day", "C A voucher is printed", "D The cafe is closed"],
                    "B",
                ),
                _ynng("The writer wants every rail to become a peg wall.", "No"),
                _short("How many mid-size workshops were reviewed?", "14", ["fourteen"], 1),
                _comp("Keys are associated with ______.", "Hatch 3", ["hatch 3"]),
                _tfng("A leaflet replaces a bench.", "False"),
                _ynng("A café without RC-9, Hatch 3, and an oil tray still reports a successful brand.", "Yes"),
                _mcq(
                    "People who finish a night shift still have nowhere to leave:",
                    ["A A harvest box", "B A jammed lamp", "C A fridge", "D A mist ring"],
                    "B",
                ),
            ],
            start=1,
        ):
            ar13_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Overdue tools after 08:50 are presented as mainly weather.", "No"),
                _comp("A vice that stays jammed has usually failed form ______.", "RC-9", ["RC9", "form RC-9"]),
                _tfng("Souvenir-kit counts at 11:00 find the 08:00 nurse.", "False"),
                _ynng("A locked first-aid box is a reason to leave vice 7C jammed.", "No"),
                _comp("The writer’s useful form is ______.", "RC-9", ["form RC-9", "RC9"]),
                _tfng("Vice 7C jammed is presented as a first-aid problem.", "False"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A souvenir kit", "B Form RC-9, a Friday sitting, an oil tray, and a number to call", "C A gnome", "D A voucher only"],
                    "B",
                ),
                _short("Call extension", "663", ["six six three"], 1),
                _ynng("Empty-peg photographs can still leave people in the carriageway.", "Yes"),
                _comp("Collect keys at ______.", "Hatch 3", ["hatch 3"]),
                _tfng("Hatch 3 is presented as leftover decoration only.", "False"),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Dawn", "B 08:50", "C Noon", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the souvenir box keeps a lamp for a nurse.", "No"),
            ],
            start=14,
        ):
            ar13_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents nine-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size benches.", "16", ["sixteen"]),
                _tfng("A loft left to a Sunday craft open day had fewer overdue tools than form RC-9.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "RC-9", ["form RC-9", "RC9"]),
                _ynng("Noon cafe surveys miss the 08:00 night rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release selfie", "B RC-9, a Friday sitting, an oil tray, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer lofts never inspect their own benches.", "False"),
                _short("How many mid-size benches were reviewed?", "16", ["sixteen"], 1),
                _ynng("A loft without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 08:50", "C The Sunday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A loft that is not inspected becomes a warm ______.", "ornament", ["a warm ornament"]),
                _ynng("The contract is presented as the difference between a lamp on a bench and a selfie pole.", "Yes"),
            ],
            start=27,
        ):
            ar13_questions.append({**q, "number": i, "passage_order": 3})

        ar13 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v14",
            title="Academic Reading — Repair cafés, overdue tools & nine-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Repair cafés", "body": AC_P38},
                {"order": 2, "title": "Passage 2 — Overdue tools after 08:50", "body": AC_P39},
                {"order": 3, "title": "Passage 3 — Nine-day repair contracts", "body": AC_P40},
            ],
            questions=ar13_questions,
        )

        gt13_questions = []
        for i, q in enumerate(
            [
                _features("Book a Friday sitting on this form.", "A", ["A RC-9 volunteer notice", "B Jammed vice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The West Loft tool is ______.", "TL-6", ["tl-6", "tool TL-6"]),
                _tfng("A website scan after 18:00 is accepted.", "False"),
                _short("Jammed vice: call extension", "663", ["six six three"], 1),
                _features("The oil tray must stay clear.", "B", ["A RC-9 volunteer notice", "B Jammed vice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 4", "B The cafe", "C Hatch 3", "D The peg wall"],
                    "B",
                ),
                _tfng("Sunday photographs inspect a bench.", "False"),
                _comp("Collect a cloth from the ______.", "peg wall", ["the peg wall"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A RC-9 volunteer notice", "B Jammed vice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The souvenir kit box is presented as the inspection slot.", "No"),
                _short("Inspection of the first-aid box is at", "09:10", ["9:10", "nine ten"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A craft pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt13_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a vice is jammed.", "663", ["six six three"]),
                _tfng("The sofa rule applies to repair cafés.", "False"),
                _comp("A fallback sitting is booked on form ______.", "RC-9", ["RC9"]),
                _ynng("A volunteer should be sent to the souvenir kit box if RC-9 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 4", ["gate 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, loft, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 18:00 replaces form RC-9 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 08:50, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every loft should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt13_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents repair cafés as mainly a craft brand.", "No"),
                _comp("The review looked at ______ mid-size workshops.", "14", ["fourteen"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Souvenir-kit counts at 11:00 miss the 08:50 wait.", "Yes"),
                _comp("Desks should book form ______.", "RC-9", ["RC9", "form RC-9"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the vice stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still have nowhere to leave a lamp",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size workshops were reviewed?", "14", ["fourteen"], 1),
                _mcq(
                    "The useful café includes:",
                    ["A A craft box only", "B Form RC-9, an oil tray, Hatch 3, a shade cloth, and a Friday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the café contract first still keep Hatch 3 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a nurse without a ______.", "lamp", ["jammed lamp"]),
                _tfng("A craft leaflet is presented as better than form RC-9.", "False"),
                _ynng("The writer wants an oil tray and a count of work passes, not only a craft box.", "Yes"),
            ],
            start=27,
        ):
            gt13_questions.append({**q, "number": i, "passage_order": 3})

        gt13 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v14",
            title="GT Reading — Repair-café notices, loft handbook & craft brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S51}\n\n{GT_S52}\n\n{GT_S53}",
                },
                {"order": 2, "title": "Section 2 — Repair-café handbook", "body": GT_S53},
                {"order": 3, "title": "Section 3 — Repair cafés as a craft brand", "body": GT_S54},
            ],
            questions=gt13_questions,
        )

        ar14_questions = []
        for i, q in enumerate(
            [
                _ynng("The writer presents cargo-bike hubs as mainly a delivery photograph.", "No"),
                _comp("The review looked at ______ mid-size hubs.", "15", ["fifteen"]),
                _tfng("A souvenir rack is presented as a booking.", "False"),
                _ynng("Souvenir-rack counts at 11:00 miss the nurse who finishes at 07:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "HB-2", ["form HB-2", "HB2"]),
                _tfng("A website scan after 19:00 is enough.", "False"),
                _mcq(
                    "Extension 774 helps only if:",
                    ["A The mural is new", "B Someone answers the same day", "C A voucher is printed", "D The cafe is closed"],
                    "B",
                ),
                _ynng("The writer wants every rail to become a dock rail.", "No"),
                _short("How many mid-size hubs were reviewed?", "15", ["fifteen"], 1),
                _comp("Keys are associated with ______.", "Hatch 5", ["hatch 5"]),
                _tfng("A leaflet replaces a dock.", "False"),
                _ynng("A hub without HB-2, Hatch 5, and a rain cloth still reports a successful brand.", "Yes"),
                _mcq(
                    "People who finish a night shift still have nowhere to leave:",
                    ["A A harvest box", "B A crate", "C A fridge", "D A mist ring"],
                    "B",
                ),
            ],
            start=1,
        ):
            ar14_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Overdue crates after 07:15 are presented as mainly weather.", "No"),
                _comp("A hitch that stays jammed has usually failed form ______.", "HB-2", ["HB2", "form HB-2"]),
                _tfng("Souvenir-rack counts at 11:00 find the 07:00 nurse.", "False"),
                _ynng("A locked first-aid box is a reason to leave hitch 3A jammed.", "No"),
                _comp("The writer’s useful form is ______.", "HB-2", ["form HB-2", "HB2"]),
                _tfng("Hitch 3A jammed is presented as a first-aid problem.", "False"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A souvenir rack", "B Form HB-2, a Wednesday sitting, a rain cloth, and a number to call", "C A gnome", "D A voucher only"],
                    "B",
                ),
                _short("Call extension", "774", ["seven seven four"], 1),
                _ynng("Empty-rail photographs can still leave people in the carriageway.", "Yes"),
                _comp("Collect keys at ______.", "Hatch 5", ["hatch 5"]),
                _tfng("Hatch 5 is presented as leftover decoration only.", "False"),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Dawn", "B 07:15", "C Noon", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the souvenir rack keeps a crate for a nurse.", "No"),
            ],
            start=14,
        ):
            ar14_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents eleven-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size docks.", "19", ["nineteen"]),
                _tfng("A yard left to a Sunday cargo open day had fewer overdue crates than form HB-2.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _comp("The useful form is ______.", "HB-2", ["form HB-2", "HB2"]),
                _ynng("Noon cafe surveys miss the 07:00 night rota.", "Yes"),
                _mcq(
                    "The writer’s useful object is:",
                    ["A A press-release selfie", "B HB-2, a Wednesday sitting, a rain cloth, and a number to call", "C A mural", "D A voucher only"],
                    "B",
                ),
                _tfng("Richer yards never inspect their own docks.", "False"),
                _short("How many mid-size docks were reviewed?", "19", ["nineteen"], 1),
                _ynng("A yard without a named officer can fail even if the mural is new.", "Yes"),
                _mcq(
                    "Work-pass holders were found after:",
                    ["A Noon", "B 07:15", "C The Sunday open day", "D Dawn"],
                    "B",
                ),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("A yard that is not inspected becomes a warm ______.", "ornament", ["a warm ornament"]),
                _ynng("The contract is presented as the difference between a crate on a rail and a selfie pole.", "Yes"),
            ],
            start=27,
        ):
            ar14_questions.append({**q, "number": i, "passage_order": 3})

        ar14 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v15",
            title="Academic Reading — Cargo-bike hubs, overdue crates & eleven-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Cargo-bike hubs", "body": AC_P41},
                {"order": 2, "title": "Passage 2 — Overdue crates after 07:15", "body": AC_P42},
                {"order": 3, "title": "Passage 3 — Eleven-day hub contracts", "body": AC_P43},
            ],
            questions=ar14_questions,
        )

        gt14_questions = []
        for i, q in enumerate(
            [
                _features("Book a Wednesday sitting on this form.", "A", ["A HB-2 volunteer notice", "B Jammed hitch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The North Yard bike is ______.", "CB-4", ["cb-4", "bike CB-4"]),
                _tfng("A website scan after 19:00 is accepted.", "False"),
                _short("Jammed hitch: call extension", "774", ["seven seven four"], 1),
                _features("The rain cloth must stay clear.", "B", ["A HB-2 volunteer notice", "B Jammed hitch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 6", "B The cafe", "C Hatch 5", "D The dock rail"],
                    "B",
                ),
                _tfng("Sunday photographs inspect a dock.", "False"),
                _comp("Collect a cloth from the ______.", "dock rail", ["the dock rail"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A HB-2 volunteer notice", "B Jammed hitch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The souvenir rack is presented as the inspection slot.", "No"),
                _short("Inspection of the first-aid box is at", "07:40", ["7:40", "seven forty"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt14_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a hitch is jammed.", "774", ["seven seven four"]),
                _tfng("The sofa rule applies to cargo-bike hubs.", "False"),
                _comp("A fallback sitting is booked on form ______.", "HB-2", ["HB2"]),
                _ynng("A volunteer should be sent to the souvenir rack if HB-2 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 6", ["gate 6"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, yard, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 19:00 replaces form HB-2 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 07:15, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every yard should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt14_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents cargo-bike hubs as mainly a delivery brand.", "No"),
                _comp("The review looked at ______ mid-size hubs.", "15", ["fifteen"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Souvenir-rack counts at 11:00 miss the 07:15 wait.", "Yes"),
                _comp("Desks should book form ______.", "HB-2", ["HB2", "form HB-2"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the hitch stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still have nowhere to leave a crate",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size hubs were reviewed?", "15", ["fifteen"], 1),
                _mcq(
                    "The useful hub includes:",
                    ["A A cargo box only", "B Form HB-2, a rain cloth, Hatch 5, a shade cloth, and a Wednesday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the hub contract first still keep Hatch 5 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a nurse without a ______.", "crate", ["a crate"]),
                _tfng("A cargo leaflet is presented as better than form HB-2.", "False"),
                _ynng("The writer wants a rain cloth and a count of work passes, not only a cargo box.", "Yes"),
            ],
            start=27,
        ):
            gt14_questions.append({**q, "number": i, "passage_order": 3})

        gt14 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v15",
            title="GT Reading — Cargo-hub notices, yard handbook & delivery brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S55}\n\n{GT_S56}\n\n{GT_S57}",
                },
                {"order": 2, "title": "Section 2 — Cargo-hub handbook", "body": GT_S57},
                {"order": 3, "title": "Section 3 — Cargo-bike hubs as a delivery brand", "body": GT_S58},
            ],
            questions=gt14_questions,
        )

        ar15_questions = []
        wash_headings = [
            "i The first desk fitting that is not a souvenir rack",
            "ii Why an 11 a.m. cafe count hides night-shift demand",
            "iii A craft photograph sold as a wash-house",
            "iv When a phone extension is useless",
            "v Why every rail should become a folding bench",
            "vi Why a selfie pole is not a plan",
            "vii How weather alone closes every stack",
            "viii What the writer refuses to demand of every rail",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", wash_headings),
                _headings("Paragraph B", "i", wash_headings),
                _headings("Paragraph C", "ii", wash_headings),
                _headings("Paragraph D", "iv", wash_headings),
                _headings("Paragraph E", "viii", wash_headings),
                _headings("Paragraph F", "vi", wash_headings),
                _ynng("The writer presents community wash-houses as mainly a craft photograph.", "No"),
                _comp("The review looked at ______ mid-size wash-houses.", "12", ["twelve"]),
                _tfng("A souvenir rack is presented as a booking.", "False"),
                _ynng("Laundry-book counts at 11:00 miss the nurse who finishes at 05:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "WL-4", ["form WL-4", "WL4"]),
                _tfng("A website scan after 20:00 is enough.", "False"),
                _ynng("The writer wants every rail to become a folding bench.", "No"),
            ],
            start=1,
        ):
            ar15_questions.append({**q, "number": i, "passage_order": 1})
        wash_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed dryers after 05:45 are mainly weather", "A", wash_info),
                _matching_info("A review of 12 houses and the first useful form", "B", wash_info),
                _matching_info("Why an 11 a.m. cafe count misses the 05:00 nurse", "C", wash_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave dryer 4B", "D", wash_info),
                _matching_info("The writer’s useful object and extension 881", "E", wash_info),
                _matching_info("Empty-line photographs that still leave people in the carriageway", "E", wash_info),
                _ynng("Jammed dryers after 05:45 are presented as mainly weather.", "No"),
                _comp("A dryer that stays jammed has usually failed form ______.", "WL-4", ["WL4", "form WL-4"]),
                _tfng("Laundry-book counts at 11:00 find the 05:00 nurse.", "False"),
                _ynng("A locked first-aid box is a reason to leave dryer 4B jammed.", "No"),
                _short("Call extension", "881", ["eight eight one"], 1),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Dawn", "B 05:45", "C Noon", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the souvenir rack keeps a load for a nurse.", "No"),
            ],
            start=14,
        ):
            ar15_questions.append({**q, "number": i, "passage_order": 2})
        wash_endings = [
            "A become a warm ornament if they miss the second week",
            "B had fewer jammed dryers than a Sunday craft open day",
            "C miss the 05:00 night rota",
            "D are the only reason contracts fail",
            "E watch a selfie pole replace Window 5",
            "F want every voucher cancelled",
            "G is the difference between a load on a line and a selfie pole",
            "H inspect their own drums",
        ]
        for i, q in enumerate(
            [
                _endings("A house that is not inspected through the second week will", "A", wash_endings),
                _endings("Houses with a named officer, form WL-4, and a Monday sitting", "B", wash_endings),
                _endings("Noon cafe surveys", "C", wash_endings),
                _endings("Poorer stacks", "E", wash_endings),
                _endings("For the writer, the contract", "G", wash_endings),
                _endings("Richer stacks", "H", wash_endings),
                _ynng("The writer presents eight-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size drums.", "21", ["twenty-one"]),
                _tfng("A house left to a Sunday craft open day had fewer jammed dryers than form WL-4.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _short("How many mid-size drums were reviewed?", "21", ["twenty-one"], 1),
                _ynng("A house without a named officer can fail even if the mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "WL-4", ["form WL-4", "WL4"]),
            ],
            start=27,
        ):
            ar15_questions.append({**q, "number": i, "passage_order": 3})

        ar15 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v16",
            title="Academic Reading — Community wash-houses, jammed dryers & eight-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Community wash-houses", "body": AC_P44},
                {"order": 2, "title": "Passage 2 — Jammed dryers after 05:45", "body": AC_P45},
                {"order": 3, "title": "Passage 3 — Eight-day wash contracts", "body": AC_P46},
            ],
            questions=ar15_questions,
        )

        gt15_questions = []
        for i, q in enumerate(
            [
                _features("Book a Monday sitting on this form.", "A", ["A WL-4 volunteer notice", "B Jammed dryer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The South Stack house is ______.", "WH-7", ["wh-7", "house WH-7"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Jammed dryer: call extension", "881", ["eight eight one"], 1),
                _features("The rain cloth must stay clear.", "B", ["A WL-4 volunteer notice", "B Jammed dryer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 2", "B The cafe", "C Window 5", "D The coin hopper"],
                    "B",
                ),
                _tfng("Volunteers should post a video before they report the drum.", "False"),
                _comp("Collect a cloth from the ______.", "coin hopper", ["the coin hopper"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A WL-4 volunteer notice", "B Jammed dryer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat the souvenir rack as a valid booking place.", "No"),
                _short("Inspection of the first-aid box is at", "06:10", ["6:10", "six ten"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt15_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a dryer is jammed.", "881", ["eight eight one"]),
                _tfng("The sofa rule applies to community wash-houses.", "False"),
                _comp("A fallback sitting is booked on form ______.", "WL-4", ["WL4"]),
                _ynng("A volunteer should be sent to the souvenir rack if WL-4 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 2", ["gate 2"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, stack, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces form WL-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a nurse is waiting at 05:45, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every stack should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt15_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents community wash-houses as mainly a craft brand.", "No"),
                _comp("The review looked at ______ mid-size wash-houses.", "12", ["twelve"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Laundry-book counts at 11:00 miss the 05:45 wait.", "Yes"),
                _comp("Desks should book form ______.", "WL-4", ["WL4", "form WL-4"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the dryer stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Nurses who still have nowhere to leave a wet load",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size wash-houses were reviewed?", "12", ["twelve"], 1),
                _mcq(
                    "The useful house includes:",
                    ["A A craft box only", "B Form WL-4, a rain cloth, Window 5, a shade cloth, and a Monday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the house contract first still keep Window 5 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a nurse without a ______.", "load", ["a load", "wet load"]),
                _tfng("A craft leaflet is presented as better than form WL-4.", "False"),
                _ynng("The writer wants a rain cloth and a count of work passes, not only a craft box.", "Yes"),
            ],
            start=27,
        ):
            gt15_questions.append({**q, "number": i, "passage_order": 3})

        gt15 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v16",
            title="GT Reading — Wash-house notices, stack handbook & craft brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S59}\n\n{GT_S60}\n\n{GT_S61}",
                },
                {"order": 2, "title": "Section 2 — Wash-house handbook", "body": GT_S61},
                {"order": 3, "title": "Section 3 — Community wash-houses as a craft brand", "body": GT_S62},
            ],
            questions=gt15_questions,
        )

        ar16_questions = []
        kiln_headings = [
            "i The first desk fitting that is not a gift-shop mug",
            "ii Why an 11 a.m. cafe count hides night-shift demand",
            "iii A craft photograph sold as a night kiln",
            "iv When a phone extension is useless",
            "v Why every rail should become a drying rack",
            "vi Why a selfie pole is not a plan",
            "vii How weather alone closes every studio",
            "viii What the writer refuses to demand of every rail",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", kiln_headings),
                _headings("Paragraph B", "i", kiln_headings),
                _headings("Paragraph C", "ii", kiln_headings),
                _headings("Paragraph D", "iv", kiln_headings),
                _headings("Paragraph E", "viii", kiln_headings),
                _headings("Paragraph F", "vi", kiln_headings),
                _ynng("The writer presents night kilns as mainly a craft photograph.", "No"),
                _comp("The review looked at ______ mid-size kilns.", "11", ["eleven"]),
                _tfng("A gift-shop mug is presented as a booking.", "False"),
                _ynng("Glaze-shop counts at 11:00 miss the potter who finishes at 09:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "KF-6", ["form KF-6", "KF6"]),
                _tfng("A website scan after 21:00 is enough.", "False"),
                _ynng("The writer wants every rail to become a drying rack.", "No"),
            ],
            start=1,
        ):
            ar16_questions.append({**q, "number": i, "passage_order": 1})
        kiln_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed glaze after 09:20 is mainly weather", "A", kiln_info),
                _matching_info("A review of 11 kilns and the first useful form", "B", kiln_info),
                _matching_info("Why an 11 a.m. cafe count misses the 09:00 potter", "C", kiln_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave glaze 2C", "D", kiln_info),
                _matching_info("The writer’s useful object and extension 990", "E", kiln_info),
                _matching_info("Empty-shelf photographs that still leave people in the carriageway", "E", kiln_info),
                _ynng("Jammed glaze after 09:20 is presented as mainly weather.", "No"),
                _comp("A glaze that stays jammed has usually failed form ______.", "KF-6", ["KF6", "form KF-6"]),
                _tfng("Glaze-shop counts at 11:00 find the 09:00 potter.", "False"),
                _ynng("A locked first-aid box is a reason to leave glaze 2C jammed.", "No"),
                _short("Call extension", "990", ["nine nine zero"], 1),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Dawn", "B 09:20", "C Noon", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the gift-shop shelf keeps a pot for a potter.", "No"),
            ],
            start=14,
        ):
            ar16_questions.append({**q, "number": i, "passage_order": 2})
        kiln_endings = [
            "A become a warm ornament if they miss the second week",
            "B had fewer jammed glazes than a Sunday craft open day",
            "C miss the 09:00 night rota",
            "D are the only reason contracts fail",
            "E watch a selfie pole replace Hatch 8",
            "F want every voucher cancelled",
            "G is the difference between a pot on a shelf and a selfie pole",
            "H inspect their own shelves",
        ]
        for i, q in enumerate(
            [
                _endings("A kiln that is not inspected through the second week will", "A", kiln_endings),
                _endings("Studios with a named officer, form KF-6, and a Friday sitting", "B", kiln_endings),
                _endings("Noon cafe surveys", "C", kiln_endings),
                _endings("Poorer studios", "E", kiln_endings),
                _endings("For the writer, the contract", "G", kiln_endings),
                _endings("Richer studios", "H", kiln_endings),
                _ynng("The writer presents nine-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size shelves.", "18", ["eighteen"]),
                _tfng("A studio left to a Sunday craft open day had fewer jammed glazes than form KF-6.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _short("How many mid-size shelves were reviewed?", "18", ["eighteen"], 1),
                _ynng("A studio without a named officer can fail even if the mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "KF-6", ["form KF-6", "KF6"]),
            ],
            start=27,
        ):
            ar16_questions.append({**q, "number": i, "passage_order": 3})

        ar16 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v17",
            title="Academic Reading — Night kilns, jammed glaze & nine-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Night kilns", "body": AC_P47},
                {"order": 2, "title": "Passage 2 — Jammed glaze after 09:20", "body": AC_P48},
                {"order": 3, "title": "Passage 3 — Nine-day kiln contracts", "body": AC_P49},
            ],
            questions=ar16_questions,
        )

        gt16_questions = []
        for i, q in enumerate(
            [
                _features("Book a Friday sitting on this form.", "A", ["A KF-6 volunteer notice", "B Jammed glaze notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The West Kiln studio is ______.", "NK-3", ["nk-3", "kiln NK-3"]),
                _tfng("A website scan after 21:00 is accepted.", "False"),
                _short("Jammed glaze: call extension", "990", ["nine nine zero"], 1),
                _features("The rain cloth must stay clear.", "B", ["A KF-6 volunteer notice", "B Jammed glaze notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 9", "B The cafe", "C Hatch 8", "D The glaze rail"],
                    "B",
                ),
                _tfng("Volunteers should post a video before they report the shelf.", "False"),
                _comp("Collect a cloth from the ______.", "glaze rail", ["the glaze rail"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A KF-6 volunteer notice", "B Jammed glaze notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat the gift-shop mug as a valid booking place.", "No"),
                _short("Inspection of the first-aid box is at", "09:40", ["9:40", "nine forty"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt16_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a glaze is jammed.", "990", ["nine nine zero"]),
                _tfng("The sofa rule applies to night kilns.", "False"),
                _comp("A fallback sitting is booked on form ______.", "KF-6", ["KF6"]),
                _ynng("A volunteer should be sent to the gift-shop shelf if KF-6 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 9", ["gate 9"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, studio, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 21:00 replaces form KF-6 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a potter is waiting at 09:20, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every studio should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt16_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents night kilns as mainly a craft brand.", "No"),
                _comp("The review looked at ______ mid-size kilns.", "11", ["eleven"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Glaze-shop counts at 11:00 miss the 09:20 wait.", "Yes"),
                _comp("Desks should book form ______.", "KF-6", ["KF6", "form KF-6"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the glaze stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Potters who still have nowhere to leave a wet pot",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size kilns were reviewed?", "11", ["eleven"], 1),
                _mcq(
                    "The useful kiln includes:",
                    ["A A craft mug only", "B Form KF-6, a rain cloth, Hatch 8, a shade cloth, and a Friday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the kiln contract first still keep Hatch 8 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a potter without a ______.", "pot", ["a pot", "wet pot"]),
                _tfng("A craft leaflet is presented as better than form KF-6.", "False"),
                _ynng("The writer wants a rain cloth and a count of work passes, not only a craft mug.", "Yes"),
            ],
            start=27,
        ):
            gt16_questions.append({**q, "number": i, "passage_order": 3})

        gt16 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v17",
            title="GT Reading — Night-kiln notices, studio handbook & craft brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S63}\n\n{GT_S64}\n\n{GT_S65}",
                },
                {"order": 2, "title": "Section 2 — Night-kiln handbook", "body": GT_S65},
                {"order": 3, "title": "Section 3 — Night kilns as a craft brand", "body": GT_S66},
            ],
            questions=gt16_questions,
        )

        ar17_questions = []
        dome_headings = [
            "i The first desk fitting that is not a postcard star chart",
            "ii Why an 11 a.m. cafe count hides night-shift demand",
            "iii A craft photograph sold as a night observatory",
            "iv When a phone extension is useless",
            "v Why every rail should become a viewing bench",
            "vi Why a selfie pole is not a plan",
            "vii How weather alone closes every dome",
            "viii What the writer refuses to demand of every rail",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", dome_headings),
                _headings("Paragraph B", "i", dome_headings),
                _headings("Paragraph C", "ii", dome_headings),
                _headings("Paragraph D", "iv", dome_headings),
                _headings("Paragraph E", "viii", dome_headings),
                _headings("Paragraph F", "vi", dome_headings),
                _ynng("The writer presents night observatories as mainly a craft photograph.", "No"),
                _comp("The review looked at ______ mid-size domes.", "14", ["fourteen"]),
                _tfng("A postcard star chart is presented as a booking.", "False"),
                _ynng("Star-chart counts at 11:00 miss the visitor who finishes at 10:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "OD-1", ["form OD-1", "OD1"]),
                _tfng("A website scan after 22:00 is enough.", "False"),
                _ynng("The writer wants every rail to become a viewing bench.", "No"),
            ],
            start=1,
        ):
            ar17_questions.append({**q, "number": i, "passage_order": 1})
        dome_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed lenses after 10:05 are mainly weather", "A", dome_info),
                _matching_info("A review of 14 domes and the first useful form", "B", dome_info),
                _matching_info("Why an 11 a.m. cafe count misses the 10:00 visitor", "C", dome_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave lens 5C", "D", dome_info),
                _matching_info("The writer’s useful object and extension 883", "E", dome_info),
                _matching_info("Empty-rail photographs that still leave people in the carriageway", "E", dome_info),
                _ynng("Jammed lenses after 10:05 are presented as mainly weather.", "No"),
                _comp("A lens that stays jammed has usually failed form ______.", "OD-1", ["OD1", "form OD-1"]),
                _tfng("Star-chart counts at 11:00 find the 10:00 visitor.", "False"),
                _ynng("A locked first-aid box is a reason to leave lens 5C jammed.", "No"),
                _short("Call extension", "883", ["eight eight three"], 1),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Dawn", "B 10:05", "C Noon", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the postcard rack keeps a case for a visitor.", "No"),
            ],
            start=14,
        ):
            ar17_questions.append({**q, "number": i, "passage_order": 2})
        dome_endings = [
            "A become a warm ornament if they miss the second week",
            "B had fewer jammed lenses than a Sunday craft open day",
            "C miss the 10:00 night rota",
            "D are the only reason contracts fail",
            "E watch a selfie pole replace Hatch 6",
            "F want every voucher cancelled",
            "G is the difference between a case on a rail and a selfie pole",
            "H inspect their own eyepieces",
        ]
        for i, q in enumerate(
            [
                _endings("A dome that is not inspected through the second week will", "A", dome_endings),
                _endings("Studios with a named officer, form OD-1, and a Saturday sitting", "B", dome_endings),
                _endings("Noon cafe surveys", "C", dome_endings),
                _endings("Poorer studios", "E", dome_endings),
                _endings("For the writer, the contract", "G", dome_endings),
                _endings("Richer studios", "H", dome_endings),
                _ynng("The writer presents fourteen-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size eyepieces.", "22", ["twenty-two"]),
                _tfng("A studio left to a Sunday craft open day had fewer jammed lenses than form OD-1.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _short("How many mid-size eyepieces were reviewed?", "22", ["twenty-two"], 1),
                _ynng("A studio without a named officer can fail even if the mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "OD-1", ["form OD-1", "OD1"]),
            ],
            start=27,
        ):
            ar17_questions.append({**q, "number": i, "passage_order": 3})

        ar17 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v18",
            title="Academic Reading — Night observatories, jammed lenses & fourteen-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Night observatories", "body": AC_P50},
                {"order": 2, "title": "Passage 2 — Jammed lenses after 10:05", "body": AC_P51},
                {"order": 3, "title": "Passage 3 — Fourteen-day dome contracts", "body": AC_P52},
            ],
            questions=ar17_questions,
        )

        gt17_questions = []
        for i, q in enumerate(
            [
                _features("Book a Saturday sitting on this form.", "A", ["A OD-1 volunteer notice", "B Jammed lens notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The East Dome telescope is ______.", "TO-5", ["to-5", "telescope TO-5"]),
                _tfng("A website scan after 22:00 is accepted.", "False"),
                _short("Jammed lens: call extension", "883", ["eight eight three"], 1),
                _features("The rain cloth must stay clear.", "B", ["A OD-1 volunteer notice", "B Jammed lens notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Gate 4", "B The cafe", "C Hatch 6", "D The eyepiece rail"],
                    "B",
                ),
                _tfng("Volunteers should post a video before they report the eyepiece.", "False"),
                _comp("Collect a cloth from the ______.", "eyepiece rail", ["the eyepiece rail"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A OD-1 volunteer notice", "B Jammed lens notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat the postcard star chart as a valid booking place.", "No"),
                _short("Inspection of the first-aid box is at", "10:20", ["10.20", "ten twenty"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form HW-1", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt17_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a lens is jammed.", "883", ["eight eight three"]),
                _tfng("The sofa rule applies to night observatories.", "False"),
                _comp("A fallback sitting is booked on form ______.", "OD-1", ["OD1"]),
                _ynng("A volunteer should be sent to the postcard rack if OD-1 is free.", "No"),
                _short("Spare keys are stored behind", "Gate 4", ["gate 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, dome, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 22:00 replaces form OD-1 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a visitor is waiting at 10:05, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every studio should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt17_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents night observatories as mainly a craft brand.", "No"),
                _comp("The review looked at ______ mid-size domes.", "14", ["fourteen"]),
                _tfng("A selfie pole is presented as sharing.", "False"),
                _ynng("Star-chart counts at 11:00 miss the 10:05 wait.", "Yes"),
                _comp("Desks should book form ______.", "OD-1", ["OD1", "form OD-1"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the lens stays jammed?",
                    [
                        "A Shift workers in the carriageway",
                        "B Cafe surveyors at 11 a.m.",
                        "C Visitors who still have nowhere to leave a wet case",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size domes were reviewed?", "14", ["fourteen"], 1),
                _mcq(
                    "The useful dome includes:",
                    ["A A craft star only", "B Form OD-1, a rain cloth, Hatch 6, a shade cloth, and a Saturday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the dome contract first still keep Hatch 6 useful.", "False"),
                _ynng("The writer wants every rail to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a visitor without a ______.", "case", ["a case", "wet case"]),
                _tfng("A craft leaflet is presented as better than form OD-1.", "False"),
                _ynng("The writer wants a rain cloth and a count of work passes, not only a craft star.", "Yes"),
            ],
            start=27,
        ):
            gt17_questions.append({**q, "number": i, "passage_order": 3})

        gt17 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v18",
            title="GT Reading — Night-dome notices, observatory handbook & craft brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S67}\n\n{GT_S68}\n\n{GT_S69}",
                },
                {"order": 2, "title": "Section 2 — Night-observatory handbook", "body": GT_S69},
                {"order": 3, "title": "Section 3 — Night observatories as a craft brand", "body": GT_S70},
            ],
            questions=gt17_questions,
        )

        ar18_questions = []
        stake_headings = [
            "i The first desk fitting that is not a souvenir flag",
            "ii Why an 11 a.m. cafe count hides dawn demand",
            "iii An adventure photograph sold as a field camp",
            "iv When a phone extension is useless",
            "v Why every ridge should become a field camp",
            "vi Why a selfie pole is not a plan",
            "vii How weather alone closes every camp",
            "viii What the writer refuses to demand of every ridge",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", stake_headings),
                _headings("Paragraph B", "i", stake_headings),
                _headings("Paragraph C", "ii", stake_headings),
                _headings("Paragraph D", "iv", stake_headings),
                _headings("Paragraph E", "viii", stake_headings),
                _headings("Paragraph F", "vi", stake_headings),
                _ynng("The writer presents ablation-stake camps as mainly an adventure photograph.", "No"),
                _comp("The review looked at ______ mid-size stakes.", "16", ["sixteen"]),
                _tfng("A souvenir flag is presented as a booking.", "False"),
                _ynng("Hut-shop counts at 11:00 miss the researcher who finishes at 05:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "IC-2", ["form IC-2", "IC2"]),
                _tfng("A website scan after 21:00 is enough.", "False"),
                _ynng("The writer wants every ridge to become a field camp.", "No"),
            ],
            start=1,
        ):
            ar18_questions.append({**q, "number": i, "passage_order": 1})
        stake_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed stakes after 06:15 are mainly weather", "A", stake_info),
                _matching_info("A review of 16 stakes and the first useful form", "B", stake_info),
                _matching_info("Why an 11 a.m. cafe count misses the 05:00 researcher", "C", stake_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave stake 14C", "D", stake_info),
                _matching_info("The writer’s useful object and extension 406", "E", stake_info),
                _matching_info("Empty-tongue photographs that still leave people on the ice", "E", stake_info),
                _ynng("Jammed stakes after 06:15 are presented as mainly weather.", "No"),
                _comp("A stake that stays jammed has usually failed form ______.", "IC-2", ["IC2", "form IC-2"]),
                _tfng("Hut-shop counts at 11:00 find the 05:00 researcher.", "False"),
                _ynng("A locked first-aid box is a reason to leave stake 14C jammed.", "No"),
                _short("Call extension", "406", ["four zero six"], 1),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Noon", "B 06:15", "C Dawn photographs", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the souvenir flag keeps a pack for a researcher.", "No"),
            ],
            start=14,
        ):
            ar18_questions.append({**q, "number": i, "passage_order": 2})
        stake_endings = [
            "A become a warm ornament if they miss the third week",
            "B had fewer jammed disks than a Sunday adventure open day",
            "C miss the 05:00 dawn rota",
            "D are the only reason contracts fail",
            "E watch a selfie pole replace Hut 3",
            "F want every voucher cancelled",
            "G is the difference between a disk on a rod and a selfie pole",
            "H inspect their own rods",
        ]
        for i, q in enumerate(
            [
                _endings("A camp that is not inspected through the third week will", "A", stake_endings),
                _endings("Camps with a named officer, form IC-2, and a Thursday sitting", "B", stake_endings),
                _endings("Noon cafe surveys", "C", stake_endings),
                _endings("Poorer camps", "E", stake_endings),
                _endings("For the writer, the contract", "G", stake_endings),
                _endings("Richer camps", "H", stake_endings),
                _ynng("The writer presents twenty-one-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size rods.", "19", ["nineteen"]),
                _tfng("A camp left to a Sunday adventure open day had fewer jammed disks than form IC-2.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _short("How many mid-size rods were reviewed?", "19", ["nineteen"], 1),
                _ynng("A camp without a named officer can fail even if the mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "IC-2", ["form IC-2", "IC2"]),
            ],
            start=27,
        ):
            ar18_questions.append({**q, "number": i, "passage_order": 3})

        ar18 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v19",
            title="Academic Reading — Ablation stakes, jammed disks & twenty-one-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Ablation-stake camps", "body": AC_P53},
                {"order": 2, "title": "Passage 2 — Jammed stakes after 06:15", "body": AC_P54},
                {"order": 3, "title": "Passage 3 — Twenty-one-day stake contracts", "body": AC_P55},
            ],
            questions=ar18_questions,
        )

        gt18_questions = []
        for i, q in enumerate(
            [
                _features("Book a Thursday sitting on this form.", "A", ["A IC-2 volunteer notice", "B Jammed stake notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The East Tongue stake is ______.", "14C", ["14c", "stake 14C"]),
                _tfng("A website scan after 21:00 is accepted.", "False"),
                _short("Jammed stake: call extension", "406", ["four zero six"], 1),
                _features("The mass-balance card must stay clear.", "B", ["A IC-2 volunteer notice", "B Jammed stake notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Hut 3", "B The cafe", "C Hut 3", "D The snow collar"],
                    "B",
                ),
                _tfng("Volunteers should post a video before they report the disk.", "False"),
                _comp("Collect a cloth from the ______.", "snow collar", ["the snow collar"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A IC-2 volunteer notice", "B Jammed stake notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat the souvenir flag as a valid booking place.", "No"),
                _short("Inspection of the first-aid box is at", "6:40", ["06:40", "6.40", "six forty"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form OD-1", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt18_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a stake is jammed.", "406", ["four zero six"]),
                _tfng("The sofa rule applies to ablation-stake camps.", "False"),
                _comp("A fallback sitting is booked on form ______.", "IC-2", ["IC2"]),
                _ynng("A volunteer should be sent to the souvenir flag if IC-2 is free.", "No"),
                _short("Spare keys are stored behind", "Hut 3", ["hut 3"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, tongue, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 21:00 replaces form IC-2 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a researcher is waiting at 06:15, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every camp should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt18_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents ablation-stake camps as mainly an adventure brand.", "No"),
                _comp("The review looked at ______ mid-size stakes.", "16", ["sixteen"]),
                _tfng("A selfie pole is presented as science.", "False"),
                _ynng("Hut-shop counts at 11:00 miss the 06:15 wait.", "Yes"),
                _comp("Desks should book form ______.", "IC-2", ["IC2", "form IC-2"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the disk stays jammed?",
                    [
                        "A Field workers on the tongue",
                        "B Cafe surveyors at 11 a.m.",
                        "C Researchers who still have nowhere to leave a wet pack",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size stakes were reviewed?", "16", ["sixteen"], 1),
                _mcq(
                    "The useful camp includes:",
                    ["A A craft flag only", "B Form IC-2, a mass-balance card, Hut 3, a shade cloth, and a Thursday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the camp contract first still keep Hut 3 useful.", "False"),
                _ynng("The writer wants every ridge to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a researcher without a ______.", "pack", ["a pack", "wet pack"]),
                _tfng("An adventure leaflet is presented as better than form IC-2.", "False"),
                _ynng("The writer wants a mass-balance card and a count of work passes, not only a craft flag.", "Yes"),
            ],
            start=27,
        ):
            gt18_questions.append({**q, "number": i, "passage_order": 3})

        gt18 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v19",
            title="GT Reading — Glacier-camp notices, stake handbook & adventure brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S71}\n\n{GT_S72}\n\n{GT_S73}",
                },
                {"order": 2, "title": "Section 2 — Ablation-stake handbook", "body": GT_S73},
                {"order": 3, "title": "Section 3 — Ablation-stake camps as an adventure brand", "body": GT_S74},
            ],
            questions=gt18_questions,
        )

        ar19_questions = []
        loom_headings = [
            "i The first desk fitting that is not a souvenir scarf",
            "ii Why an 11 a.m. cafe count hides dawn demand",
            "iii A craft photograph sold as a hand-loom mill",
            "iv When a phone extension is useless",
            "v Why every street should become a mill",
            "vi Why a selfie pole is not a plan",
            "vii How weather alone closes every mill",
            "viii What the writer refuses to demand of every street",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", loom_headings),
                _headings("Paragraph B", "i", loom_headings),
                _headings("Paragraph C", "ii", loom_headings),
                _headings("Paragraph D", "iv", loom_headings),
                _headings("Paragraph E", "viii", loom_headings),
                _headings("Paragraph F", "vi", loom_headings),
                _ynng("The writer presents hand-loom mills as mainly a craft photograph.", "No"),
                _comp("The review looked at ______ mid-size sheds.", "13", ["thirteen"]),
                _tfng("A souvenir scarf is presented as a booking.", "False"),
                _ynng("Mill-shop counts at 11:00 miss the weaver who finishes at 06:00.", "Yes"),
                _comp("The first fitting at the desk is form ______.", "LM-8", ["form LM-8", "LM8"]),
                _tfng("A website scan after 12:00 is enough.", "False"),
                _ynng("The writer wants every street to become a mill.", "No"),
            ],
            start=1,
        ):
            ar19_questions.append({**q, "number": i, "passage_order": 1})
        loom_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed looms after 07:05 are mainly weather", "A", loom_info),
                _matching_info("A review of 13 sheds and the first useful form", "B", loom_info),
                _matching_info("Why an 11 a.m. cafe count misses the 06:00 weaver", "C", loom_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave loom 3B", "D", loom_info),
                _matching_info("The writer’s useful object and extension 519", "E", loom_info),
                _matching_info("Empty-shed photographs that still leave people at the beam", "E", loom_info),
                _ynng("Jammed looms after 07:05 are presented as mainly weather.", "No"),
                _comp("A loom that stays jammed has usually failed form ______.", "LM-8", ["LM8", "form LM-8"]),
                _tfng("Mill-shop counts at 11:00 find the 06:00 weaver.", "False"),
                _ynng("A locked first-aid box is a reason to leave loom 3B jammed.", "No"),
                _short("Call extension", "519", ["five one nine"], 1),
                _mcq(
                    "Work-pass holders were counted after:",
                    ["A Noon", "B 07:05", "C Dawn photographs", "D The Sunday open day"],
                    "B",
                ),
                _ynng("A gnome at the souvenir scarf keeps a warp for a weaver.", "No"),
            ],
            start=14,
        ):
            ar19_questions.append({**q, "number": i, "passage_order": 2})
        loom_endings = [
            "A become a warm ornament if they miss the second week",
            "B had fewer jammed shuttles than a Sunday craft open day",
            "C miss the 06:00 dawn rota",
            "D are the only reason contracts fail",
            "E watch a selfie pole replace Desk L",
            "F want every voucher cancelled",
            "G is the difference between a shuttle on a beam and a selfie pole",
            "H inspect their own beams",
        ]
        for i, q in enumerate(
            [
                _endings("A mill that is not inspected through the second week will", "A", loom_endings),
                _endings("Sheds with a named officer, form LM-8, and a Tuesday sitting", "B", loom_endings),
                _endings("Noon cafe surveys", "C", loom_endings),
                _endings("Poorer sheds", "E", loom_endings),
                _endings("For the writer, the contract", "G", loom_endings),
                _endings("Richer sheds", "H", loom_endings),
                _ynng("The writer presents twelve-day contracts as mainly bureaucracy to drop.", "No"),
                _comp("The review looked at ______ mid-size looms.", "17", ["seventeen"]),
                _tfng("A mill left to a Sunday craft open day had fewer jammed shuttles than form LM-8.", "False"),
                _ynng("Vandalism is presented as the only reason contracts fail.", "No"),
                _short("How many mid-size looms were reviewed?", "17", ["seventeen"], 1),
                _ynng("A mill without a named officer can fail even if the mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "LM-8", ["form LM-8", "LM8"]),
            ],
            start=27,
        ):
            ar19_questions.append({**q, "number": i, "passage_order": 3})

        ar19 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v20",
            title="Academic Reading — Hand-loom mills, jammed shuttles & twelve-day contracts",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Hand-loom mills", "body": AC_P56},
                {"order": 2, "title": "Passage 2 — Jammed looms after 07:05", "body": AC_P57},
                {"order": 3, "title": "Passage 3 — Twelve-day mill contracts", "body": AC_P58},
            ],
            questions=ar19_questions,
        )

        gt19_questions = []
        for i, q in enumerate(
            [
                _features("Book a Tuesday sitting on this form.", "A", ["A LM-8 volunteer notice", "B Jammed shuttle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The Shed 4 loom is ______.", "3B", ["3b", "loom 3B"]),
                _tfng("A website scan after 12:00 is accepted.", "False"),
                _short("Jammed shuttle: call extension", "519", ["five one nine"], 1),
                _features("The cloth roll must stay clear.", "B", ["A LM-8 volunteer notice", "B Jammed shuttle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare keys are not kept in:",
                    ["A The store behind Desk L", "B The cafe", "C Desk L", "D The warp beam"],
                    "B",
                ),
                _tfng("Volunteers should post a video before they report the hook.", "False"),
                _comp("Collect a cloth from the ______.", "warp beam", ["the warp beam"]),
                _features("A fallback sitting should be offered within 24 hours.", "C", ["A LM-8 volunteer notice", "B Jammed shuttle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat the souvenir scarf as a valid booking place.", "No"),
                _short("Inspection of the first-aid box is at", "7:40", ["07:40", "7.40"], 1),
                _tfng("Spare keys are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form IC-2", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt19_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Trainers are banned on the inspection walk.", "No"),
                _comp("Call extension ______ if a shuttle is jammed.", "519", ["five one nine"]),
                _tfng("The sofa rule applies to hand-loom mills.", "False"),
                _comp("A fallback sitting is booked on form ______.", "LM-8", ["LM8"]),
                _ynng("A volunteer should be sent to the souvenir scarf if LM-8 is free.", "No"),
                _short("Spare keys are stored behind", "Desk L", ["desk l"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, shed, and work-pass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 12:00 replaces form LM-8 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback sitting within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a weaver is waiting at 07:05, write:",
                    ["A A diagnosis", "B The work-pass count", "C Nothing", "D The cafe survey"],
                    "B",
                ),
                _tfng("The handbook says every mill should become a park.", "False"),
                _short("How soon should a fallback sitting be offered, in hours?", "24", ["twenty-four"], 1),
            ],
            start=14,
        ):
            gt19_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents hand-loom mills as mainly a craft brand.", "No"),
                _comp("The review looked at ______ mid-size sheds.", "13", ["thirteen"]),
                _tfng("A selfie pole is presented as making.", "False"),
                _ynng("Mill-shop counts at 11:00 miss the 07:05 wait.", "Yes"),
                _comp("Desks should book form ______.", "LM-8", ["LM8", "form LM-8"]),
                _mcq_multi(
                    "Which TWO groups are hurt when the shuttle stays jammed?",
                    [
                        "A Weavers in the shed",
                        "B Cafe surveyors at 11 a.m.",
                        "C Weavers who still have nowhere to leave a wet warp",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a plan.", "No"),
                _short("How many mid-size sheds were reviewed?", "13", ["thirteen"], 1),
                _mcq(
                    "The useful mill includes:",
                    ["A A craft scarf only", "B Form LM-8, a cloth roll, Desk L, a shade cloth, and a Tuesday inspection", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Cities that cancel the mill contract first still keep Desk L useful.", "False"),
                _ynng("The writer wants every street to become a festival.", "No"),
                _comp("Mornings sold as “open” still left a weaver without a ______.", "warp", ["a warp", "wet warp"]),
                _tfng("A craft leaflet is presented as better than form LM-8.", "False"),
                _ynng("The writer wants a cloth roll and a count of work passes, not only a craft scarf.", "Yes"),
            ],
            start=27,
        ):
            gt19_questions.append({**q, "number": i, "passage_order": 3})

        gt19 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v20",
            title="GT Reading — Mill notices, loom handbook & craft brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S75}\n\n{GT_S76}\n\n{GT_S77}",
                },
                {"order": 2, "title": "Section 2 — Hand-loom handbook", "body": GT_S77},
                {"order": 3, "title": "Section 3 — Hand-loom mills as a craft brand", "body": GT_S78},
            ],
            questions=gt19_questions,
        )

        ar20_questions = []
        grass_headings = [
            "i Why a green polygon is not a burial rate",
            "ii Carbon stored under the plants, not in the leaves",
            "iii A flowering plant mistaken for seaweed",
            "iv Why loose shoots fail without a bag",
            "v Why every harbour should become a meadow",
            "vi How a propeller scar widens",
            "vii Why winter alone empties every bay",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", grass_headings),
                _headings("Paragraph B", "ii", grass_headings),
                _headings("Paragraph C", "vi", grass_headings),
                _headings("Paragraph D", "iv", grass_headings),
                _headings("Paragraph E", "viii", grass_headings),
                _headings("Paragraph F", "i", grass_headings),
                _ynng("The writer presents seagrass as mainly seaweed.", "No"),
                _comp("A hectare can bury about ______ tonnes of carbon over a decade.", "3.2", ["3.2 tonnes"]),
                _tfng("Plastic seaweed on a pontoon is presented as a rooted planting.", "False"),
                _ynng("Bay 6 lost cover after weekend boats, not after a cold winter.", "Yes"),
                _comp("A useful planting uses a peg driven to ______ cm.", "12", ["12 cm", "twelve"]),
                _tfng("A tourism map polygon is presented as a burial rate.", "False"),
                _ynng("The writer wants every harbour to become a meadow.", "No"),
            ],
            start=1,
        ):
            ar20_questions.append({**q, "number": i, "passage_order": 1})
        grass_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that propeller scars are mainly weather", "A", grass_info),
                _matching_info("A trial of 14 plots and the first useful kit", "B", grass_info),
                _matching_info("Why a noon boat count misses the Thursday dive", "C", grass_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a scar", "D", grass_info),
                _matching_info("The writer’s useful object and a 21-day check", "E", grass_info),
                _matching_info("Green tourism maps that still leave carbon leaking", "E", grass_info),
                _ynng("Propeller scars are presented as mainly weather.", "No"),
                _comp("The first useful object on the raft is kit ______.", "SK-4", ["SK4", "kit SK-4"]),
                _tfng("Weekend boat counts at noon find the Thursday 6:40 dive.", "False"),
                _ynng("A locked first-aid box is a reason to leave a scar unpegged.", "No"),
                _short("A useful shoot is how many centimetres", "18", ["18 cm", "eighteen"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Noon", "B 6:40", "C Dawn photographs", "D The Saturday trip"],
                    "B",
                ),
                _ynng("A postcard of plastic seaweed holds sediment for a shoot.", "No"),
            ],
            start=14,
        ):
            ar20_questions.append({**q, "number": i, "passage_order": 2})
        grass_endings = [
            "A become a green ornament if they miss the third week",
            "B had more rooted shoots than a Saturday glass-bottom trip",
            "C miss the 6:40 ebb dive",
            "D are the only reason plots fail",
            "E watch a plastic frond replace the tide pole",
            "F want every voucher cancelled",
            "G is the difference between a rhizome in the sediment and a postcard",
            "H inspect their own pegs",
        ]
        for i, q in enumerate(
            [
                _endings("A plot that is not checked through the third week will", "A", grass_endings),
                _endings("Bays with a named officer, kit SK-4, and a Thursday dive", "B", grass_endings),
                _endings("Noon visitor counts", "C", grass_endings),
                _endings("Poorer harbours", "E", grass_endings),
                _endings("For the writer, the survey", "G", grass_endings),
                _endings("Richer harbours", "H", grass_endings),
                _ynng("The writer presents twenty-one-day surveys as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size plots.", "19", ["nineteen"]),
                _tfng("A meadow left to a Saturday trip had fewer washed-out bags than kit SK-4.", "False"),
                _ynng("Storms are presented as the only reason plots fail.", "No"),
                _short("How many mid-size plots were reviewed?", "19", ["nineteen"], 1),
                _ynng("A meadow without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful kit is ______.", "SK-4", ["kit SK-4", "SK4"]),
            ],
            start=27,
        ):
            ar20_questions.append({**q, "number": i, "passage_order": 3})

        ar20 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v21",
            title="Academic Reading — Seagrass carbon, propeller scars & twenty-one-day surveys",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Seagrass meadows", "body": AC_P59},
                {"order": 2, "title": "Passage 2 — Propeller scars after one season", "body": AC_P60},
                {"order": 3, "title": "Passage 3 — Twenty-one-day seagrass surveys", "body": AC_P61},
            ],
            questions=ar20_questions,
        )

        gt20_questions = []
        for i, q in enumerate(
            [
                _features("Join the Thursday 6:40 dive on this kit.", "A", ["A SK-4 volunteer notice", "B Ripped-bag notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The meadow site is ______.", "Bay 6", ["bay 6"]),
                _tfng("A website scan after 18:00 is accepted.", "False"),
                _short("Lead researcher", "Hale", ["hale", "Dr Hale"], 1),
                _features("The rhizome trench must stay clear.", "B", ["A SK-4 volunteer notice", "B Ripped-bag notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare pegs are not kept in:",
                    ["A The locker behind the tide pole", "B The cafe", "C The tide pole", "D The nursery raft"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the bag.", "False"),
                _comp("Collect a log from the ______.", "tide pole", ["the tide pole"]),
                _features("A fallback dive should be offered within 24 hours.", "C", ["A SK-4 volunteer notice", "B Ripped-bag notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat plastic seaweed as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "6:50", ["06:50", "6.50"], 1),
                _tfng("Spare pegs are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form LM-8", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt20_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the raft.", "No"),
                _comp("Log a missing peg on the ______.", "tide pole", ["the tide pole"]),
                _tfng("A cafe waiting-list rule applies to seagrass dives.", "False"),
                _comp("A fallback dive is booked on kit ______.", "SK-4", ["SK4"]),
                _ynng("A volunteer should be sent to the plastic seaweed display if SK-4 is free.", "No"),
                _short("Spare pegs are stored behind the", "tide pole", ["the tide pole"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, bay, and burial count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 18:00 replaces kit SK-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback dive within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a diver is waiting at 06:40, write:",
                    ["A A diagnosis", "B The burial count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is SK-4, not plastic seaweed.", "Yes"),
            ],
            start=14,
        ):
            gt20_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents seagrass meadows as mainly a carbon brand photograph.", "No"),
                _comp("A useful shoot is ______ cm long.", "18", ["18 cm", "eighteen"]),
                _tfng("A green polygon is presented as a burial rate.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit SK-4",
                        "B A plastic frond",
                        "C A 400 g bag",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size plots were reviewed?", "14", ["fourteen"], 1),
                _mcq(
                    "The useful meadow includes:",
                    ["A A green postcard only", "B Kit SK-4, an 18 cm shoot, a 400 g bag, a 12 cm peg, and a 21-day survey", "C A selfie", "D A Saturday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the meadow budget first still keep the tide pole useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open meadow” still left a diver without a ______.", "log", ["a log", "wet log"]),
                _tfng("A carbon leaflet is presented as better than kit SK-4.", "False"),
                _ynng("The writer wants a 400 g bag and a count of burial, not only a green polygon.", "Yes"),
                _ynng("Visitor counts at noon miss the 6:40 dive.", "Yes"),
                _comp("A peg should be driven to ______ cm.", "12", ["12 cm", "twelve"]),
            ],
            start=27,
        ):
            gt20_questions.append({**q, "number": i, "passage_order": 3})

        gt20 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v21",
            title="GT Reading — Meadow notices, dive handbook & carbon brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S79}\n\n{GT_S80}\n\n{GT_S81}",
                },
                {"order": 2, "title": "Section 2 — Seagrass dive handbook", "body": GT_S81},
                {"order": 3, "title": "Section 3 — Seagrass meadows as a carbon brand", "body": GT_S82},
            ],
            questions=gt20_questions,
        )

        ar21_questions = []
        fog_headings = [
            "i Why a white lantern is not a sounding night",
            "ii Low notes travel under fog, not a cafe loop",
            "iii A leftover horn mistaken for theatre",
            "iv Why East Horn still needs 4:05",
            "v Why every headland should keep a horn",
            "vi How open heritage hides a jammed valve",
            "vii Why winter alone silences every station",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", fog_headings),
                _headings("Paragraph B", "ii", fog_headings),
                _headings("Paragraph C", "iv", fog_headings),
                _headings("Paragraph D", "vi", fog_headings),
                _headings("Paragraph E", "viii", fog_headings),
                _headings("Paragraph F", "i", fog_headings),
                _ynng("The writer presents fog horns as mainly leftover theatre.", "No"),
                _comp("A still night can throw about ______ kilometres.", "2.4", ["2.4 km", "2.4 kilometres"]),
                _tfng("A cafe speaker loop is presented as a seated reed plate.", "False"),
                _ynng("Keepers who arrive for the Sunday lantern show find a silent compressor.", "Yes"),
                _comp("Keepers who arrive for a useful watch use form ______.", "FH-7", ["form FH-7", "FH7"]),
                _tfng("A tourism map lantern is presented as a sounding night.", "False"),
                _ynng("The writer wants every headland to keep a horn.", "No"),
            ],
            start=1,
        ):
            ar21_questions.append({**q, "number": i, "passage_order": 1})
        fog_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed compressors are mainly weather", "A", fog_info),
                _matching_info("A trial of 17 stations and the first useful form", "B", fog_info),
                _matching_info("Why a ten o’clock lantern count misses the Thursday watch", "C", fog_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a valve jammed", "D", fog_info),
                _matching_info("The writer’s useful object and a 16-day check", "E", fog_info),
                _matching_info("White tourism maps that still leave the channel unheard", "E", fog_info),
                _ynng("Jammed compressors are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "FH-7", ["FH7", "form FH-7"]),
                _tfng("Weekend lantern counts at ten find the Thursday 4:05 watch.", "False"),
                _ynng("A locked first-aid box is a reason to leave a compressor jammed.", "No"),
                _short("A useful inspection lasts how many days", "16", ["sixteen", "16 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 4:05", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of a souvenir lighthouse seats a reed.", "No"),
            ],
            start=14,
        ):
            ar21_questions.append({**q, "number": i, "passage_order": 2})
        fog_endings = [
            "A become a white ornament if they miss the third week",
            "B had more sounding nights than a Sunday lantern show",
            "C miss the 4:05 watch",
            "D are the only reason horns fail",
            "E watch a souvenir lighthouse replace Hatch 4",
            "F want every voucher cancelled",
            "G is the difference between a reed in the plate and a postcard",
            "H inspect their own reeds",
        ]
        for i, q in enumerate(
            [
                _endings("A station that is not checked through the third week will", "A", fog_endings),
                _endings("Yards with a named officer, form FH-7, and a Thursday watch", "B", fog_endings),
                _endings("Lantern counts at ten", "C", fog_endings),
                _endings("Poorer harbours", "E", fog_endings),
                _endings("For the writer, the survey", "G", fog_endings),
                _endings("Richer harbours", "H", fog_endings),
                _ynng("The writer presents sixteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size stations.", "17", ["seventeen"]),
                _tfng("A station left to a Sunday show had fewer jammed compressors than form FH-7.", "False"),
                _ynng("Storms are presented as the only reason horns fail.", "No"),
                _short("How many mid-size stations were reviewed?", "17", ["seventeen"], 1),
                _ynng("A station without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "FH-7", ["form FH-7", "FH7"]),
            ],
            start=27,
        ):
            ar21_questions.append({**q, "number": i, "passage_order": 3})

        ar21 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v22",
            title="Academic Reading — Fog signals, jammed compressors & sixteen-day watches",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Fog-signal stations", "body": AC_P62},
                {"order": 2, "title": "Passage 2 — Jammed compressors after one bank", "body": AC_P63},
                {"order": 3, "title": "Passage 3 — Sixteen-day fog-signal inspections", "body": AC_P64},
            ],
            questions=ar21_questions,
        )

        gt21_questions = []
        for i, q in enumerate(
            [
                _features("Join the Thursday 4:05 watch on this form.", "A", ["A FH-7 volunteer notice", "B Jammed-compressor notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The station is ______.", "East Horn", ["east horn"]),
                _tfng("A website scan after 22:00 is accepted.", "False"),
                _short("Lead keeper", "Quaye", ["quaye"], 1),
                _features("The trumpet deck must stay clear.", "B", ["A FH-7 volunteer notice", "B Jammed-compressor notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare reeds are not kept in:",
                    ["A The locker behind Hatch 4", "B The cafe", "C Hatch 4", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the compressor.", "False"),
                _comp("Collect a card from ______.", "Hatch 4", ["hatch 4"]),
                _features("A fallback watch should be offered within 24 hours.", "C", ["A FH-7 volunteer notice", "B Jammed-compressor notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat a souvenir lighthouse as a valid booking.", "No"),
                _short("Inspection of the first-aid box is at", "4:10", ["04:10", "4.10"], 1),
                _tfng("Spare reeds are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form SK-4", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt21_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the deck.", "No"),
                _comp("Log a jammed compressor on ______.", "Hatch 4", ["hatch 4"]),
                _tfng("A cafe waiting-list rule applies to fog watches.", "False"),
                _comp("A fallback watch is booked on form ______.", "FH-7", ["FH7"]),
                _ynng("A volunteer should be sent to the souvenir lighthouse if FH-7 is free.", "No"),
                _short("Spare reeds are stored behind", "Hatch 4", ["hatch 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, station, and range count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 22:00 replaces form FH-7 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback watch within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a keeper is waiting at 04:05, write:",
                    ["A A diagnosis", "B The range count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful form is FH-7, not a souvenir lighthouse.", "Yes"),
            ],
            start=14,
        ):
            gt21_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents fog-signal stations as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "16", ["sixteen", "16 days"]),
                _tfng("A white lantern is presented as a sounding night.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Form FH-7",
                        "B A souvenir lighthouse",
                        "C A reed plate",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size stations were reviewed?", "17", ["seventeen"], 1),
                _mcq(
                    "The useful station includes:",
                    ["A A white postcard only", "B Form FH-7, a reed plate, an oil cup, lamp 3, and a 16-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the station budget first still keep Hatch 4 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a keeper without a ______.", "log", ["a log", "wet log"]),
                _tfng("A lantern leaflet is presented as better than form FH-7.", "False"),
                _ynng("The writer wants a reed plate and a count of sounding nights, not only a white lantern.", "Yes"),
                _ynng("Visitor counts at ten miss the 4:05 watch.", "Yes"),
                _comp("Keepers arrive at ______.", "4:05", ["04:05", "4.05"]),
            ],
            start=27,
        ):
            gt21_questions.append({**q, "number": i, "passage_order": 3})

        gt21 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v22",
            title="GT Reading — Fog notices, watch handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S83}\n\n{GT_S84}\n\n{GT_S85}",
                },
                {"order": 2, "title": "Section 2 — Fog-watch handbook", "body": GT_S85},
                {"order": 3, "title": "Section 3 — Fog-signal stations as a heritage brand", "body": GT_S86},
            ],
            questions=gt21_questions,
        )

        ar22_questions = []
        ice_headings = [
            "i Why a white cube is not a kept catch",
            "ii Sawdust slows the thaw, not a cafe freezer",
            "iii A leftover house mistaken for theatre",
            "iv Why North Ice still needs 5:10",
            "v Why every quay should keep a pond",
            "vi How open heritage hides a jammed hatch",
            "vii Why winter alone fills every hold",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", ice_headings),
                _headings("Paragraph B", "ii", ice_headings),
                _headings("Paragraph C", "iv", ice_headings),
                _headings("Paragraph D", "vi", ice_headings),
                _headings("Paragraph E", "viii", ice_headings),
                _headings("Paragraph F", "i", ice_headings),
                _ynng("The writer presents ice-houses as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "1.6", ["1.6 tonnes"]),
                _tfng("A cafe freezer loop is presented as an 8 cm pack.", "False"),
                _ynng("Fishers who arrive for the Sunday lantern show find a melted hatch.", "Yes"),
                _comp("Fishers who arrive for a useful cut use form ______.", "IH-9", ["form IH-9", "IH9"]),
                _tfng("A tourism map cube is presented as a kept catch.", "False"),
                _ynng("The writer wants every quay to keep a pond.", "No"),
            ],
            start=1,
        ):
            ar22_questions.append({**q, "number": i, "passage_order": 1})
        ice_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed hatches are mainly weather", "A", ice_info),
                _matching_info("A trial of 12 houses and the first useful form", "B", ice_info),
                _matching_info("Why a ten o’clock lantern count misses the Tuesday cut", "C", ice_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a hatch jammed", "D", ice_info),
                _matching_info("The writer’s useful object and an 18-day check", "E", ice_info),
                _matching_info("White tourism maps that still leave the catch unkept", "E", ice_info),
                _ynng("Jammed hatches are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "IH-9", ["IH9", "form IH-9"]),
                _tfng("Weekend lantern counts at ten find the Tuesday 5:10 cut.", "False"),
                _ynng("A locked first-aid box is a reason to leave a hatch jammed.", "No"),
                _short("A useful inspection lasts how many days", "18", ["eighteen", "18 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 5:10", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir ice packs a block.", "No"),
            ],
            start=14,
        ):
            ar22_questions.append({**q, "number": i, "passage_order": 2})
        ice_endings = [
            "A become a white ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 5:10 cut",
            "D are the only reason holds fail",
            "E watch souvenir ice replace Window 7",
            "F want every voucher cancelled",
            "G is the difference between a pack in the hold and a postcard",
            "H inspect their own packs",
        ]
        for i, q in enumerate(
            [
                _endings("A house that is not checked through the third week will", "A", ice_endings),
                _endings("Yards with a named officer, form IH-9, and a Tuesday cut", "B", ice_endings),
                _endings("Lantern counts at ten", "C", ice_endings),
                _endings("Poorer harbours", "E", ice_endings),
                _endings("For the writer, the survey", "G", ice_endings),
                _endings("Richer harbours", "H", ice_endings),
                _ynng("The writer presents eighteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size houses.", "12", ["twelve"]),
                _tfng("A house left to a Sunday show had fewer melted blocks than form IH-9.", "False"),
                _ynng("Storms are presented as the only reason holds fail.", "No"),
                _short("How many mid-size houses were reviewed?", "12", ["twelve"], 1),
                _ynng("A house without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "IH-9", ["form IH-9", "IH9"]),
            ],
            start=27,
        ):
            ar22_questions.append({**q, "number": i, "passage_order": 3})

        ar22 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v23",
            title="Academic Reading — Ice-houses, jammed hatches & eighteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Ice-houses", "body": AC_P65},
                {"order": 2, "title": "Passage 2 — Jammed hatches after one thaw", "body": AC_P66},
                {"order": 3, "title": "Passage 3 — Eighteen-day ice-house inspections", "body": AC_P67},
            ],
            questions=ar22_questions,
        )

        gt22_questions = []
        for i, q in enumerate(
            [
                _features("Join the Tuesday 5:10 cut on this kit.", "A", ["A IH-9 volunteer notice", "B Jammed-hatch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The pond is ______.", "Pond 3", ["pond 3"]),
                _tfng("A website scan after 21:00 is accepted.", "False"),
                _short("Lead fisher", "Ndongo", ["ndongo"], 1),
                _features("Pond 3 must stay clear.", "B", ["A IH-9 volunteer notice", "B Jammed-hatch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare flags are not kept in:",
                    ["A The locker behind Window 7", "B The cafe", "C Window 7", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the hatch.", "False"),
                _comp("Collect a log from ______.", "Window 7", ["window 7"]),
                _features("A fallback cut should be offered within 24 hours.", "C", ["A IH-9 volunteer notice", "B Jammed-hatch notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir ice as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "5:15", ["05:15", "5.15"], 1),
                _tfng("Spare flags are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt22_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the sled.", "No"),
                _comp("Log a jammed hatch on ______.", "Window 7", ["window 7"]),
                _tfng("A cafe waiting-list rule applies to ice weeks.", "False"),
                _comp("A fallback cut is booked on kit ______.", "IH-9", ["IH9"]),
                _ynng("A volunteer should be sent to the souvenir ice if IH-9 is free.", "No"),
                _short("Spare flags are stored behind", "Window 7", ["window 7"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, pond, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 21:00 replaces kit IH-9 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback cut within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a fisher is waiting at 05:10, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is IH-9, not souvenir ice.", "Yes"),
            ],
            start=14,
        ):
            gt22_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents ice-houses as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "18", ["eighteen", "18 days"]),
                _tfng("A white cube is presented as a kept catch.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit IH-9",
                        "B Souvenir ice",
                        "C An 8 cm pack",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size houses were reviewed?", "12", ["twelve"], 1),
                _mcq(
                    "The useful house includes:",
                    ["A A white postcard only", "B Kit IH-9, a 40 cm block, an 8 cm pack, Hold 2, and an 18-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the house budget first still keep Window 7 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a fisher without a ______.", "log", ["a log", "wet log"]),
                _tfng("A cube leaflet is presented as better than kit IH-9.", "False"),
                _ynng("The writer wants an 8 cm pack and a count of kept mass, not only a white cube.", "Yes"),
                _ynng("Visitor counts at ten miss the 5:10 cut.", "Yes"),
                _comp("Fishers arrive at ______.", "5:10", ["05:10", "5.10"]),
            ],
            start=27,
        ):
            gt22_questions.append({**q, "number": i, "passage_order": 3})

        gt22 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v23",
            title="GT Reading — Ice notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S87}\n\n{GT_S88}\n\n{GT_S89}",
                },
                {"order": 2, "title": "Section 2 — Ice-week handbook", "body": GT_S89},
                {"order": 3, "title": "Section 3 — Ice-houses as a heritage brand", "body": GT_S90},
            ],
            questions=gt22_questions,
        )

        ar23_questions = []
        rope_headings = [
            "i Why a white coil is not a kept hawser",
            "ii Tar slows the rot, not a cafe winch",
            "iii A leftover walk mistaken for theatre",
            "iv Why East Walk still needs 6:20",
            "v Why every quay should keep a hemp shed",
            "vi How open heritage hides a jammed flyer",
            "vii Why winter alone fills every jack",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", rope_headings),
                _headings("Paragraph B", "ii", rope_headings),
                _headings("Paragraph C", "iv", rope_headings),
                _headings("Paragraph D", "vi", rope_headings),
                _headings("Paragraph E", "viii", rope_headings),
                _headings("Paragraph F", "i", rope_headings),
                _ynng("The writer presents rope-walks as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ kilometres.", "2.1", ["2.1 kilometres"]),
                _tfng("A cafe winch loop is presented as a tar kettle.", "False"),
                _ynng("Walkers who arrive for the Sunday lantern show find a jammed flyer.", "Yes"),
                _comp("Walkers who arrive for a useful lay use form ______.", "RW-4", ["form RW-4", "RW4"]),
                _tfng("A tourism map coil is presented as a kept hawser.", "False"),
                _ynng("The writer wants every quay to keep a hemp shed.", "No"),
            ],
            start=1,
        ):
            ar23_questions.append({**q, "number": i, "passage_order": 1})
        rope_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed flyers are mainly weather", "A", rope_info),
                _matching_info("A trial of 15 walks and the first useful form", "B", rope_info),
                _matching_info("Why a ten o’clock lantern count misses the Wednesday lay", "C", rope_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a flyer jammed", "D", rope_info),
                _matching_info("The writer’s useful object and a 14-day check", "E", rope_info),
                _matching_info("White tourism maps that still leave the hawser unlaid", "E", rope_info),
                _ynng("Jammed flyers are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "RW-4", ["RW4", "form RW-4"]),
                _tfng("Weekend lantern counts at ten find the Wednesday 6:20 lay.", "False"),
                _ynng("A locked first-aid box is a reason to leave a flyer jammed.", "No"),
                _short("A useful inspection lasts how many days", "14", ["fourteen", "14 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 6:20", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir rope primes a jack.", "No"),
            ],
            start=14,
        ):
            ar23_questions.append({**q, "number": i, "passage_order": 2})
        rope_endings = [
            "A become a white ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 6:20 lay",
            "D are the only reason jacks fail",
            "E watch souvenir rope replace Bay 5",
            "F want every voucher cancelled",
            "G is the difference between a flyer on the jack and a postcard",
            "H inspect their own kettles",
        ]
        for i, q in enumerate(
            [
                _endings("A walk that is not checked through the third week will", "A", rope_endings),
                _endings("Yards with a named officer, form RW-4, and a Wednesday lay", "B", rope_endings),
                _endings("Lantern counts at ten", "C", rope_endings),
                _endings("Poorer harbours", "E", rope_endings),
                _endings("For the writer, the survey", "G", rope_endings),
                _endings("Richer harbours", "H", rope_endings),
                _ynng("The writer presents fourteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size walks.", "15", ["fifteen"]),
                _tfng("A walk left to a Sunday show had fewer jammed flyers than form RW-4.", "False"),
                _ynng("Storms are presented as the only reason jacks fail.", "No"),
                _short("How many mid-size walks were reviewed?", "15", ["fifteen"], 1),
                _ynng("A walk without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "RW-4", ["form RW-4", "RW4"]),
            ],
            start=27,
        ):
            ar23_questions.append({**q, "number": i, "passage_order": 3})

        ar23 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v24",
            title="Academic Reading — Rope-walks, jammed flyers & fourteen-day yards",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Rope-walks", "body": AC_P68},
                {"order": 2, "title": "Passage 2 — Jammed flyers after one thaw", "body": AC_P69},
                {"order": 3, "title": "Passage 3 — Fourteen-day rope-walk inspections", "body": AC_P70},
            ],
            questions=ar23_questions,
        )

        gt23_questions = []
        for i, q in enumerate(
            [
                _features("Join the Wednesday 6:20 lay on this kit.", "A", ["A RW-4 volunteer notice", "B Jammed-flyer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The walk is ______.", "Walk 4", ["walk 4"]),
                _tfng("A website scan after 21:00 is accepted.", "False"),
                _short("Lead walker", "Kalu", ["kalu"], 1),
                _features("Walk 4 must stay clear.", "B", ["A RW-4 volunteer notice", "B Jammed-flyer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare hemp is not kept in:",
                    ["A The locker behind Bay 5", "B The cafe", "C Bay 5", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the flyer.", "False"),
                _comp("Collect a log from ______.", "Bay 5", ["bay 5"]),
                _features("A fallback lay should be offered within 24 hours.", "C", ["A RW-4 volunteer notice", "B Jammed-flyer notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir rope as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "6:25", ["06:25", "6.25"], 1),
                _tfng("Spare hemp is in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt23_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the jack floor.", "No"),
                _comp("Log a jammed flyer on ______.", "Bay 5", ["bay 5"]),
                _tfng("A cafe waiting-list rule applies to rope weeks.", "False"),
                _comp("A fallback lay is booked on kit ______.", "RW-4", ["RW4"]),
                _ynng("A volunteer should be sent to the souvenir rope if RW-4 is free.", "No"),
                _short("Spare hemp is stored behind", "Bay 5", ["bay 5"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, walk, and length count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 21:00 replaces kit RW-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback lay within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a walker is waiting at 06:20, write:",
                    ["A A diagnosis", "B The length count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is RW-4, not souvenir rope.", "Yes"),
            ],
            start=14,
        ):
            gt23_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents rope-walks as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "14", ["fourteen", "14 days"]),
                _tfng("A white coil is presented as a kept hawser.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit RW-4",
                        "B Souvenir rope",
                        "C A tar kettle",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size walks were reviewed?", "15", ["fifteen"], 1),
                _mcq(
                    "The useful walk includes:",
                    ["A A white postcard only", "B Kit RW-4, a 6:20 lay, a tar kettle, Bay 5, and a 14-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the walk budget first still keep Bay 5 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a walker without a ______.", "log", ["a log", "wet log"]),
                _tfng("A coil leaflet is presented as better than kit RW-4.", "False"),
                _ynng("The writer wants a tar kettle and a count of kept length, not only a white coil.", "Yes"),
                _ynng("Visitor counts at ten miss the 6:20 lay.", "Yes"),
                _comp("Walkers arrive at ______.", "6:20", ["06:20", "6.20"]),
            ],
            start=27,
        ):
            gt23_questions.append({**q, "number": i, "passage_order": 3})

        gt23 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v24",
            title="GT Reading — Rope notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S91}\n\n{GT_S92}\n\n{GT_S93}",
                },
                {"order": 2, "title": "Section 2 — Rope-week handbook", "body": GT_S93},
                {"order": 3, "title": "Section 3 — Rope-walks as a heritage brand", "body": GT_S94},
            ],
            questions=gt23_questions,
        )

        ar24_questions = []
        oyster_headings = [
            "i Why a white shell is not a kept catch",
            "ii Mesh bags slow the wash, not a cafe freezer",
            "iii A leftover bed mistaken for theatre",
            "iv Why South Bed still needs 7:15",
            "v Why every quay should keep a trestle",
            "vi How open heritage hides a jammed trestle",
            "vii Why winter alone fills every crate",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", oyster_headings),
                _headings("Paragraph B", "ii", oyster_headings),
                _headings("Paragraph C", "iv", oyster_headings),
                _headings("Paragraph D", "vi", oyster_headings),
                _headings("Paragraph E", "viii", oyster_headings),
                _headings("Paragraph F", "i", oyster_headings),
                _ynng("The writer presents oyster-beds as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "3.2", ["3.2 tonnes"]),
                _tfng("A cafe freezer loop is presented as a mesh bag.", "False"),
                _ynng("Fishers who arrive for the Sunday lantern show find a jammed trestle.", "Yes"),
                _comp("Fishers who arrive for a useful seed use form ______.", "OB-5", ["form OB-5", "OB5"]),
                _tfng("A tourism map shell is presented as a kept catch.", "False"),
                _ynng("The writer wants every quay to keep a trestle.", "No"),
            ],
            start=1,
        ):
            ar24_questions.append({**q, "number": i, "passage_order": 1})
        oyster_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed trestles are mainly weather", "A", oyster_info),
                _matching_info("A trial of 13 beds and the first useful form", "B", oyster_info),
                _matching_info("Why a ten o’clock lantern count misses the Friday seed", "C", oyster_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a trestle jammed", "D", oyster_info),
                _matching_info("The writer’s useful object and a 21-day check", "E", oyster_info),
                _matching_info("White tourism maps that still leave the catch unkept", "E", oyster_info),
                _ynng("Jammed trestles are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "OB-5", ["OB5", "form OB-5"]),
                _tfng("Weekend lantern counts at ten find the Friday 7:15 seed.", "False"),
                _ynng("A locked first-aid box is a reason to leave a trestle jammed.", "No"),
                _short("A useful inspection lasts how many days", "21", ["twenty-one", "21 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 7:15", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir oyster packs spat.", "No"),
            ],
            start=14,
        ):
            ar24_questions.append({**q, "number": i, "passage_order": 2})
        oyster_endings = [
            "A become a white ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 7:15 seed",
            "D are the only reason crates fail",
            "E watch souvenir oyster replace Window 8",
            "F want every voucher cancelled",
            "G is the difference between a bag on the trestle and a postcard",
            "H inspect their own bags",
        ]
        for i, q in enumerate(
            [
                _endings("A bed that is not checked through the third week will", "A", oyster_endings),
                _endings("Yards with a named officer, form OB-5, and a Friday seed", "B", oyster_endings),
                _endings("Lantern counts at ten", "C", oyster_endings),
                _endings("Poorer harbours", "E", oyster_endings),
                _endings("For the writer, the survey", "G", oyster_endings),
                _endings("Richer harbours", "H", oyster_endings),
                _ynng("The writer presents twenty-one-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size beds.", "13", ["thirteen"]),
                _tfng("A bed left to a Sunday show had fewer jammed trestles than form OB-5.", "False"),
                _ynng("Storms are presented as the only reason crates fail.", "No"),
                _short("How many mid-size beds were reviewed?", "13", ["thirteen"], 1),
                _ynng("A bed without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "OB-5", ["form OB-5", "OB5"]),
            ],
            start=27,
        ):
            ar24_questions.append({**q, "number": i, "passage_order": 3})

        ar24 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v25",
            title="Academic Reading — Oyster-beds, jammed trestles & twenty-one-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Oyster-beds", "body": AC_P71},
                {"order": 2, "title": "Passage 2 — Jammed trestles after one thaw", "body": AC_P72},
                {"order": 3, "title": "Passage 3 — Twenty-one-day oyster-bed inspections", "body": AC_P73},
            ],
            questions=ar24_questions,
        )

        gt24_questions = []
        for i, q in enumerate(
            [
                _features("Join the Friday 7:15 seed on this kit.", "A", ["A OB-5 volunteer notice", "B Jammed-trestle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The bed is ______.", "South Bed", ["south bed"]),
                _tfng("A website scan after 21:00 is accepted.", "False"),
                _short("Lead fisher", "Okonkwo", ["okonkwo"], 1),
                _features("South Bed must stay clear.", "B", ["A OB-5 volunteer notice", "B Jammed-trestle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare mesh is not kept in:",
                    ["A The locker behind Window 8", "B The cafe", "C Window 8", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the trestle.", "False"),
                _comp("Collect a log from ______.", "Crate 6", ["crate 6"]),
                _features("A fallback seed should be offered within 24 hours.", "C", ["A OB-5 volunteer notice", "B Jammed-trestle notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir oyster as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "7:20", ["07:20", "7.20"], 1),
                _tfng("Spare mesh is in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt24_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the trestle.", "No"),
                _comp("Log a jammed trestle on ______.", "Window 8", ["window 8"]),
                _tfng("A cafe waiting-list rule applies to oyster weeks.", "False"),
                _comp("A fallback seed is booked on kit ______.", "OB-5", ["OB5"]),
                _ynng("A volunteer should be sent to the souvenir oyster if OB-5 is free.", "No"),
                _short("Spare mesh is stored behind", "Window 8", ["window 8"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, bed, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 21:00 replaces kit OB-5 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback seed within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a fisher is waiting at 07:15, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is OB-5, not souvenir oyster.", "Yes"),
            ],
            start=14,
        ):
            gt24_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents oyster-beds as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "21", ["twenty-one", "21 days"]),
                _tfng("A white shell is presented as a kept catch.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit OB-5",
                        "B Souvenir oyster",
                        "C A mesh bag",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size beds were reviewed?", "13", ["thirteen"], 1),
                _mcq(
                    "The useful bed includes:",
                    ["A A white postcard only", "B Kit OB-5, a 7:15 seed, a mesh bag, Crate 6, and a 21-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the bed budget first still keep Window 8 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a fisher without a ______.", "log", ["a log", "wet log"]),
                _tfng("A shell leaflet is presented as better than kit OB-5.", "False"),
                _ynng("The writer wants a mesh bag and a count of kept mass, not only a white shell.", "Yes"),
                _ynng("Visitor counts at ten miss the 7:15 seed.", "Yes"),
                _comp("Fishers arrive at ______.", "7:15", ["07:15", "7.15"]),
            ],
            start=27,
        ):
            gt24_questions.append({**q, "number": i, "passage_order": 3})

        gt24 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v25",
            title="GT Reading — Oyster notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S95}\n\n{GT_S96}\n\n{GT_S97}",
                },
                {"order": 2, "title": "Section 2 — Oyster-week handbook", "body": GT_S97},
                {"order": 3, "title": "Section 3 — Oyster-beds as a heritage brand", "body": GT_S98},
            ],
            questions=gt24_questions,
        )

        ar25_questions = []
        salt_headings = [
            "i Why a white cake is not a kept rake",
            "ii Brine slows the wash, not a cafe mill",
            "iii A leftover pan mistaken for theatre",
            "iv Why West Pan still needs 8:40",
            "v Why every quay should keep a crystalliser",
            "vi How open heritage hides a jammed crystalliser",
            "vii Why winter alone fills every pan",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", salt_headings),
                _headings("Paragraph B", "ii", salt_headings),
                _headings("Paragraph C", "iv", salt_headings),
                _headings("Paragraph D", "vi", salt_headings),
                _headings("Paragraph E", "viii", salt_headings),
                _headings("Paragraph F", "i", salt_headings),
                _ynng("The writer presents salt-pans as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "4.1", ["4.1 tonnes"]),
                _tfng("A cafe mill loop is presented as a brine rake.", "False"),
                _ynng("Walkers who arrive for the Sunday lantern show find a jammed crystalliser.", "Yes"),
                _comp("Walkers who arrive for a useful cut use form ______.", "SP-8", ["form SP-8", "SP8"]),
                _tfng("A tourism map cake is presented as a kept rake.", "False"),
                _ynng("The writer wants every quay to keep a crystalliser.", "No"),
            ],
            start=1,
        ):
            ar25_questions.append({**q, "number": i, "passage_order": 1})
        salt_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed crystallisers are mainly weather", "A", salt_info),
                _matching_info("A trial of 19 pans and the first useful form", "B", salt_info),
                _matching_info("Why a ten o’clock lantern count misses the Monday cut", "C", salt_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a crystalliser jammed", "D", salt_info),
                _matching_info("The writer’s useful object and an 11-day check", "E", salt_info),
                _matching_info("White tourism maps that still leave the salt unkept", "E", salt_info),
                _ynng("Jammed crystallisers are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "SP-8", ["SP8", "form SP-8"]),
                _tfng("Weekend lantern counts at ten find the Monday 8:40 cut.", "False"),
                _ynng("A locked first-aid box is a reason to leave a crystalliser jammed.", "No"),
                _short("A useful inspection lasts how many days", "11", ["eleven", "11 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 8:40", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir salt packs a rake.", "No"),
            ],
            start=14,
        ):
            ar25_questions.append({**q, "number": i, "passage_order": 2})
        salt_endings = [
            "A become a white ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 8:40 cut",
            "D are the only reason pans fail",
            "E watch souvenir salt replace Hatch 8",
            "F want every voucher cancelled",
            "G is the difference between a rake on the crystalliser and a postcard",
            "H inspect their own rakes",
        ]
        for i, q in enumerate(
            [
                _endings("A pan that is not checked through the third week will", "A", salt_endings),
                _endings("Yards with a named officer, form SP-8, and a Monday cut", "B", salt_endings),
                _endings("Lantern counts at ten", "C", salt_endings),
                _endings("Poorer harbours", "E", salt_endings),
                _endings("For the writer, the survey", "G", salt_endings),
                _endings("Richer harbours", "H", salt_endings),
                _ynng("The writer presents eleven-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size pans.", "19", ["nineteen"]),
                _tfng("A pan left to a Sunday show had fewer jammed crystallisers than form SP-8.", "False"),
                _ynng("Storms are presented as the only reason pans fail.", "No"),
                _short("How many mid-size pans were reviewed?", "19", ["nineteen"], 1),
                _ynng("A pan without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "SP-8", ["form SP-8", "SP8"]),
            ],
            start=27,
        ):
            ar25_questions.append({**q, "number": i, "passage_order": 3})

        ar25 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v26",
            title="Academic Reading — Salt-pans, jammed crystallisers & eleven-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Salt-pans", "body": AC_P74},
                {"order": 2, "title": "Passage 2 — Jammed crystallisers after one thaw", "body": AC_P75},
                {"order": 3, "title": "Passage 3 — Eleven-day salt-pan inspections", "body": AC_P76},
            ],
            questions=ar25_questions,
        )

        gt25_questions = []
        for i, q in enumerate(
            [
                _features("Join the Monday 8:40 cut on this kit.", "A", ["A SP-8 volunteer notice", "B Jammed-crystalliser notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The pan is ______.", "West Pan", ["west pan"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead walker", "Quispe", ["quispe"], 1),
                _features("West Pan must stay clear.", "B", ["A SP-8 volunteer notice", "B Jammed-crystalliser notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare brine is not kept in:",
                    ["A The locker behind Hatch 8", "B The cafe", "C Hatch 8", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the crystalliser.", "False"),
                _comp("Collect a log from ______.", "Hatch 8", ["hatch 8"]),
                _features("A fallback cut should be offered within 24 hours.", "C", ["A SP-8 volunteer notice", "B Jammed-crystalliser notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir salt as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "8:45", ["08:45", "8.45"], 1),
                _tfng("Spare brine is in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt25_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the crystalliser.", "No"),
                _comp("Log a jammed crystalliser on ______.", "Hatch 8", ["hatch 8"]),
                _tfng("A cafe waiting-list rule applies to salt weeks.", "False"),
                _comp("A fallback cut is booked on kit ______.", "SP-8", ["SP8"]),
                _ynng("A volunteer should be sent to the souvenir salt if SP-8 is free.", "No"),
                _short("Spare brine is stored behind", "Hatch 8", ["hatch 8"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, pan, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit SP-8 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback cut within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a walker is waiting at 08:40, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is SP-8, not souvenir salt.", "Yes"),
            ],
            start=14,
        ):
            gt25_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents salt-pans as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "11", ["eleven", "11 days"]),
                _tfng("A white cake is presented as a kept rake.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit SP-8",
                        "B Souvenir salt",
                        "C A brine rake",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size pans were reviewed?", "19", ["nineteen"], 1),
                _mcq(
                    "The useful pan includes:",
                    ["A A white postcard only", "B Kit SP-8, an 8:40 cut, a brine rake, Pan 2, and an 11-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the pan budget first still keep Hatch 8 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a walker without a ______.", "log", ["a log", "wet log"]),
                _tfng("A cake leaflet is presented as better than kit SP-8.", "False"),
                _ynng("The writer wants a brine rake and a count of kept mass, not only a white cake.", "Yes"),
                _ynng("Visitor counts at ten miss the 8:40 cut.", "Yes"),
                _comp("Walkers arrive at ______.", "8:40", ["08:40", "8.40"]),
            ],
            start=27,
        ):
            gt25_questions.append({**q, "number": i, "passage_order": 3})

        gt25 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v26",
            title="GT Reading — Salt notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S99}\n\n{GT_S100}\n\n{GT_S101}",
                },
                {"order": 2, "title": "Section 2 — Salt-week handbook", "body": GT_S101},
                {"order": 3, "title": "Section 3 — Salt-pans as a heritage brand", "body": GT_S102},
            ],
            questions=gt25_questions,
        )

        ar26_questions = []
        mill_headings = [
            "i Why a white sack is not a kept grind",
            "ii A wheel slows the flood, not a cafe mill",
            "iii A leftover mill mistaken for theatre",
            "iv Why East Mill still needs 9:25",
            "v Why every quay should keep a wheel",
            "vi How open heritage hides a jammed wheel",
            "vii Why winter alone fills every mill",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", mill_headings),
                _headings("Paragraph B", "ii", mill_headings),
                _headings("Paragraph C", "iv", mill_headings),
                _headings("Paragraph D", "vi", mill_headings),
                _headings("Paragraph E", "viii", mill_headings),
                _headings("Paragraph F", "i", mill_headings),
                _ynng("The writer presents tide-mills as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "5.4", ["5.4 tonnes"]),
                _tfng("A cafe mill loop is presented as a sluice pin.", "False"),
                _ynng("Millers who arrive for the Sunday lantern show find a jammed wheel.", "Yes"),
                _comp("Millers who arrive for a useful grind use form ______.", "TM-3", ["form TM-3", "TM3"]),
                _tfng("A tourism map sack is presented as a kept grind.", "False"),
                _ynng("The writer wants every quay to keep a wheel.", "No"),
            ],
            start=1,
        ):
            ar26_questions.append({**q, "number": i, "passage_order": 1})
        mill_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed wheels are mainly weather", "A", mill_info),
                _matching_info("A trial of 16 mills and the first useful form", "B", mill_info),
                _matching_info("Why a ten o’clock lantern count misses the Saturday grind", "C", mill_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a wheel jammed", "D", mill_info),
                _matching_info("The writer’s useful object and a 13-day check", "E", mill_info),
                _matching_info("White tourism maps that still leave the flour unkept", "E", mill_info),
                _ynng("Jammed wheels are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "TM-3", ["TM3", "form TM-3"]),
                _tfng("Weekend lantern counts at ten find the Saturday 9:25 grind.", "False"),
                _ynng("A locked first-aid box is a reason to leave a wheel jammed.", "No"),
                _short("A useful inspection lasts how many days", "13", ["thirteen", "13 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 9:25", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir flour packs a pin.", "No"),
            ],
            start=14,
        ):
            ar26_questions.append({**q, "number": i, "passage_order": 2})
        mill_endings = [
            "A become a white ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 9:25 grind",
            "D are the only reason mills fail",
            "E watch souvenir flour replace Hatch 3",
            "F want every voucher cancelled",
            "G is the difference between a pin on the wheel and a postcard",
            "H inspect their own pins",
        ]
        for i, q in enumerate(
            [
                _endings("A mill that is not checked through the third week will", "A", mill_endings),
                _endings("Yards with a named officer, form TM-3, and a Saturday grind", "B", mill_endings),
                _endings("Lantern counts at ten", "C", mill_endings),
                _endings("Poorer harbours", "E", mill_endings),
                _endings("For the writer, the survey", "G", mill_endings),
                _endings("Richer harbours", "H", mill_endings),
                _ynng("The writer presents thirteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size mills.", "16", ["sixteen"]),
                _tfng("A mill left to a Sunday show had fewer jammed wheels than form TM-3.", "False"),
                _ynng("Storms are presented as the only reason mills fail.", "No"),
                _short("How many mid-size mills were reviewed?", "16", ["sixteen"], 1),
                _ynng("A mill without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "TM-3", ["form TM-3", "TM3"]),
            ],
            start=27,
        ):
            ar26_questions.append({**q, "number": i, "passage_order": 3})

        ar26 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v27",
            title="Academic Reading — Tide-mills, jammed wheels & thirteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Tide-mills", "body": AC_P77},
                {"order": 2, "title": "Passage 2 — Jammed wheels after one thaw", "body": AC_P78},
                {"order": 3, "title": "Passage 3 — Thirteen-day tide-mill inspections", "body": AC_P79},
            ],
            questions=ar26_questions,
        )

        gt26_questions = []
        for i, q in enumerate(
            [
                _features("Join the Saturday 9:25 grind on this kit.", "A", ["A TM-3 volunteer notice", "B Jammed-wheel notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The mill is ______.", "East Mill", ["east mill"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead miller", "Adebayo", ["adebayo"], 1),
                _features("East Mill must stay clear.", "B", ["A TM-3 volunteer notice", "B Jammed-wheel notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare pins are not kept in:",
                    ["A The locker behind Hatch 3", "B The cafe", "C Hatch 3", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the wheel.", "False"),
                _comp("Collect a log from ______.", "Hatch 3", ["hatch 3"]),
                _features("A fallback grind should be offered within 24 hours.", "C", ["A TM-3 volunteer notice", "B Jammed-wheel notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir flour as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "9:30", ["09:30", "9.30"], 1),
                _tfng("Spare pins are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt26_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the wheel pit.", "No"),
                _comp("Log a jammed wheel on ______.", "Hatch 3", ["hatch 3"]),
                _tfng("A cafe waiting-list rule applies to mill weeks.", "False"),
                _comp("A fallback grind is booked on kit ______.", "TM-3", ["TM3"]),
                _ynng("A volunteer should be sent to the souvenir flour if TM-3 is free.", "No"),
                _short("Spare pins are stored behind", "Hatch 3", ["hatch 3"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, mill, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit TM-3 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback grind within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a miller is waiting at 09:25, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is TM-3, not souvenir flour.", "Yes"),
            ],
            start=14,
        ):
            gt26_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents tide-mills as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "13", ["thirteen", "13 days"]),
                _tfng("A white sack is presented as a kept grind.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit TM-3",
                        "B Souvenir flour",
                        "C A sluice pin",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size mills were reviewed?", "16", ["sixteen"], 1),
                _mcq(
                    "The useful mill includes:",
                    ["A A white postcard only", "B Kit TM-3, a 9:25 grind, a sluice pin, Sluice 4, and a 13-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the mill budget first still keep Hatch 3 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a miller without a ______.", "log", ["a log", "wet log"]),
                _tfng("A sack leaflet is presented as better than kit TM-3.", "False"),
                _ynng("The writer wants a sluice pin and a count of kept mass, not only a white sack.", "Yes"),
                _ynng("Visitor counts at ten miss the 9:25 grind.", "Yes"),
                _comp("Millers arrive at ______.", "9:25", ["09:25", "9.25"]),
            ],
            start=27,
        ):
            gt26_questions.append({**q, "number": i, "passage_order": 3})

        gt26 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v27",
            title="GT Reading — Tide-mill notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S103}\n\n{GT_S104}\n\n{GT_S105}",
                },
                {"order": 2, "title": "Section 2 — Mill-week handbook", "body": GT_S105},
                {"order": 3, "title": "Section 3 — Tide-mills as a heritage brand", "body": GT_S106},
            ],
            questions=gt26_questions,
        )

        ar27_questions = []
        oast_headings = [
            "i Why a gold wreath is not a kept pick",
            "ii A kiln slows the wash, not a cafe mill",
            "iii A leftover oast mistaken for theatre",
            "iv Why North Oast still needs 6:50",
            "v Why every quay should keep a kiln",
            "vi How open heritage hides a jammed kiln",
            "vii Why winter alone fills every oast",
            "viii What the writer refuses to demand of every harbour",
        ]
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", oast_headings),
                _headings("Paragraph B", "ii", oast_headings),
                _headings("Paragraph C", "iv", oast_headings),
                _headings("Paragraph D", "vi", oast_headings),
                _headings("Paragraph E", "viii", oast_headings),
                _headings("Paragraph F", "i", oast_headings),
                _ynng("The writer presents oast-houses as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "3.8", ["3.8 tonnes"]),
                _tfng("A cafe mill loop is presented as a hop rake.", "False"),
                _ynng("Pickers who arrive for the Sunday lantern show find a jammed kiln.", "Yes"),
                _comp("Pickers who arrive for a useful pick use form ______.", "OH-4", ["form OH-4", "OH4"]),
                _tfng("A tourism map wreath is presented as a kept pick.", "False"),
                _ynng("The writer wants every quay to keep a kiln.", "No"),
            ],
            start=1,
        ):
            ar27_questions.append({**q, "number": i, "passage_order": 1})
        oast_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed kilns are mainly weather", "A", oast_info),
                _matching_info("A trial of 18 oasts and the first useful form", "B", oast_info),
                _matching_info("Why a ten o’clock lantern count misses the Thursday pick", "C", oast_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a kiln jammed", "D", oast_info),
                _matching_info("The writer’s useful object and a 14-day check", "E", oast_info),
                _matching_info("Gold tourism maps that still leave the hops unkept", "E", oast_info),
                _ynng("Jammed kilns are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "OH-4", ["OH4", "form OH-4"]),
                _tfng("Weekend lantern counts at ten find the Thursday 6:50 pick.", "False"),
                _ynng("A locked first-aid box is a reason to leave a kiln jammed.", "No"),
                _short("A useful inspection lasts how many days", "14", ["fourteen", "14 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 6:50", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir hops packs a slat.", "No"),
            ],
            start=14,
        ):
            ar27_questions.append({**q, "number": i, "passage_order": 2})
        oast_endings = [
            "A become a gold ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 6:50 pick",
            "D are the only reason oasts fail",
            "E watch souvenir hops replace Hatch 6",
            "F want every voucher cancelled",
            "G is the difference between a slat on the kiln and a postcard",
            "H inspect their own slats",
        ]
        for i, q in enumerate(
            [
                _endings("An oast that is not checked through the third week will", "A", oast_endings),
                _endings("Yards with a named officer, form OH-4, and a Thursday pick", "B", oast_endings),
                _endings("Lantern counts at ten", "C", oast_endings),
                _endings("Poorer harbours", "E", oast_endings),
                _endings("For the writer, the survey", "G", oast_endings),
                _endings("Richer harbours", "H", oast_endings),
                _ynng("The writer presents fourteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size oasts.", "18", ["eighteen"]),
                _tfng("An oast left to a Sunday show had fewer jammed kilns than form OH-4.", "False"),
                _ynng("Storms are presented as the only reason oasts fail.", "No"),
                _short("How many mid-size oasts were reviewed?", "18", ["eighteen"], 1),
                _ynng("An oast without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "OH-4", ["form OH-4", "OH4"]),
            ],
            start=27,
        ):
            ar27_questions.append({**q, "number": i, "passage_order": 3})

        ar27 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v28",
            title="Academic Reading — Oast-houses, jammed kilns & fourteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Oast-houses", "body": AC_P80},
                {"order": 2, "title": "Passage 2 — Jammed kilns after one thaw", "body": AC_P81},
                {"order": 3, "title": "Passage 3 — Fourteen-day oast-house inspections", "body": AC_P82},
            ],
            questions=ar27_questions,
        )

        gt27_questions = []
        for i, q in enumerate(
            [
                _features("Join the Thursday 6:50 pick on this kit.", "A", ["A OH-4 volunteer notice", "B Jammed-kiln notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The oast is ______.", "North Oast", ["north oast"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead picker", "Farouk", ["farouk"], 1),
                _features("North Oast must stay clear.", "B", ["A OH-4 volunteer notice", "B Jammed-kiln notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare slats are not kept in:",
                    ["A The locker behind Hatch 6", "B The cafe", "C Hatch 6", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the kiln.", "False"),
                _comp("Collect a log from ______.", "Hatch 6", ["hatch 6"]),
                _features("A fallback pick should be offered within 24 hours.", "C", ["A OH-4 volunteer notice", "B Jammed-kiln notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir hops as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "7:00", ["07:00", "7.00"], 1),
                _tfng("Spare slats are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt27_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the kiln floor.", "No"),
                _comp("Log a jammed kiln on ______.", "Hatch 6", ["hatch 6"]),
                _tfng("A cafe waiting-list rule applies to oast weeks.", "False"),
                _comp("A fallback pick is booked on kit ______.", "OH-4", ["OH4"]),
                _ynng("A volunteer should be sent to the souvenir hops if OH-4 is free.", "No"),
                _short("Spare slats are stored behind", "Hatch 6", ["hatch 6"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, oast, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit OH-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback pick within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a picker is waiting at 06:50, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is OH-4, not souvenir hops.", "Yes"),
            ],
            start=14,
        ):
            gt27_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents oast-houses as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "14", ["fourteen", "14 days"]),
                _tfng("A gold wreath is presented as a kept pick.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit OH-4",
                        "B Souvenir hops",
                        "C A hop rake",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size oasts were reviewed?", "18", ["eighteen"], 1),
                _mcq(
                    "The useful oast includes:",
                    ["A A gold postcard only", "B Kit OH-4, a 6:50 pick, a hop rake, Cowl 2, and a 14-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the oast budget first still keep Hatch 6 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a picker without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit OH-4.", "False"),
                _ynng("The writer wants a hop rake and a count of kept mass, not only a gold wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 6:50 pick.", "Yes"),
                _comp("Pickers arrive at ______.", "6:50", ["06:50", "6.50"]),
            ],
            start=27,
        ):
            gt27_questions.append({**q, "number": i, "passage_order": 3})

        gt27 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v28",
            title="GT Reading — Oast-house notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S107}\n\n{GT_S108}\n\n{GT_S109}",
                },
                {"order": 2, "title": "Section 2 — Oast-week handbook", "body": GT_S109},
                {"order": 3, "title": "Section 3 — Oast-houses as a heritage brand", "body": GT_S110},
            ],
            questions=gt27_questions,
        )

        cider_headings = [
            "i Why a copper bottle is not a kept mill",
            "ii A beam slows the wash, not a cafe mill",
            "iii A leftover press mistaken for theatre",
            "iv Why West Press still needs 4:40",
            "v Why every quay should keep a beam",
            "vi How open heritage hides a jammed beam",
            "vii Why winter alone fills every press",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar28_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", cider_headings),
                _headings("Paragraph B", "ii", cider_headings),
                _headings("Paragraph C", "iv", cider_headings),
                _headings("Paragraph D", "vi", cider_headings),
                _headings("Paragraph E", "viii", cider_headings),
                _headings("Paragraph F", "i", cider_headings),
                _ynng("The writer presents cider-presses as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "2.6", ["2.6 tonnes"]),
                _tfng("A cafe mill loop is presented as a mill stone.", "False"),
                _ynng("Pressers who arrive for the Sunday lantern show find a jammed beam.", "Yes"),
                _comp("Pressers who arrive for a useful mill use form ______.", "CP-7", ["form CP-7", "CP7"]),
                _tfng("A tourism map bottle is presented as a kept mill.", "False"),
                _ynng("The writer wants every quay to keep a beam.", "No"),
            ],
            start=1,
        ):
            ar28_questions.append({**q, "number": i, "passage_order": 1})
        cider_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed beams are mainly weather", "A", cider_info),
                _matching_info("A trial of 19 presses and the first useful form", "B", cider_info),
                _matching_info("Why a ten o’clock lantern count misses the Tuesday mill", "C", cider_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a beam jammed", "D", cider_info),
                _matching_info("The writer’s useful object and an 11-day check", "E", cider_info),
                _matching_info("Copper tourism maps that still leave the juice unkept", "E", cider_info),
                _ynng("Jammed beams are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "CP-7", ["CP7", "form CP-7"]),
                _tfng("Weekend lantern counts at ten find the Tuesday 4:40 mill.", "False"),
                _ynng("A locked first-aid box is a reason to leave a beam jammed.", "No"),
                _short("A useful inspection lasts how many days", "11", ["eleven", "11 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 4:40", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir cider packs a mill stone.", "No"),
            ],
            start=14,
        ):
            ar28_questions.append({**q, "number": i, "passage_order": 2})
        cider_endings = [
            "A become a copper ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 4:40 mill",
            "D are the only reason presses fail",
            "E watch souvenir cider replace Hatch 8",
            "F want every voucher cancelled",
            "G is the difference between a mill stone on the beam and a postcard",
            "H inspect their own mill stones",
        ]
        for i, q in enumerate(
            [
                _endings("A press that is not checked through the third week will", "A", cider_endings),
                _endings("Yards with a named officer, form CP-7, and a Tuesday mill", "B", cider_endings),
                _endings("Lantern counts at ten", "C", cider_endings),
                _endings("Poorer harbours", "E", cider_endings),
                _endings("For the writer, the survey", "G", cider_endings),
                _endings("Richer harbours", "H", cider_endings),
                _ynng("The writer presents eleven-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size presses.", "19", ["nineteen"]),
                _tfng("A press left to a Sunday show had fewer jammed beams than form CP-7.", "False"),
                _ynng("Storms are presented as the only reason presses fail.", "No"),
                _short("How many mid-size presses were reviewed?", "19", ["nineteen"], 1),
                _ynng("A press without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "CP-7", ["form CP-7", "CP7"]),
            ],
            start=27,
        ):
            ar28_questions.append({**q, "number": i, "passage_order": 3})

        ar28 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v29",
            title="Academic Reading — Cider-presses, jammed beams & eleven-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Cider-presses", "body": AC_P83},
                {"order": 2, "title": "Passage 2 — Jammed beams after one thaw", "body": AC_P84},
                {"order": 3, "title": "Passage 3 — Eleven-day cider-press inspections", "body": AC_P85},
            ],
            questions=ar28_questions,
        )

        gt28_questions = []
        for i, q in enumerate(
            [
                _features("Join the Tuesday 4:40 mill on this kit.", "A", ["A CP-7 volunteer notice", "B Jammed-beam notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The press is ______.", "West Press", ["west press"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead presser", "Keiko", ["keiko"], 1),
                _features("West Press must stay clear.", "B", ["A CP-7 volunteer notice", "B Jammed-beam notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare mill stones are not kept in:",
                    ["A The locker behind Hatch 8", "B The cafe", "C Hatch 8", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the beam.", "False"),
                _comp("Collect a log from ______.", "Hatch 8", ["hatch 8"]),
                _features("A fallback mill should be offered within 24 hours.", "C", ["A CP-7 volunteer notice", "B Jammed-beam notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir cider as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "4:45", ["04:45", "4.45"], 1),
                _tfng("Spare mill stones are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt28_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the mill stone.", "No"),
                _comp("Log a jammed beam on ______.", "Hatch 8", ["hatch 8"]),
                _tfng("A cafe waiting-list rule applies to press weeks.", "False"),
                _comp("A fallback mill is booked on kit ______.", "CP-7", ["CP7"]),
                _ynng("A volunteer should be sent to the souvenir cider if CP-7 is free.", "No"),
                _short("Spare mill stones are stored behind", "Hatch 8", ["hatch 8"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, press, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit CP-7 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback mill within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a presser is waiting at 04:40, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is CP-7, not souvenir cider.", "Yes"),
            ],
            start=14,
        ):
            gt28_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents cider-presses as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "11", ["eleven", "11 days"]),
                _tfng("A copper bottle is presented as a kept mill.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit CP-7",
                        "B Souvenir cider",
                        "C A mill stone",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size presses were reviewed?", "19", ["nineteen"], 1),
                _mcq(
                    "The useful press includes:",
                    ["A A copper postcard only", "B Kit CP-7, a 4:40 mill, a mill stone, Rack 5, and an 11-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the press budget first still keep Hatch 8 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a presser without a ______.", "log", ["a log", "wet log"]),
                _tfng("A bottle leaflet is presented as better than kit CP-7.", "False"),
                _ynng("The writer wants a mill stone and a count of kept mass, not only a copper bottle.", "Yes"),
                _ynng("Visitor counts at ten miss the 4:40 mill.", "Yes"),
                _comp("Pressers arrive at ______.", "4:40", ["04:40", "4.40"]),
            ],
            start=27,
        ):
            gt28_questions.append({**q, "number": i, "passage_order": 3})

        gt28 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v29",
            title="GT Reading — Cider-press notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S111}\n\n{GT_S112}\n\n{GT_S113}",
                },
                {"order": 2, "title": "Section 2 — Press-week handbook", "body": GT_S113},
                {"order": 3, "title": "Section 3 — Cider-presses as a heritage brand", "body": GT_S114},
            ],
            questions=gt28_questions,
        )

        osier_headings = [
            "i Why an indigo wreath is not a kept holt",
            "ii A soak slows the wash, not a cafe mill",
            "iii A leftover holt mistaken for theatre",
            "iv Why South Holt still needs 7:15",
            "v Why every quay should keep a soak",
            "vi How open heritage hides a jammed bed",
            "vii Why winter alone fills every holt",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar29_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", osier_headings),
                _headings("Paragraph B", "ii", osier_headings),
                _headings("Paragraph C", "iv", osier_headings),
                _headings("Paragraph D", "vi", osier_headings),
                _headings("Paragraph E", "viii", osier_headings),
                _headings("Paragraph F", "i", osier_headings),
                _ynng("The writer presents osier-holts as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "4.7", ["4.7 tonnes"]),
                _tfng("A cafe mill loop is presented as a withy cleave.", "False"),
                _ynng("Cutters who arrive for the Sunday lantern show find a jammed bed.", "Yes"),
                _comp("Cutters who arrive for a useful cut use form ______.", "OS-6", ["form OS-6", "OS6"]),
                _tfng("A tourism map wreath is presented as a kept holt.", "False"),
                _ynng("The writer wants every quay to keep a soak.", "No"),
            ],
            start=1,
        ):
            ar29_questions.append({**q, "number": i, "passage_order": 1})
        osier_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed beds are mainly weather", "A", osier_info),
                _matching_info("A trial of 17 holts and the first useful form", "B", osier_info),
                _matching_info("Why a ten o’clock lantern count misses the Friday cut", "C", osier_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a bed jammed", "D", osier_info),
                _matching_info("The writer’s useful object and a 12-day check", "E", osier_info),
                _matching_info("Indigo tourism maps that still leave the withies unkept", "E", osier_info),
                _ynng("Jammed beds are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "OS-6", ["OS6", "form OS-6"]),
                _tfng("Weekend lantern counts at ten find the Friday 7:15 cut.", "False"),
                _ynng("A locked first-aid box is a reason to leave a bed jammed.", "No"),
                _short("A useful inspection lasts how many days", "12", ["twelve", "12 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 7:15", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir willow packs a withy cleave.", "No"),
            ],
            start=14,
        ):
            ar29_questions.append({**q, "number": i, "passage_order": 2})
        osier_endings = [
            "A become an indigo ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 7:15 cut",
            "D are the only reason holts fail",
            "E watch souvenir willow replace Hatch 5",
            "F want every voucher cancelled",
            "G is the difference between a withy cleave on the soak and a postcard",
            "H inspect their own withy cleaves",
        ]
        for i, q in enumerate(
            [
                _endings("A holt that is not checked through the third week will", "A", osier_endings),
                _endings("Yards with a named officer, form OS-6, and a Friday cut", "B", osier_endings),
                _endings("Lantern counts at ten", "C", osier_endings),
                _endings("Poorer harbours", "E", osier_endings),
                _endings("For the writer, the survey", "G", osier_endings),
                _endings("Richer harbours", "H", osier_endings),
                _ynng("The writer presents twelve-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size holts.", "17", ["seventeen"]),
                _tfng("A holt left to a Sunday show had fewer jammed beds than form OS-6.", "False"),
                _ynng("Storms are presented as the only reason holts fail.", "No"),
                _short("How many mid-size holts were reviewed?", "17", ["seventeen"], 1),
                _ynng("A holt without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "OS-6", ["form OS-6", "OS6"]),
            ],
            start=27,
        ):
            ar29_questions.append({**q, "number": i, "passage_order": 3})

        ar29 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v30",
            title="Academic Reading — Osier-holts, jammed beds & twelve-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Osier-holts", "body": AC_P86},
                {"order": 2, "title": "Passage 2 — Jammed beds after one thaw", "body": AC_P87},
                {"order": 3, "title": "Passage 3 — Twelve-day osier-holt inspections", "body": AC_P88},
            ],
            questions=ar29_questions,
        )

        gt29_questions = []
        for i, q in enumerate(
            [
                _features("Join the Friday 7:15 cut on this kit.", "A", ["A OS-6 volunteer notice", "B Jammed-bed notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The holt is ______.", "South Holt", ["south holt"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead cutter", "Wanjiru", ["wanjiru"], 1),
                _features("South Holt must stay clear.", "B", ["A OS-6 volunteer notice", "B Jammed-bed notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare withy cleaves are not kept in:",
                    ["A The locker behind Hatch 5", "B The cafe", "C Hatch 5", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the bed.", "False"),
                _comp("Collect a log from ______.", "Hatch 5", ["hatch 5"]),
                _features("A fallback cut should be offered within 24 hours.", "C", ["A OS-6 volunteer notice", "B Jammed-bed notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir willow as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "7:20", ["07:20", "7.20"], 1),
                _tfng("Spare withy cleaves are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt29_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the withy cleave.", "No"),
                _comp("Log a jammed bed on ______.", "Hatch 5", ["hatch 5"]),
                _tfng("A cafe waiting-list rule applies to holt weeks.", "False"),
                _comp("A fallback cut is booked on kit ______.", "OS-6", ["OS6"]),
                _ynng("A volunteer should be sent to the souvenir willow if OS-6 is free.", "No"),
                _short("Spare withy cleaves are stored behind", "Hatch 5", ["hatch 5"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, holt, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit OS-6 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback cut within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a cutter is waiting at 07:15, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is OS-6, not souvenir willow.", "Yes"),
            ],
            start=14,
        ):
            gt29_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents osier-holts as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "12", ["twelve", "12 days"]),
                _tfng("An indigo wreath is presented as a kept holt.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit OS-6",
                        "B Souvenir willow",
                        "C A withy cleave",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size holts were reviewed?", "17", ["seventeen"], 1),
                _mcq(
                    "The useful holt includes:",
                    ["A An indigo postcard only", "B Kit OS-6, a 7:15 cut, a withy cleave, Bed 4, and a 12-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the holt budget first still keep Hatch 5 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a cutter without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit OS-6.", "False"),
                _ynng("The writer wants a withy cleave and a count of kept mass, not only an indigo wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 7:15 cut.", "Yes"),
                _comp("Cutters arrive at ______.", "7:15", ["07:15", "7.15"]),
            ],
            start=27,
        ):
            gt29_questions.append({**q, "number": i, "passage_order": 3})

        gt29 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v30",
            title="GT Reading — Osier-holt notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S115}\n\n{GT_S116}\n\n{GT_S117}",
                },
                {"order": 2, "title": "Section 2 — Holt-week handbook", "body": GT_S117},
                {"order": 3, "title": "Section 3 — Osier-holts as a heritage brand", "body": GT_S118},
            ],
            questions=gt29_questions,
        )

        lime_headings = [
            "i Why an ochre wreath is not a kept kiln",
            "ii A lining slows the wash, not a cafe mill",
            "iii A leftover kiln mistaken for theatre",
            "iv Why East Quay still needs 5:05",
            "v Why every quay should keep a lining",
            "vi How open heritage hides a jammed chamber",
            "vii Why winter alone fills every kiln",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar30_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", lime_headings),
                _headings("Paragraph B", "ii", lime_headings),
                _headings("Paragraph C", "iv", lime_headings),
                _headings("Paragraph D", "vi", lime_headings),
                _headings("Paragraph E", "viii", lime_headings),
                _headings("Paragraph F", "i", lime_headings),
                _ynng("The writer presents lime-kilns as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "3.3", ["3.3 tonnes"]),
                _tfng("A cafe mill loop is presented as a draw bar.", "False"),
                _ynng("Burners who arrive for the Sunday lantern show find a jammed chamber.", "Yes"),
                _comp("Burners who arrive for a useful burn use form ______.", "LK-2", ["form LK-2", "LK2"]),
                _tfng("A tourism map wreath is presented as a kept kiln.", "False"),
                _ynng("The writer wants every quay to keep a lining.", "No"),
            ],
            start=1,
        ):
            ar30_questions.append({**q, "number": i, "passage_order": 1})
        lime_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed chambers are mainly weather", "A", lime_info),
                _matching_info("A trial of 16 kilns and the first useful form", "B", lime_info),
                _matching_info("Why a ten o’clock lantern count misses the Wednesday burn", "C", lime_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a chamber jammed", "D", lime_info),
                _matching_info("The writer’s useful object and a 15-day check", "E", lime_info),
                _matching_info("Ochre tourism maps that still leave the lime unkept", "E", lime_info),
                _ynng("Jammed chambers are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "LK-2", ["LK2", "form LK-2"]),
                _tfng("Weekend lantern counts at ten find the Wednesday 5:05 burn.", "False"),
                _ynng("A locked first-aid box is a reason to leave a chamber jammed.", "No"),
                _short("A useful inspection lasts how many days", "15", ["fifteen", "15 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 5:05", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir lime packs a lining.", "No"),
            ],
            start=14,
        ):
            ar30_questions.append({**q, "number": i, "passage_order": 2})
        lime_endings = [
            "A become an ochre ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 5:05 burn",
            "D are the only reason kilns fail",
            "E watch souvenir lime replace Hatch 2",
            "F want every voucher cancelled",
            "G is the difference between a draw bar on the lining and a postcard",
            "H inspect their own draw bars",
        ]
        for i, q in enumerate(
            [
                _endings("A kiln that is not checked through the third week will", "A", lime_endings),
                _endings("Yards with a named officer, form LK-2, and a Wednesday burn", "B", lime_endings),
                _endings("Lantern counts at ten", "C", lime_endings),
                _endings("Poorer harbours", "E", lime_endings),
                _endings("For the writer, the survey", "G", lime_endings),
                _endings("Richer harbours", "H", lime_endings),
                _ynng("The writer presents fifteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size kilns.", "16", ["sixteen"]),
                _tfng("A kiln left to a Sunday show had fewer jammed chambers than form LK-2.", "False"),
                _ynng("Storms are presented as the only reason kilns fail.", "No"),
                _short("How many mid-size kilns were reviewed?", "16", ["sixteen"], 1),
                _ynng("A kiln without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "LK-2", ["form LK-2", "LK2"]),
            ],
            start=27,
        ):
            ar30_questions.append({**q, "number": i, "passage_order": 3})

        ar30 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v31",
            title="Academic Reading — Lime-kilns, jammed chambers & fifteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Lime-kilns", "body": AC_P89},
                {"order": 2, "title": "Passage 2 — Jammed chambers after one thaw", "body": AC_P90},
                {"order": 3, "title": "Passage 3 — Fifteen-day lime-kiln inspections", "body": AC_P91},
            ],
            questions=ar30_questions,
        )

        gt30_questions = []
        for i, q in enumerate(
            [
                _features("Join the Wednesday 5:05 burn on this kit.", "A", ["A LK-2 volunteer notice", "B Jammed-chamber notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The kiln is ______.", "East Quay", ["east quay"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead burner", "Saskia", ["saskia"], 1),
                _features("East Quay must stay clear.", "B", ["A LK-2 volunteer notice", "B Jammed-chamber notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare draw bars are not kept in:",
                    ["A The locker behind Hatch 2", "B The cafe", "C Hatch 2", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the chamber.", "False"),
                _comp("Collect a log from ______.", "Hatch 2", ["hatch 2"]),
                _features("A fallback burn should be offered within 24 hours.", "C", ["A LK-2 volunteer notice", "B Jammed-chamber notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir lime as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "5:10", ["05:10", "5.10"], 1),
                _tfng("Spare draw bars are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt30_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the lining.", "No"),
                _comp("Log a jammed chamber on ______.", "Hatch 2", ["hatch 2"]),
                _tfng("A cafe waiting-list rule applies to kiln weeks.", "False"),
                _comp("A fallback burn is booked on kit ______.", "LK-2", ["LK2"]),
                _ynng("A volunteer should be sent to the souvenir lime if LK-2 is free.", "No"),
                _short("Spare draw bars are stored behind", "Hatch 2", ["hatch 2"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, kiln, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit LK-2 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback burn within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a burner is waiting at 05:05, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is LK-2, not souvenir lime.", "Yes"),
            ],
            start=14,
        ):
            gt30_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents lime-kilns as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "15", ["fifteen", "15 days"]),
                _tfng("An ochre wreath is presented as a kept kiln.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit LK-2",
                        "B Souvenir lime",
                        "C A draw bar",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size kilns were reviewed?", "16", ["sixteen"], 1),
                _mcq(
                    "The useful kiln includes:",
                    ["A An ochre postcard only", "B Kit LK-2, a 5:05 burn, a draw bar, Chamber 3, and a 15-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the kiln budget first still keep Hatch 2 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a burner without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit LK-2.", "False"),
                _ynng("The writer wants a draw bar and a count of kept mass, not only an ochre wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 5:05 burn.", "Yes"),
                _comp("Burners arrive at ______.", "5:05", ["05:05", "5.05"]),
            ],
            start=27,
        ):
            gt30_questions.append({**q, "number": i, "passage_order": 3})

        gt30 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v31",
            title="GT Reading — Lime-kiln notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S119}\n\n{GT_S120}\n\n{GT_S121}",
                },
                {"order": 2, "title": "Section 2 — Kiln-week handbook", "body": GT_S121},
                {"order": 3, "title": "Section 3 — Lime-kilns as a heritage brand", "body": GT_S122},
            ],
            questions=gt30_questions,
        )

        reed_headings = [
            "i How a later season still keeps 5.1 tonnes",
            "ii A soak slows the wash, not a cafe mill",
            "iii A leftover fen mistaken for theatre",
            "iv Why North Fen still needs 3:20",
            "v Why every quay should keep a soak",
            "vi How open heritage hides a jammed sheaf",
            "vii Why winter alone fills every fen",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar31_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", reed_headings),
                _headings("Paragraph B", "ii", reed_headings),
                _headings("Paragraph C", "iv", reed_headings),
                _headings("Paragraph D", "vi", reed_headings),
                _headings("Paragraph E", "viii", reed_headings),
                _headings("Paragraph F", "i", reed_headings),
                _ynng("The writer presents reed-fens as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "5.1", ["5.1 tonnes"]),
                _tfng("A cafe mill loop is presented as a reed knife.", "False"),
                _ynng("Cutters who arrive for the Sunday lantern show find a jammed sheaf.", "Yes"),
                _comp("Cutters who arrive for a useful cut use form ______.", "RF-9", ["form RF-9", "RF9"]),
                _tfng("A tourism map wreath is presented as a kept fen.", "False"),
                _ynng("The writer wants every quay to keep a soak.", "No"),
            ],
            start=1,
        ):
            ar31_questions.append({**q, "number": i, "passage_order": 1})
        reed_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed sheaves are mainly weather", "A", reed_info),
                _matching_info("A trial of 18 fens and the first useful form", "B", reed_info),
                _matching_info("Why a ten o’clock lantern count misses the Tuesday cut", "C", reed_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a sheaf jammed", "D", reed_info),
                _matching_info("The writer’s useful object and a 16-day check", "E", reed_info),
                _matching_info("Russet tourism maps that still leave the reeds unkept", "E", reed_info),
                _ynng("Jammed sheaves are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "RF-9", ["RF9", "form RF-9"]),
                _tfng("Weekend lantern counts at ten find the Tuesday 3:20 cut.", "False"),
                _ynng("A locked first-aid box is a reason to leave a sheaf jammed.", "No"),
                _short("A useful inspection lasts how many days", "16", ["sixteen", "16 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 3:20", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir reed packs a soak.", "No"),
            ],
            start=14,
        ):
            ar31_questions.append({**q, "number": i, "passage_order": 2})
        reed_endings = [
            "A become a russet ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 3:20 cut",
            "D are the only reason fens fail",
            "E watch souvenir reed replace Hatch 7",
            "F want every voucher cancelled",
            "G is the difference between a reed knife on the soak and a postcard",
            "H inspect their own reed knives",
        ]
        for i, q in enumerate(
            [
                _endings("A fen that is not checked through the third week will", "A", reed_endings),
                _endings("Yards with a named officer, form RF-9, and a Tuesday cut", "B", reed_endings),
                _endings("Lantern counts at ten", "C", reed_endings),
                _endings("Poorer harbours", "E", reed_endings),
                _endings("For the writer, the survey", "G", reed_endings),
                _endings("Richer harbours", "H", reed_endings),
                _ynng("The writer presents sixteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size fens.", "18", ["eighteen"]),
                _tfng("A fen left to a Sunday show had fewer jammed sheaves than form RF-9.", "False"),
                _ynng("Storms are presented as the only reason fens fail.", "No"),
                _short("How many mid-size fens were reviewed?", "18", ["eighteen"], 1),
                _ynng("A fen without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "RF-9", ["form RF-9", "RF9"]),
            ],
            start=27,
        ):
            ar31_questions.append({**q, "number": i, "passage_order": 3})

        ar31 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v32",
            title="Academic Reading — Reed-fens, jammed sheaves & sixteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Reed-fens", "body": AC_P92},
                {"order": 2, "title": "Passage 2 — Jammed sheaves after one thaw", "body": AC_P93},
                {"order": 3, "title": "Passage 3 — Sixteen-day reed-fen inspections", "body": AC_P94},
            ],
            questions=ar31_questions,
        )

        gt31_questions = []
        for i, q in enumerate(
            [
                _features("Join the Tuesday 3:20 cut on this kit.", "A", ["A RF-9 volunteer notice", "B Jammed-sheaf notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The fen is ______.", "North Fen", ["north fen"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead cutter", "Bodil", ["bodil"], 1),
                _features("North Fen must stay clear.", "B", ["A RF-9 volunteer notice", "B Jammed-sheaf notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare reed knives are not kept in:",
                    ["A The locker behind Hatch 7", "B The cafe", "C Hatch 7", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the sheaf.", "False"),
                _comp("Collect a log from ______.", "Hatch 7", ["hatch 7"]),
                _features("A fallback cut should be offered within 24 hours.", "C", ["A RF-9 volunteer notice", "B Jammed-sheaf notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir reed as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "15:25", ["3:25", "15.25"], 1),
                _tfng("Spare reed knives are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt31_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the soak.", "No"),
                _comp("Log a jammed sheaf on ______.", "Hatch 7", ["hatch 7"]),
                _tfng("A cafe waiting-list rule applies to fen weeks.", "False"),
                _comp("A fallback cut is booked on kit ______.", "RF-9", ["RF9"]),
                _ynng("A volunteer should be sent to the souvenir reed if RF-9 is free.", "No"),
                _short("Spare reed knives are stored behind", "Hatch 7", ["hatch 7"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, fen, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit RF-9 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback cut within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a cutter is waiting at 15:20, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is RF-9, not souvenir reed.", "Yes"),
            ],
            start=14,
        ):
            gt31_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents reed-fens as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "16", ["sixteen", "16 days"]),
                _tfng("A russet wreath is presented as a kept fen.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit RF-9",
                        "B Souvenir reed",
                        "C A reed knife",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size fens were reviewed?", "18", ["eighteen"], 1),
                _mcq(
                    "The useful fen includes:",
                    ["A A russet postcard only", "B Kit RF-9, a 3:20 cut, a reed knife, Cut 6, and a 16-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the fen budget first still keep Hatch 7 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a cutter without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit RF-9.", "False"),
                _ynng("The writer wants a reed knife and a count of kept mass, not only a russet wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 3:20 cut.", "Yes"),
                _comp("Cutters arrive at ______.", "3:20", ["03:20", "3.20"]),
            ],
            start=27,
        ):
            gt31_questions.append({**q, "number": i, "passage_order": 3})

        gt31 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v32",
            title="GT Reading — Reed-fen notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S123}\n\n{GT_S124}\n\n{GT_S125}",
                },
                {"order": 2, "title": "Section 2 — Fen-week handbook", "body": GT_S125},
                {"order": 3, "title": "Section 3 — Reed-fens as a heritage brand", "body": GT_S126},
            ],
            questions=gt31_questions,
        )

        clamp_headings = [
            "i How a later season still keeps 6.2 tonnes",
            "ii A wattle slows the wash, not a cafe mill",
            "iii A leftover clamp mistaken for theatre",
            "iv Why South Clamp still needs 8:10",
            "v Why every quay should keep a wattle",
            "vi How open heritage hides a jammed bay",
            "vii Why winter alone fills every clamp",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar32_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", clamp_headings),
                _headings("Paragraph B", "ii", clamp_headings),
                _headings("Paragraph C", "iv", clamp_headings),
                _headings("Paragraph D", "vi", clamp_headings),
                _headings("Paragraph E", "viii", clamp_headings),
                _headings("Paragraph F", "i", clamp_headings),
                _ynng("The writer presents brick-clamps as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "6.2", ["6.2 tonnes"]),
                _tfng("A cafe mill loop is presented as a setting bar.", "False"),
                _ynng("Setters who arrive for the Sunday lantern show find a jammed bay.", "Yes"),
                _comp("Setters who arrive for a useful fire use form ______.", "BC-4", ["form BC-4", "BC4"]),
                _tfng("A tourism map wreath is presented as a kept clamp.", "False"),
                _ynng("The writer wants every quay to keep a wattle.", "No"),
            ],
            start=1,
        ):
            ar32_questions.append({**q, "number": i, "passage_order": 1})
        clamp_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed bays are mainly weather", "A", clamp_info),
                _matching_info("A trial of 19 clamps and the first useful form", "B", clamp_info),
                _matching_info("Why a ten o’clock lantern count misses the Thursday fire", "C", clamp_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a bay jammed", "D", clamp_info),
                _matching_info("The writer’s useful object and a 17-day check", "E", clamp_info),
                _matching_info("Umber tourism maps that still leave the bricks unkept", "E", clamp_info),
                _ynng("Jammed bays are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "BC-4", ["BC4", "form BC-4"]),
                _tfng("Weekend lantern counts at ten find the Thursday 8:10 fire.", "False"),
                _ynng("A locked first-aid box is a reason to leave a bay jammed.", "No"),
                _short("A useful inspection lasts how many days", "17", ["seventeen", "17 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 8:10", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir brick packs a wattle.", "No"),
            ],
            start=14,
        ):
            ar32_questions.append({**q, "number": i, "passage_order": 2})
        clamp_endings = [
            "A become an umber ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 8:10 fire",
            "D are the only reason clamps fail",
            "E watch souvenir brick replace Hatch 4",
            "F want every voucher cancelled",
            "G is the difference between a setting bar on the wattle and a postcard",
            "H inspect their own setting bars",
        ]
        for i, q in enumerate(
            [
                _endings("A clamp that is not checked through the third week will", "A", clamp_endings),
                _endings("Yards with a named officer, form BC-4, and a Thursday fire", "B", clamp_endings),
                _endings("Lantern counts at ten", "C", clamp_endings),
                _endings("Poorer harbours", "E", clamp_endings),
                _endings("For the writer, the survey", "G", clamp_endings),
                _endings("Richer harbours", "H", clamp_endings),
                _ynng("The writer presents seventeen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size clamps.", "19", ["nineteen"]),
                _tfng("A clamp left to a Sunday show had fewer jammed bays than form BC-4.", "False"),
                _ynng("Storms are presented as the only reason clamps fail.", "No"),
                _short("How many mid-size clamps were reviewed?", "19", ["nineteen"], 1),
                _ynng("A clamp without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "BC-4", ["form BC-4", "BC4"]),
            ],
            start=27,
        ):
            ar32_questions.append({**q, "number": i, "passage_order": 3})

        ar32 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v33",
            title="Academic Reading — Brick-clamps, jammed bays & seventeen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Brick-clamps", "body": AC_P95},
                {"order": 2, "title": "Passage 2 — Jammed bays after one thaw", "body": AC_P96},
                {"order": 3, "title": "Passage 3 — Seventeen-day brick-clamp inspections", "body": AC_P97},
            ],
            questions=ar32_questions,
        )

        gt32_questions = []
        for i, q in enumerate(
            [
                _features("Join the Thursday 8:10 fire on this kit.", "A", ["A BC-4 volunteer notice", "B Jammed-bay notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The clamp is ______.", "South Clamp", ["south clamp"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead setter", "Yara", ["yara"], 1),
                _features("South Clamp must stay clear.", "B", ["A BC-4 volunteer notice", "B Jammed-bay notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare setting bars are not kept in:",
                    ["A The locker behind Hatch 4", "B The cafe", "C Hatch 4", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the bay.", "False"),
                _comp("Collect a log from ______.", "Hatch 4", ["hatch 4"]),
                _features("A fallback fire should be offered within 24 hours.", "C", ["A BC-4 volunteer notice", "B Jammed-bay notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir brick as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "16:40", ["4:40", "16.40"], 1),
                _tfng("Spare setting bars are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt32_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the wattle.", "No"),
                _comp("Log a jammed bay on ______.", "Hatch 4", ["hatch 4"]),
                _tfng("A cafe waiting-list rule applies to clamp weeks.", "False"),
                _comp("A fallback fire is booked on kit ______.", "BC-4", ["BC4"]),
                _ynng("A volunteer should be sent to the souvenir brick if BC-4 is free.", "No"),
                _short("Spare setting bars are stored behind", "Hatch 4", ["hatch 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, clamp, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit BC-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback fire within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a setter is waiting at 16:35, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is BC-4, not souvenir brick.", "Yes"),
            ],
            start=14,
        ):
            gt32_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents brick-clamps as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "17", ["seventeen", "17 days"]),
                _tfng("An umber wreath is presented as a kept clamp.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit BC-4",
                        "B Souvenir brick",
                        "C A setting bar",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size clamps were reviewed?", "19", ["nineteen"], 1),
                _mcq(
                    "The useful clamp includes:",
                    ["A An umber postcard only", "B Kit BC-4, an 8:10 fire, a setting bar, Bay 3, and a 17-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the clamp budget first still keep Hatch 4 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a setter without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit BC-4.", "False"),
                _ynng("The writer wants a setting bar and a count of kept mass, not only an umber wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 8:10 fire.", "Yes"),
                _comp("Setters arrive at ______.", "8:10", ["08:10", "8.10"]),
            ],
            start=27,
        ):
            gt32_questions.append({**q, "number": i, "passage_order": 3})

        gt32 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v33",
            title="GT Reading — Brick-clamp notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S127}\n\n{GT_S128}\n\n{GT_S129}",
                },
                {"order": 2, "title": "Section 2 — Clamp-week handbook", "body": GT_S129},
                {"order": 3, "title": "Section 3 — Brick-clamps as a heritage brand", "body": GT_S130},
            ],
            questions=gt32_questions,
        )

        peat_headings = [
            "i How a later season still keeps 7.4 tonnes",
            "ii A dry slows the wash, not a cafe mill",
            "iii A leftover bog mistaken for theatre",
            "iv Why West Bog still needs 10:45",
            "v Why every quay should keep a dry",
            "vi How open heritage hides a jammed bank",
            "vii Why winter alone fills every bog",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar33_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", peat_headings),
                _headings("Paragraph B", "ii", peat_headings),
                _headings("Paragraph C", "iv", peat_headings),
                _headings("Paragraph D", "vi", peat_headings),
                _headings("Paragraph E", "viii", peat_headings),
                _headings("Paragraph F", "i", peat_headings),
                _ynng("The writer presents peat-bogs as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "7.4", ["7.4 tonnes"]),
                _tfng("A cafe mill loop is presented as a peat iron.", "False"),
                _ynng("Cutters who arrive for the Sunday lantern show find a jammed bank.", "Yes"),
                _comp("Cutters who arrive for a useful cut use form ______.", "PB-5", ["form PB-5", "PB5"]),
                _tfng("A tourism map wreath is presented as a kept bog.", "False"),
                _ynng("The writer wants every quay to keep a dry.", "No"),
            ],
            start=1,
        ):
            ar33_questions.append({**q, "number": i, "passage_order": 1})
        peat_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed banks are mainly weather", "A", peat_info),
                _matching_info("A trial of 21 bogs and the first useful form", "B", peat_info),
                _matching_info("Why a ten o’clock lantern count misses the Monday cut", "C", peat_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a bank jammed", "D", peat_info),
                _matching_info("The writer’s useful object and a 19-day check", "E", peat_info),
                _matching_info("Tawny tourism maps that still leave the peat unkept", "E", peat_info),
                _ynng("Jammed banks are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "PB-5", ["PB5", "form PB-5"]),
                _tfng("Weekend lantern counts at ten find the Monday 10:45 cut.", "False"),
                _ynng("A locked first-aid box is a reason to leave a bank jammed.", "No"),
                _short("A useful inspection lasts how many days", "19", ["nineteen", "19 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 10:45", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir peat packs a dry.", "No"),
            ],
            start=14,
        ):
            ar33_questions.append({**q, "number": i, "passage_order": 2})
        peat_endings = [
            "A become a tawny ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 10:45 cut",
            "D are the only reason bogs fail",
            "E watch souvenir peat replace Hatch 9",
            "F want every voucher cancelled",
            "G is the difference between a peat iron on the dry and a postcard",
            "H inspect their own peat irons",
        ]
        for i, q in enumerate(
            [
                _endings("A bog that is not checked through the third week will", "A", peat_endings),
                _endings("Yards with a named officer, form PB-5, and a Monday cut", "B", peat_endings),
                _endings("Lantern counts at ten", "C", peat_endings),
                _endings("Poorer harbours", "E", peat_endings),
                _endings("For the writer, the survey", "G", peat_endings),
                _endings("Richer harbours", "H", peat_endings),
                _ynng("The writer presents nineteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size bogs.", "21", ["twenty-one"]),
                _tfng("A bog left to a Sunday show had fewer jammed banks than form PB-5.", "False"),
                _ynng("Storms are presented as the only reason bogs fail.", "No"),
                _short("How many mid-size bogs were reviewed?", "21", ["twenty-one"], 1),
                _ynng("A bog without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "PB-5", ["form PB-5", "PB5"]),
            ],
            start=27,
        ):
            ar33_questions.append({**q, "number": i, "passage_order": 3})

        ar33 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v34",
            title="Academic Reading — Peat-bogs, jammed banks & nineteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Peat-bogs", "body": AC_P98},
                {"order": 2, "title": "Passage 2 — Jammed banks after one thaw", "body": AC_P99},
                {"order": 3, "title": "Passage 3 — Nineteen-day peat-bog inspections", "body": AC_P100},
            ],
            questions=ar33_questions,
        )

        gt33_questions = []
        for i, q in enumerate(
            [
                _features("Join the Monday 10:45 cut on this kit.", "A", ["A PB-5 volunteer notice", "B Jammed-bank notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The bog is ______.", "West Bog", ["west bog"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead cutter", "Eilidh", ["eilidh"], 1),
                _features("West Bog must stay clear.", "B", ["A PB-5 volunteer notice", "B Jammed-bank notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare peat irons are not kept in:",
                    ["A The locker behind Hatch 9", "B The cafe", "C Hatch 9", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the bank.", "False"),
                _comp("Collect a log from ______.", "Hatch 9", ["hatch 9"]),
                _features("A fallback cut should be offered within 24 hours.", "C", ["A PB-5 volunteer notice", "B Jammed-bank notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir peat as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "17:10", ["5:10", "17.10"], 1),
                _tfng("Spare peat irons are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt33_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the dry.", "No"),
                _comp("Log a jammed bank on ______.", "Hatch 9", ["hatch 9"]),
                _tfng("A cafe waiting-list rule applies to bog weeks.", "False"),
                _comp("A fallback cut is booked on kit ______.", "PB-5", ["PB5"]),
                _ynng("A volunteer should be sent to the souvenir peat if PB-5 is free.", "No"),
                _short("Spare peat irons are stored behind", "Hatch 9", ["hatch 9"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, bog, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit PB-5 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback cut within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a cutter is waiting at 17:05, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is PB-5, not souvenir peat.", "Yes"),
            ],
            start=14,
        ):
            gt33_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents peat-bogs as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "19", ["nineteen", "19 days"]),
                _tfng("A tawny wreath is presented as a kept bog.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit PB-5",
                        "B Souvenir peat",
                        "C A peat iron",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size bogs were reviewed?", "21", ["twenty-one"], 1),
                _mcq(
                    "The useful bog includes:",
                    ["A A tawny postcard only", "B Kit PB-5, a 10:45 cut, a peat iron, Bank 2, and a 19-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the bog budget first still keep Hatch 9 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a cutter without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit PB-5.", "False"),
                _ynng("The writer wants a peat iron and a count of kept mass, not only a tawny wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 10:45 cut.", "Yes"),
                _comp("Cutters arrive at ______.", "10:45", ["10.45"]),
            ],
            start=27,
        ):
            gt33_questions.append({**q, "number": i, "passage_order": 3})

        gt33 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v34",
            title="GT Reading — Peat-bog notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S131}\n\n{GT_S132}\n\n{GT_S133}",
                },
                {"order": 2, "title": "Section 2 — Bog-week handbook", "body": GT_S133},
                {"order": 3, "title": "Section 3 — Peat-bogs as a heritage brand", "body": GT_S134},
            ],
            questions=gt33_questions,
        )

        charcoal_headings = [
            "i How a later season still keeps 8.6 tonnes",
            "ii A turf cover slows the wash, not a cafe mill",
            "iii A leftover hearth mistaken for theatre",
            "iv Why East Hearth still needs 11:30",
            "v Why every quay should keep a turf cover",
            "vi How open heritage hides a jammed ring",
            "vii Why winter alone fills every hearth",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar34_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", charcoal_headings),
                _headings("Paragraph B", "ii", charcoal_headings),
                _headings("Paragraph C", "iv", charcoal_headings),
                _headings("Paragraph D", "vi", charcoal_headings),
                _headings("Paragraph E", "viii", charcoal_headings),
                _headings("Paragraph F", "i", charcoal_headings),
                _ynng("The writer presents charcoal-hearths as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "8.6", ["8.6 tonnes"]),
                _tfng("A cafe mill loop is presented as a charcoal rake.", "False"),
                _ynng("Colliers who arrive for the Sunday lantern show find a jammed ring.", "Yes"),
                _comp("Colliers who arrive for a useful fire use form ______.", "CH-8", ["form CH-8", "CH8"]),
                _tfng("A tourism map wreath is presented as a kept hearth.", "False"),
                _ynng("The writer wants every quay to keep a turf cover.", "No"),
            ],
            start=1,
        ):
            ar34_questions.append({**q, "number": i, "passage_order": 1})
        charcoal_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed rings are mainly weather", "A", charcoal_info),
                _matching_info("A trial of 22 hearths and the first useful form", "B", charcoal_info),
                _matching_info("Why a ten o’clock lantern count misses the Saturday fire", "C", charcoal_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a ring jammed", "D", charcoal_info),
                _matching_info("The writer’s useful object and a 21-day check", "E", charcoal_info),
                _matching_info("Slate tourism maps that still leave the charcoal unkept", "E", charcoal_info),
                _ynng("Jammed rings are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "CH-8", ["CH8", "form CH-8"]),
                _tfng("Weekend lantern counts at ten find the Saturday 11:30 fire.", "False"),
                _ynng("A locked first-aid box is a reason to leave a ring jammed.", "No"),
                _short("A useful inspection lasts how many days", "21", ["twenty-one", "21 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 11:30", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir charcoal packs a cover.", "No"),
            ],
            start=14,
        ):
            ar34_questions.append({**q, "number": i, "passage_order": 2})
        charcoal_endings = [
            "A become a slate ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 11:30 fire",
            "D are the only reason hearths fail",
            "E watch souvenir charcoal replace Hatch 1",
            "F want every voucher cancelled",
            "G is the difference between a charcoal rake on the cover and a postcard",
            "H inspect their own charcoal rakes",
        ]
        for i, q in enumerate(
            [
                _endings("A hearth that is not checked through the third week will", "A", charcoal_endings),
                _endings("Yards with a named officer, form CH-8, and a Saturday fire", "B", charcoal_endings),
                _endings("Lantern counts at ten", "C", charcoal_endings),
                _endings("Poorer harbours", "E", charcoal_endings),
                _endings("For the writer, the survey", "G", charcoal_endings),
                _endings("Richer harbours", "H", charcoal_endings),
                _ynng("The writer presents twenty-one-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size hearths.", "22", ["twenty-two"]),
                _tfng("A hearth left to a Sunday show had fewer jammed rings than form CH-8.", "False"),
                _ynng("Storms are presented as the only reason hearths fail.", "No"),
                _short("How many mid-size hearths were reviewed?", "22", ["twenty-two"], 1),
                _ynng("A hearth without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "CH-8", ["form CH-8", "CH8"]),
            ],
            start=27,
        ):
            ar34_questions.append({**q, "number": i, "passage_order": 3})

        ar34 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v35",
            title="Academic Reading — Charcoal-hearths, jammed rings & twenty-one-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Charcoal-hearths", "body": AC_P101},
                {"order": 2, "title": "Passage 2 — Jammed rings after one thaw", "body": AC_P102},
                {"order": 3, "title": "Passage 3 — Twenty-one-day charcoal-hearth inspections", "body": AC_P103},
            ],
            questions=ar34_questions,
        )

        gt34_questions = []
        for i, q in enumerate(
            [
                _features("Join the Saturday 11:30 fire on this kit.", "A", ["A CH-8 volunteer notice", "B Jammed-ring notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The hearth is ______.", "East Hearth", ["east hearth"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead collier", "Tove", ["tove"], 1),
                _features("East Hearth must stay clear.", "B", ["A CH-8 volunteer notice", "B Jammed-ring notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare charcoal rakes are not kept in:",
                    ["A The locker behind Hatch 1", "B The cafe", "C Hatch 1", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the ring.", "False"),
                _comp("Collect a log from ______.", "Hatch 1", ["hatch 1"]),
                _features("A fallback fire should be offered within 24 hours.", "C", ["A CH-8 volunteer notice", "B Jammed-ring notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir charcoal as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "18:20", ["6:20", "18.20"], 1),
                _tfng("Spare charcoal rakes are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt34_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the cover.", "No"),
                _comp("Log a jammed ring on ______.", "Hatch 1", ["hatch 1"]),
                _tfng("A cafe waiting-list rule applies to hearth weeks.", "False"),
                _comp("A fallback fire is booked on kit ______.", "CH-8", ["CH8"]),
                _ynng("A volunteer should be sent to the souvenir charcoal if CH-8 is free.", "No"),
                _short("Spare charcoal rakes are stored behind", "Hatch 1", ["hatch 1"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, hearth, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit CH-8 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback fire within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a collier is waiting at 18:15, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is CH-8, not souvenir charcoal.", "Yes"),
            ],
            start=14,
        ):
            gt34_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents charcoal-hearths as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "21", ["twenty-one", "21 days"]),
                _tfng("A slate wreath is presented as a kept hearth.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit CH-8",
                        "B Souvenir charcoal",
                        "C A charcoal rake",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size hearths were reviewed?", "22", ["twenty-two"], 1),
                _mcq(
                    "The useful hearth includes:",
                    ["A A slate postcard only", "B Kit CH-8, an 11:30 fire, a charcoal rake, Ring 5, and a 21-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the hearth budget first still keep Hatch 1 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a collier without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit CH-8.", "False"),
                _ynng("The writer wants a charcoal rake and a count of kept mass, not only a slate wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 11:30 fire.", "Yes"),
                _comp("Colliers arrive at ______.", "11:30", ["11.30"]),
            ],
            start=27,
        ):
            gt34_questions.append({**q, "number": i, "passage_order": 3})

        gt34 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v35",
            title="GT Reading — Charcoal-hearth notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S135}\n\n{GT_S136}\n\n{GT_S137}",
                },
                {"order": 2, "title": "Section 2 — Hearth-week handbook", "body": GT_S137},
                {"order": 3, "title": "Section 3 — Charcoal-hearths as a heritage brand", "body": GT_S138},
            ],
            questions=gt34_questions,
        )

        pilchard_headings = [
            "i How a later season still keeps 9.2 tonnes",
            "ii A salt layer slows the wash, not a cafe mill",
            "iii A leftover palace mistaken for theatre",
            "iv Why South Palace still needs 8:55",
            "v Why every quay should keep a salt layer",
            "vi How open heritage hides a jammed bulkhead",
            "vii Why winter alone fills every palace",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar35_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", pilchard_headings),
                _headings("Paragraph B", "ii", pilchard_headings),
                _headings("Paragraph C", "iv", pilchard_headings),
                _headings("Paragraph D", "vi", pilchard_headings),
                _headings("Paragraph E", "viii", pilchard_headings),
                _headings("Paragraph F", "i", pilchard_headings),
                _ynng("The writer presents pilchard-palaces as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "9.2", ["9.2 tonnes"]),
                _tfng("A cafe mill loop is presented as a pilchard press.", "False"),
                _ynng("Curers who arrive for the Sunday lantern show find a jammed bulkhead.", "Yes"),
                _comp("Curers who arrive for a useful press use form ______.", "PP-9", ["form PP-9", "PP9"]),
                _tfng("A tourism map wreath is presented as a kept palace.", "False"),
                _ynng("The writer wants every quay to keep a salt layer.", "No"),
            ],
            start=1,
        ):
            ar35_questions.append({**q, "number": i, "passage_order": 1})
        pilchard_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed bulkheads are mainly weather", "A", pilchard_info),
                _matching_info("A trial of 24 palaces and the first useful form", "B", pilchard_info),
                _matching_info("Why a ten o’clock lantern count misses the Tuesday press", "C", pilchard_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a bulkhead jammed", "D", pilchard_info),
                _matching_info("The writer’s useful object and an 18-day check", "E", pilchard_info),
                _matching_info("Crimson tourism maps that still leave the pilchard unkept", "E", pilchard_info),
                _ynng("Jammed bulkheads are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "PP-9", ["PP9", "form PP-9"]),
                _tfng("Weekend lantern counts at ten find the Tuesday 8:55 press.", "False"),
                _ynng("A locked first-aid box is a reason to leave a bulkhead jammed.", "No"),
                _short("A useful inspection lasts how many days", "18", ["eighteen", "18 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 8:55", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir pilchard packs a salt.", "No"),
            ],
            start=14,
        ):
            ar35_questions.append({**q, "number": i, "passage_order": 2})
        pilchard_endings = [
            "A become a crimson ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 8:55 press",
            "D are the only reason palaces fail",
            "E watch souvenir pilchard replace Bulkhead 8",
            "F want every voucher cancelled",
            "G is the difference between a pilchard press on the salt and a postcard",
            "H inspect their own pilchard presses",
        ]
        for i, q in enumerate(
            [
                _endings("A palace that is not checked through the third week will", "A", pilchard_endings),
                _endings("Yards with a named officer, form PP-9, and a Tuesday press", "B", pilchard_endings),
                _endings("Lantern counts at ten", "C", pilchard_endings),
                _endings("Poorer harbours", "E", pilchard_endings),
                _endings("For the writer, the survey", "G", pilchard_endings),
                _endings("Richer harbours", "H", pilchard_endings),
                _ynng("The writer presents eighteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size palaces.", "24", ["twenty-four"]),
                _tfng("A palace left to a Sunday show had fewer jammed bulkheads than form PP-9.", "False"),
                _ynng("Storms are presented as the only reason palaces fail.", "No"),
                _short("How many mid-size palaces were reviewed?", "24", ["twenty-four"], 1),
                _ynng("A palace without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "PP-9", ["form PP-9", "PP9"]),
            ],
            start=27,
        ):
            ar35_questions.append({**q, "number": i, "passage_order": 3})

        ar35 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v36",
            title="Academic Reading — Pilchard-palaces, jammed bulkheads & eighteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Pilchard-palaces", "body": AC_P104},
                {"order": 2, "title": "Passage 2 — Jammed bulkheads after one thaw", "body": AC_P105},
                {"order": 3, "title": "Passage 3 — Eighteen-day pilchard-palace inspections", "body": AC_P106},
            ],
            questions=ar35_questions,
        )

        gt35_questions = []
        for i, q in enumerate(
            [
                _features("Join the Tuesday 8:55 press on this kit.", "A", ["A PP-9 volunteer notice", "B Jammed-bulkhead notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The palace is ______.", "South Palace", ["south palace"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead curer", "Nerys", ["nerys"], 1),
                _features("South Palace must stay clear.", "B", ["A PP-9 volunteer notice", "B Jammed-bulkhead notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare pilchard presses are not kept in:",
                    ["A The locker behind Bulkhead 8", "B The cafe", "C Bulkhead 8", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the bulkhead.", "False"),
                _comp("Collect a log from ______.", "Bulkhead 8", ["bulkhead 8"]),
                _features("A fallback press should be offered within 24 hours.", "C", ["A PP-9 volunteer notice", "B Jammed-bulkhead notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir pilchard as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "19:10", ["7:10", "19.10"], 1),
                _tfng("Spare pilchard presses are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt35_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the salt.", "No"),
                _comp("Log a jammed bulkhead on ______.", "Bulkhead 8", ["bulkhead 8"]),
                _tfng("A cafe waiting-list rule applies to palace weeks.", "False"),
                _comp("A fallback press is booked on kit ______.", "PP-9", ["PP9"]),
                _ynng("A volunteer should be sent to the souvenir pilchard if PP-9 is free.", "No"),
                _short("Spare pilchard presses are stored behind", "Bulkhead 8", ["bulkhead 8"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, palace, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit PP-9 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback press within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a curer is waiting at 19:05, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is PP-9, not souvenir pilchard.", "Yes"),
            ],
            start=14,
        ):
            gt35_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents pilchard-palaces as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "18", ["eighteen", "18 days"]),
                _tfng("A crimson wreath is presented as a kept palace.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit PP-9",
                        "B Souvenir pilchard",
                        "C A pilchard press",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size palaces were reviewed?", "24", ["twenty-four"], 1),
                _mcq(
                    "The useful palace includes:",
                    ["A A crimson postcard only", "B Kit PP-9, an 8:55 press, a pilchard press, Cell 7, and an 18-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the palace budget first still keep Bulkhead 8 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a curer without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit PP-9.", "False"),
                _ynng("The writer wants a pilchard press and a count of kept mass, not only a crimson wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 8:55 press.", "Yes"),
                _comp("Curers arrive at ______.", "8:55", ["8.55"]),
            ],
            start=27,
        ):
            gt35_questions.append({**q, "number": i, "passage_order": 3})

        gt35 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v36",
            title="GT Reading — Pilchard-palace notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S139}\n\n{GT_S140}\n\n{GT_S141}",
                },
                {"order": 2, "title": "Section 2 — Palace-week handbook", "body": GT_S141},
                {"order": 3, "title": "Section 3 — Pilchard-palaces as a heritage brand", "body": GT_S142},
            ],
            questions=gt35_questions,
        )

        slate_headings = [
            "i How a later season still keeps 11.8 tonnes",
            "ii A dressing bench slows the wash, not a cafe mill",
            "iii A leftover quarry mistaken for theatre",
            "iv Why North Gallery still needs 2:40",
            "v Why every quay should keep a dressing bench",
            "vi How open heritage hides a jammed adit",
            "vii Why winter alone fills every gallery",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar36_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", slate_headings),
                _headings("Paragraph B", "ii", slate_headings),
                _headings("Paragraph C", "iv", slate_headings),
                _headings("Paragraph D", "vi", slate_headings),
                _headings("Paragraph E", "viii", slate_headings),
                _headings("Paragraph F", "i", slate_headings),
                _ynng("The writer presents slate-quarries as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "11.8", ["11.8 tonnes"]),
                _tfng("A cafe mill loop is presented as a slate chisel.", "False"),
                _ynng("Splitters who arrive for the Sunday lantern show find a jammed adit.", "Yes"),
                _comp("Splitters who arrive for a useful split use form ______.", "SQ-3", ["form SQ-3", "SQ3"]),
                _tfng("A tourism map wreath is presented as a kept quarry.", "False"),
                _ynng("The writer wants every quay to keep a dressing bench.", "No"),
            ],
            start=1,
        ):
            ar36_questions.append({**q, "number": i, "passage_order": 1})
        slate_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed adits are mainly weather", "A", slate_info),
                _matching_info("A trial of 26 galleries and the first useful form", "B", slate_info),
                _matching_info("Why a ten o’clock lantern count misses the Friday split", "C", slate_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave an adit jammed", "D", slate_info),
                _matching_info("The writer’s useful object and a 23-day check", "E", slate_info),
                _matching_info("Pewter tourism maps that still leave the slate unkept", "E", slate_info),
                _ynng("Jammed adits are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "SQ-3", ["SQ3", "form SQ-3"]),
                _tfng("Weekend lantern counts at ten find the Friday 2:40 split.", "False"),
                _ynng("A locked first-aid box is a reason to leave an adit jammed.", "No"),
                _short("A useful inspection lasts how many days", "23", ["twenty-three", "23 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 2:40", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir slate packs a bench.", "No"),
            ],
            start=14,
        ):
            ar36_questions.append({**q, "number": i, "passage_order": 2})
        slate_endings = [
            "A become a pewter ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 2:40 split",
            "D are the only reason quarries fail",
            "E watch souvenir slate replace Adit 4",
            "F want every voucher cancelled",
            "G is the difference between a slate chisel on the bench and a postcard",
            "H inspect their own slate chisels",
        ]
        for i, q in enumerate(
            [
                _endings("A quarry that is not checked through the third week will", "A", slate_endings),
                _endings("Yards with a named officer, form SQ-3, and a Friday split", "B", slate_endings),
                _endings("Lantern counts at ten", "C", slate_endings),
                _endings("Poorer harbours", "E", slate_endings),
                _endings("For the writer, the survey", "G", slate_endings),
                _endings("Richer harbours", "H", slate_endings),
                _ynng("The writer presents twenty-three-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size galleries.", "26", ["twenty-six"]),
                _tfng("A quarry left to a Sunday show had fewer jammed adits than form SQ-3.", "False"),
                _ynng("Storms are presented as the only reason quarries fail.", "No"),
                _short("How many mid-size galleries were reviewed?", "26", ["twenty-six"], 1),
                _ynng("A quarry without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "SQ-3", ["form SQ-3", "SQ3"]),
            ],
            start=27,
        ):
            ar36_questions.append({**q, "number": i, "passage_order": 3})

        ar36 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v37",
            title="Academic Reading — Slate-quarries, jammed adits & twenty-three-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Slate-quarries", "body": AC_P107},
                {"order": 2, "title": "Passage 2 — Jammed adits after one thaw", "body": AC_P108},
                {"order": 3, "title": "Passage 3 — Twenty-three-day slate-quarry inspections", "body": AC_P109},
            ],
            questions=ar36_questions,
        )

        gt36_questions = []
        for i, q in enumerate(
            [
                _features("Join the Friday 2:40 split on this kit.", "A", ["A SQ-3 volunteer notice", "B Jammed-adit notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The gallery is ______.", "North Gallery", ["north gallery"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead splitter", "Iorwerth", ["iorwerth"], 1),
                _features("North Gallery must stay clear.", "B", ["A SQ-3 volunteer notice", "B Jammed-adit notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare slate chisels are not kept in:",
                    ["A The locker behind Adit 4", "B The cafe", "C Adit 4", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the adit.", "False"),
                _comp("Collect a log from ______.", "Adit 4", ["adit 4"]),
                _features("A fallback split should be offered within 24 hours.", "C", ["A SQ-3 volunteer notice", "B Jammed-adit notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir slate as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "17:40", ["5:40", "17.40"], 1),
                _tfng("Spare slate chisels are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt36_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the bench.", "No"),
                _comp("Log a jammed adit on ______.", "Adit 4", ["adit 4"]),
                _tfng("A cafe waiting-list rule applies to quarry weeks.", "False"),
                _comp("A fallback split is booked on kit ______.", "SQ-3", ["SQ3"]),
                _ynng("A volunteer should be sent to the souvenir slate if SQ-3 is free.", "No"),
                _short("Spare slate chisels are stored behind", "Adit 4", ["adit 4"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, quarry, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit SQ-3 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback split within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a splitter is waiting at 17:35, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is SQ-3, not souvenir slate.", "Yes"),
            ],
            start=14,
        ):
            gt36_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents slate-quarries as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "23", ["twenty-three", "23 days"]),
                _tfng("A pewter wreath is presented as a kept quarry.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit SQ-3",
                        "B Souvenir slate",
                        "C A slate chisel",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size galleries were reviewed?", "26", ["twenty-six"], 1),
                _mcq(
                    "The useful quarry includes:",
                    ["A A pewter postcard only", "B Kit SQ-3, a 2:40 split, a slate chisel, Face 6, and a 23-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the quarry budget first still keep Adit 4 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a splitter without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit SQ-3.", "False"),
                _ynng("The writer wants a slate chisel and a count of kept mass, not only a pewter wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 2:40 split.", "Yes"),
                _comp("Splitters arrive at ______.", "2:40", ["2.40"]),
            ],
            start=27,
        ):
            gt36_questions.append({**q, "number": i, "passage_order": 3})

        gt36 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v37",
            title="GT Reading — Slate-quarry notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S143}\n\n{GT_S144}\n\n{GT_S145}",
                },
                {"order": 2, "title": "Section 2 — Quarry-week handbook", "body": GT_S145},
                {"order": 3, "title": "Section 3 — Slate-quarries as a heritage brand", "body": GT_S146},
            ],
            questions=gt36_questions,
        )

        tin_headings = [
            "i How a later season still keeps 7.4 tonnes",
            "ii A buddle slows the wash, not a cafe mill",
            "iii A leftover stream mistaken for theatre",
            "iv Why East Leat still needs 6:15",
            "v Why every quay should keep a buddle",
            "vi How open heritage hides a jammed sluice",
            "vii Why winter alone fills every leat",
            "viii What the writer refuses to demand of every harbour",
        ]
        ar37_questions = []
        for i, q in enumerate(
            [
                _headings("Paragraph A", "iii", tin_headings),
                _headings("Paragraph B", "ii", tin_headings),
                _headings("Paragraph C", "iv", tin_headings),
                _headings("Paragraph D", "vi", tin_headings),
                _headings("Paragraph E", "viii", tin_headings),
                _headings("Paragraph F", "i", tin_headings),
                _ynng("The writer presents tin-streams as mainly leftover theatre.", "No"),
                _comp("A still night can keep about ______ tonnes.", "7.4", ["7.4 tonnes"]),
                _tfng("A cafe mill loop is presented as a tin shovel.", "False"),
                _ynng("Streamers who arrive for the Sunday lantern show find a jammed sluice.", "Yes"),
                _comp("Streamers who arrive for a useful stream use form ______.", "TS-4", ["form TS-4", "TS4"]),
                _tfng("A tourism map wreath is presented as a kept stream.", "False"),
                _ynng("The writer wants every quay to keep a buddle.", "No"),
            ],
            start=1,
        ):
            ar37_questions.append({**q, "number": i, "passage_order": 1})
        tin_info = ["A", "B", "C", "D", "E"]
        for i, q in enumerate(
            [
                _matching_info("A claim that jammed sluices are mainly weather", "A", tin_info),
                _matching_info("A trial of 28 leats and the first useful form", "B", tin_info),
                _matching_info("Why a ten o’clock lantern count misses the Wednesday stream", "C", tin_info),
                _matching_info("Why a locked first-aid lid is not a reason to leave a sluice jammed", "D", tin_info),
                _matching_info("The writer’s useful object and a 19-day check", "E", tin_info),
                _matching_info("Amber tourism maps that still leave the tin unkept", "E", tin_info),
                _ynng("Jammed sluices are presented as mainly weather.", "No"),
                _comp("The first useful object on the yard is form ______.", "TS-4", ["TS4", "form TS-4"]),
                _tfng("Weekend lantern counts at ten find the Wednesday 6:15 stream.", "False"),
                _ynng("A locked first-aid box is a reason to leave a sluice jammed.", "No"),
                _short("A useful inspection lasts how many days", "19", ["nineteen", "19 days"], 1),
                _mcq(
                    "Work logs were found after:",
                    ["A Ten o’clock", "B 6:15", "C Dawn photographs", "D The Sunday show"],
                    "B",
                ),
                _ynng("A postcard of souvenir tin packs a buddle.", "No"),
            ],
            start=14,
        ):
            ar37_questions.append({**q, "number": i, "passage_order": 2})
        tin_endings = [
            "A become an amber ornament if they miss the third week",
            "B had more kept nights than a Sunday lantern show",
            "C miss the 6:15 stream",
            "D are the only reason leats fail",
            "E watch souvenir tin replace Sluice 2",
            "F want every voucher cancelled",
            "G is the difference between a tin shovel on the bench and a postcard",
            "H inspect their own tin shovels",
        ]
        for i, q in enumerate(
            [
                _endings("A leat that is not checked through the third week will", "A", tin_endings),
                _endings("Yards with a named officer, form TS-4, and a Wednesday stream", "B", tin_endings),
                _endings("Lantern counts at ten", "C", tin_endings),
                _endings("Poorer harbours", "E", tin_endings),
                _endings("For the writer, the survey", "G", tin_endings),
                _endings("Richer harbours", "H", tin_endings),
                _ynng("The writer presents nineteen-day inspections as mainly red tape to drop.", "No"),
                _comp("The review looked at ______ mid-size leats.", "28", ["twenty-eight"]),
                _tfng("A leat left to a Sunday show had fewer jammed sluices than form TS-4.", "False"),
                _ynng("Storms are presented as the only reason leats fail.", "No"),
                _short("How many mid-size leats were reviewed?", "28", ["twenty-eight"], 1),
                _ynng("A leat without a named officer can fail even if the visitor mural is new.", "Yes"),
                _tfng("The writer wants every voucher cancelled.", "False"),
                _comp("The useful form is ______.", "TS-4", ["form TS-4", "TS4"]),
            ],
            start=27,
        ):
            ar37_questions.append({**q, "number": i, "passage_order": 3})

        ar37 = await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-exam-pack-v38",
            title="Academic Reading — Tin-streams, jammed sluices & nineteen-day stores",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {"order": 1, "title": "Passage 1 — Tin-streams", "body": AC_P110},
                {"order": 2, "title": "Passage 2 — Jammed sluices after one thaw", "body": AC_P111},
                {"order": 3, "title": "Passage 3 — Nineteen-day tin-stream inspections", "body": AC_P112},
            ],
            questions=ar37_questions,
        )

        gt37_questions = []
        for i, q in enumerate(
            [
                _features("Join the Wednesday 6:15 stream on this kit.", "A", ["A TS-4 volunteer notice", "B Jammed-sluice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _comp("The leat is ______.", "East Leat", ["east leat"]),
                _tfng("A website scan after 20:00 is accepted.", "False"),
                _short("Lead streamer", "Gwenael", ["gwenael"], 1),
                _features("East Leat must stay clear.", "B", ["A TS-4 volunteer notice", "B Jammed-sluice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _mcq(
                    "Spare tin shovels are not kept in:",
                    ["A The locker behind Sluice 2", "B The cafe", "C Sluice 2", "D The compressor shed"],
                    "B",
                ),
                _tfng("Volunteers should film a video before they report the sluice.", "False"),
                _comp("Collect a log from ______.", "Sluice 2", ["sluice 2"]),
                _features("A fallback stream should be offered within 24 hours.", "C", ["A TS-4 volunteer notice", "B Jammed-sluice notice", "C Staff handbook"], ["matching_features", "section1"]),
                _ynng("The notices treat souvenir tin as a valid planting.", "No"),
                _short("Inspection of the first-aid box is at", "16:50", ["4:50", "16.50"], 1),
                _tfng("Spare tin shovels are in the cafe.", "False"),
                _mcq(
                    "Under-16s need:",
                    ["A A website scan", "B A parent signature", "C Form FH-7", "D A cargo pass"],
                    "B",
                ),
            ],
            start=1,
        ):
            gt37_questions.append({**q, "number": i, "passage_order": 1})
        for i, q in enumerate(
            [
                _ynng("Soft shoes are banned on the bench.", "No"),
                _comp("Log a jammed sluice on ______.", "Sluice 2", ["sluice 2"]),
                _tfng("A cafe waiting-list rule applies to stream weeks.", "False"),
                _comp("A fallback stream is booked on kit ______.", "TS-4", ["TS4"]),
                _ynng("A volunteer should be sent to the souvenir tin if TS-4 is free.", "No"),
                _short("Spare tin shovels are stored behind", "Sluice 2", ["sluice 2"], 2),
                _mcq(
                    "The incident book should record:",
                    ["A A medical guess", "B Time, leat, and mass count", "C The mural colour", "D A cafe order"],
                    "B",
                ),
                _tfng("A website scan after 20:00 replaces kit TS-4 in the handbook.", "False"),
                _ynng("A named badge is required.", "Yes"),
                _comp("Offer a fallback stream within ______ hours.", "24", ["twenty-four"]),
                _mcq(
                    "If a streamer is waiting at 16:45, write:",
                    ["A A diagnosis", "B The mass count", "C Nothing", "D The visitor survey"],
                    "B",
                ),
                _tfng("The handbook says every harbour should become a park.", "False"),
                _ynng("The useful kit is TS-4, not souvenir tin.", "Yes"),
            ],
            start=14,
        ):
            gt37_questions.append({**q, "number": i, "passage_order": 2})
        for i, q in enumerate(
            [
                _ynng("The writer presents tin-streams as mainly a heritage photograph.", "No"),
                _comp("A useful inspection lasts ______ days.", "19", ["nineteen", "19 days"]),
                _tfng("An amber wreath is presented as a kept stream.", "False"),
                _mcq_multi(
                    "Which TWO objects does the writer treat as useful?",
                    [
                        "A Kit TS-4",
                        "B Souvenir tin",
                        "C A tin shovel",
                        "D Postcard printers",
                        "E Leaflet printers only",
                    ],
                    ["A", "C"],
                    ["mcq_multi", "section3"],
                ),
                _ynng("A leaflet replaces a survey.", "No"),
                _short("How many mid-size leats were reviewed?", "28", ["twenty-eight"], 1),
                _mcq(
                    "The useful stream includes:",
                    ["A An amber postcard only", "B Kit TS-4, a 6:15 stream, a tin shovel, Sett 9, and a 19-day survey", "C A selfie", "D A Sunday photograph"],
                    "B",
                ),
                _tfng("Harbours that cancel the stream budget first still keep Sluice 2 useful.", "False"),
                _ynng("The writer wants every harbour to become a festival.", "No"),
                _comp("Mornings sold as “open heritage” still left a streamer without a ______.", "log", ["a log", "wet log"]),
                _tfng("A wreath leaflet is presented as better than kit TS-4.", "False"),
                _ynng("The writer wants a tin shovel and a count of kept mass, not only an amber wreath.", "Yes"),
                _ynng("Visitor counts at ten miss the 6:15 stream.", "Yes"),
                _comp("Streamers arrive at ______.", "6:15", ["6.15"]),
            ],
            start=27,
        ):
            gt37_questions.append({**q, "number": i, "passage_order": 3})

        gt37 = await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-exam-pack-v38",
            title="GT Reading — Tin-stream notices, week handbook & heritage brand",
            time_limit_sec=3600,
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Section 1 — Local notices",
                    "body": f"{GT_S147}\n\n{GT_S148}\n\n{GT_S149}",
                },
                {"order": 2, "title": "Section 2 — Stream-week handbook", "body": GT_S149},
                {"order": 3, "title": "Section 3 — Tin-streams as a heritage brand", "body": GT_S150},
            ],
            questions=gt37_questions,
        )

        locker_names = [
            "A Ada Okeke",
            "B Ken Malik",
            "C Nora Chen",
            "D Both Okeke and Chen",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-names-v1",
            title="Academic drill — Matching researchers",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Who should stamp a night locker", "body": AC_P31}],
            questions=[
                {**_features("A hospital supervisor should stamp the rota hours.", "A", locker_names, ["matching_features", "names"]), "number": 1, "passage_order": 1},
                {**_features("Only the depot can see whether locker 12B is free.", "B", locker_names, ["matching_features", "names"]), "number": 2, "passage_order": 1},
                {**_features("Both the hospital and the depot should stamp.", "C", locker_names, ["matching_features", "names"]), "number": 3, "passage_order": 1},
                {**_features("Phones should stay in the tray during the photo.", "A", locker_names, ["matching_features", "names"]), "number": 4, "passage_order": 1},
                {**_features("A pocket is safer if the tray is shared.", "B", locker_names, ["matching_features", "names"]), "number": 5, "passage_order": 1},
                {**_features("The useful rule is a published tray, not a souvenir padlock.", "C", locker_names, ["matching_features", "names"]), "number": 6, "passage_order": 1},
            ],
        )

        gt_notice_features = [
            "A Night Nursery notice",
            "B Last-mile lighting handbook",
            "C Harbour Breakfast Club notice",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-features-v1",
            title="GT drill — Matching notices",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[
                {
                    "order": 1,
                    "title": "Local notices",
                    "body": f"{GT_S27}\n\n{GT_S28}\n\n{GT_S29}",
                }
            ],
            questions=[
                {**_features("Book a child on form NN-3", "A", gt_notice_features), "number": 1, "passage_order": 1},
                {**_features("Call extension 309 if a stop kerb is dark", "B", gt_notice_features), "number": 2, "passage_order": 1},
                {**_features("Volunteers book on form BC-5", "C", gt_notice_features), "number": 3, "passage_order": 1},
                {**_features("A booked night costs £8 if paid by Friday", "A", gt_notice_features), "number": 4, "passage_order": 1},
                {**_features("A lamp should be fitted within 48 hours", "B", gt_notice_features), "number": 5, "passage_order": 1},
                {**_features("The sitting starts at 07:20", "C", gt_notice_features), "number": 6, "passage_order": 1},
                {**_features("Spare bulbs are behind Gate 4", "B", gt_notice_features), "number": 7, "passage_order": 1},
                {**_features("A website scan is not enough after 18:00", "A", gt_notice_features), "number": 8, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="general",
            slug="reading-gt-short-drill-v2",
            title="GT drill — forms & facts",
            time_limit_sec=600,
            kind="drill",
            passages=[{"order": 1, "title": "Leisure centre", "body": GT_S1}],
            questions=[
                {**_short("Yearly membership price?", "340", ["£340", "340 pounds"], 2), "number": 1, "passage_order": 1},
                {**_short("Coin deposit for lockers?", "1", ["£1", "1 pound"], 2), "number": 2, "passage_order": 1},
                {**_comp("Book induction at least ______ hours ahead.", "24", ["twenty-four"], ["completion"]), "number": 3, "passage_order": 1},
                {**_tfng("Under-16s can join without any adult signature.", "False"), "number": 4, "passage_order": 1},
            ],
        )

        listen = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-campus-v2",
            title="Listening — Campus & city (Sections 1–4)",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CAMPUS_AUDIO),
            questions=CAMPUS_QUESTIONS,
        )

        listen2 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-housing-v1",
            title="Listening — Housing & the compact city (Sections 1–4)",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(HOUSING_AUDIO),
            questions=HOUSING_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-numbers-v2",
            title="Listening drill — Numbers & spelling",
            time_limit_sec=600,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(NUMBERS_AUDIO),
            questions=NUMBERS_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-sports-v1",
            title="Listening drill — Sports club form",
            time_limit_sec=600,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(SPORTS_AUDIO),
            questions=SPORTS_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-garden-v1",
            title="Listening drill — Community garden map",
            time_limit_sec=600,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(GARDEN_AUDIO),
            questions=GARDEN_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-seminar-v1",
            title="Listening drill — Seminar field report",
            time_limit_sec=600,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SEMINAR_AUDIO),
            questions=SEMINAR_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-soils-v1",
            title="Listening drill — Urban soils lecture",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LECTURE_AUDIO),
            questions=LECTURE_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-sentence-v1",
            title="Listening drill — Sentence completion",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LECTURE_AUDIO),
            questions=[
                {**_comp("Compacted soil under pavements stores ______ water.", "less", ["less water"]), "number": 1, "audio_order": 1},
                {**_comp("Roadside soil often holds more ______ than park soil.", "metals", ["metal"]), "number": 2, "audio_order": 1},
                {**_comp("The survey looked at ______ street pits.", "80", ["eighty"]), "number": 3, "audio_order": 1},
                {**_comp("Available water was about ______ percent lower in compacted beds.", "40", ["forty"]), "number": 4, "audio_order": 1},
                {**_comp("The water gap disappeared where engineers specified a ______ soil mix.", "structural", ["structural soil"]), "number": 5, "audio_order": 1},
                {**_comp("A useful working volume is about ______ cubic metres.", "8", ["eight"]), "number": 6, "audio_order": 1},
                {**_comp("Many pits in the survey were under ______.", "two", ["2"]), "number": 7, "audio_order": 1},
                {**_comp("Next week the lecture looks at ______ salt.", "de-icing", ["deicing", "de icing"]), "number": 8, "audio_order": 1},
            ],
        )

        listen4 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-library-v1",
            title="Listening — Library, workshop map & digital lending",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIBRARY_AUDIO),
            questions=LIBRARY_QUESTIONS,
        )

        listen3 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clinic-v1",
            title="Listening — Clinic, museum map & tidal energy",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLINIC_AUDIO),
            questions=CLINIC_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pass-flow-v1",
            title="Listening drill — Night-bus pass flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PASS_AUDIO),
            questions=PASS_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ferry-table-v1",
            title="Listening drill — Harbour ferry table",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(FERRY_AUDIO),
            questions=FERRY_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-choose-two-v1",
            title="Listening drill — Choose TWO letters",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CHOOSE_TWO_AUDIO),
            questions=CHOOSE_TWO_QUESTIONS,
        )

        listen5 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-riverside-v1",
            title="Listening — Sports club, garden map & urban soils",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(RIVERSIDE_AUDIO),
            questions=RIVERSIDE_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-desk-v1",
            title="Listening drill — Harbour visitor desk",
            time_limit_sec=600,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(DESK_AUDIO),
            questions=DESK_QUESTIONS,
        )

        listen6 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-harbour-v1",
            title="Listening — Visitor desk, ferry table & night-bus pass",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(HARBOUR_AUDIO),
            questions=HARBOUR_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-match-v1",
            title="Listening drill — Who does what",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MATCH_AUDIO),
            questions=MATCH_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-quay-v1",
            title="Listening — Visitor desk, garden map & who does what",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(QUAY_AUDIO),
            questions=QUAY_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-museum-v1",
            title="Listening drill — Gallery ticket form",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(MUSEUM_AUDIO),
            questions=MUSEUM_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-wharf-v1",
            title="Listening drill — Fish-wharf map",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(WHARF_AUDIO),
            questions=WHARF_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-brief-v1",
            title="Listening drill — Storm-surge brief",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(BRIEF_AUDIO),
            questions=BRIEF_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tidal-v1",
            title="Listening drill — Storm-surge lecture",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(TIDAL_AUDIO),
            questions=TIDAL_QUESTIONS,
        )

        listen7 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pier-v1",
            title="Listening — Gallery, wharf map & surge lecture",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PIER_AUDIO),
            questions=PIER_QUESTIONS,
        )

        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kitchen-v1",
            title="Listening drill — Kitchen sitting form",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KITCHEN_AUDIO),
            questions=KITCHEN_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-nursery-v1",
            title="Listening drill — Night-nursery map",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(NURSERY_AUDIO),
            questions=NURSERY_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-club-v1",
            title="Listening drill — Breakfast-club briefing",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLUB_AUDIO),
            questions=CLUB_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lighting-v1",
            title="Listening drill — Last-mile lighting lecture",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIGHTING_AUDIO),
            questions=LIGHTING_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-diagram-v1",
            title="Listening drill — Surge-gate diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(GATE_AUDIO),
            questions=GATE_QUESTIONS,
        )
        listen8 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lane-v1",
            title="Listening — Kitchen form, nursery map, briefing & lighting lecture",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LANE_AUDIO),
            questions=LANE_QUESTIONS,
        )
        listen9 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dock-v1",
            title="Listening — Desk form, garden map, briefing & surge-gate diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(DOCK_AUDIO),
            questions=DOCK_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-summary-v1",
            title="Listening drill — Rain-garden summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(RAIN_AUDIO),
            questions=RAIN_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pit-v1",
            title="Listening drill — Rain-garden volunteer form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PIT_AUDIO),
            questions=PIT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pit-map-v1",
            title="Listening drill — East Kerb rain-garden map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PIT_MAP_AUDIO),
            questions=PIT_MAP_QUESTIONS,
        )
        listen10 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-basin-v1",
            title="Listening — Volunteer form, unique map, briefing & rain-garden summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(BASIN_AUDIO),
            questions=BASIN_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mist-v1",
            title="Listening drill — Mist-kiosk volunteer form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MIST_AUDIO),
            questions=MIST_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mist-map-v1",
            title="Listening drill — Civic Square mist-stop map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MIST_MAP_AUDIO),
            questions=MIST_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mist-sentence-v1",
            title="Listening drill — Mist-kiosk sentence completion",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(MIST_LECTURE_AUDIO),
            questions=MIST_LECTURE_QUESTIONS,
        )
        listen11 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiosk-v1",
            title="Listening — Mist form, unique map, briefing & sentence lecture",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KIOSK_AUDIO),
            questions=KIOSK_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-locker-flow-v1",
            title="Listening drill — Night-locker flow-chart",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(LOCK_AUDIO),
            questions=LOCK_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-bay-v1",
            title="Listening drill — Night-locker booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(BAY_AUDIO),
            questions=BAY_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-bay-map-v1",
            title="Listening drill — Night Depot yard map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(BAY_MAP_AUDIO),
            questions=BAY_MAP_QUESTIONS,
        )
        listen12 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-yard-v1",
            title="Listening — Locker form, unique map, briefing & flow-chart",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(YARD_AUDIO),
            questions=YARD_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-code-table-v1",
            title="Listening drill — Night-locker issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CODE_AUDIO),
            questions=CODE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fridge-notes-v1",
            title="Listening drill — Community-fridge notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FRIDGE_AUDIO),
            questions=FRIDGE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-porch-map-v1",
            title="Listening drill — East Porch fridge map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FRIDGE_MAP_AUDIO),
            questions=FRIDGE_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fridge-summary-v1",
            title="Listening drill — Community-fridge lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(FRIDGE_LECTURE_AUDIO),
            questions=FRIDGE_LECTURE_QUESTIONS,
        )
        listen13 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-porch-v1",
            title="Listening — Fridge notes, unique map, briefing & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PORCH_AUDIO),
            questions=PORCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loft-notes-v1",
            title="Listening drill — Repair-café notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOFT_S1_AUDIO),
            questions=LOFT_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loft-map-v1",
            title="Listening drill — West Loft repair-café map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOFT_MAP_AUDIO),
            questions=LOFT_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loft-summary-v1",
            title="Listening drill — Repair-café lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(LOFT_LECTURE_AUDIO),
            questions=LOFT_LECTURE_QUESTIONS,
        )
        listen14 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loft-v1",
            title="Listening — Repair-café notes, unique map, briefing & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOFT_AUDIO),
            questions=LOFT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-hub-notes-v1",
            title="Listening drill — Cargo-hub notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(HUB_S1_AUDIO),
            questions=HUB_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-hub-map-v1",
            title="Listening drill — North Yard cargo-hub map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(HUB_MAP_AUDIO),
            questions=HUB_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-hub-summary-v1",
            title="Listening drill — Cargo-hub lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(HUB_LECTURE_AUDIO),
            questions=HUB_LECTURE_QUESTIONS,
        )
        listen15 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-hub-v1",
            title="Listening — Cargo-hub notes, unique map, briefing & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(HUB_AUDIO),
            questions=HUB_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-wash-form-v1",
            title="Listening drill — Wash-house booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(WASH_S1_AUDIO),
            questions=WASH_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-wash-table-v1",
            title="Listening drill — Wash-house issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(WASH_S2_AUDIO),
            questions=WASH_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-wash-match-v1",
            title="Listening drill — Unique wash-house matching",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(WASH_S3_AUDIO),
            questions=WASH_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-wash-flow-v1",
            title="Listening drill — Wash-house cycle flow-chart",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(WASH_S4_AUDIO),
            questions=WASH_FLOW_QUESTIONS,
        )
        listen16 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stack-v1",
            title="Listening — Wash-house form, issue table, unique matching & cycle flow-chart",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(STACK_AUDIO),
            questions=STACK_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiln-notes-v1",
            title="Listening drill — Night-kiln notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KILN_S1_AUDIO),
            questions=KILN_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiln-table-v1",
            title="Listening drill — Night-kiln choose TWO and firing table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KILN_S2_AUDIO),
            questions=KILN_S2_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiln-sentence-v1",
            title="Listening drill — Night-kiln sentence completion",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KILN_S3_AUDIO),
            questions=KILN_S3_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiln-mcq-v1",
            title="Listening drill — Night-kiln lecture multiple choice",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(KILN_S4_AUDIO),
            questions=KILN_S4_QUESTIONS,
        )
        listen17 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-kiln-v1",
            title="Listening — Night-kiln notes, choose TWO & table, sentences & lecture MCQ",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(KILN_AUDIO),
            questions=KILN_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dome-form-v1",
            title="Listening drill — Night-observatory booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(DOME_S1_AUDIO),
            questions=DOME_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dome-map-v1",
            title="Listening drill — East Dome unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(DOME_S2_AUDIO),
            questions=DOME_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dome-brief-v1",
            title="Listening drill — Observatory who-does-what and choose TWO",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(DOME_S3_AUDIO),
            questions=DOME_BRIEF_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dome-summary-v1",
            title="Listening drill — Night-observatory lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(DOME_S4_AUDIO),
            questions=DOME_LECTURE_QUESTIONS,
        )
        listen18 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-dome-v1",
            title="Listening — Night-observatory form, unique map, briefing & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(DOME_AUDIO),
            questions=DOME_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stake-short-v1",
            title="Listening drill — Glacier-camp short answers",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(STAKE_S1_AUDIO),
            questions=STAKE_SHORT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stake-diagram-v1",
            title="Listening drill — Ablation-stake object diagram",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(STAKE_S2_AUDIO),
            questions=STAKE_DIAGRAM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stake-class-v1",
            title="Listening drill — Glacier-camp classification",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(STAKE_S3_AUDIO),
            questions=STAKE_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stake-sentence-v1",
            title="Listening drill — Ablation-stake lecture sentences",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(STAKE_S4_AUDIO),
            questions=STAKE_SENTENCE_QUESTIONS,
        )
        listen19 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-stake-v1",
            title="Listening — Glacier short answers, object diagram, classification & lecture sentences",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(STAKE_AUDIO),
            questions=STAKE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loom-table-v1",
            title="Listening drill — Hand-loom issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="easy",
            passages=[],
            audio=_audio_seed_items(LOOM_S1_AUDIO),
            questions=LOOM_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loom-flow-v1",
            title="Listening drill — Warp-to-cloth flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOOM_S2_AUDIO),
            questions=LOOM_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loom-match-v1",
            title="Listening drill — Mill places, each letter once",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOOM_S3_AUDIO),
            questions=LOOM_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loom-summary-v1",
            title="Listening drill — Hand-loom lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(LOOM_S4_AUDIO),
            questions=LOOM_SUMMARY_QUESTIONS,
        )
        listen20 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-loom-v1",
            title="Listening — Mill table, warp flow-chart, unique matching & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LOOM_AUDIO),
            questions=LOOM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-grass-notes-v1",
            title="Listening drill — Seagrass field notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(GRASS_S1_AUDIO),
            questions=GRASS_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-grass-map-v1",
            title="Listening drill — Bay 6 meadow map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(GRASS_S2_AUDIO),
            questions=GRASS_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-grass-match-v1",
            title="Listening drill — Who does what on the dive",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(GRASS_S3_AUDIO),
            questions=GRASS_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-grass-flow-v1",
            title="Listening drill — Seagrass planting flow-chart",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(GRASS_S4_AUDIO),
            questions=GRASS_FLOW_QUESTIONS,
        )
        listen21 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-grass-v1",
            title="Listening — Seagrass notes, unique map, speaker matching & planting flow-chart",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(GRASS_AUDIO),
            questions=GRASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fog-form-v1",
            title="Listening drill — Fog-watch booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FOG_S1_AUDIO),
            questions=FOG_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fog-map-v1",
            title="Listening drill — East Horn yard map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FOG_S2_AUDIO),
            questions=FOG_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fog-match-v1",
            title="Listening drill — Who does what on the fog-watch",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FOG_S3_AUDIO),
            questions=FOG_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fog-diagram-v1",
            title="Listening drill — Fog-horn diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(FOG_S4_AUDIO),
            questions=FOG_DIAGRAM_QUESTIONS,
        )
        listen22 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-fog-v1",
            title="Listening — Fog-watch form, unique map, unique matching & horn diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(FOG_AUDIO),
            questions=FOG_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ice-notes-v1",
            title="Listening drill — Ice-house field notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ICE_S1_AUDIO),
            questions=ICE_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ice-flow-v1",
            title="Listening drill — Ice-house packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ICE_S2_AUDIO),
            questions=ICE_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ice-class-v1",
            title="Listening drill — Who does what on the ice week",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ICE_S3_AUDIO),
            questions=ICE_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ice-summary-v1",
            title="Listening drill — Ice-house lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(ICE_S4_AUDIO),
            questions=ICE_SUMMARY_QUESTIONS,
        )
        listen23 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-ice-v1",
            title="Listening — Ice-house notes, packing flow-chart, classification & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ICE_AUDIO),
            questions=ICE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-rope-table-v1",
            title="Listening drill — Rope-walk issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ROPE_S1_AUDIO),
            questions=ROPE_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-rope-map-v1",
            title="Listening drill — East Walk unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ROPE_S2_AUDIO),
            questions=ROPE_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-rope-sentences-v1",
            title="Listening drill — Rope-week sentence completion",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ROPE_S3_AUDIO),
            questions=ROPE_SENTENCE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-rope-diagram-v1",
            title="Listening drill — Rope-jack diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(ROPE_S4_AUDIO),
            questions=ROPE_DIAGRAM_QUESTIONS,
        )
        listen24 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-rope-v1",
            title="Listening — Rope-walk table, unique map, sentence completion & jack diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(ROPE_AUDIO),
            questions=ROPE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oyster-form-v1",
            title="Listening drill — Oyster-bed booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OYSTER_S1_AUDIO),
            questions=OYSTER_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oyster-flow-v1",
            title="Listening drill — Oyster-bed packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OYSTER_S2_AUDIO),
            questions=OYSTER_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oyster-match-v1",
            title="Listening drill — Who does what on the oyster week",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OYSTER_S3_AUDIO),
            questions=OYSTER_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oyster-mcq-v1",
            title="Listening drill — Oyster-bed lecture MCQs",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(OYSTER_S4_AUDIO),
            questions=OYSTER_MCQ_QUESTIONS,
        )
        listen25 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oyster-v1",
            title="Listening — Oyster-bed form, packing flow-chart, unique matching & lecture MCQs",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OYSTER_AUDIO),
            questions=OYSTER_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-salt-short-v1",
            title="Listening drill — Salt-pan short answers",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SALT_S1_AUDIO),
            questions=SALT_SHORT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-salt-map-v1",
            title="Listening drill — West Pan unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SALT_S2_AUDIO),
            questions=SALT_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-salt-class-v1",
            title="Listening drill — Who does what on the salt week",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SALT_S3_AUDIO),
            questions=SALT_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-salt-summary-v1",
            title="Listening drill — Salt-pan lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(SALT_S4_AUDIO),
            questions=SALT_SUMMARY_QUESTIONS,
        )
        listen26 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-salt-v1",
            title="Listening — Salt-pan short answers, unique map, classification & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SALT_AUDIO),
            questions=SALT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mill-notes-v1",
            title="Listening drill — Tide-mill field notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MILL_S1_AUDIO),
            questions=MILL_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mill-map-v1",
            title="Listening drill — East Mill unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MILL_S2_AUDIO),
            questions=MILL_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mill-sentences-v1",
            title="Listening drill — Tide-mill sentence completion",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MILL_S3_AUDIO),
            questions=MILL_SENTENCE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mill-mcq-v1",
            title="Listening drill — Tide-mill lecture MCQs",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(MILL_S4_AUDIO),
            questions=MILL_MCQ_QUESTIONS,
        )
        listen27 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-mill-v1",
            title="Listening — Tide-mill notes, unique map, sentence completion & lecture MCQs",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(MILL_AUDIO),
            questions=MILL_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oast-form-v1",
            title="Listening drill — Oast-house booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OAST_S1_AUDIO),
            questions=OAST_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oast-map-v1",
            title="Listening drill — North Oast unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OAST_S2_AUDIO),
            questions=OAST_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oast-class-v1",
            title="Listening drill — Oast-house classification",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OAST_S3_AUDIO),
            questions=OAST_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oast-summary-v1",
            title="Listening drill — Oast-house lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(OAST_S4_AUDIO),
            questions=OAST_SUMMARY_QUESTIONS,
        )
        listen28 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-oast-v1",
            title="Listening — Oast-house form, unique map, classification & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OAST_AUDIO),
            questions=OAST_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-cider-table-v1",
            title="Listening drill — Cider-press issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CIDER_S1_AUDIO),
            questions=CIDER_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-cider-map-v1",
            title="Listening drill — West Press unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CIDER_S2_AUDIO),
            questions=CIDER_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-cider-flow-v1",
            title="Listening drill — Cider-press packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CIDER_S3_AUDIO),
            questions=CIDER_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-cider-mcq-v1",
            title="Listening drill — Cider-press lecture MCQs",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(CIDER_S4_AUDIO),
            questions=CIDER_MCQ_QUESTIONS,
        )
        listen29 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-cider-v1",
            title="Listening — Cider-press table, unique map, packing flow-chart & lecture MCQs",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CIDER_AUDIO),
            questions=CIDER_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-osier-short-v1",
            title="Listening drill — Osier-holt short answers",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OSIER_S1_AUDIO),
            questions=OSIER_SHORT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-osier-flow-v1",
            title="Listening drill — Osier-holt packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OSIER_S2_AUDIO),
            questions=OSIER_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-osier-match-v1",
            title="Listening drill — Osier-holt unique matching",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OSIER_S3_AUDIO),
            questions=OSIER_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-osier-diagram-v1",
            title="Listening drill — Willow cleave diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(OSIER_S4_AUDIO),
            questions=OSIER_DIAGRAM_QUESTIONS,
        )
        listen30 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-osier-v1",
            title="Listening — Osier-holt short answers, packing flow-chart, unique matching & cleave diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(OSIER_AUDIO),
            questions=OSIER_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lime-notes-v1",
            title="Listening drill — Lime-kiln field notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIME_S1_AUDIO),
            questions=LIME_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lime-map-v1",
            title="Listening drill — East Quay unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIME_S2_AUDIO),
            questions=LIME_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lime-match-v1",
            title="Listening drill — Lime-kiln unique matching",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIME_S3_AUDIO),
            questions=LIME_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lime-diagram-v1",
            title="Listening drill — Lime kiln diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(LIME_S4_AUDIO),
            questions=LIME_DIAGRAM_QUESTIONS,
        )
        listen31 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-lime-v1",
            title="Listening — Lime-kiln notes, unique map, unique matching & kiln diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(LIME_AUDIO),
            questions=LIME_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-reed-table-v1",
            title="Listening drill — Reed-fen issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(REED_S1_AUDIO),
            questions=REED_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-reed-flow-v1",
            title="Listening drill — Reed-fen packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(REED_S2_AUDIO),
            questions=REED_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-reed-class-v1",
            title="Listening drill — Reed-fen job classification",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(REED_S3_AUDIO),
            questions=REED_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-reed-summary-v1",
            title="Listening drill — Reed-fen lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(REED_S4_AUDIO),
            questions=REED_SUMMARY_QUESTIONS,
        )
        listen32 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-reed-v1",
            title="Listening — Reed-fen table, packing flow-chart, classification & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(REED_AUDIO),
            questions=REED_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clamp-form-v1",
            title="Listening drill — Brick-clamp booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLAMP_S1_AUDIO),
            questions=CLAMP_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clamp-flow-v1",
            title="Listening drill — Brick-clamp packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLAMP_S2_AUDIO),
            questions=CLAMP_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clamp-class-v1",
            title="Listening drill — Brick-clamp job classification",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLAMP_S3_AUDIO),
            questions=CLAMP_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clamp-diagram-v1",
            title="Listening drill — Brick clamp diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(CLAMP_S4_AUDIO),
            questions=CLAMP_DIAGRAM_QUESTIONS,
        )
        listen33 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-clamp-v1",
            title="Listening — Brick-clamp form, packing flow-chart, classification & clamp diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CLAMP_AUDIO),
            questions=CLAMP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-peat-short-v1",
            title="Listening drill — Peat-bog short answers",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PEAT_S1_AUDIO),
            questions=PEAT_SHORT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-peat-map-v1",
            title="Listening drill — West Bog unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PEAT_S2_AUDIO),
            questions=PEAT_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-peat-flow-v1",
            title="Listening drill — Peat-bog packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PEAT_S3_AUDIO),
            questions=PEAT_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-peat-summary-v1",
            title="Listening drill — Peat-bog lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(PEAT_S4_AUDIO),
            questions=PEAT_SUMMARY_QUESTIONS,
        )
        listen34 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-peat-v1",
            title="Listening — Peat-bog short answers, unique map, packing flow-chart & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PEAT_AUDIO),
            questions=PEAT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-charcoal-notes-v1",
            title="Listening drill — Charcoal-hearth field notes",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CHARCOAL_S1_AUDIO),
            questions=CHARCOAL_NOTES_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-charcoal-map-v1",
            title="Listening drill — East Hearth unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CHARCOAL_S2_AUDIO),
            questions=CHARCOAL_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-charcoal-flow-v1",
            title="Listening drill — Charcoal-hearth packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CHARCOAL_S3_AUDIO),
            questions=CHARCOAL_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-charcoal-summary-v1",
            title="Listening drill — Charcoal-hearth lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(CHARCOAL_S4_AUDIO),
            questions=CHARCOAL_SUMMARY_QUESTIONS,
        )
        listen35 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-charcoal-v1",
            title="Listening — Charcoal-hearth notes, unique map, packing flow-chart & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(CHARCOAL_AUDIO),
            questions=CHARCOAL_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pilchard-form-v1",
            title="Listening drill — Pilchard-palace booking form",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PILCHARD_S1_AUDIO),
            questions=PILCHARD_FORM_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pilchard-map-v1",
            title="Listening drill — South Palace unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PILCHARD_S2_AUDIO),
            questions=PILCHARD_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pilchard-flow-v1",
            title="Listening drill — Pilchard-palace packing flow-chart",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PILCHARD_S3_AUDIO),
            questions=PILCHARD_FLOW_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pilchard-summary-v1",
            title="Listening drill — Pilchard-palace lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(PILCHARD_S4_AUDIO),
            questions=PILCHARD_SUMMARY_QUESTIONS,
        )
        listen36 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-pilchard-v1",
            title="Listening — Pilchard-palace form, unique map, packing flow-chart & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(PILCHARD_AUDIO),
            questions=PILCHARD_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-slate-short-v1",
            title="Listening drill — Slate-quarry short answers",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SLATE_S1_AUDIO),
            questions=SLATE_SHORT_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-slate-map-v1",
            title="Listening drill — North Gallery unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SLATE_S2_AUDIO),
            questions=SLATE_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-slate-match-v1",
            title="Listening drill — Slate-quarry unique matching",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SLATE_S3_AUDIO),
            questions=SLATE_MATCH_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-slate-summary-v1",
            title="Listening drill — Slate-quarry lecture summary",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(SLATE_S4_AUDIO),
            questions=SLATE_SUMMARY_QUESTIONS,
        )
        listen37 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-slate-v1",
            title="Listening — Slate-quarry short answers, unique map, unique matching & lecture summary",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(SLATE_AUDIO),
            questions=SLATE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tin-table-v1",
            title="Listening drill — Tin-stream issue table",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(TIN_S1_AUDIO),
            questions=TIN_TABLE_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tin-map-v1",
            title="Listening drill — East Leat unique map",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(TIN_S2_AUDIO),
            questions=TIN_MAP_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tin-class-v1",
            title="Listening drill — Tin-stream classification",
            time_limit_sec=480,
            kind="drill",
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(TIN_S3_AUDIO),
            questions=TIN_CLASS_QUESTIONS,
        )
        await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tin-diagram-v1",
            title="Listening drill — Tin buddle diagram",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[],
            audio=_audio_seed_items(TIN_S4_AUDIO),
            questions=TIN_DIAGRAM_QUESTIONS,
        )
        listen38 = await _ensure_set(
            db,
            skill="listening",
            module="shared",
            slug="listening-shared-tin-v1",
            title="Listening — Tin-stream table, unique map, classification & object diagram",
            time_limit_sec=1800,
            difficulty="medium",
            passages=[],
            audio=_audio_seed_items(TIN_AUDIO),
            questions=TIN_QUESTIONS,
        )

        science_endings = [
            "A relocate the toll booth from readers to authors",
            "B treat a public draft as a risk to a later book contract",
            "C require messy datasets to be posted without curators",
            "D close every subscription journal next year",
            "E count a repository PDF as the whole of open science",
            "F prove that hybrid prices fall as more articles become open",
        ]
        science_features = [
            "A Hybrid journals",
            "B Fully open journals",
            "C Preprint servers",
            "D Data repositories",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-endings-features-v1",
            title="Academic drill — Sentence endings & features",
            time_limit_sec=900,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Open science", "body": AC_P3}],
            questions=[
                {**_endings("Article processing charges", "A", science_endings), "number": 1, "passage_order": 1},
                {**_endings("Parts of the humanities still", "B", science_endings), "number": 2, "passage_order": 1},
                {**_endings("Funders that only count PDFs", "E", science_endings), "number": 3, "passage_order": 1},
                {**_features("Criticised for charging libraries and authors", "A", science_features), "number": 4, "passage_order": 1},
                {**_features("Used for decades by physicists", "C", science_features), "number": 5, "passage_order": 1},
                {**_features("Often left as 'available on request'", "D", science_features), "number": 6, "passage_order": 1},
                {**_table("What do independent analyses find about hybrid prices so far?", "little decline", ["little evidence of decline", "little evidence"], "Hybrid prices"), "number": 7, "passage_order": 1},
                {**_table("Who may be excluded by APCs?", "early-career researchers", ["early career researchers"], "APC barrier"), "number": 8, "passage_order": 1},
            ],
        )

        breakfast_only = [
            "A does not feed the child whose parent finishes at 22:10",
            "B kept the hygiene score",
            "C failed the next inspection",
            "D found eaters classified as no demand",
            "E should turn every hall into a canteen",
            "F cannot complete before dawn",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-endings-v1",
            title="Academic drill — Matching sentence endings",
            time_limit_sec=720,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "School breakfast clubs", "body": AC_P21}],
            questions=[
                {**_endings("A club that only opens for a harvest festival", "A", breakfast_only), "number": 1, "passage_order": 1},
                {**_endings("Clubs that paired a paid closer with a volunteer cook", "B", breakfast_only), "number": 2, "passage_order": 1},
                {**_endings("Clubs that left the closer as whoever stays", "C", breakfast_only), "number": 3, "passage_order": 1},
                {**_endings("Schools that counted work-pass households at 07:40", "D", breakfast_only), "number": 4, "passage_order": 1},
                {**_endings("A form a nurse can stamp in two minutes beats a website scan a night-shift parent", "F", breakfast_only), "number": 5, "passage_order": 1},
            ],
        )

        pollinator_classes = [
            "A Honey bees",
            "B Wild pollinators",
            "C Both",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-classify-v1",
            title="Academic drill — Classification",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Honey bees and wild pollinators", "body": AC_P2}],
            questions=[
                {**_features("The waggle dance encodes distance and direction relative to the sun.", "A", pollinator_classes, ["matching_features", "classification"]), "number": 1, "passage_order": 1},
                {**_features("Often work in cooler hours or on flowers that honey bees ignore.", "B", pollinator_classes, ["matching_features", "classification"]), "number": 2, "passage_order": 1},
                {**_features("Need forage in the weeks when crop flowers do not bloom.", "C", pollinator_classes, ["matching_features", "classification"]), "number": 3, "passage_order": 1},
                {**_features("Are trucked from almond groves to berry fields.", "A", pollinator_classes, ["matching_features", "classification"]), "number": 4, "passage_order": 1},
                {**_features("Receive less policy attention than commercial hive operations.", "B", pollinator_classes, ["matching_features", "classification"]), "number": 5, "passage_order": 1},
            ],
        )

        heat_two = [
            "A Satellite maps always show where pedestrians feel heat",
            "B Surface heat islands are measured by satellite",
            "C Canopy heat islands are measured a few metres above street level",
            "D Night-time city centres are cooler than surrounding rural areas",
            "E A neighbourhood that looks cool from space cannot trap heat at pavement height",
        ]
        roof_two = [
            "A Cool roofs may reflect heat onto neighbouring pedestrians",
            "B Green roofs require structural loading capacity and maintenance budgets",
            "C Cool roofs always fail in the first summer",
            "D Green roofs are banned on warehouses",
            "E Reflective roofs raise night-time humidity",
        ]
        equity_two = [
            "A City-wide cool-roof subsidies can favour owners of large commercial properties",
            "B Renters can freely alter a roof they do not own",
            "C Sensors on civic buildings under-report heat in laneways behind warehouses",
            "D Combined programmes cool nights by more than five degrees",
            "E Street trees are never constrained by underground utilities",
        ]
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-choosetwo-v1",
            title="Academic drill — Choose TWO letters",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Urban heat islands", "body": AC_P1}],
            questions=[
                {**_mcq_multi("Which TWO statements about measuring urban heat are true?", heat_two, ["B", "C"], ["mcq_multi", "choose_two"]), "number": 1, "passage_order": 1},
                {**_mcq_multi("Which TWO limitations of cool or green roofs are mentioned?", roof_two, ["A", "B"], ["mcq_multi", "choose_two"]), "number": 2, "passage_order": 1},
                {**_mcq_multi("Which TWO claims does the writer make about equity or evaluation?", equity_two, ["A", "C"], ["mcq_multi", "choose_two"]), "number": 3, "passage_order": 1},
            ],
        )

        rain_diagram = {
            "id": "rain-garden-section",
            "title": "Street rain garden (cross-section)",
            "parts": [
                {"id": "1", "label": "1", "x": 14, "y": 28, "name": "Kerb inlet"},
                {"id": "2", "label": "2", "x": 36, "y": 22, "name": "Mulch layer"},
                {"id": "3", "label": "3", "x": 50, "y": 40, "name": "Engineered soil"},
                {"id": "4", "label": "4", "x": 50, "y": 62, "name": "Underdrain"},
                {"id": "5", "label": "5", "x": 78, "y": 18, "name": "Overflow weir"},
                {"id": "6", "label": "6", "x": 86, "y": 8, "name": "Shade tree"},
            ],
        }
        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-diagram-v1",
            title="Academic drill — Diagram labelling",
            time_limit_sec=720,
            kind="drill",
            difficulty="medium",
            passages=[{"order": 1, "title": "Street rain gardens", "body": AC_P25}],
            questions=[
                {**_diagram_label("Opening at pavement height", "kerb inlet", ["the kerb inlet", "inlet"], rain_diagram), "number": 1, "passage_order": 1},
                {**_diagram_label("Immediately below the plants", "mulch layer", ["the mulch layer", "mulch"], rain_diagram), "number": 2, "passage_order": 1},
                {**_diagram_label("Specified mix under the mulch", "engineered soil", ["the engineered soil"], rain_diagram), "number": 3, "passage_order": 1},
                {**_diagram_label("Perforated pipe at the base", "underdrain", ["the underdrain"], rain_diagram), "number": 4, "passage_order": 1},
                {**_diagram_label("Downhill notch for a cloudburst", "overflow weir", ["the overflow weir", "weir"], rain_diagram), "number": 5, "passage_order": 1},
                {**_diagram_label("Canopy on the high side", "shade tree", ["the shade tree", "tree"], rain_diagram), "number": 6, "passage_order": 1},
            ],
        )

        await _ensure_set(
            db,
            skill="reading",
            module="academic",
            slug="reading-ac-flowchart-v1",
            title="Academic drill — Flow-chart completion",
            time_limit_sec=900,
            kind="drill",
            difficulty="hard",
            passages=[{"order": 1, "title": "Plastic recovery", "body": AC_P4}],
            questions=[
                {
                    **_flowchart(
                        "After collection, mixed plastics are sent for ______.",
                        "optical sorting",
                        ["optical sorters", "sorting", "optical separators"],
                        "optical sorting",
                    ),
                    "number": 1,
                    "passage_order": 1,
                },
                {
                    **_flowchart(
                        "A small share of PVC in a PET bale can ______.",
                        "ruin a batch",
                        ["ruin the batch", "spoil a batch"],
                        "ruin a batch",
                    ),
                    "number": 2,
                    "passage_order": 1,
                },
                {
                    **_flowchart(
                        "Chemical recycling breaks polymers back into ______.",
                        "feedstock",
                        ["feedstock recovery", "chemical feedstock"],
                        "feedstock",
                    ),
                    "number": 3,
                    "passage_order": 1,
                },
                {
                    **_flowchart(
                        "Some chemical plants still send a large share of input to ______.",
                        "incineration",
                        ["incineration plants", "burning"],
                        "incineration",
                    ),
                    "number": 4,
                    "passage_order": 1,
                },
                {
                    **_flowchart(
                        "Carbon-black pigment absorbs the ______ that separators use.",
                        "infrared signal",
                        ["infrared", "IR signal"],
                        "infrared signal",
                    ),
                    "number": 5,
                    "passage_order": 1,
                },
                {
                    **_flowchart(
                        "Design-for-recycling rules limit certain ______.",
                        "pigments and adhesives",
                        ["pigments", "adhesives"],
                        "pigments and adhesives",
                    ),
                    "number": 6,
                    "passage_order": 1,
                },
            ],
        )

        # Refresh mock blueprints to point at v2 packs
        for title, module, reading, writing1, writing2, cues in [
            (
                "Academic full mock v1",
                "academic",
                ar1,
                "The charts below show the proportion of energy produced from coal, gas, nuclear and renewables "
                "in a European country in 2000 and 2020.\n\nSummarise the information by selecting and reporting "
                "the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
                "Some people believe that unpaid community service should be a compulsory part of high school "
                "programmes. To what extent do you agree or disagree?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[0]["payload"]["speaking"],
            ),
            (
                "General Training full mock v1",
                "general",
                gt1,
                "You recently stayed in a hotel and had several problems with the room and the service.\n\n"
                "Write a letter to the hotel manager. In your letter:\n"
                "- describe the problems\n- explain how they affected your stay\n"
                "- say what you would like the manager to do\n\nWrite at least 150 words.",
                "In many countries, people are living longer. What problems does this cause for individuals "
                "and society? What measures could be taken to address these problems?\n\nWrite at least 250 words.",
                CURATED_SPEAKING[1]["payload"]["speaking"],
            ),
            (
                "Academic full mock v2",
                "academic",
                ar2,
                "The graph below shows how people in a city travelled to work in 1990, 2005 and 2020.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "More people are choosing to work from home rather than in an office. Is this a positive or "
                "negative development?\n\nGive reasons for your answer and include any relevant examples from "
                "your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[4]["payload"]["speaking"],
            ),
            (
                "General Training full mock v2",
                "general",
                gt2,
                "You bought an item online and it arrived damaged. Write a letter to the company. In your letter:\n"
                "- describe the item and the problem\n- explain what you have already done\n"
                "- say what you want the company to do\n\nWrite at least 150 words.",
                "More people now shop online instead of going to local shops. Do the advantages of this outweigh "
                "the disadvantages?\n\nGive reasons for your answer and include any relevant examples from your "
                "own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[7]["payload"]["speaking"],
            ),
            (
                "Academic full mock v3",
                "academic",
                ar1,
                "The maps below show an island before and after the construction of a tourist resort.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think universities should provide graduates with the knowledge and skills needed "
                "in the workplace. Others think the true function of a university is to give access to knowledge "
                "for its own sake. Discuss both views and give your opinion.\n\nGive reasons for your answer and "
                "include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[2]["payload"]["speaking"],
            ),
            (
                "General Training full mock v3",
                "general",
                gt1,
                "You have a neighbour who plays loud music late at night. Write a letter to your neighbour. "
                "In your letter:\n- explain the problem\n- say how it is affecting you\n"
                "- suggest what they could do\n\nWrite at least 150 words.",
                "Fast food is becoming more popular, and this is having a negative effect on health. "
                "What are the causes of this, and what solutions can you suggest?\n\nGive reasons for your answer "
                "and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[5]["payload"]["speaking"],
            ),
            (
                "Academic full mock v4",
                "academic",
                ar3,
                "The chart and table below show the number of visits to a city museum and the museum’s income in 2018 and 2022.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think that governments should spend money on railways rather than roads. "
                "To what extent do you agree or disagree?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[3]["payload"]["speaking"],
            ),
            (
                "General Training full mock v4",
                "general",
                gt3,
                "You want to join an adult apprenticeship programme at a local college. Write a letter to the course coordinator. "
                "In your letter:\n- explain why you are interested\n- describe your relevant experience\n"
                "- ask about the application deadline and any placement rules\n\nWrite at least 150 words.",
                "Some people say that vocational apprenticeships are more useful than university degrees. "
                "To what extent do you agree or disagree?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[6]["payload"]["speaking"],
            ),
            (
                "Academic full mock v5",
                "academic",
                ar4,
                "The diagram below shows how cement is produced and then used to make concrete.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should spend more on public transport, including night buses, "
                "rather than on new roads. To what extent do you agree or disagree?\n\nGive reasons for your answer "
                "and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[8]["payload"]["speaking"],
            ),
            (
                "General Training full mock v5",
                "general",
                gt4,
                "You want to hire the Oak Room at City Hall for an evening class. Write a letter to the bookings officer. "
                "In your letter:\n- say what the class is\n- ask about times, fees and the piano\n"
                "- explain any catering you need\n\nWrite at least 150 words.",
                "Independent high-street shops are closing in many towns. What problems does this cause, and what "
                "measures could be taken to support remaining shops?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[9]["payload"]["speaking"],
            ),
            (
                "Academic full mock v6",
                "academic",
                ar5,
                "The table below shows harbour-ferry passenger numbers and ticket income in 2018 and 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should run night buses even when they lose money. "
                "To what extent do you agree or disagree?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "General Training full mock v6",
                "general",
                gt5,
                "You booked a harbour walking tour that was cancelled because of fog. Write a letter to the visitor desk. "
                "In your letter:\n- say which tour you booked\n- explain the problem this caused\n"
                "- ask to move the tickets to another date\n\nWrite at least 150 words.",
                "Tourist walking tours are becoming more popular in harbour cities. Do the advantages of this outweigh "
                "the disadvantages?\n\nGive reasons for your answer and include any relevant examples from your "
                "own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "Academic full mock v7",
                "academic",
                ar6,
                "The diagram below shows how a harbour storm-surge gate is closed and then reopened.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should spend more on storm-surge gates than on night buses. "
                "To what extent do you agree or disagree?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "General Training full mock v7",
                "general",
                gt6,
                "You booked an evening print talk that was moved because the fog horn sounded. Write a letter to the gallery box office. "
                "In your letter:\n- say which talk you booked\n- explain the problem this caused\n"
                "- ask to keep the tickets for the Saturday sitting\n\nWrite at least 150 words.",
                "Some people think cities should spend more on galleries than on flood gates. "
                "Do the advantages of this outweigh the disadvantages?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "Academic full mock v8",
                "academic",
                ar7,
                "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund night nurseries for shift workers. Others think families should "
                "make their own arrangements. Discuss both views and give your opinion.\n\nGive reasons for your answer "
                "and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "General Training full mock v8",
                "general",
                gt7,
                "You want to book a night-nursery place for a neighbour who works a late hospital rota. Write a letter to the nursery. "
                "In your letter:\n- say who the place is for and which nights you need\n- explain why a Saturday open day is not enough\n"
                "- ask whether a ward clerk can stamp the referral\n\nWrite at least 150 words.",
                "Last-mile lighting is often sold as a festival string of bulbs. What problems does this cause for night workers, "
                "and what measures would make streets safer after dark?\n\nGive reasons for your answer and include "
                "any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "Academic full mock v9",
                "academic",
                ar8,
                "The table below shows night-bus passenger numbers and ticket income in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should spend more on cool roofs than on street trees. To what extent "
                "do you agree or disagree?\n\nGive reasons for your answer and include any relevant examples from "
                "your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "General Training full mock v9",
                "general",
                gt8,
                "You are visiting a friend during a heatwave and the room they offered is too hot to sleep in. Write a letter to your friend. "
                "In your letter:\n- explain the problem with the room\n- suggest another place you could sleep\n"
                "- say how you will still help during the visit\n\nWrite at least 150 words.",
                "Some people think cities should spend more on cool roofs than on street trees. To what extent "
                "do you agree or disagree?\n\nGive reasons for your answer and include any relevant examples from "
                "your own knowledge or experience.\n\nWrite at least 250 words.",
                CURATED_SPEAKING[-1]["payload"]["speaking"],
            ),
            (
                "Academic full mock v10",
                "academic",
                ar9,
                "The diagram below shows how a street rain garden takes runoff from the kerb and then releases leftover water.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Flooded hot streets are becoming more common in cities. What problems does this cause, and what "
                "measures could make kerbs cooler and drier?\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-rain-garden")["payload"]["speaking"],
            ),
            (
                "General Training full mock v10",
                "general",
                gt9,
                "The rain garden outside your building has a blocked kerb inlet and the shade tree is dry. Write a letter to the council. "
                "In your letter:\n- describe the problem at the kerb\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Flooded hot streets are becoming more common in cities. What problems does this cause, and what "
                "measures could make kerbs cooler and drier?\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-rain-garden")["payload"]["speaking"],
            ),
            (
                "Academic full mock v11",
                "academic",
                ar10,
                "The table below shows mean wait times and mist hours at three bus stops in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Hot bus stops are becoming more common in cities. What problems does this cause, and what "
                "measures could make queues cooler?\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-mist-kiosk")["payload"]["speaking"],
            ),
            (
                "General Training full mock v11",
                "general",
                gt10,
                "The mist kiosk at your stop has a clogged nozzle and no shade. Write a letter to the council. "
                "In your letter:\n- describe the problem at the stop\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Hot bus stops are becoming more common in cities. What problems does this cause, and what "
                "measures could make queues cooler?\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-mist-kiosk")["payload"]["speaking"],
            ),
            (
                "Academic full mock v12",
                "academic",
                ar11,
                "The table below shows lost locker codes and issued lockers at three depots in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund night lockers for shift workers. Others think bike lanes are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-locker")["payload"]["speaking"],
            ),
            (
                "General Training full mock v12",
                "general",
                gt11,
                "Your night locker is jammed and the desk will not accept an online scan. Write a letter to the depot. "
                "In your letter:\n- describe the problem with the locker\n- explain how it affects your travel\n"
                "- say what you want the depot to do\n\nWrite at least 150 words.",
                "Some people think cities should fund night lockers for shift workers. Others think bike lanes are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-locker")["payload"]["speaking"],
            ),
            (
                "Academic full mock v13",
                "academic",
                ar12,
                "The table below shows empty shelves and issued food drops at three porches in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund community fridges. Others think food banks are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-community-fridge")["payload"]["speaking"],
            ),
            (
                "General Training full mock v13",
                "general",
                gt12,
                "The community fridge at your porch is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the fridge\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund community fridges. Others think food banks are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-community-fridge")["payload"]["speaking"],
            ),
            (
                "Academic full mock v14",
                "academic",
                ar13,
                "The table below shows overdue tools and issued loans at three lofts in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund repair cafés. Others think new-buy vouchers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-repair-cafe")["payload"]["speaking"],
            ),
            (
                "General Training full mock v14",
                "general",
                gt13,
                "The vice at your repair café is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the vice\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund repair cafés. Others think new-buy vouchers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-repair-cafe")["payload"]["speaking"],
            ),
            (
                "Academic full mock v15",
                "academic",
                ar14,
                "The table below shows overdue crates and issued loans at three yards in 2019 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund cargo-bike hubs. Others think van vouchers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-cargo-hub")["payload"]["speaking"],
            ),
            (
                "General Training full mock v15",
                "general",
                gt14,
                "The hitch at your cargo-bike hub is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the hitch\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund cargo-bike hubs. Others think van vouchers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-cargo-hub")["payload"]["speaking"],
            ),
            (
                "Academic full mock v16",
                "academic",
                ar15,
                "The diagram below shows how a community wash-house takes a load from the coin hopper and then hangs leftover washing.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund community wash-houses. Others think home machines are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-wash-house")["payload"]["speaking"],
            ),
            (
                "General Training full mock v16",
                "general",
                gt15,
                "The dryer at your community wash-house is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the dryer\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund community wash-houses. Others think home machines are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-wash-house")["payload"]["speaking"],
            ),
            (
                "Academic full mock v17",
                "academic",
                ar16,
                "The maps below show a night-kiln yard before and after a Friday firing desk was added.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund night kilns. Others think home ovens are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-kiln")["payload"]["speaking"],
            ),
            (
                "General Training full mock v17",
                "general",
                gt16,
                "The glaze at your night kiln is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the glaze\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund night kilns. Others think home ovens are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-kiln")["payload"]["speaking"],
            ),
            (
                "Academic full mock v18",
                "academic",
                ar17,
                "The chart below shows the share of night-observatory viewings by visitor group in 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think cities should fund night observatories. Others think home binoculars are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-dome")["payload"]["speaking"],
            ),
            (
                "General Training full mock v18",
                "general",
                gt17,
                "The lens at your night observatory is jammed and the desk will not accept an online scan. Write a letter to the council. "
                "In your letter:\n- describe the problem with the lens\n- explain how it affects residents\n"
                "- say what you want the council to do\n\nWrite at least 150 words.",
                "Some people think cities should fund night observatories. Others think home binoculars are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-night-dome")["payload"]["speaking"],
            ),
            (
                "Academic full mock v19",
                "academic",
                ar18,
                "The table below shows summer melt, in centimetres, for four glacier basins in 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund glacier-field camps. Others think satellite photos are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-glacier-stake")["payload"]["speaking"],
            ),
            (
                "General Training full mock v19",
                "general",
                gt18,
                "The ablation disk at your glacier-field camp is jammed and the desk will not accept an online scan. Write a letter to the institute. "
                "In your letter:\n- describe the problem with the stake\n- explain how it affects the field team\n"
                "- say what you want the institute to do\n\nWrite at least 150 words.",
                "Some people think governments should fund glacier-field camps. Others think satellite photos are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-glacier-stake")["payload"]["speaking"],
            ),
            (
                "Academic full mock v20",
                "academic",
                ar19,
                "The charts below show cloth output and shift hours at four mill sheds in 2024 and 2025.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund hand-loom mills. Others think factory cloth is enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-hand-loom")["payload"]["speaking"],
            ),
            (
                "General Training full mock v20",
                "general",
                gt19,
                "The shuttle at your hand-loom mill is jammed and the desk will not accept an online scan. Write a letter to the mill office. "
                "In your letter:\n- describe the problem with the loom\n- explain how it affects the weavers\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund hand-loom mills. Others think factory cloth is enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-hand-loom")["payload"]["speaking"],
            ),
            (
                "Academic full mock v21",
                "academic",
                ar20,
                "The graph below shows seagrass cover, in hectares, at four bays between 2000 and 2020.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should restore seagrass meadows. Others think seawalls are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-seagrass")["payload"]["speaking"],
            ),
            (
                "General Training full mock v21",
                "general",
                gt20,
                "The sediment bag at your seagrass meadow is ripped and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the bag\n- explain how it affects the dive team\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should restore seagrass meadows. Others think seawalls are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-seagrass")["payload"]["speaking"],
            ),
            (
                "Academic full mock v22",
                "academic",
                ar21,
                "The table below shows fog-watch hours at four stations in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund fog-signal stations. Others think GPS charts are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-fog-signal")["payload"]["speaking"],
            ),
            (
                "General Training full mock v22",
                "general",
                gt21,
                "The compressor at your fog-signal station is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the horn\n- explain how it affects the night watch\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund fog-signal stations. Others think GPS charts are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-fog-signal")["payload"]["speaking"],
            ),
            (
                "Academic full mock v23",
                "academic",
                ar22,
                "The diagram below shows how a night ice-house takes a block from the pond to the hold.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund ice-houses. Others think electric freezers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-ice-house")["payload"]["speaking"],
            ),
            (
                "General Training full mock v23",
                "general",
                gt22,
                "The hatch at your ice-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the hold\n- explain how it affects the night cut\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund ice-houses. Others think electric freezers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-ice-house")["payload"]["speaking"],
            ),
            (
                "Academic full mock v24",
                "academic",
                ar23,
                "The maps below show East Walk in 2010 and in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund rope-walks. Others think steel cables are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-rope-walk")["payload"]["speaking"],
            ),
            (
                "General Training full mock v24",
                "general",
                gt23,
                "The flyer at your rope-walk is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the jack\n- explain how it affects the night lay\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund rope-walks. Others think steel cables are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-rope-walk")["payload"]["speaking"],
            ),
            (
                "Academic full mock v25",
                "academic",
                ar24,
                "The chart below shows oyster harvest by bed in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund oyster-beds. Others think imported frozen packs are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-oyster-bed")["payload"]["speaking"],
            ),
            (
                "General Training full mock v25",
                "general",
                gt24,
                "The trestle at your oyster-bed is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the bed\n- explain how it affects the night seed\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund oyster-beds. Others think imported frozen packs are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-oyster-bed")["payload"]["speaking"],
            ),
            (
                "Academic full mock v26",
                "academic",
                ar25,
                "The chart below shows salt harvest in tonnes at four pans in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund salt-pans. Others think imported table packs are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-salt-pan")["payload"]["speaking"],
            ),
            (
                "General Training full mock v26",
                "general",
                gt25,
                "The crystalliser at your salt-pan is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the pan\n- explain how it affects the night cut\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund salt-pans. Others think imported table packs are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-salt-pan")["payload"]["speaking"],
            ),
            (
                "Academic full mock v27",
                "academic",
                ar26,
                "The chart and table below show grain harvest in tonnes at four mills in 2024 and sluice hours at East Mill in 2018 and 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund tide-mills. Others think electric grinders are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-tide-mill")["payload"]["speaking"],
            ),
            (
                "General Training full mock v27",
                "general",
                gt26,
                "The wheel at your tide-mill is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the mill\n- explain how it affects the night grind\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund tide-mills. Others think electric grinders are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-tide-mill")["payload"]["speaking"],
            ),
            (
                "Academic full mock v28",
                "academic",
                ar27,
                "The graph below shows hop harvest in tonnes at three oasts from 2018 to 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund oast-houses. Others think electric driers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-oast-house")["payload"]["speaking"],
            ),
            (
                "General Training full mock v28",
                "general",
                gt27,
                "The kiln at your oast-house is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the oast\n- explain how it affects the night pick\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund oast-houses. Others think electric driers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-oast-house")["payload"]["speaking"],
            ),
            (
                "Academic full mock v29",
                "academic",
                ar28,
                "The chart and table below show cider harvest in tonnes at four presses in 2024 and rack hours at West Press in 2018 and 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund cider-presses. Others think electric juicers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-cider-press")["payload"]["speaking"],
            ),
            (
                "General Training full mock v29",
                "general",
                gt28,
                "The beam at your cider-press is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the press\n- explain how it affects the night mill\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund cider-presses. Others think electric juicers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-cider-press")["payload"]["speaking"],
            ),
            (
                "Academic full mock v30",
                "academic",
                ar29,
                "The chart and table below show osier harvest by holt in 2024 and soak hours at South Holt in 2018 and 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund osier-holts. Others think electric splitters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-osier-holt")["payload"]["speaking"],
            ),
            (
                "General Training full mock v30",
                "general",
                gt29,
                "The bed at your osier-holt is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the holt\n- explain how it affects the night cut\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund osier-holts. Others think electric splitters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-osier-holt")["payload"]["speaking"],
            ),
            (
                "Academic full mock v31",
                "academic",
                ar30,
                "The diagram below shows how a lime-kiln takes stone from the hopper to Chamber 3.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund lime-kilns. Others think electric crushers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-lime-kiln")["payload"]["speaking"],
            ),
            (
                "General Training full mock v31",
                "general",
                gt30,
                "The chamber at your lime-kiln is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the kiln\n- explain how it affects the night burn\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund lime-kilns. Others think electric crushers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-lime-kiln")["payload"]["speaking"],
            ),
            (
                "Academic full mock v32",
                "academic",
                ar31,
                "The graph below shows reed harvest in tonnes at three fens from 2018 to 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund reed-fens. Others think electric trimmers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-reed-fen")["payload"]["speaking"],
            ),
            (
                "General Training full mock v32",
                "general",
                gt31,
                "The sheaf at your reed-fen is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the fen\n- explain how it affects the night cut\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund reed-fens. Others think electric trimmers are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-reed-fen")["payload"]["speaking"],
            ),
            (
                "Academic full mock v33",
                "academic",
                ar32,
                "The chart below shows brick harvest in tonnes at four clamps in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund brick-clamps. Others think electric kilns are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-brick-clamp")["payload"]["speaking"],
            ),
            (
                "General Training full mock v33",
                "general",
                gt32,
                "The bay at your brick-clamp is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the clamp\n- explain how it affects the night fire\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund brick-clamps. Others think electric kilns are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-brick-clamp")["payload"]["speaking"],
            ),
            (
                "Academic full mock v34",
                "academic",
                ar33,
                "The table below shows peat harvest in tonnes at West Bog in 2018 and 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund peat-bogs. Others think electric heaters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-peat-bog")["payload"]["speaking"],
            ),
            (
                "General Training full mock v34",
                "general",
                gt33,
                "The bank at your peat-bog is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the bog\n- explain how it affects the night cut\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund peat-bogs. Others think electric heaters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-peat-bog")["payload"]["speaking"],
            ),
            (
                "Academic full mock v35",
                "academic",
                ar34,
                "The diagram below shows how a charcoal-hearth takes wood from the yard to Ring 5.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund charcoal-hearths. Others think gas heaters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-charcoal-hearth")["payload"]["speaking"],
            ),
            (
                "General Training full mock v35",
                "general",
                gt34,
                "The ring at your charcoal-hearth is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the hearth\n- explain how it affects the night fire\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund charcoal-hearths. Others think gas heaters are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-charcoal-hearth")["payload"]["speaking"],
            ),
            (
                "Academic full mock v36",
                "academic",
                ar35,
                "The chart below shows how pilchard mass was stored at South Palace in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund pilchard-palaces. Others think freezer units are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-pilchard-palace")["payload"]["speaking"],
            ),
            (
                "General Training full mock v36",
                "general",
                gt35,
                "The bulkhead at your pilchard-palace is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the palace\n- explain how it affects the night press\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund pilchard-palaces. Others think freezer units are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-pilchard-palace")["payload"]["speaking"],
            ),
            (
                "Academic full mock v37",
                "academic",
                ar36,
                "The chart below shows slate harvest in tonnes at four galleries in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund slate-quarries. Others think ceramic tiles are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-slate-quarry")["payload"]["speaking"],
            ),
            (
                "General Training full mock v37",
                "general",
                gt36,
                "The adit at your slate-quarry is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the quarry\n- explain how it affects the night split\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund slate-quarries. Others think ceramic tiles are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-slate-quarry")["payload"]["speaking"],
            ),
            (
                "Academic full mock v38",
                "academic",
                ar37,
                "The table below shows tin recovered in kilograms at three leats in 2024.\n\n"
                "Summarise the information by selecting and reporting the main features, and make comparisons "
                "where relevant.\n\nWrite at least 150 words.",
                "Some people think governments should fund tin-streams. Others think plastic pans are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-tin-stream")["payload"]["speaking"],
            ),
            (
                "General Training full mock v38",
                "general",
                gt37,
                "The sluice at your tin-stream is jammed and the desk will not accept an online scan. Write a letter to the harbour office. "
                "In your letter:\n- describe the problem with the stream\n- explain how it affects the night wash\n"
                "- say what you want the office to do\n\nWrite at least 150 words.",
                "Some people think governments should fund tin-streams. Others think plastic pans are enough. "
                "Discuss both views and give your opinion.\n\nGive reasons for your answer and include any relevant "
                "examples from your own knowledge or experience.\n\nWrite at least 250 words.",
                next(row for row in CURATED_SPEAKING if row["slug"] == "s-tin-stream")["payload"]["speaking"],
            ),
        ]:
            bp = await db.scalar(select(MockBlueprint).where(MockBlueprint.title == title))
            if bp is None:
                bp = MockBlueprint(module=module, title=title, review_status="published")
                db.add(bp)
            bp.module = module
            if "v38" in title:
                bp.listening_set_id = listen38.id
            elif "v37" in title:
                bp.listening_set_id = listen37.id
            elif "v36" in title:
                bp.listening_set_id = listen36.id
            elif "v35" in title:
                bp.listening_set_id = listen35.id
            elif "v34" in title:
                bp.listening_set_id = listen34.id
            elif "v33" in title:
                bp.listening_set_id = listen33.id
            elif "v32" in title:
                bp.listening_set_id = listen32.id
            elif "v31" in title:
                bp.listening_set_id = listen31.id
            elif "v30" in title:
                bp.listening_set_id = listen30.id
            elif "v29" in title:
                bp.listening_set_id = listen29.id
            elif "v28" in title:
                bp.listening_set_id = listen28.id
            elif "v27" in title:
                bp.listening_set_id = listen27.id
            elif "v26" in title:
                bp.listening_set_id = listen26.id
            elif "v25" in title:
                bp.listening_set_id = listen25.id
            elif "v24" in title:
                bp.listening_set_id = listen24.id
            elif "v23" in title:
                bp.listening_set_id = listen23.id
            elif "v22" in title:
                bp.listening_set_id = listen22.id
            elif "v21" in title:
                bp.listening_set_id = listen21.id
            elif "v20" in title:
                bp.listening_set_id = listen20.id
            elif "v19" in title:
                bp.listening_set_id = listen19.id
            elif "v18" in title:
                bp.listening_set_id = listen18.id
            elif "v17" in title:
                bp.listening_set_id = listen17.id
            elif "v16" in title:
                bp.listening_set_id = listen16.id
            elif "v15" in title:
                bp.listening_set_id = listen15.id
            elif "v14" in title:
                bp.listening_set_id = listen14.id
            elif "v13" in title:
                bp.listening_set_id = listen13.id
            elif "v12" in title:
                bp.listening_set_id = listen12.id
            elif "v11" in title:
                bp.listening_set_id = listen11.id
            elif "v10" in title:
                bp.listening_set_id = listen10.id
            elif "v9" in title:
                bp.listening_set_id = listen9.id
            elif "v8" in title:
                bp.listening_set_id = listen8.id
            elif "v7" in title:
                bp.listening_set_id = listen7.id
            elif "v6" in title:
                bp.listening_set_id = listen6.id
            elif "v5" in title and module == "general":
                bp.listening_set_id = listen4.id
            elif "v5" in title or ("v4" in title and module == "general"):
                bp.listening_set_id = listen5.id
            elif "v4" in title:
                bp.listening_set_id = listen3.id
            elif "v3" in title:
                bp.listening_set_id = listen4.id
            elif "v2" in title:
                bp.listening_set_id = listen2.id
            else:
                bp.listening_set_id = listen.id
            bp.reading_set_id = reading.id
            bp.writing_task1_prompt = writing1
            bp.writing_task2_prompt = writing2
            bp.speaking_cues = cues
            bp.review_status = "published"

        await db.commit()
        # Retire short demo packs from bank v1 so hubs show exam-quality sets.
        for slug in (
            "reading-ac-bees-v1",
            "reading-ac-bees-short-v1",
            "reading-gt-library-v1",
            "reading-gt-library-drill-v1",
            "listening-shared-demo-v1",
            "listening-shared-numbers-v1",
        ):
            old = await db.scalar(select(ContentSet).where(ContentSet.slug == slug))
            if old:
                old.review_status = "retired"
        await db.commit()
        await _seed_prompt_bank(db)
        stamp = await db.scalar(select(ContentSet).where(ContentSet.slug == BANK_STAMP_SLUG))
        if stamp is None:
            stamp = ContentSet(
                skill="reading",
                module="academic",
                slug=BANK_STAMP_SLUG,
                title="Content bank stamp",
                time_limit_sec=0,
                review_status="retired",
                difficulty="medium",
                version=SEED_BANK_VERSION,
                meta={"seed": True, "bank_version": SEED_BANK_VERSION, "prompt_version": PROMPT_BANK_VERSION, "kind": "stamp"},
            )
            db.add(stamp)
        else:
            stamp.version = SEED_BANK_VERSION
            stamp.review_status = "retired"
            stamp.meta = {"seed": True, "bank_version": SEED_BANK_VERSION, "prompt_version": PROMPT_BANK_VERSION, "kind": "stamp"}
        await db.commit()
        print(f"Seeded/refreshed content bank v{SEED_BANK_VERSION}.")


async def _seed_prompt_bank(db) -> None:
    for row in all_curated():
        existing = await db.scalar(select(PromptItem).where(PromptItem.slug == row["slug"]))
        version = int((existing.meta or {}).get("bank_version") or 0) if existing else 0
        if existing and version >= PROMPT_BANK_VERSION and existing.source == "curated":
            continue
        if existing is None:
            existing = PromptItem(slug=row["slug"])
            db.add(existing)
        existing.skill = row["skill"]
        existing.module = row["module"]
        existing.task = row["task"]
        existing.title = row["title"]
        existing.prompt = row["prompt"]
        existing.payload = row.get("payload") or {}
        existing.source = "curated"
        existing.review_status = "published"
        existing.owner_user_id = None
        existing.meta = {"seed": True, "bank_version": PROMPT_BANK_VERSION}
    await db.commit()


if __name__ == "__main__":
    asyncio.run(seed_content())
