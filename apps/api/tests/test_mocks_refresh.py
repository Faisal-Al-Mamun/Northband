"""Mock session helpers — refresh must ignore metadata keys in job_ids."""

from uuid import uuid4

from app.routers.mocks import META_JOB_KEYS, _four_skills_ready, _is_job_uuid


def test_metadata_keys_are_not_job_uuids():
    assert not _is_job_uuid("_started_at")
    assert not _is_job_uuid("_writing_sec")
    assert not _is_job_uuid("_abandoned_at")
    assert not _is_job_uuid(None)
    assert not _is_job_uuid(123)
    assert not _is_job_uuid("not-a-uuid")
    job_id = str(uuid4())
    assert _is_job_uuid(job_id)
    assert "_started_at" in META_JOB_KEYS


def test_four_skills_ready_requires_writing_pair():
    job = str(uuid4())
    bands = {"listening": 6.5, "reading": 7.0, "speaking": 6.0}
    jobs = {
        "listening": job,
        "reading": job,
        "speaking": job,
        "writing_task1": job,
        "_started_at": "2026-01-01T00:00:00+00:00",
    }
    assert not _four_skills_ready(bands, jobs)
    jobs["writing"] = job
    assert _four_skills_ready(bands, jobs)
