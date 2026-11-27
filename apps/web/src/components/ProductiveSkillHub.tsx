"use client";

import { useEffect, useState, type ComponentType } from "react";
import { useSearchParams } from "next/navigation";
import { api } from "@/lib/api";
import type { ProgressSummary } from "@/lib/types";
import { skillLabel } from "@/lib/labels";
import { Button, Chip } from "@/components/ui/Button";
import { ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";

export function ProductiveSkillHub({
  skill,
  Exam,
}: {
  skill: "writing" | "speaking";
  Exam: ComponentType;
}) {
  const search = useSearchParams();
  const deepLink =
    Boolean(search.get("mock")) ||
    Boolean(search.get("task")) ||
    Boolean(search.get("parent")) ||
    Boolean(search.get("item")) ||
    Boolean(search.get("prompt")) ||
    Boolean(search.get("study")) ||
    search.get("start") === "1";

  const [progress, setProgress] = useState<ProgressSummary | null>(null);
  const [module, setModule] = useState<"academic" | "general">("academic");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [reloadToken, setReloadToken] = useState(0);

  useEffect(() => {
    if (deepLink) return;
    setLoading(true);
    setError("");
    Promise.all([api.me(), api.progress()])
      .then(([profile, summary]) => {
        setModule(profile.preferred_module);
        setProgress(summary);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load this skill"))
      .finally(() => setLoading(false));
  }, [deepLink, reloadToken]);

  if (deepLink) return <Exam />;

  if (loading) {
    return (
      <div className="section-gap">
        <PageHeader
          eyebrow={skillLabel(skill)}
          title={`${skillLabel(skill)} studio`}
          lede="Choose a timed paper, then review criteria with quoted evidence."
        />
        <PageSkeleton />
      </div>
    );
  }

  if (error) {
    return (
      <ErrorCard message={error}>
        <Button onClick={() => setReloadToken((value) => value + 1)}>Try again</Button>
      </ErrorCard>
    );
  }

  const skillRow = progress?.skills.find((row) => row.skill === skill);
  const isWriting = skill === "writing";

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow={skillLabel(skill)}
        title={`${skillLabel(skill)} studio`}
        lede={
          isWriting
            ? "Academic and General Training Task 1 and Task 2. Four criteria, quoted evidence, exam-length ceilings."
            : "Parts 1–3 or a full interview. Record under exam timing, or paste a transcript for practice feedback."
        }
        action={
          <Button href={`/app/${skill}?start=1`} size="lg">
            {isWriting ? "Start Writing paper" : "Start Speaking"}
          </Button>
        }
      />

      <div className="stat-row">
        <div className="card stat-card">
          <p className="label">Latest band</p>
          <p className="stat-value">
            {skillRow?.latest_band != null ? skillRow.latest_band.toFixed(1) : "—"}
          </p>
          <p className="muted">{skillRow?.attempt_count ?? 0} sits · practice estimate</p>
        </div>
        <div className="card stat-card">
          <p className="label">Module</p>
          <p className="stat-value-sm">{module === "academic" ? "Academic" : "General Training"}</p>
          <div className="chip-row">
            <Chip
              selected={module === "academic"}
              onClick={() => {
                setModule("academic");
                void api.updateMe({ preferred_module: "academic" }).catch(() => undefined);
              }}
            >
              Academic
            </Chip>
            <Chip
              selected={module === "general"}
              onClick={() => {
                setModule("general");
                void api.updateMe({ preferred_module: "general" }).catch(() => undefined);
              }}
            >
              General Training
            </Chip>
          </div>
        </div>
        <div className="card stat-card">
          <p className="label">Next focus</p>
          <p className="stat-value-sm">{progress?.next_focus || "Sit a paper to get a coach focus"}</p>
          <Button href="/app/coach" size="sm" variant="secondary">
            Open Coach
          </Button>
        </div>
      </div>

      <div className="grid-2">
        {isWriting ? (
          <>
            <div className="card section-gap">
              <h2>Task 1</h2>
              <p className="muted">
                {module === "academic"
                  ? "Describe a chart, graph, map, or process. Aim for 150+ words in about 20 minutes."
                  : "Write a letter. Cover every bullet. Aim for 150+ words."}
              </p>
              <Button href="/app/writing?task=task1&start=1">Open Task 1</Button>
            </div>
            <div className="card section-gap">
              <h2>Task 2</h2>
              <p className="muted">Essay with a clear position. Aim for 250+ words in about 40 minutes. Under-length caps the band.</p>
              <Button href="/app/writing?task=task2&start=1">Open Task 2</Button>
            </div>
            <div className="card section-gap">
              <h2>Full Writing paper</h2>
              <p className="muted">Task 1 then Task 2 in one 60-minute sitting — the exam shape.</p>
              <Button href="/app/writing?start=1">Start full paper</Button>
            </div>
          </>
        ) : (
          <>
            <div className="card section-gap">
              <h2>Full interview</h2>
              <p className="muted">Parts 1–3 in one sit: interview, cue-card long turn, then discussion.</p>
              <Button href="/app/speaking?start=1">Start full test</Button>
            </div>
            <div className="card section-gap">
              <h2>Part practice</h2>
              <p className="muted">Drill one part when you want shorter feedback loops.</p>
              <div className="btn-row wrap">
                <Button href="/app/speaking?task=part1&start=1" variant="secondary" size="sm">
                  Part 1
                </Button>
                <Button href="/app/speaking?task=part2&start=1" variant="secondary" size="sm">
                  Part 2
                </Button>
                <Button href="/app/speaking?task=part3&start=1" variant="secondary" size="sm">
                  Part 3
                </Button>
              </div>
            </div>
          </>
        )}
        <div className="card section-gap">
          <h2>In a full mock</h2>
          <p className="muted">
            {isWriting
              ? "Writing follows Listening and Reading. Task 1 is one third of the Writing band; Task 2 is two thirds."
              : "Speaking is the last skill in the mock. Record if you can — transcript-only is practice feedback."}
          </p>
          <Button href="/app/mock" variant="secondary">
            Open full mock
          </Button>
        </div>
      </div>
    </div>
  );
}
