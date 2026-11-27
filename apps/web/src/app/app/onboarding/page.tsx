"use client";

import { FormEvent, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";
import { Button, Chip } from "@/components/ui/Button";
import { ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";

export default function OnboardingPage() {
  const router = useRouter();
  const [module, setModule] = useState<"academic" | "general">("academic");
  const [target, setTarget] = useState(7);
  const [examDate, setExamDate] = useState("");
  const [goal, setGoal] = useState<"mock" | "skills" | "band">("skills");
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .me()
      .then((profile) => {
        setModule(profile.preferred_module);
        if (profile.target_band != null) setTarget(profile.target_band);
        if (profile.exam_date) setExamDate(profile.exam_date.slice(0, 10));
        if (profile.target_band != null) {
          router.replace("/app");
        }
      })
      .catch(() => setError("Could not load your profile."))
      .finally(() => setLoading(false));
  }, [router]);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setPending(true);
    setError("");
    try {
      await api.updateMe({
        preferred_module: module,
        target_band: target,
        exam_date: examDate || null,
      });
      try {
        window.localStorage.setItem("nb-onboarding-goal", goal);
      } catch {
        /* private mode */
      }
      if (goal === "mock") router.push("/app/mock");
      else if (goal === "band") router.push("/app/writing");
      else router.push("/app/listening");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save your plan");
      setPending(false);
    }
  }

  if (loading) return <PageSkeleton />;
  if (error && !pending) {
    return (
      <ErrorCard message={error}>
        <Button href="/app" variant="secondary">
          Skip for now
        </Button>
      </ErrorCard>
    );
  }

  return (
    <div className="section-gap onboarding">
      <PageHeader
        eyebrow="Welcome"
        title="Set your IELTS plan"
        lede="Two minutes now so Listening, Reading, Writing, Speaking, and full mocks match the paper you will sit."
      />
      <form className="card section-gap" onSubmit={onSubmit}>
        <div>
          <p className="label">Which module?</p>
          <div className="chip-row">
            <Chip selected={module === "academic"} onClick={() => setModule("academic")}>
              Academic
            </Chip>
            <Chip selected={module === "general"} onClick={() => setModule("general")}>
              General Training
            </Chip>
          </div>
          <p className="helper">
            Academic is for university entry. General Training is for work or migration. Listening and Speaking are
            shared; Reading and Writing differ.
          </p>
        </div>

        <label>
          Target band
          <input
            type="number"
            min={4}
            max={9}
            step={0.5}
            value={target}
            onChange={(event) => setTarget(Number(event.target.value))}
            required
          />
          <span className="helper">Half bands from 4.0 to 9.0. You can change this later in Settings.</span>
        </label>

        <label>
          Exam date (optional)
          <input type="date" value={examDate} onChange={(event) => setExamDate(event.target.value)} />
          <span className="helper">Progress builds a weekly plan that tightens as the date approaches.</span>
        </label>

        <div>
          <p className="label">Where do you want to start?</p>
          <div className="chip-row">
            <Chip selected={goal === "skills"} onClick={() => setGoal("skills")}>
              Skill practice
            </Chip>
            <Chip selected={goal === "mock"} onClick={() => setGoal("mock")}>
              Full mock
            </Chip>
            <Chip selected={goal === "band"} onClick={() => setGoal("band")}>
              Writing band check
            </Chip>
          </div>
        </div>

        {error && <p className="error">{error}</p>}
        <div className="btn-row">
          <Button type="submit" loading={pending}>
            Start practising
          </Button>
          <Button
            type="button"
            variant="ghost"
            onClick={async () => {
              setPending(true);
              try {
                await api.updateMe({
                  preferred_module: module,
                  target_band: target || 7,
                  exam_date: examDate || null,
                });
                router.push("/app/listening");
              } catch {
                router.push("/app");
              }
            }}
          >
            Skip
          </Button>
        </div>
      </form>
    </div>
  );
}
