"use client";

import { useEffect, useMemo, useState } from "react";
import { api } from "@/lib/api";
import type { EvaluationSummary, StudyPlanItem } from "@/lib/types";
import { Button, Chip } from "@/components/ui/Button";
import { ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";
import { drillHref } from "@/lib/labels";

const LESSONS = [
  {
    id: "listening-form-map",
    skill: "Listening",
    title: "Forms, notes and maps",
    body: "Section 1 is usually a form: names, numbers, dates, and spelling. Write exactly what you hear. Section 2 often labels a plan — read the legend first, then click as the recording moves. Each section plays once in exam mode.",
    href: "/app/listening?qtype=diagram_label&start=1",
  },
  {
    id: "listening-mcq",
    skill: "Listening",
    title: "Multiple choice while listening",
    body: "Underline the difference between options before the audio starts. Answers often paraphrase the recording. If two options seem right, wait for the contrast word (but, however, actually).",
    href: "/app/listening?qtype=multiple_choice&start=1",
  },
  {
    id: "reading-ng",
    skill: "Reading",
    title: "True / False / Not Given",
    body: "TFNG tests information in the passage. Not Given means the text does not decide the statement — do not use outside knowledge. Matching headings: each heading is used once.",
    href: "/app/reading?qtype=tfng&start=1",
  },
  {
    id: "reading-ynng",
    skill: "Reading",
    title: "Yes / No / Not Given",
    body: "YNNG is the writer’s view, not a fact hunt. Yes means the passage states that claim. No means the writer says the opposite. Not Given means the writer never decides.",
    href: "/app/reading?qtype=ynng&start=1",
  },
  {
    id: "reading-headings",
    skill: "Reading",
    title: "Matching headings",
    body: "Read the whole paragraph, not the first line. A name in the opening sentence is often a distractor. Cross off used headings so two paragraphs cannot share one numeral.",
    href: "/app/reading?qtype=matching_headings&start=1",
  },
  {
    id: "reading-summary",
    skill: "Reading",
    title: "Summary and note completion",
    body: "Summaries follow passage order and the word limit on the paper. Copy the word you see, not a synonym you prefer. If the gap is a noun, do not add an article the key omits.",
    href: "/app/reading?qtype=summary_completion&start=1",
  },
  {
    id: "writing-task1-overview",
    skill: "Writing",
    title: "Task 1 overview",
    body: "Academic Task 1 needs a clear overview of the main trend or comparison — not a list of every number. Group data; quote two or three standout figures. Aim for 150+ words.",
    href: "/app/writing?task=task1",
  },
  {
    id: "writing-task2-position",
    skill: "Writing",
    title: "Task 2 clear position",
    body: "State a position in the introduction and keep it through the conclusion. Each body paragraph needs one controlling idea plus an example. Aim for 250+ words; under-length caps the band.",
    href: "/app/writing?task=task2",
  },
  {
    id: "writing-coherence",
    skill: "Writing",
    title: "Coherence without filler linkers",
    body: "Prefer clear topic sentences over “Firstly / Moreover / In conclusion” stacks. Refer back with this / these + noun. Examiners reward logic, not decoration.",
    href: "/app/writing",
  },
  {
    id: "speaking-part1",
    skill: "Speaking",
    title: "Part 1 short answers",
    body: "Answer the question, then add one reason or example. Avoid one-word replies and memorised speeches. Keep going for 10–20 seconds per question.",
    href: "/app/speaking",
  },
  {
    id: "speaking-part2",
    skill: "Speaking",
    title: "Part 2 long turn",
    body: "Use the one-minute prep to note who / what / when / why. Cover every bullet on the cue card. Speak for the full two minutes — silence costs fluency marks.",
    href: "/app/speaking",
  },
  {
    id: "speaking-part3",
    skill: "Speaking",
    title: "Part 3 discussion",
    body: "Compare, speculate, and justify. Use hedges (might, tends to) when you are not stating a fact. Develop each answer with a reason and a brief example.",
    href: "/app/speaking",
  },
  {
    id: "mock-strategy",
    skill: "Full mock",
    title: "Sitting a four-skill mock",
    body: "Order is fixed: Listening → Reading → Writing → Speaking. Do not skip ahead. Refresh scores after each paper. Abandon only if you must — submitted skills still appear in Attempts.",
    href: "/app/mock",
  },
  {
    id: "vocab-loop",
    skill: "Vocabulary",
    title: "Reuse language from feedback",
    body: "Writing and Speaking reports push upgrades into a spaced-repetition deck. Review due cards before the next timed sit so new lexis shows up under pressure.",
    href: "/app/vocab",
  },
];

const SKILLS = ["All", "Listening", "Reading", "Writing", "Speaking", "Full mock", "Vocabulary"] as const;

export default function CoachPage() {
  const [plan, setPlan] = useState<StudyPlanItem[]>([]);
  const [recent, setRecent] = useState<EvaluationSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [filter, setFilter] = useState<(typeof SKILLS)[number]>("All");
  const [reloadToken, setReloadToken] = useState(0);

  useEffect(() => {
    setLoading(true);
    setError("");
    Promise.all([api.studyPlan(), api.listEvaluations("?limit=8")])
      .then(([items, rows]) => {
        setPlan(items.filter((item) => item.status !== "done").slice(0, 6));
        setRecent(rows);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load coach data"))
      .finally(() => setLoading(false));
  }, [reloadToken]);

  const lessons = useMemo(
    () => (filter === "All" ? LESSONS : LESSONS.filter((lesson) => lesson.skill === filter)),
    [filter],
  );

  if (loading) return <PageSkeleton />;
  if (error && plan.length === 0 && recent.length === 0) {
    return (
      <ErrorCard message={error}>
        <Button onClick={() => setReloadToken((value) => value + 1)}>Try again</Button>
      </ErrorCard>
    );
  }

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow="Coach"
        title="Band-boost studio"
        lede="Short lessons for the official task types, then drills from your last reports. Vocabulary upgrades from Writing and Speaking land in the spaced-repetition deck."
        action={
          <Button href="/app/vocab" variant="secondary">
            Review vocabulary
          </Button>
        }
      />

      <div className="card section-gap">
        <h2>Open drills</h2>
        {plan.length === 0 ? (
          <p className="muted">Finish a scored paper and the coach will add timed drills here.</p>
        ) : (
          plan.map((item) => (
            <div className="plan-item" key={item.id}>
              <strong>{item.title}</strong>
              <p className="muted">{item.detail}</p>
              <Button href={drillHref(item)} size="sm">
                Start drill
              </Button>
            </div>
          ))
        )}
      </div>

      <div className="chip-row">
        {SKILLS.map((skill) => (
          <Chip key={skill} selected={filter === skill} onClick={() => setFilter(skill)}>
            {skill}
          </Chip>
        ))}
      </div>

      <div className="grid-2">
        {lessons.map((lesson) => (
          <article className="lesson-card" key={lesson.id}>
            <p className="eyebrow">{lesson.skill}</p>
            <h2>{lesson.title}</h2>
            <p className="muted">{lesson.body}</p>
            <Button href={lesson.href} size="sm" variant="secondary">
              Practise this
            </Button>
          </article>
        ))}
      </div>

      {recent.length > 0 && (
        <div className="card">
          <h2>Recent sits</h2>
          {recent.slice(0, 4).map((item) => (
            <p key={item.id} className="muted">
              {item.skill} · {item.overall_band != null ? `band ${item.overall_band.toFixed(1)}` : item.status}
            </p>
          ))}
          <Button href="/app/attempts" variant="ghost" size="sm">
            All attempts
          </Button>
        </div>
      )}
    </div>
  );
}
