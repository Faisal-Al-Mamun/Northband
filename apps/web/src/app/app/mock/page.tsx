"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { MockBlueprint, MockSession } from "@/lib/types";
import { formatClock, moduleLabel, skillLabel, statusLabel } from "@/lib/labels";
import { Button, Chip } from "@/components/ui/Button";
import { ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";

const ORDER = ["listening", "reading", "writing", "speaking"] as const;
const MOCK_LEDE =
  "Sit the papers in order: Listening, Reading, Writing (Task 1 then Task 2), then Speaking. Writing overall weights Task 1 as one third and Task 2 as two thirds, then half-bands. Overall is the mean of the four skills, rounded to the nearest 0.5. Practice estimate only.";

export default function MockPage() {
  const [module, setModule] = useState<"academic" | "general">("academic");
  const [blueprints, setBlueprints] = useState<MockBlueprint[]>([]);
  const [session, setSession] = useState<MockSession | null>(null);
  const [history, setHistory] = useState<MockSession[]>([]);
  const [loading, setLoading] = useState(true);
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");
  const [elapsed, setElapsed] = useState(0);
  const [clockOn, setClockOn] = useState(false);
  const [reloadToken, setReloadToken] = useState(0);

  useEffect(() => {
    const saved = window.localStorage.getItem("nb-mock-active");
    setLoading(true);
    api
      .me()
      .then((profile) => {
        setModule(profile.preferred_module);
      })
      .catch(() => undefined)
      .then(() => Promise.all([api.listMocks("in_progress"), api.listMocks()]))
      .then(([activeRows, allRows]) => {
        setHistory(
          allRows.filter((row) => row.status === "completed" || row.status === "abandoned").slice(0, 8),
        );
        if (activeRows[0]) {
          window.localStorage.setItem("nb-mock-active", activeRows[0].id);
          return activeRows[0];
        }
        return saved ? api.getMock(saved).catch(() => null) : null;
      })
      .then((active) => {
        if (active && active.status === "in_progress") setSession(active);
        else {
          setSession(null);
          window.localStorage.removeItem("nb-mock-active");
        }
      })
      .catch(() => {
        window.localStorage.removeItem("nb-mock-active");
      })
      .finally(() => setLoading(false));
  }, [reloadToken]);

  useEffect(() => {
    setError("");
    api
      .listMockBlueprints(module)
      .then(setBlueprints)
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load blueprints"));
  }, [module, reloadToken]);

  async function start(blueprintId?: string) {
    setPending(true);
    setError("");
    try {
      const next = await api.startMock({ module, blueprint_id: blueprintId });
      setSession(next);
      window.localStorage.setItem("nb-mock-active", next.id);
      window.sessionStorage.removeItem(`nb_mock_start_${next.id}`);
      setElapsed(0);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not start mock");
    } finally {
      setPending(false);
    }
  }

  useEffect(() => {
    if (!session) return;
    const apiStart = session.job_ids?._started_at
      ? Date.parse(String(session.job_ids._started_at))
      : NaN;
    const storedRaw = window.sessionStorage.getItem(`nb_mock_start_${session.id}`);
    const stored = Number.isFinite(apiStart) ? apiStart : storedRaw ? Number(storedRaw) : NaN;
    if (!Number.isFinite(stored)) {
      setElapsed(0);
      setClockOn(false);
      return;
    }
    setClockOn(true);
    const tick = () => setElapsed(Math.max(0, Math.floor((Date.now() - stored) / 1000)));
    tick();
    const id = window.setInterval(tick, 1000);
    return () => window.clearInterval(id);
  }, [session?.id]);

  function beginSkill(skill: string) {
    if (!session) return;
    if (!window.sessionStorage.getItem(`nb_mock_start_${session.id}`)) {
      window.sessionStorage.setItem(`nb_mock_start_${session.id}`, String(Date.now()));
      setElapsed(0);
      setClockOn(true);
    }
    window.location.assign(hrefFor(skill));
  }

  async function refresh() {
    if (!session) return;
    setPending(true);
    setError("");
    try {
      const next = await api.refreshMock(session.id);
      setSession(next);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not refresh scores");
    } finally {
      setPending(false);
    }
  }

  async function abandon() {
    if (!session) return;
    if (!window.confirm("Abandon this mock? Your submitted skill scores stay in Attempts, but the session will end.")) {
      return;
    }
    setPending(true);
    setError("");
    try {
      await api.abandonMock(session.id);
      window.localStorage.removeItem("nb-mock-active");
      window.sessionStorage.removeItem(`nb_mock_start_${session.id}`);
      setSession(null);
      setReloadToken((value) => value + 1);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not abandon mock");
    } finally {
      setPending(false);
    }
  }

  if (loading) {
    return (
      <div className="section-gap">
        <PageHeader eyebrow="Full mock" title="Four-skill mock" lede={MOCK_LEDE} />
        <PageSkeleton />
      </div>
    );
  }
  if (error && !blueprints.length && !session) {
    return (
      <ErrorCard message={error}>
        <Button onClick={() => setReloadToken((value) => value + 1)}>Try again</Button>
        <Button href="/app" variant="secondary">
          Home
        </Button>
      </ErrorCard>
    );
  }

  const current = session?.current_skill || "listening";
  const currentIndex = ORDER.indexOf(current as (typeof ORDER)[number]);
  const hrefFor = (skill: string) => {
    if (!session) return "/app";
    if (skill === "listening") return `/app/listening?mock=${session.id}&start=1`;
    if (skill === "reading") return `/app/reading?mock=${session.id}&start=1`;
    if (skill === "writing") return `/app/writing?mock=${session.id}`;
    return `/app/speaking?mock=${session.id}`;
  };
  const skillComplete = (skill: string) => {
    if (!session) return false;
    if (skill === "writing") return Boolean(session.job_ids?.writing);
    return Boolean(session.job_ids?.[skill]);
  };
  const completed = session?.status === "completed";

  return (
    <div className="section-gap">
      <PageHeader eyebrow="Full mock" title="Four-skill mock" lede={MOCK_LEDE} />

      {!session && (
      <div className="chip-row">
        <Chip selected={module === "academic"} onClick={() => setModule("academic")}>
          Academic
        </Chip>
        <Chip selected={module === "general"} onClick={() => setModule("general")}>
          General Training
        </Chip>
      </div>
      )}

      {!session ? (
        <div className="section-gap">
          <div className="card section-gap">
            <h2>Choose a blueprint</h2>
            <p className="muted">
              After you finish a mock, the next unused paper is offered first. Writing and speaking prompts rotate from
              the bank; Listening and Reading stay on published sets with answer keys.
            </p>
            <Button onClick={() => start()} loading={pending}>
              Start next unused mock
            </Button>
            {blueprints.length === 0 ? (
              <p className="muted">No published blueprints for {moduleLabel(module)}.</p>
            ) : (
              blueprints.slice(0, 12).map((bp) => (
                <div className="plan-item" key={bp.id}>
                  <strong>{bp.title}</strong>
                  <p className="muted">{moduleLabel(bp.module)}</p>
                  <Button onClick={() => start(bp.id)} loading={pending} variant="secondary">
                    Start this mock
                  </Button>
                </div>
              ))
            )}
            {error && <p className="error">{error}</p>}
          </div>
          {history.length > 0 && (
            <div className="card section-gap">
              <h2>Past mocks</h2>
              {history.map((row) => {
                const listenJob = row.job_ids?.listening;
                return (
                  <div className="plan-item" key={row.id}>
                    <strong>{row.blueprint?.title || "Mock"}</strong>
                    <p className="muted">
                      {statusLabel(row.status)}
                      {row.overall_band != null ? ` · overall ${Number(row.overall_band).toFixed(1)}` : ""}
                      {row.confidence != null ? ` · confidence ${(row.confidence * 100).toFixed(0)}%` : ""}
                    </p>
                    <div className="btn-row">
                      {typeof listenJob === "string" && !listenJob.startsWith("_") && (
                        <Button href={`/app/results/${listenJob}`} size="sm" variant="secondary">
                          Listening results
                        </Button>
                      )}
                      {row.job_ids?.reading && typeof row.job_ids.reading === "string" && (
                        <Button href={`/app/results/${row.job_ids.reading}`} size="sm" variant="ghost">
                          Reading
                        </Button>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      ) : (
        <div className="section-gap">
          <div className="card">
            <h2>{session.blueprint?.title || (completed ? "Mock complete" : "Mock in progress")}</h2>
            <p className="muted">
              Status: {statusLabel(session.status)} · current:{" "}
              {current === "done" || completed ? "Complete" : skillLabel(current)}
            </p>
            <p className="timer-readout" aria-live="polite">
              {clockOn
                ? `Mock clock ${formatClock(elapsed)} elapsed · official shape ~2h 45m (L 30 + R 60 + W 60 + S 14)`
                : "Clock starts when you begin Listening. Official shape ~2h 45m (L 30 + R 60 + W 60 + S 14)."}
            </p>
            {session.overall_band != null && (
              <p>
                Overall estimate <strong>{session.overall_band.toFixed(1)}</strong>
                {session.confidence != null
                  ? ` · confidence ${(session.confidence * 100).toFixed(0)}%`
                  : ""}
              </p>
            )}
            {error && <p className="error">{error}</p>}
            <div className="btn-row">
              <Button onClick={refresh} variant="secondary" loading={pending}>
                Refresh scores
              </Button>
              {!completed && (
                <Button onClick={abandon} variant="ghost" loading={pending}>
                  Abandon mock
                </Button>
              )}
              <Button href="/app" variant="ghost">
                Home
              </Button>
            </div>
          </div>
          {completed && (
            <div className="card section-gap">
              <h2>Mock report</h2>
              <p className="muted">
                Four-skill mean with Writing Task 1×⅓ + Task 2×⅔. Practice estimate only — not an official IELTS result.
              </p>
              <div className="preview-grid">
                {ORDER.map((skill) => (
                  <div key={skill}>
                    <span>{skillLabel(skill)}</span>
                    <strong>
                      {session.skill_bands?.[skill] != null
                        ? Number(session.skill_bands[skill]).toFixed(1)
                        : "—"}
                    </strong>
                  </div>
                ))}
              </div>
            </div>
          )}
          <div className="grid-2">
            {ORDER.map((skill) => {
              const band = session.skill_bands?.[skill];
              const jobId =
                skill === "writing"
                  ? session.job_ids?.writing || session.job_ids?.writing_task1
                  : session.job_ids?.[skill];
              const index = ORDER.indexOf(skill);
              const isCurrent = current === skill;
              const locked = !completed && current !== "done" && (currentIndex < 0 || index > currentIndex);
              const done = skillComplete(skill);
              const resultHref =
                typeof jobId === "string" && !jobId.startsWith("_") ? `/app/results/${jobId}` : null;
              return (
                <div className="card" key={skill}>
                  <h3>{skillLabel(skill)}</h3>
                  <p className="muted">
                    {band != null ? `Band ${Number(band).toFixed(1)}` : done ? "Submitted" : "Not completed"}
                    {isCurrent && !completed ? " · up next" : locked ? " · sit the earlier papers first" : ""}
                    {skill === "writing" && session.job_ids?.writing_task1 && !session.job_ids?.writing
                      ? " · Task 2 remaining (Task 2 is two-thirds of the Writing band)"
                      : skill === "writing" && session.job_ids?.writing
                        ? " · Task 1 is 1/3, Task 2 is 2/3"
                        : ""}
                  </p>
                  <div className="btn-row">
                    {done || completed ? (
                      resultHref ? (
                        <Button href={resultHref} variant="secondary" size="sm">
                          Review results
                        </Button>
                      ) : (
                        <Button disabled size="sm" variant="secondary">
                          Awaiting score
                        </Button>
                      )
                    ) : (
                      <Button
                        onClick={() => beginSkill(skill)}
                        variant={isCurrent ? "primary" : "secondary"}
                        size="sm"
                        disabled={locked}
                      >
                        {isCurrent ? "Start" : "Open"}
                      </Button>
                    )}
                    {resultHref && !done && (
                      <Button href={resultHref} variant="ghost" size="sm">
                        Results
                      </Button>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
