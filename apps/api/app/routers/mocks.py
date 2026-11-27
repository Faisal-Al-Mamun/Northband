from datetime import UTC, datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm.attributes import flag_modified

from app.auth.security import get_current_user
from app.content.assign import next_mock_blueprint
from app.db.models import Attempt, EvaluationJob, MockBlueprint, MockSession, User
from app.db.session import get_db
from app.schemas.content import MockBlueprintOut, MockSessionCreate, MockSessionOut
from app.scoring.bands import combine_writing_bands
from app.scoring.raw_to_band import overall_ielts_band

router = APIRouter(prefix="/mocks", tags=["mocks"])

SKILL_ORDER = ("listening", "reading", "writing", "speaking")
ATTACHABLE = {"listening", "reading", "writing", "writing_task1", "speaking"}
META_JOB_KEYS = {"_started_at", "_writing_sec", "_abandoned_at"}


def _is_job_uuid(value: object) -> bool:
    if not isinstance(value, str) or value.startswith("_"):
        return False
    try:
        UUID(value)
        return True
    except ValueError:
        return False


def _blueprint_out(item: MockBlueprint | None) -> MockBlueprintOut | None:
    if item is None:
        return None
    return MockBlueprintOut(
        id=str(item.id),
        module=item.module,
        title=item.title,
        listening_set_id=str(item.listening_set_id) if item.listening_set_id else None,
        reading_set_id=str(item.reading_set_id) if item.reading_set_id else None,
        writing_task1_prompt=item.writing_task1_prompt or "",
        writing_task2_prompt=item.writing_task2_prompt or "",
        speaking_cues=item.speaking_cues or {},
    )


def _session_out(session: MockSession, blueprint: MockBlueprint | None = None) -> MockSessionOut:
    return MockSessionOut(
        id=str(session.id),
        module=session.module,
        status=session.status,
        current_skill=session.current_skill,
        job_ids=session.job_ids or {},
        skill_bands=session.skill_bands or {},
        overall_band=session.overall_band,
        confidence=session.confidence,
        blueprint=_blueprint_out(blueprint),
    )


def _recompute_overall(session: MockSession, bands: dict) -> dict:
    t1 = bands.get("writing_task1")
    t2 = bands.get("writing")
    if isinstance(t1, (int, float)) and isinstance(t2, (int, float)):
        bands["writing"] = combine_writing_bands(t1, t2)
    result = overall_ielts_band({k: bands.get(k) for k in SKILL_ORDER})
    session.skill_bands = bands
    flag_modified(session, "skill_bands")
    session.overall_band = result["overall_band"]
    session.confidence = result["confidence"]
    return bands


def _four_skills_ready(bands: dict, jobs: dict) -> bool:
    has_listening = isinstance(bands.get("listening"), (int, float)) or _is_job_uuid(jobs.get("listening"))
    has_reading = isinstance(bands.get("reading"), (int, float)) or _is_job_uuid(jobs.get("reading"))
    has_writing = _is_job_uuid(jobs.get("writing")) and (
        _is_job_uuid(jobs.get("writing_task1")) or isinstance(bands.get("writing"), (int, float))
    )
    has_speaking = isinstance(bands.get("speaking"), (int, float)) or _is_job_uuid(jobs.get("speaking"))
    return bool(has_listening and has_reading and has_writing and has_speaking)


async def apply_job_to_session(
    db: AsyncSession,
    *,
    session: MockSession,
    skill: str,
    job_id: str,
) -> MockSession:
    """Attach an evaluation job to a mock session and advance skill order."""
    if skill not in ATTACHABLE:
        raise HTTPException(status_code=400, detail="Invalid skill")
    job = await db.get(EvaluationJob, UUID(job_id))
    if job is None or job.user_id != session.user_id:
        raise HTTPException(status_code=404, detail="Job not found")
    jobs = dict(session.job_ids or {})
    jobs[skill] = str(job.id)
    session.job_ids = jobs
    flag_modified(session, "job_ids")

    attempt = await db.scalar(select(Attempt).where(Attempt.job_id == job.id))
    bands = dict(session.skill_bands or {})
    if attempt and attempt.overall_band is not None:
        bands[skill] = attempt.overall_band

    if skill == "writing_task1":
        session.current_skill = "writing"
    elif skill == "writing":
        session.current_skill = "speaking"
    elif skill in SKILL_ORDER and SKILL_ORDER.index(skill) < len(SKILL_ORDER) - 1:
        session.current_skill = SKILL_ORDER[SKILL_ORDER.index(skill) + 1]
    elif skill == "speaking":
        session.current_skill = "done"

    bands = _recompute_overall(session, bands)
    if _four_skills_ready(bands, jobs) and all(
        isinstance(bands.get(k), (int, float)) for k in SKILL_ORDER
    ):
        session.status = "completed"
        session.current_skill = "done"
    return session


@router.get("/blueprints", response_model=list[MockBlueprintOut])
async def list_blueprints(
    module: str | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[MockBlueprintOut]:
    query = select(MockBlueprint).where(MockBlueprint.review_status == "published")
    if module:
        query = query.where(MockBlueprint.module == module)
    rows = (await db.scalars(query.order_by(MockBlueprint.title))).all()
    return [_blueprint_out(row) for row in rows if row]


@router.get("/sessions", response_model=list[MockSessionOut])
async def list_sessions(
    status: str | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[MockSessionOut]:
    query = select(MockSession).where(MockSession.user_id == user.id)
    if status:
        query = query.where(MockSession.status == status)
    rows = (await db.scalars(query.order_by(MockSession.updated_at.desc()).limit(20))).all()
    out: list[MockSessionOut] = []
    for session in rows:
        blueprint = await db.get(MockBlueprint, session.blueprint_id) if session.blueprint_id else None
        out.append(_session_out(session, blueprint))
    return out


@router.post("/sessions", response_model=MockSessionOut)
async def start_session(
    body: MockSessionCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MockSessionOut:
    blueprint = None
    if body.blueprint_id:
        blueprint = await db.get(MockBlueprint, UUID(body.blueprint_id))
    if blueprint is None:
        blueprint = await next_mock_blueprint(db, user, module=body.module)
    if blueprint is None:
        raise HTTPException(status_code=404, detail="No mock blueprint for this module")
    session = MockSession(
        user_id=user.id,
        blueprint_id=blueprint.id,
        module=blueprint.module,
        status="in_progress",
        current_skill="listening",
        job_ids={"_started_at": datetime.now(UTC).isoformat(), "_writing_sec": 60 * 60},
        skill_bands={},
    )
    db.add(session)
    await db.commit()
    await db.refresh(session)
    return _session_out(session, blueprint)


@router.get("/sessions/{session_id}", response_model=MockSessionOut)
async def get_session(
    session_id: UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MockSessionOut:
    session = await db.get(MockSession, session_id)
    if session is None or session.user_id != user.id:
        raise HTTPException(status_code=404, detail="Mock session not found")
    blueprint = await db.get(MockBlueprint, session.blueprint_id) if session.blueprint_id else None
    return _session_out(session, blueprint)


@router.post("/sessions/{session_id}/attach/{skill}", response_model=MockSessionOut)
async def attach_job(
    session_id: UUID,
    skill: str,
    job_id: str,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MockSessionOut:
    session = await db.get(MockSession, session_id)
    if session is None or session.user_id != user.id:
        raise HTTPException(status_code=404, detail="Mock session not found")
    if session.status == "abandoned":
        raise HTTPException(status_code=400, detail="Mock session was abandoned")
    await apply_job_to_session(db, session=session, skill=skill, job_id=job_id)
    await db.commit()
    await db.refresh(session)
    blueprint = await db.get(MockBlueprint, session.blueprint_id) if session.blueprint_id else None
    return _session_out(session, blueprint)


@router.post("/sessions/{session_id}/abandon", response_model=MockSessionOut)
async def abandon_session(
    session_id: UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MockSessionOut:
    session = await db.get(MockSession, session_id)
    if session is None or session.user_id != user.id:
        raise HTTPException(status_code=404, detail="Mock session not found")
    if session.status == "completed":
        raise HTTPException(status_code=400, detail="Completed mocks cannot be abandoned")
    jobs = dict(session.job_ids or {})
    jobs["_abandoned_at"] = datetime.now(UTC).isoformat()
    session.job_ids = jobs
    flag_modified(session, "job_ids")
    session.status = "abandoned"
    session.current_skill = "done"
    await db.commit()
    await db.refresh(session)
    blueprint = await db.get(MockBlueprint, session.blueprint_id) if session.blueprint_id else None
    return _session_out(session, blueprint)


@router.post("/sessions/{session_id}/refresh", response_model=MockSessionOut)
async def refresh_bands(
    session_id: UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> MockSessionOut:
    session = await db.get(MockSession, session_id)
    if session is None or session.user_id != user.id:
        raise HTTPException(status_code=404, detail="Mock session not found")
    bands = dict(session.skill_bands or {})
    jobs = dict(session.job_ids or {})
    for skill, job_id in jobs.items():
        if skill in META_JOB_KEYS or not _is_job_uuid(job_id):
            continue
        job = await db.get(EvaluationJob, UUID(job_id))
        if not job:
            continue
        attempt = await db.scalar(select(Attempt).where(Attempt.job_id == job.id))
        if attempt and attempt.overall_band is not None:
            bands[skill] = attempt.overall_band
    bands = _recompute_overall(session, bands)
    if session.status != "abandoned" and all(isinstance(bands.get(k), (int, float)) for k in SKILL_ORDER):
        session.status = "completed"
        session.current_skill = "done"
    await db.commit()
    await db.refresh(session)
    blueprint = await db.get(MockBlueprint, session.blueprint_id) if session.blueprint_id else None
    return _session_out(session, blueprint)
