"use client";

import { Suspense, useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";
import type { NextPaper } from "@/lib/types";
import { formatClock, recommendedMinutes, wordCount, writingChecks } from "@/lib/labels";
import { formatWritingPrompt } from "@/lib/examPrompt";
import { findTaskVisual, normalizeTaskVisual, visualFeatureLabels, type TaskVisualSpec } from "@/lib/taskVisuals";
import { Button, Chip } from "@/components/ui/Button";
import { PageHeader, PageSkeleton } from "@/components/ui/PageHeader";
import { ExamPrompt } from "@/components/ExamPrompt";
import { ProductiveSkillHub } from "@/components/ProductiveSkillHub";

const bank = {
  academic: {
    task1: formatWritingPrompt({
      topic:
        "The chart below shows the percentage of households in owned and rented accommodation in England and Wales between 1918 and 2011.",
      instruction: "Summarise the information by selecting and reporting the main features, and make comparisons where relevant.",
    }),
    task2: formatWritingPrompt({
      topic:
        "Some people believe that unpaid community service should be a compulsory part of high school programmes. To what extent do you agree or disagree?",
      instruction:
        "Give reasons for your answer and include any relevant examples from your own knowledge or experience.",
    }),
  },
  general: {
    task1: formatWritingPrompt({
      topic:
        "You recently stayed in a hotel and had several problems with the room and service. Write a letter to the hotel manager.",
      bulletLead: "In your letter:",
      bullets: [
        "describe the problems",
        "explain how they affected your stay",
        "say what you would like the manager to do",
      ],
    }),
    task2: formatWritingPrompt({
      topic:
        "In many countries, people are living longer. What problems does this cause for individuals and society? What measures could be taken to address these problems?",
      instruction:
        "Give reasons for your answer and include any relevant examples from your own knowledge or experience.",
    }),
  },
};

function WritingExam() {
  const router = useRouter();
  const [module, setModule] = useState<"academic" | "general">("academic");
  const [task, setTask] = useState<"task1" | "task2">("task2");
  const [fullPaper, setFullPaper] = useState(false);
  const [prompt, setPrompt] = useState(bank.academic.task2);
  const [editingPrompt, setEditingPrompt] = useState(false);
  const [essay, setEssay] = useState("");
  const [error, setError] = useState("");
  const [paperError, setPaperError] = useState("");
  const [pending, setPending] = useState(false);
  const [running, setRunning] = useState(false);
  const [awaitingStart, setAwaitingStart] = useState(false);
  const [remaining, setRemaining] = useState(recommendedMinutes("writing", "task2") * 60);
  const [spellcheck, setSpellcheck] = useState(false);
  const [parentId, setParentId] = useState<string | undefined>();
  const [studyItemId, setStudyItemId] = useState<string | undefined>();
  const [mockSessionId, setMockSessionId] = useState<string | null>(null);
  const [mockTask2, setMockTask2] = useState<string>("");
  const [bankItemId, setBankItemId] = useState<string | undefined>();
  const [paperMeta, setPaperMeta] = useState<NextPaper | null>(null);
  const [paperVisual, setPaperVisual] = useState<TaskVisualSpec | null>(null);
  const promptLocked = useRef(false);
  const submittedRef = useRef(false);
  const paperSeq = useRef(0);
  const keepClockRef = useRef(false);
  const target = task === "task1" ? 150 : 250;
  const words = wordCount(essay);
  const liveVisual =
    paperVisual ||
    (task === "task1" ? findTaskVisual(prompt, { skill: "writing", task, module }) : null);
  const checks = writingChecks({
    text: essay,
    module,
    task,
    prompt,
    visualLabels: visualFeatureLabels(liveVisual),
    visual: liveVisual,
  });
  const minutes = recommendedMinutes("writing", fullPaper ? "full" : task);

  function applyPaper(paper: NextPaper, nextModule: "academic" | "general", nextTask: "task1" | "task2") {
    setPrompt(paper.prompt || bank[nextModule][nextTask]);
    setBankItemId(paper.id || undefined);
    setPaperMeta(paper);
    setPaperVisual(
      normalizeTaskVisual(paper.visual) ||
        findTaskVisual(paper.prompt, { skill: "writing", task: nextTask, module: nextModule }),
    );
    setEditingPrompt(false);
    try {
      const saved = window.sessionStorage.getItem(`nb-write-${paper.id || "local"}-${nextTask}`);
      setEssay(saved || "");
    } catch {
      setEssay("");
    }
  }

  async function loadPaper(nextModule: "academic" | "general", nextTask: "task1" | "task2", excludeId?: string) {
    const seq = ++paperSeq.current;
    setPaperError("");
    try {
      const paper = await api.nextPrompt("writing", nextTask, nextModule, excludeId);
      if (seq !== paperSeq.current) return;
      if (paper.task && paper.task !== nextTask) {
        /* requested Task 1 must never render a Task 2 essay */
      } else if (paper.prompt) {
        applyPaper(paper, nextModule, nextTask);
        return;
      }
    } catch (err) {
      if (seq !== paperSeq.current) return;
      setPaperError(err instanceof Error ? err.message : "Could not load a bank paper");
    }
    if (seq !== paperSeq.current) return;
    setPrompt(bank[nextModule][nextTask]);
    setBankItemId(undefined);
    setPaperMeta(null);
    setPaperVisual(null);
  }

  function chooseModule(next: "academic" | "general") {
    if (mockSessionId) return;
    promptLocked.current = false;
    setModule(next);
    void loadPaper(next, fullPaper ? "task1" : task);
  }

  function chooseTask(next: "task1" | "task2") {
    if (mockSessionId) return;
    promptLocked.current = false;
    setFullPaper(false);
    setTask(next);
    void loadPaper(module, next);
  }

  function chooseFullPaper() {
    if (mockSessionId) return;
    promptLocked.current = false;
    setFullPaper(true);
    setTask("task1");
    setEssay("");
    setRemaining(recommendedMinutes("writing", "full") * 60);
    void loadPaper(module, "task1");
  }

  useEffect(() => {
    api
      .me()
      .then((user) => setModule(user.preferred_module))
      .catch(() => undefined);
    const params = new URLSearchParams(window.location.search);
    const queryPrompt = params.get("prompt");
    const queryTask = params.get("task");
    const queryParent = params.get("parent");
    const queryItem = params.get("item");
    const queryMock = params.get("mock");
    const initialTask = queryTask === "task1" || queryTask === "task2" ? queryTask : "task2";
    if (queryTask === "task1" || queryTask === "task2") setTask(queryTask);
    if (queryPrompt) {
      setPrompt(queryPrompt);
      promptLocked.current = true;
      setEditingPrompt(false);
    }
    if (queryParent) setParentId(queryParent);
    if (queryItem) setStudyItemId(queryItem);
    if (queryMock) {
      setMockSessionId(queryMock);
      api
        .getMock(queryMock)
        .then((session) => {
          setModule(session.module === "general" ? "general" : "academic");
          setMockTask2(session.blueprint?.writing_task2_prompt || "");
          const doneTask1 = Boolean(session.job_ids?.writing_task1);
          const t2 = session.blueprint?.writing_task2_prompt;
          const t1 = session.blueprint?.writing_task1_prompt;
          const writeKey = `nb_mock_write_${queryMock}`;
          const storedWrite = Number(window.sessionStorage.getItem(writeKey) || 0);
          const resume = storedWrite > 0;
          const writeLeft = resume ? storedWrite : 60 * 60;
          if (doneTask1 && t2 && !queryPrompt) {
            setTask("task2");
            setPrompt(t2);
            promptLocked.current = true;
            setRemaining(writeLeft);
            setRunning(resume);
            setAwaitingStart(!resume);
            return;
          }
          if (t1 && !queryPrompt) {
            setTask("task1");
            setPrompt(t1);
            promptLocked.current = true;
            setRemaining(writeLeft);
            setRunning(resume);
            setAwaitingStart(!resume);
          }
        })
        .catch(() => undefined);
      return;
    }
    if (!queryPrompt) {
      api
        .me()
        .then((user) => {
          const nextModule = user.preferred_module;
          setModule(nextModule);
          return loadPaper(nextModule, initialTask);
        })
        .catch(() => loadPaper("academic", initialTask));
    }
  }, []);

  useEffect(() => {
    if (promptLocked.current) return;
    if (keepClockRef.current) {
      keepClockRef.current = false;
      return;
    }
    setRemaining(recommendedMinutes("writing", fullPaper ? "full" : task) * 60);
    setRunning(false);
  }, [module, task, fullPaper]);

  useEffect(() => {
    if (!running) return;
    const id = window.setInterval(() => setRemaining((value) => {
      const next = Math.max(0, value - 1);
      if (mockSessionId) window.sessionStorage.setItem(`nb_mock_write_${mockSessionId}`, String(next));
      return next;
    }), 1000);
    return () => window.clearInterval(id);
  }, [running]);

  useEffect(() => {
    if (submittedRef.current || pending) return;
    // Hand in whatever is on the page when time expires — under-length papers still get scored with exam ceilings.
    if (running && remaining <= 0 && essay.trim().length > 0) {
      submittedRef.current = true;
      setRunning(false);
      void submit();
    }
  }, [remaining, running, pending, essay]);

  useEffect(() => {
    try {
      window.sessionStorage.setItem(`nb-write-${bankItemId || "local"}-${task}`, essay);
    } catch {
      /* private mode */
    }
  }, [essay, bankItemId, task]);

  useEffect(() => {
    const dirty = essay.trim().length > 0;
    if (!dirty) return;
    const onLeave = (event: BeforeUnloadEvent) => {
      event.preventDefault();
      event.returnValue = "";
    };
    window.addEventListener("beforeunload", onLeave);
    return () => window.removeEventListener("beforeunload", onLeave);
  }, [essay]);

  async function submit() {
    setPending(true);
    setError("");
    try {
      const job = await api.createWriting({
        module,
        task,
        prompt,
        essay,
        parent_attempt_id: parentId,
        study_item_id: studyItemId,
        bank_item_id: bankItemId,
        mock_session_id: mockSessionId || undefined,
      });
      try {
        window.sessionStorage.removeItem(`nb-write-${bankItemId || "local"}-${task}`);
      } catch {
        /* private mode */
      }
      if (mockSessionId) {
        const attachAs = task === "task1" ? "writing_task1" : "writing";
        try {
          await api.attachMockJob(mockSessionId, attachAs, job.id);
        } catch {
          /* non-fatal */
        }
        if (task === "task1") {
          const next = mockTask2 || bank[module].task2;
          setEssay("");
          setTask("task2");
          setPrompt(next);
          promptLocked.current = true;
          const left = Math.max(0, remaining);
          window.sessionStorage.setItem(`nb_mock_write_${mockSessionId}`, String(left));
          setRemaining(left);
          setRunning(true);
          submittedRef.current = false;
          window.history.replaceState(null, "", `/app/writing?mock=${mockSessionId}&task=task2`);
          return;
        }
      }
      if (fullPaper && task === "task1") {
        keepClockRef.current = true;
        promptLocked.current = false;
        setEssay("");
        setTask("task2");
        setPaperMeta(null);
        setPaperVisual(null);
        submittedRef.current = false;
        void loadPaper(module, "task2");
        return;
      }
      router.push(`/app/results/${job.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not start evaluation");
    } finally {
      setPending(false);
    }
  }

  const showChart = module === "academic" && task === "task1";

  return (
    <div>
      <PageHeader
        eyebrow="Writing"
        title={
          fullPaper
            ? `Full paper · ${task === "task1" ? "Task 1" : "Task 2"}${paperMeta?.title ? ` · ${paperMeta.title}` : ""}`
            : paperMeta?.title
              ? `${task === "task1" ? "Task 1" : "Task 2"} · ${paperMeta.title}`
              : task === "task1"
                ? "Task 1"
                : "Task 2"
        }
        lede={`${module === "academic" ? "Academic" : "General Training"} · write at least ${target} words · ${fullPaper ? "60 minutes for both tasks · examiners recommend about 20 minutes for Task 1 and 40 for Task 2" : `${minutes} minutes`}. ${mockSessionId ? (task === "task1" ? "Task 2 follows this paper." : "Last writing task of the mock.") : fullPaper ? (task === "task1" ? "Task 2 uses the remaining time after you hand this in." : "Last task of this paper.") : paperMeta ? `${paperMeta.completed} done · ${paperMeta.remaining} new papers left in this bank.` : "Practice estimate — not an official IELTS score."}`}
      />
      {paperError && (
        <p className="error">
          {paperError} — using a starter prompt.{" "}
          <button type="button" className="inline-link" onClick={() => void loadPaper(module, fullPaper ? "task1" : task)}>
            Try again
          </button>
        </p>
      )}

      <div className="studio-bar">
        {!mockSessionId && (
        <div className="section-gap">
          <div>
            <p className="field-label">Module</p>
            <div className="chip-row">
              <Chip selected={module === "academic"} onClick={() => chooseModule("academic")}>
                Academic
              </Chip>
              <Chip selected={module === "general"} onClick={() => chooseModule("general")}>
                General Training
              </Chip>
            </div>
          </div>
          <div>
            <p className="field-label">Task</p>
            <div className="chip-row">
              <Chip selected={!fullPaper && task === "task1"} onClick={() => chooseTask("task1")}>
                Task 1
              </Chip>
              <Chip selected={!fullPaper && task === "task2"} onClick={() => chooseTask("task2")}>
                Task 2
              </Chip>
              <Chip selected={fullPaper} onClick={chooseFullPaper}>
                Full paper
              </Chip>
            </div>
          </div>
        </div>
        )}
        <div className={`timer${remaining <= 0 ? " is-over" : ""}`}>
          <span className="timer-readout" aria-live="polite">{formatClock(Math.max(0, remaining))}</span>
          {!mockSessionId && (
          <div className="btn-row">
            <Button variant="ghost" size="sm" onClick={() => setRunning((value) => !value)}>
              {running ? "Pause" : remaining === minutes * 60 ? "Start timer" : "Resume"}
            </Button>
            <Button
              variant="ghost"
              size="sm"
              onClick={() => {
                promptLocked.current = false;
                void loadPaper(module, task, bankItemId);
              }}
            >
              Next unused paper
            </Button>
          </div>
          )}
        </div>
      </div>

      {awaitingStart ? (
        <div className="card section-gap exam-start">
          <h2>Ready to start Writing?</h2>
          <p className="muted">
            You have 60 minutes for both tasks. You cannot pause. Task 1 is one third of the Writing band; Task 2 is
            two thirds. Recommended split: 20 minutes then 40.
          </p>
          <Button
            onClick={() => {
              setAwaitingStart(false);
              setRunning(true);
            }}
          >
            Start the paper
          </Button>
        </div>
      ) : (
      <div className={showChart ? "exam-stack" : "studio-grid"}>
        <ExamPrompt
          skill="writing"
          task={task}
          module={module}
          prompt={prompt}
          visual={paperVisual}
          editing={editingPrompt}
          onChange={mockSessionId ? undefined : setPrompt}
          onToggleEdit={mockSessionId ? undefined : () => setEditingPrompt((value) => !value)}
        />
        <div className="card section-gap">
          <label>
            Your answer
            <textarea
              className="exam-editor"
              value={essay}
              onChange={(event) => setEssay(event.target.value)}
              placeholder={
                task === "task1" && module === "general"
                  ? "Write your letter here."
                  : "Write your answer here."
              }
              maxLength={8000}
              spellCheck={spellcheck && !mockSessionId}
              autoCorrect={spellcheck && !mockSessionId ? "on" : "off"}
              autoCapitalize={spellcheck && !mockSessionId ? "sentences" : "off"}
              autoComplete="off"
            />
          </label>
          <div className="word-meter">
            <span className="helper">
              <strong className={words >= target ? "ok" : words > 0 ? "warn" : ""}>{words}</strong> words · {target}+
              expected
            </span>
            <Button onClick={submit} loading={pending} disabled={words < 20}>
              {mockSessionId && task === "task1"
                ? "Hand in Task 1"
                : fullPaper && task === "task1"
                  ? "Hand in Task 1"
                  : "Submit for scoring"}
            </Button>
          </div>
          <ul className="write-checks" aria-live="polite">
            <li className={checks.underLength ? "is-warn" : words >= target ? "is-ok" : ""}>
              {target}+ words{checks.underLength ? " — under the exam minimum" : ""}
            </li>
            {checks.overview != null && (
              <li className={checks.overview ? "is-ok" : words > 40 ? "is-warn" : ""}>
                {checks.overview ? "Overview language detected" : "Academic Task 1 needs a clear overview (no opinion)"}
              </li>
            )}
            {module === "academic" && task === "task1" && checks.missingVisualFeatures.length > 0 && words > 40 && (
              <li className="is-warn">
                Mention every category or stage ({checks.missingVisualFeatures.length} still thin)
              </li>
            )}
            {module === "academic" && task === "task1" && checks.inventedFigures.length > 0 && (
              <li className="is-warn">
                Use only figures from the chart or diagram ({checks.inventedFigures.slice(0, 3).join(", ")})
              </li>
            )}
            {module === "academic" && task === "task1" && checks.missingChartFigures && (
              <li className="is-warn">
                Select and report figures from the chart or table — an overview alone is not enough
              </li>
            )}
            {module === "academic" && task === "task1" && checks.missingChartUnits && (
              <li className="is-warn">
                Keep the units with the figures — centimetres, hours, or percent, not bare numbers
              </li>
            )}
            {task === "task1" && words >= 160 && (
              <li className={checks.weakParagraphs ? "is-warn" : "is-ok"}>
                {checks.weakParagraphs
                  ? "Split Task 1 into an overview paragraph and a details paragraph"
                  : "Paragraphing looks exam-plausible"}
              </li>
            )}
            {module === "academic" && task === "task1" && (
              <li className={checks.task1PersonalOpinion ? "is-warn" : words > 40 ? "is-ok" : ""}>
                {checks.task1PersonalOpinion
                  ? "Academic Task 1 should not include personal opinion"
                  : "No personal opinion in the data report"}
              </li>
            )}
            {module === "general" && task === "task1" && (
              <li className={checks.missingBullets.length ? "is-warn" : words > 40 ? "is-ok" : ""}>
                {checks.missingBullets.length
                  ? `Cover every letter bullet (${checks.missingBullets.length} may be missing)`
                  : "Letter bullets look covered"}
              </li>
            )}
            {task === "task2" && (
              <li className={checks.paragraphs >= 4 ? "is-ok" : words > 80 ? "is-warn" : ""}>
                {checks.paragraphs >= 4 ? "Four paragraphs" : "Aim for four paragraphs: position, two reasons, close"}
              </li>
            )}
            {task === "task2" && checks.cannedEssay && (
              <li className="is-warn">Avoid memorised template phrases — answer this question, not a stored essay</li>
            )}
            {task === "task2" && checks.weakParagraphs && (
              <li className="is-warn">An exam-length Task 2 needs clear paragraphs, not one block</li>
            )}
            {task === "task2" && checks.hasConclusion === false && (
              <li className="is-warn">Close with a conclusion that restates your position</li>
            )}
            {task === "task2" && checks.colloquialEnglish && (
              <li className="is-warn">Keep Task 2 formal — avoid spoken forms like gonna or you know</li>
            )}
            {task === "task2" && checks.hasExamples === false && (
              <li className="is-warn">Add a clear example (for example / such as / a study)</li>
            )}
            {task === "task2" && checks.twoPartCovered != null && (
              <li className={checks.twoPartCovered ? "is-ok" : words > 80 ? "is-warn" : ""}>
                {checks.twoPartCovered
                  ? /outweigh|advantages and disadvantages/i.test(prompt)
                    ? "Both sides and a clear outweigh verdict"
                    : "Both parts of the question look covered"
                  : /outweigh|advantages and disadvantages/i.test(prompt)
                    ? "Name both sides and say which outweighs"
                    : "Two-part question: cover both sides or both tasks"}
              </li>
            )}
            {task === "task2" && checks.hasComplexSyntax === false && (
              <li className="is-warn">Use some complex sentences (because, although, which)</li>
            )}
            {module === "academic" && task === "task1" && checks.hasComparison === false && (
              <li className="is-warn">Make comparisons where relevant — contrast the main features</li>
            )}
            {module === "academic" && task === "task1" && checks.hasProcessSequence === false && (
              <li className="is-warn">Describe the stages in order — first, then, finally</li>
            )}
            {module === "general" && task === "task1" && checks.letterOpened === false && (
              <li className="is-warn">Open the letter (Dear … or Hi …)</li>
            )}
            {module === "general" && task === "task1" && checks.letterSignedOff === false && (
              <li className="is-warn">Close the letter (Yours sincerely / faithfully, or an informal sign-off)</li>
            )}
            {module === "general" && task === "task1" && checks.letterRegisterOk != null && (
              <li className={checks.letterRegisterOk ? "is-ok" : words > 40 ? "is-warn" : ""}>
                {checks.letterRegisterOk
                  ? checks.letterRegisterExpected === "informal"
                    ? "Informal register looks right for a friend"
                    : "Formal register looks right for this reader"
                  : checks.letterRegisterExpected === "informal"
                    ? "This is a letter to a friend — avoid Dear Sir / Yours faithfully"
                    : "This reader expects a formal letter — open with purpose, close sincerely"}
              </li>
            )}
            {task === "task2" && checks.offTopic && (
              <li className="is-warn">The essay looks off-topic for this question</li>
            )}
            {task === "task2" && checks.copiedQuestion && (
              <li className="is-warn">Rewrite the question in your own words — examiners do not award copying</li>
            )}
            {task === "task2" && checks.opinionPresent != null && (
              <li className={checks.opinionPresent ? "is-ok" : words > 80 ? "is-warn" : ""}>
                {checks.opinionPresent
                  ? "A personal position is visible"
                  : "Opinion essay: say how far you agree"}
              </li>
            )}
          </ul>
          {words > 0 && words < target && (
            <p className="muted">The exam expects at least {target} words. You can still submit, but the Task score may be limited.</p>
          )}
          {!mockSessionId && (
            <label className="spell-toggle">
              <input
                type="checkbox"
                checked={spellcheck}
                onChange={(event) => setSpellcheck(event.target.checked)}
              />
              Allow spellcheck (computer-delivered IELTS does not)
            </label>
          )}
          {remaining <= 0 && !essay.trim() && (
            <p className="error">Time is up. Type at least a few words so the paper can be handed in.</p>
          )}
          {error && <p className="error">{error}</p>}
        </div>
      </div>
      )}
    </div>
  );
}

export default function WritingPage() {
  return (
    <Suspense fallback={<PageSkeleton />}>
      <ProductiveSkillHub skill="writing" Exam={WritingExam} />
    </Suspense>
  );
}
