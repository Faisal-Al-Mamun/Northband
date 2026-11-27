"use client";

import { useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { api } from "@/lib/api";
import type { ContentSetSummary, ProgressSummary } from "@/lib/types";
import { moduleLabel, qtypeLabel, skillLabel } from "@/lib/labels";
import { Button, Chip } from "@/components/ui/Button";
import { EmptyState, ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";
import { ObjectivePractice } from "@/components/ObjectivePractice";

const LISTENING_TYPES = [
  { id: "form_completion", label: "Forms & notes", href: "/app/listening?qtype=form_completion&start=1" },
  { id: "diagram_label", label: "Maps & diagrams", href: "/app/listening?qtype=diagram_label&start=1" },
  { id: "multiple_choice", label: "Multiple choice", href: "/app/listening?qtype=multiple_choice&start=1" },
];

const READING_TYPES = [
  { id: "tfng", label: "True / False / NG", href: "/app/reading?qtype=tfng&start=1" },
  { id: "ynng", label: "Yes / No / NG", href: "/app/reading?qtype=ynng&start=1" },
  { id: "matching_headings", label: "Matching headings", href: "/app/reading?qtype=matching_headings&start=1" },
  { id: "summary_completion", label: "Summary completion", href: "/app/reading?qtype=summary_completion&start=1" },
];

export function SkillHub({ skill }: { skill: "listening" | "reading" }) {
  const router = useRouter();
  const search = useSearchParams();
  const deepLink =
    Boolean(search.get("mock")) ||
    Boolean(search.get("set")) ||
    Boolean(search.get("qtype")) ||
    search.get("start") === "1";

  const [module, setModule] = useState<"academic" | "general">("academic");
  const [sets, setSets] = useState<ContentSetSummary[]>([]);
  const [progress, setProgress] = useState<ProgressSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [reloadToken, setReloadToken] = useState(0);

  useEffect(() => {
    if (deepLink) return;
    setLoading(true);
    setError("");
    Promise.all([
      api.me(),
      api.progress(),
      api.listContentSets(skill),
    ])
      .then(([profile, summary, rows]) => {
        setModule(profile.preferred_module);
        setProgress(summary);
        const filtered =
          skill === "reading"
            ? rows.filter((row) => row.module === profile.preferred_module || row.module === "shared")
            : rows;
        setSets(filtered);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load this skill"))
      .finally(() => setLoading(false));
  }, [skill, deepLink, reloadToken]);

  if (deepLink) {
    return <ObjectivePractice skill={skill} />;
  }

  if (loading) {
    return (
      <div className="section-gap">
        <PageHeader
          eyebrow={skillLabel(skill)}
          title={skill === "listening" ? "Listening studio" : "Reading studio"}
          lede="Choose a full paper, a question-type drill, or continue where you left off."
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
  const weakType = progress?.weakest_qtype;
  const moduleSets =
    skill === "reading"
      ? sets.filter((item) => item.module === module || item.module === "shared")
      : sets;
  const exams = moduleSets.filter((item) => item.kind !== "drill");
  const drills = moduleSets.filter((item) => item.kind === "drill");
  const typeLinks = skill === "listening" ? LISTENING_TYPES : READING_TYPES;
  const tip =
    skill === "listening"
      ? "Computer-delivered Listening has no transfer time. Type as you listen; each section plays once in exam mode."
      : "A full Academic or GT paper is 60 minutes. Highlight freely, flag doubts, and hand in before the clock hits zero.";

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow={skillLabel(skill)}
        title={skill === "listening" ? "Listening studio" : "Reading studio"}
        lede={tip}
        action={
          <Button href={`/app/${skill}?start=1`} size="lg">
            Start next paper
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
          <p className="label">Papers in bank</p>
          <p className="stat-value">{exams.length}</p>
          <p className="muted">{drills.length} drills · {moduleLabel(module)}</p>
        </div>
        <div className="card stat-card">
          <p className="label">Weakest focus</p>
          <p className="stat-value-sm">
            {weakType && progress?.weakest_skill === skill ? qtypeLabel(weakType) : "Sit a paper to find it"}
          </p>
          {weakType && progress?.weakest_skill === skill ? (
            <Button href={`/app/${skill}?qtype=${encodeURIComponent(weakType)}&start=1`} size="sm" variant="secondary">
              Drill this
            </Button>
          ) : (
            <p className="muted">Coach uses your misses after the first scorecard.</p>
          )}
        </div>
      </div>

      <div className="grid-2">
        <div className="card section-gap">
          <h2>Full exam paper</h2>
          <p className="muted">
            {skill === "listening"
              ? "Four sections, 40 questions, one play per recording. Marked from the answer key."
              : "Three passages (Academic) or GT sections, 40 questions, 60 minutes. Marked from the answer key."}
          </p>
          {skill === "reading" && (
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
          )}
          <div className="btn-row">
            <Button href={`/app/${skill}?start=1`}>Open exam mode</Button>
            <Button href="/app/mock" variant="secondary">
              Sit in a full mock
            </Button>
          </div>
        </div>
        <div className="card section-gap">
          <h2>Question-type drills</h2>
          <p className="muted">Short packs for the formats that cost the most marks.</p>
          <div className="btn-row wrap">
            {typeLinks.map((item) => (
              <Button key={item.id} href={item.href} variant="secondary" size="sm">
                {item.label}
              </Button>
            ))}
          </div>
        </div>
      </div>

      <div className="card section-gap">
        <h2>How to use this skill</h2>
        <ol className="pipeline compact">
          <li>
            <span className="pipeline-step">1</span>
            <div>
              <h3>Exam conditions</h3>
              <p className="muted">Timer on, no pause. Build the stamina the real paper demands.</p>
            </div>
          </li>
          <li>
            <span className="pipeline-step">2</span>
            <div>
              <h3>Review the answer sheet</h3>
              <p className="muted">See every miss with a tip. Add weak vocabulary from Writing/Speaking in Vocab.</p>
            </div>
          </li>
          <li>
            <span className="pipeline-step">3</span>
            <div>
              <h3>Drill the weak type</h3>
              <p className="muted">Then re-sit a full paper and watch the raw score move.</p>
            </div>
          </li>
        </ol>
        <div className="btn-row">
          <Button href="/app/coach" variant="ghost">
            Coach lessons
          </Button>
          <Button href="/app/attempts" variant="ghost">
            Past attempts
          </Button>
        </div>
      </div>

      {exams.length === 0 && (
        <EmptyState title="No published papers yet" body="Seed the content bank on the API, then refresh.">
          <Button onClick={() => setReloadToken((value) => value + 1)}>Refresh</Button>
        </EmptyState>
      )}

      {exams.length > 0 && (
        <div className="card section-gap">
          <h2>Pick a specific paper</h2>
          <div className="set-picker">
            {exams.slice(0, 8).map((item) => (
              <button
                key={item.id}
                type="button"
                className="set-chip"
                onClick={() => router.push(`/app/${skill}?set=${item.id}&start=1`)}
              >
                <strong>{item.title}</strong>
                <span>
                  {item.question_count} questions · {moduleLabel(item.module)}
                </span>
              </button>
            ))}
          </div>
          {exams.length > 8 && (
            <Button href={`/app/${skill}?start=1`} variant="secondary" size="sm">
              Browse all {exams.length} papers
            </Button>
          )}
        </div>
      )}
    </div>
  );
}
