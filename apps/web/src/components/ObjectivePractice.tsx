"use client";

import { Fragment, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";
import type { ContentQuestion, ContentSetDetail, ContentSetSummary, NextSet } from "@/lib/types";
import { answerAllowsNumber, formatClock, matchesDrill, moduleLabel, qtypeInstruction, qtypeLabel, wordCount } from "@/lib/labels";
import { unansweredFrom as nextUnanswered } from "@/lib/examNav";
import { Button, Chip } from "@/components/ui/Button";
import { EmptyState, ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";
import { ListeningDesk } from "@/components/ListeningDesk";
import {
  ExamDiagram,
  ExamFlow,
  ExamForm,
  ExamFormRow,
  ExamMap,
  ExamNotes,
  ExamNotesRow,
  ExamTableFrame,
  asString,
  clusterItems,
  isFilled,
  uniqueMatching,
  usedChoices,
  type AnswerValue,
  type DiagramSpec,
  type FlowSpec,
  type FormSpec,
  type NotesSpec,
  type MapPlace,
  type MapSpec,
  type TableSpec,
} from "@/components/exam/QuestionTypes";

type Mode = "exam" | "practice";

function splitChoice(choice: string, index: number) {
  const roman = choice.trim().match(/^(x|ix|iv|v?i{0,3})\s+(.+)$/i);
  if (roman && roman[1] && /[ivx]/i.test(roman[1])) {
    return { letter: roman[1].toLowerCase(), text: roman[2] };
  }
  const match = choice.trim().match(/^([A-Ha-h])(?:[).:\-]|)\s+(.*)$/);
  if (match) return { letter: match[1].toUpperCase(), text: match[2] };
  const lead = choice.trim().match(/^([A-Ha-h])\b(.*)$/);
  if (lead && lead[2]) return { letter: lead[1].toUpperCase(), text: lead[2].trim() };
  return { letter: String.fromCharCode(65 + index), text: choice };
}

function storedAnswer(qtype: string, letter: string, text: string) {
  if (qtype === "tfng" || qtype === "ynng") return text;
  return letter;
}

function isChoiceQuestion(qtype: string, choices: string[]) {
  return (
    choices.length > 0 ||
    [
      "mcq",
      "mcq_multi",
      "tfng",
      "ynng",
      "matching",
      "matching_headings",
      "matching_features",
      "matching_information",
      "matching_sentence_endings",
      "diagram_label",
      "map_label",
    ].includes(qtype)
  );
}

function escapeRegExp(value: string) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function StemText({
  stem,
  blank,
  mark,
}: {
  stem: string;
  blank?: ReactNode;
  mark?: (text: string) => ReactNode;
}) {
  const paint = mark || ((text: string) => text);
  const parts = stem.split(/_{2,}/);
  if (parts.length === 1) return <>{paint(stem)}</>;
  return (
    <>
      {parts.map((part, index) => (
        <Fragment key={`${part}-${index}`}>
          {paint(part)}
          {index < parts.length - 1 &&
            (blank ?? <span className="blank-gap" aria-label="blank" />)}
        </Fragment>
      ))}
    </>
  );
}

function hasInlineBlank(stem: string) {
  return /_{2,}/.test(stem);
}

function wordLimitLabel(limit: number, qtype: string) {
  const base = `${limit} word${limit === 1 ? "" : "s"} max`;
  return answerAllowsNumber(qtype) ? `${base} and/or a number` : base;
}

function groupQuestions(questions: ContentQuestion[]) {
  const groups: { qtype: string; start: number; end: number; items: ContentQuestion[] }[] = [];
  for (const question of questions) {
    const last = groups[groups.length - 1];
    if (last && last.qtype === question.qtype) {
      last.items.push(question);
      last.end = question.number;
      continue;
    }
    groups.push({
      qtype: question.qtype,
      start: question.number,
      end: question.number,
      items: [question],
    });
  }
  return groups;
}

function AnswerInput({
  question,
  value,
  onChange,
  locked,
  compact = false,
  taken = new Set(),
}: {
  question: ContentQuestion;
  value: AnswerValue;
  onChange: (next: AnswerValue) => void;
  locked: boolean;
  compact?: boolean;
  taken?: Set<string>;
}) {
  const choices = question.options?.choices || [];
  const textValue = asString(value);
  if (isChoiceQuestion(question.qtype, choices)) {
    const options =
      choices.length > 0
        ? choices
        : question.qtype === "ynng"
          ? ["Yes", "No", "Not Given"]
          : ["True", "False", "Not Given"];
    const unique = uniqueMatching(question.qtype, question.options);
    const selectCount = question.qtype === "mcq_multi" ? Number(question.options?.select || 2) : 1;
    const picked = textValue
      .split(/[,;/\s]+/)
      .map((item) => item.trim().toUpperCase())
      .filter(Boolean);
    return (
      <div
        className="option-list"
        role={selectCount > 1 ? "group" : "radiogroup"}
        aria-label={`Question ${question.number}${selectCount > 1 ? `, choose ${selectCount}` : ""}`}
      >
        {selectCount > 1 ? (
          <p className="muted">Choose {selectCount} letters. Either order is marked.</p>
        ) : null}
        {options.map((choice, index) => {
          const { letter, text } = splitChoice(choice, index);
          const stored = storedAnswer(question.qtype, letter, text);
          const selected =
            selectCount > 1
              ? picked.includes(letter) || picked.includes(stored)
              : textValue === stored ||
                textValue === letter ||
                textValue === choice ||
                textValue.toLowerCase() === text.toLowerCase();
          const hideLetter = question.qtype === "tfng" || question.qtype === "ynng";
          const blocked = unique && !selected && (taken.has(stored) || taken.has(letter));
          const full = selectCount > 1 && !selected && picked.length >= selectCount;
          return (
            <button
              key={`${letter}-${text}`}
              type="button"
              className={`option-row${selected ? " is-on" : ""}`}
              role={selectCount > 1 ? "checkbox" : "radio"}
              aria-checked={selected}
              disabled={locked || blocked || full}
              onClick={() => {
                if (locked || blocked || full) return;
                if (selectCount <= 1) {
                  onChange(stored);
                  return;
                }
                const next = selected ? picked.filter((item) => item !== letter) : [...picked, letter];
                onChange(Array.from(new Set(next)).sort().join(","));
              }}
            >
              {!hideLetter && <span className="option-letter">{letter}</span>}
              <span>{text}{blocked ? " · used" : full ? " · pick two only" : ""}</span>
            </button>
          );
        })}
      </div>
    );
  }
  const allowsNumber = answerAllowsNumber(question.qtype);
  const words = wordCount(textValue, allowsNumber);
  const over = Boolean(question.word_limit && words > question.word_limit);
  const limitPhrase = question.word_limit
    ? `NO MORE THAN ${question.word_limit} WORD${question.word_limit === 1 ? "" : "S"}${allowsNumber ? " AND/OR A NUMBER" : ""}`
    : "";
  return (
    <span className="answer-wrap">
      <input
        className={`answer-field${compact ? " is-blank" : ""}${over ? " is-over" : ""}`}
        value={textValue}
        disabled={locked}
        onChange={(event) => onChange(event.target.value)}
        placeholder={compact ? "" : limitPhrase || "Your answer"}
        aria-label={`Answer for question ${question.number}`}
        aria-invalid={over}
      />
      {over && (
        <span className="word-over" role="status">
          Over the limit — {limitPhrase.toLowerCase()} — this mark will be wrong
        </span>
      )}
    </span>
  );
}

function highlightKey(body: string) {
  return `nb-hl-${body.length}-${body.slice(0, 32).replace(/\s+/g, " ")}`;
}

function useTextHighlights(storageKey: string) {
  const [highlights, setHighlights] = useState<string[]>([]);
  const skipSave = useRef(true);

  useEffect(() => {
    if (typeof window === "undefined") return;
    skipSave.current = true;
    try {
      const raw = window.sessionStorage.getItem(storageKey);
      const parsed = raw ? JSON.parse(raw) : [];
      setHighlights(Array.isArray(parsed) ? parsed.filter((item) => typeof item === "string") : []);
    } catch {
      setHighlights([]);
    }
  }, [storageKey]);

  useEffect(() => {
    if (skipSave.current) {
      skipSave.current = false;
      return;
    }
    try {
      window.sessionStorage.setItem(storageKey, JSON.stringify(highlights));
    } catch {
      /* private mode */
    }
  }, [storageKey, highlights]);

  function captureSelection() {
    const selected = window.getSelection()?.toString().replace(/\s+/g, " ").trim() || "";
    if (selected.length < 4 || selected.length > 220) return;
    setHighlights((prev) => (prev.includes(selected) ? prev : [...prev, selected]));
  }

  function renderMarked(text: string) {
    if (highlights.length === 0) return text;
    const pattern = new RegExp(`(${highlights.map(escapeRegExp).join("|")})`, "gi");
    return text.split(pattern).map((part, index) => {
      const hit = highlights.some((item) => item.toLowerCase() === part.toLowerCase());
      if (!hit) return <Fragment key={`${part}-${index}`}>{part}</Fragment>;
      return (
        <mark
          key={`${part}-${index}`}
          className="passage-mark"
          tabIndex={0}
          role="button"
          aria-label="Remove highlight"
          onClick={(event) => {
            event.stopPropagation();
            setHighlights((prev) => prev.filter((item) => item.toLowerCase() !== part.toLowerCase()));
          }}
          onKeyDown={(event) => {
            if (event.key === "Enter" || event.key === " ") {
              event.preventDefault();
              setHighlights((prev) => prev.filter((item) => item.toLowerCase() !== part.toLowerCase()));
            }
          }}
        >
          {part}
        </mark>
      );
    });
  }

  return { captureSelection, renderMarked };
}

function PassageBody({ body }: { body: string }) {
  const { captureSelection, renderMarked } = useTextHighlights(highlightKey(body));
  const paragraphs = body
    .split(/\n+/)
    .map((part) => part.trim())
    .filter(Boolean);

  return (
    <div className="passage-body" onMouseUp={captureSelection}>
      <p className="passage-hint muted">Select text to highlight — click a highlight to remove it. Same as computer-delivered IELTS.</p>
      {paragraphs.map((paragraph, index) => {
        const letter = String.fromCharCode(65 + index);
        return (
        <p key={`${index}-${paragraph.slice(0, 32)}`}>
          <span className="para-letter">
            <span className="sr-only">Paragraph </span>
            {letter}
          </span>
          {renderMarked(paragraph)}
        </p>
        );
      })}
    </div>
  );
}

export function ObjectivePractice({ skill }: { skill: "reading" | "listening" }) {
  const router = useRouter();
  const [module, setModule] = useState<"academic" | "general">("academic");
  const [sets, setSets] = useState<ContentSetSummary[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [nextSet, setNextSet] = useState<NextSet | null>(null);
  const [detail, setDetail] = useState<ContentSetDetail | null>(null);
  const [answers, setAnswers] = useState<Record<string, AnswerValue>>({});
  const [qtypeFocus, setQtypeFocus] = useState<string | null>(null);
  const [flagged, setFlagged] = useState<Record<string, boolean>>({});
  const [confirmBlanks, setConfirmBlanks] = useState(false);
  const [scratch, setScratch] = useState("");
  const [mode, setMode] = useState<Mode>("exam");
  const [remaining, setRemaining] = useState(0);
  const [running, setRunning] = useState(false);
  const [awaitingStart, setAwaitingStart] = useState(false);
  const [activeSectionId, setActiveSectionId] = useState<string | null>(null);
  const [focusQuestionId, setFocusQuestionId] = useState<string | null>(null);
  const [passageIndex, setPassageIndex] = useState(0);
  const [loading, setLoading] = useState(true);
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");
  const [reloadToken, setReloadToken] = useState(0);
  const mockSessionId =
    typeof window !== "undefined" ? new URLSearchParams(window.location.search).get("mock") : null;
  const submittedRef = useRef(false);
  const questionHl = useTextHighlights(`nb-qhl-${selectedId || "none"}`);

  useEffect(() => {
    api
      .me()
      .then((user) => setModule(user.preferred_module))
      .catch(() => undefined);
  }, []);

  useEffect(() => {
    setLoading(true);
    setError("");
    const search = typeof window !== "undefined" ? new URLSearchParams(window.location.search) : null;
    const mockId = search?.get("mock") || null;
    const wantedSet = search?.get("set");
    const wantedType = search?.get("qtype");
    if (wantedType) setQtypeFocus(wantedType);
    Promise.all([
      api.listContentSets(skill, skill === "listening" ? undefined : module),
      api.nextSet(skill, skill === "listening" ? undefined : module).catch(() => null),
      mockId ? api.getMock(mockId).catch(() => null) : Promise.resolve(null),
    ])
      .then(([rows, assigned, mock]) => {
        const ordered = [...rows].sort((a, b) => {
          const ak = a.kind === "drill" ? 1 : 0;
          const bk = b.kind === "drill" ? 1 : 0;
          if (ak !== bk) return ak - bk;
          return b.question_count - a.question_count;
        });
        setSets(ordered);
        setNextSet(assigned);
        const mockSetId =
          skill === "listening" ? mock?.blueprint?.listening_set_id : mock?.blueprint?.reading_set_id;
        if (mockSetId && ordered.some((item) => item.id === mockSetId)) {
          setSelectedId(mockSetId);
          return;
        }
        if (wantedSet && ordered.some((item) => item.id === wantedSet)) {
          setSelectedId(wantedSet);
          return;
        }
        if (wantedType) {
          const typed =
            ordered.find((item) => item.kind === "drill" && matchesDrill(item.slug, item.title, wantedType)) ||
            ordered.find((item) => item.kind === "drill");
          if (typed) {
            setSelectedId(typed.id);
            return;
          }
        }
        if (assigned?.id && ordered.some((item) => item.id === assigned.id)) {
          setSelectedId(assigned.id);
          return;
        }
        if (ordered[0]) setSelectedId(ordered[0].id);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load sets"))
      .finally(() => setLoading(false));
  }, [skill, module, reloadToken]);

  useEffect(() => {
    if (!selectedId) {
      setDetail(null);
      return;
    }
    let cancelled = false;
    api
      .getContentSet(selectedId, false)
      .then(async (set) => {
        if (cancelled) return;
        setDetail(set);
        setConfirmBlanks(false);
        setRunning(false);
        setAwaitingStart(false);
        setActiveSectionId(set.audio_assets[0]?.id ?? null);
        setPassageIndex(0);
        submittedRef.current = false;
        try {
          const raw = window.sessionStorage.getItem(`nb-exam-${set.id}`);
          const saved = raw ? JSON.parse(raw) : {};
          setAnswers(saved.answers && typeof saved.answers === "object" ? saved.answers : {});
          setFlagged(saved.flagged && typeof saved.flagged === "object" ? saved.flagged : {});
          setScratch(
            typeof saved.scratch === "string"
              ? saved.scratch
              : window.sessionStorage.getItem(`nb-notes-${set.id}`) || "",
          );
          const savedLeft = Number(saved.remaining);
          const resume =
            Number.isFinite(savedLeft) && savedLeft >= 0 && savedLeft < set.time_limit_sec - 2;
          setRemaining(
            Number.isFinite(savedLeft) && savedLeft >= 0
              ? Math.min(savedLeft, set.time_limit_sec)
              : set.time_limit_sec,
          );
          setAwaitingStart(!resume);
        } catch {
          setAnswers({});
          setFlagged({});
          setScratch("");
          setRemaining(set.time_limit_sec);
          setAwaitingStart(true);
        }
        if (mockSessionId) setMode("exam");
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not open set"));
    return () => {
      cancelled = true;
    };
  }, [selectedId, skill]);

  useEffect(() => {
    if (!running) return;
    const id = window.setInterval(() => setRemaining((value) => Math.max(0, value - 1)), 1000);
    return () => window.clearInterval(id);
  }, [running]);

  useEffect(() => {
    if (submittedRef.current || !detail) return;
    if (running && remaining <= 0) {
      submittedRef.current = true;
      setRunning(false);
      void submit(true);
    }
  }, [remaining, running, detail]);

  useEffect(() => {
    // Listening owns the exam clock via ListeningDesk (preview / first play).
    // Starting it when the paper unlocks would burn time while audio is still preparing.
    if (mode === "exam" && detail && !awaitingStart && skill !== "listening") setRunning(true);
    if (awaitingStart) setRunning(false);
  }, [mode, detail?.id, awaitingStart, skill]);

  useEffect(() => {
    if (!detail || submittedRef.current) return;
    try {
      window.sessionStorage.setItem(
        `nb-exam-${detail.id}`,
        JSON.stringify({ answers, flagged, scratch, remaining }),
      );
      window.sessionStorage.setItem(`nb-notes-${detail.id}`, scratch);
    } catch {
      /* private mode */
    }
  }, [detail?.id, answers, flagged, scratch, remaining]);

  const locked = mode === "exam" && remaining <= 0;
  const groups = useMemo(() => {
    if (!detail) return [];
    const sourceQuestions =
      skill === "reading" && detail.passages.length > 1
        ? detail.questions.filter((question) => question.passage_id === detail.passages[passageIndex]?.id)
        : detail.questions;
    if (skill !== "listening") return groupQuestions(sourceQuestions);
    const bySection: { qtype: string; start: number; end: number; items: ContentQuestion[] }[] = [];
    const assets = [...detail.audio_assets].sort((a, b) => a.order_index - b.order_index);
    for (const asset of assets) {
      const items = detail.questions.filter((question) => question.audio_asset_id === asset.id);
      if (!items.length) continue;
      bySection.push({
        qtype: asset.section_label,
        start: items[0].number,
        end: items[items.length - 1].number,
        items,
      });
    }
    const leftover = detail.questions.filter((question) => !question.audio_asset_id);
    if (leftover.length) {
      bySection.push(...groupQuestions(leftover));
    }
    return bySection.length ? bySection : groupQuestions(detail.questions);
  }, [detail, skill, passageIndex]);

  const progress = useMemo(() => {
    if (!detail) return 0;
    const filled = detail.questions.filter((q) => isFilled(answers[q.id])).length;
    return detail.questions.length ? Math.round((filled / detail.questions.length) * 100) : 0;
  }, [answers, detail]);

  const unanswered = useMemo(() => {
    if (!detail) return [];
    return detail.questions.filter((question) => !isFilled(answers[question.id]));
  }, [answers, detail]);

  function unansweredFrom(fromId: string | null | undefined, direction: 1 | -1) {
    if (!detail) return null;
    return nextUnanswered(detail.questions, unanswered, fromId ?? undefined, direction);
  }

  function scrollToQuestion(id: string) {
    if (detail) {
      const question = detail.questions.find((item) => item.id === id);
      if (question?.passage_id) {
        const idx = detail.passages.findIndex((passage) => passage.id === question.passage_id);
        if (idx >= 0) setPassageIndex(idx);
      }
    }
    setFocusQuestionId(id);
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.setTimeout(() => {
      const node = document.getElementById(`q-${id}`);
      node?.scrollIntoView({
        behavior: reduceMotion ? "auto" : "smooth",
        block: "center",
      });
      const field = node?.querySelector<HTMLElement>("input, textarea, select, button");
      field?.focus();
    }, 50);
  }

  function toggleFlag(id: string) {
    setFlagged((prev) => ({ ...prev, [id]: !prev[id] }));
  }

  useEffect(() => {
    function onKey(event: KeyboardEvent) {
      const target = event.target as HTMLElement | null;
      const typing = Boolean(
        target && (target.tagName === "INPUT" || target.tagName === "TEXTAREA" || target.isContentEditable),
      );
      if ((event.key === "n" || event.key === "N") && !typing && unanswered.length) {
        event.preventDefault();
        const next = unansweredFrom(focusQuestionId, event.shiftKey ? -1 : 1);
        if (next) scrollToQuestion(next.id);
        return;
      }
      if ((event.key === "f" || event.key === "F") && !typing) {
        const fromCard = target?.closest("[id^='q-']")?.id?.slice(2);
        const id = fromCard || focusQuestionId || unanswered[0]?.id || detail?.questions[0]?.id;
        if (id) {
          event.preventDefault();
          toggleFlag(id);
          setFocusQuestionId(id);
        }
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [unanswered, focusQuestionId, detail]);

  async function submit(force = false) {
    if (!detail) return;
    if (!force && unanswered.length > 0) {
      setConfirmBlanks(true);
      scrollToQuestion(unanswered[0].id);
      return;
    }
    setConfirmBlanks(false);
    setPending(true);
    setError("");
    try {
      const body = {
        content_set_id: detail.id,
        module: detail.module === "shared" ? module : detail.module,
        mode,
        answers,
        mock_session_id: mockSessionId || undefined,
      };
      const job =
        skill === "reading" ? await api.createReading(body) : await api.createListening(body);
      submittedRef.current = true;
      try {
        window.sessionStorage.removeItem(`nb-exam-${detail.id}`);
        window.sessionStorage.removeItem(`nb-notes-${detail.id}`);
      } catch {
        /* private mode */
      }
      if (mockSessionId) {
        try {
          await api.attachMockJob(mockSessionId, skill, job.id);
        } catch {
          /* non-fatal */
        }
      }
      router.push(`/app/results/${job.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Submit failed");
      setPending(false);
    }
  }

  if (loading) return <PageSkeleton />;
  if (error && !detail) {
    return (
      <ErrorCard message={error}>
        <Button onClick={() => setReloadToken((value) => value + 1)}>Try again</Button>
        <Button href="/app" variant="secondary">
          Home
        </Button>
      </ErrorCard>
    );
  }

  const questionPanel = detail ? (
    <div className="questions-pane" onMouseUp={questionHl.captureSelection}>
      <div className="paper-nav" role="navigation" aria-label="Question navigator">
        {detail.questions.map((question) => {
          const filled = isFilled(answers[question.id]);
          const isFlagged = Boolean(flagged[question.id]);
          return (
            <button
              key={question.id}
              type="button"
              className={`nav-dot${filled ? " is-filled" : ""}${isFlagged ? " is-flagged" : ""}`}
              onClick={() => scrollToQuestion(question.id)}
              title={`Question ${question.number}${filled ? " · answered" : " · unanswered"}${isFlagged ? " · flagged" : ""}`}
            >
              {question.number}
            </button>
          );
        })}
      </div>
      {confirmBlanks && unanswered.length > 0 && (
        <div className="blank-banner">
          <p>
            {unanswered.length} question{unanswered.length === 1 ? "" : "s"} still blank. In the exam those score zero.
          </p>
          <div className="btn-row">
            <Button size="sm" variant="secondary" onClick={() => scrollToQuestion(unanswered[0].id)}>
              Go to first blank
            </Button>
            <Button size="sm" onClick={() => void submit(true)} loading={pending}>
              Submit anyway
            </Button>
            <Button size="sm" variant="ghost" onClick={() => setConfirmBlanks(false)}>
              Keep answering
            </Button>
          </div>
        </div>
      )}
      {groups.map((group) => (
        <section
          className={`question-group${
            group.items.some((question) => question.audio_asset_id && question.audio_asset_id === activeSectionId)
              ? " is-live"
              : ""
          }`}
          key={`${group.qtype}-${group.start}`}
        >
          <header className="question-group-head">
            <h3>
              {skill === "listening" && /^section/i.test(group.qtype)
                ? `${group.qtype.replace(/section/i, "Section ")} · Questions ${group.start}${group.end !== group.start ? `–${group.end}` : ""}`
                : group.start === group.end
                  ? `Question ${group.start}`
                  : `Questions ${group.start}–${group.end}`}
            </h3>
            <p className="muted">
              {skill === "listening" && /^section/i.test(group.qtype)
                ? "Answer as you listen"
                : qtypeLabel(group.qtype)}
            </p>
          </header>
          {!(skill === "listening" && /^section/i.test(group.qtype)) && (
            <p className="q-instruction">
              {qtypeInstruction(group.qtype, skill, {
                unique: group.items.some((question) => uniqueMatching(question.qtype, question.options)),
              })}
            </p>
          )}
          {clusterItems(group.items).map((cluster, clusterIndex) => {
            const layout = cluster.layout;
            const takenBase = usedChoices(group.items, answers, "");
            const formSpec = layout?.kind === "form" ? (layout.spec as FormSpec) : null;
            const notesSpec = layout?.kind === "notes" ? (layout.spec as NotesSpec) : null;
            const mapSpec = layout?.kind === "map" ? (layout.spec as MapSpec) : null;
            const tableSpec = layout?.kind === "table" ? (layout.spec as TableSpec) : null;
            const flowSpec = layout?.kind === "flowchart" ? (layout.spec as FlowSpec) : null;
            const diagramSpec = layout?.kind === "diagram" ? (layout.spec as DiagramSpec) : null;
            return (
              <div key={`${group.qtype}-${clusterIndex}-${layout?.id || "plain"}`}>
                {formSpec && cluster.items.length > 1 ? (
                  <ExamForm title={formSpec.title}>
                    {cluster.items.map((question) => (
                      <ExamFormRow key={question.id} number={question.number} label={question.options?.form?.field || question.stem}>
                        <AnswerInput
                          question={question}
                          value={answers[question.id] || ""}
                          locked={locked}
                          compact
                          onChange={(next) => setAnswers((prev) => ({ ...prev, [question.id]: next }))}
                        />
                      </ExamFormRow>
                    ))}
                  </ExamForm>
                ) : null}
                {notesSpec && cluster.items.length > 1 ? (
                  <ExamNotes title={notesSpec.title}>
                    {cluster.items.map((question) => (
                      <ExamNotesRow key={question.id} number={question.number} label={question.options?.notes?.field || question.stem}>
                        <AnswerInput
                          question={question}
                          value={answers[question.id] || ""}
                          locked={locked}
                          compact
                          onChange={(next) => setAnswers((prev) => ({ ...prev, [question.id]: next }))}
                        />
                      </ExamNotesRow>
                    ))}
                  </ExamNotes>
                ) : null}
                {mapSpec?.places?.length ? (
                  <ExamMap
                    title={mapSpec.title}
                    places={mapSpec.places as MapPlace[]}
                    answers={answers}
                    items={cluster.items}
                    locked={locked}
                    onSelect={(questionId, placeId) =>
                      setAnswers((prev) => ({ ...prev, [questionId]: placeId }))
                    }
                  />
                ) : null}
                {tableSpec?.headers?.length ? (
                  <ExamTableFrame title={tableSpec.title} headers={tableSpec.headers}>
                    {cluster.items.map((question) => (
                      <tr key={question.id} id={`q-${question.id}`}>
                        <th scope="row">{question.options?.table?.row_label || question.stem}</th>
                        <td>
                          <AnswerInput
                            question={question}
                            value={answers[question.id] || ""}
                            locked={locked}
                            compact
                            onChange={(next) => setAnswers((prev) => ({ ...prev, [question.id]: next }))}
                          />
                        </td>
                      </tr>
                    ))}
                  </ExamTableFrame>
                ) : null}
                {flowSpec?.steps?.length ? <ExamFlow title={flowSpec.title} steps={flowSpec.steps} /> : null}
                {diagramSpec?.parts?.length ? <ExamDiagram title={diagramSpec.title} parts={diagramSpec.parts} /> : null}
                {((formSpec && cluster.items.length > 1) || (notesSpec && cluster.items.length > 1) || Boolean(mapSpec?.places?.length) || Boolean(tableSpec?.headers?.length))
                  ? cluster.items.map((question) => (
                      <div key={`flag-${question.id}`} className="sr-only">
                        Question {question.number}: {question.stem}
                      </div>
                    ))
                  : cluster.items.map((question) => {
                      const choices = question.options?.choices || [];
                      const isChoice = isChoiceQuestion(question.qtype, choices);
                      const stemHasBlank = hasInlineBlank(question.stem);
                      const inlineBlank = !isChoice && (stemHasBlank || skill === "listening");
                      const taken = uniqueMatching(question.qtype, question.options)
                        ? usedChoices(group.items, answers, question.id)
                        : takenBase;
                      const field = (
                        <AnswerInput
                          question={question}
                          value={answers[question.id] || ""}
                          locked={locked}
                          compact={inlineBlank}
                          taken={taken}
                          onChange={(next) => setAnswers((prev) => ({ ...prev, [question.id]: next }))}
                        />
                      );
                      return (
                        <article key={question.id} id={`q-${question.id}`} className={`question-card${flagged[question.id] ? " is-flagged" : ""}`}>
                          <div className={`question-stem${inlineBlank ? " has-blank" : ""}`}>
                            <span className="question-num">{question.number}</span>
                            <span>
                              <StemText
                                stem={question.stem}
                                blank={stemHasBlank ? field : undefined}
                                mark={questionHl.renderMarked}
                              />
                              {inlineBlank && !stemHasBlank ? field : null}
                              {question.word_limit && !inlineBlank ? (
                                <span className="word-limit"> ({wordLimitLabel(question.word_limit, question.qtype)})</span>
                              ) : null}
                            </span>
                            <button
                              type="button"
                              className={`flag-btn${flagged[question.id] ? " is-on" : ""}`}
                              onClick={() => toggleFlag(question.id)}
                              aria-pressed={Boolean(flagged[question.id])}
                              aria-label={`Flag question ${question.number}`}
                            >
                              {flagged[question.id] ? "Flagged" : "Flag"}
                            </button>
                          </div>
                          {!inlineBlank && field}
                        </article>
                      );
                    })}
              </div>
            );
          })}
        </section>
      ))}
      {error && <p className="error">{error}</p>}
      <nav className="q-review" aria-label="Question review">
        {detail.questions.map((question) => {
          const filled = isFilled(answers[question.id]);
          return (
            <button
              key={question.id}
              type="button"
              className={`q-review-btn${filled ? " is-filled" : ""}${flagged[question.id] ? " is-flagged" : ""}`}
              onClick={() => scrollToQuestion(question.id)}
              aria-label={`Question ${question.number}${filled ? ", answered" : ", blank"}${flagged[question.id] ? ", flagged" : ""}`}
            >
              {question.number}
            </button>
          );
        })}
      </nav>
      <label className="exam-notes">
        Notes (not marked — same as computer-delivered IELTS)
        <textarea
          value={scratch}
          onChange={(event) => setScratch(event.target.value)}
          maxLength={2000}
          placeholder="Keywords only. These notes are not submitted."
        />
      </label>
      <div className="btn-row sticky-actions">
        <Button onClick={() => void submit()} loading={pending} disabled={locked && progress === 0}>
          Submit for marking
        </Button>
        <Button href="/app" variant="ghost">
          Cancel
        </Button>
      </div>
    </div>
  ) : null;

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow={skill === "reading" ? "Reading" : "Listening"}
        title={detail?.title || (skill === "reading" ? "Reading" : "Listening")}
        lede={
          skill === "reading"
            ? "Read the passage, then answer the questions. Marks come from the answer key. Explanations appear after you submit."
            : detail
              ? `${detail.audio_assets.length || 4} section${(detail.audio_assets.length || 4) === 1 ? "" : "s"}, ${detail.questions.length} questions. Each recording plays once. Computer-delivered IELTS has no extra transfer time — type as you listen.`
              : "Four sections, 40 questions. Each recording plays once. Computer-delivered IELTS has no extra 10-minute transfer time — type as you listen."
        }
      />
      {nextSet && nextSet.total > 0 && (
        <p className="muted">
          {nextSet.recycled
            ? "You have sat every published set in this bank — this paper is a re-sit."
            : `${nextSet.completed} set${nextSet.completed === 1 ? "" : "s"} completed · ${nextSet.remaining} unused left. The next unused paper is selected for you.`}
        </p>
      )}

      <div className="chip-row">
        {skill === "reading" && (
          <>
            <Chip selected={module === "academic"} onClick={() => !mockSessionId && setModule("academic")} disabled={Boolean(mockSessionId)}>
              Academic
            </Chip>
            <Chip selected={module === "general"} onClick={() => !mockSessionId && setModule("general")} disabled={Boolean(mockSessionId)}>
              General Training
            </Chip>
          </>
        )}
        <Chip selected={mode === "practice"} onClick={() => !mockSessionId && setMode("practice")} disabled={Boolean(mockSessionId)}>
          Practice
        </Chip>
        <Chip selected={mode === "exam"} onClick={() => setMode("exam")}>
          Exam mode
        </Chip>
        {qtypeFocus ? (
          <Chip selected onClick={() => setQtypeFocus(null)}>
            {qtypeLabel(qtypeFocus)} drill
          </Chip>
        ) : null}
      </div>
      {skill === "listening" && (
        <p className="exam-note">
          You will hear each recording once. In exam mode, replay is locked. There is no paper-based transfer time on
          computer-delivered IELTS — write answers as the audio plays. Select question text to highlight. Press N for the
          next blank, F to flag.
        </p>
      )}
      {skill === "reading" && (
        <p className="exam-note">
          60 minutes on a full paper. No extra transfer time. Select text to highlight. Press N for the next blank, F to
          flag.
        </p>
      )}

      {sets.length === 0 ? (
        <EmptyState title="No published sets yet" body="Seed content on the API, then refresh.">
          <Button onClick={() => setReloadToken((value) => value + 1)}>Refresh papers</Button>
        </EmptyState>
      ) : (
        <div className="set-picker">
          {(["exam", "drill"] as const).map((kind) => {
            const rows = sets.filter((item) => (item.kind === "drill" ? "drill" : "exam") === kind);
            if (!rows.length) return null;
            return (
              <Fragment key={kind}>
                <p className="set-picker-label">{kind === "exam" ? "Exam papers" : "Skill drills"}</p>
                {rows.map((item) => (
                  <button
                    key={item.id}
                    type="button"
                    className={`set-chip${selectedId === item.id ? " is-on" : ""}`}
                    onClick={() => !mockSessionId && setSelectedId(item.id)}
                    disabled={Boolean(mockSessionId)}
                  >
                    <strong>{item.title}</strong>
                    <span>
                      {item.question_count} questions · {moduleLabel(item.module)}
                      {item.difficulty && item.difficulty !== "medium" ? ` · ${item.difficulty}` : ""}
                      {kind === "drill" ? " · drill" : ""}
                      {nextSet?.completed_ids.includes(item.id) ? " · sat" : nextSet?.id === item.id ? " · next" : ""}
                    </span>
                  </button>
                ))}
              </Fragment>
            );
          })}
        </div>
      )}

      {detail && awaitingStart && mode === "exam" && (
        <div className="card section-gap exam-start">
          <h2>Ready to start?</h2>
          <p className="muted">
            The clock starts when you begin. You cannot pause.{" "}
            {skill === "listening"
              ? "You will hear each recording once. There is no extra transfer time — write as you listen."
              : "There is no extra transfer time. Select text to highlight. Press N for the next blank, F to flag."}
          </p>
          <Button
            onClick={() => {
              setAwaitingStart(false);
              setRunning(true);
              const first = detail.questions[0];
              if (first) {
                window.setTimeout(() => scrollToQuestion(first.id), 0);
              }
            }}
          >
            Start the paper
          </Button>
          <details className="practice-tools">
            <summary>Computer-delivered keys</summary>
            <ul>
              <li>
                <kbd>N</kbd> next unanswered blank
              </li>
              <li>
                <kbd>Shift</kbd>+<kbd>N</kbd> previous unanswered blank
              </li>
              <li>
                <kbd>F</kbd> flag this question
              </li>
              <li>Select text to highlight (reading)</li>
              <li>Scratch notes stay on this device</li>
            </ul>
          </details>
        </div>
      )}

      {detail && !(awaitingStart && mode === "exam") && (
        <>
          {skill === "reading" && (
          <div className="tool-strip">
            <span className="timer-readout" aria-live="polite">{formatClock(Math.max(0, remaining))}</span>
            <span>
              {Object.values(answers).filter((value) => isFilled(value)).length}/{detail.questions.length} answered
              {unanswered.length > 0 ? ` · ${unanswered.length} blank` : ""}
            </span>
            {unanswered.length > 0 && (
              <Button
                size="sm"
                variant="ghost"
                onClick={() => {
                  const next = unansweredFrom(focusQuestionId, 1);
                  if (next) scrollToQuestion(next.id);
                }}
              >
                Next blank
              </Button>
            )}
            {Object.entries(flagged).some(([, on]) => on) && (
              <Button
                size="sm"
                variant="ghost"
                onClick={() => {
                  const id = Object.entries(flagged).find(([, on]) => on)?.[0];
                  if (id) scrollToQuestion(id);
                }}
              >
                Next flag
              </Button>
            )}
            {mode !== "exam" && (
            <Button size="sm" variant="secondary" onClick={() => setRunning((value) => !value)}>
              {running ? "Pause timer" : "Start timer"}
            </Button>
            )}
          </div>
          )}

          {skill === "listening" && (
            <>
              <ListeningDesk
                detail={detail}
                mode={mode}
                remaining={remaining}
                running={running}
                setRunning={setRunning}
                onSectionChange={setActiveSectionId}
              />
              <p className="muted">
                {Object.values(answers).filter((value) => isFilled(value)).length}/{detail.questions.length} answered
                {unanswered.length > 0 ? ` · ${unanswered.length} blank` : ""}
                {activeSectionId ? " · scroll to the highlighted section as the recording plays" : ""}
              </p>
              <div className="btn-row">
                {unanswered.length > 0 && (
                  <Button
                    size="sm"
                    variant="ghost"
                    onClick={() => {
                      const next = unansweredFrom(focusQuestionId, 1);
                      if (next) scrollToQuestion(next.id);
                    }}
                  >
                    Next blank
                  </Button>
                )}
              </div>
            </>
          )}

          {skill === "reading" ? (
            <div className="exam-split">
              <aside className="passage-pane">
                {detail.passages.length > 1 && (
                  <div className="chip-row">
                    {detail.passages.map((passage, index) => (
                      <Chip key={passage.id} selected={passageIndex === index} onClick={() => setPassageIndex(index)}>
                        Passage {index + 1}
                      </Chip>
                    ))}
                  </div>
                )}
                {(detail.passages.length > 1 ? [detail.passages[passageIndex]] : detail.passages).map((passage) => (
                  <article key={passage.id}>
                    <p className="eyebrow">Passage {passageIndex + 1}</p>
                    <h2>{passage.title || "Reading passage"}</h2>
                    <PassageBody body={passage.body} />
                  </article>
                ))}
              </aside>
              {questionPanel}
            </div>
          ) : (
            questionPanel
          )}
        </>
      )}
    </div>
  );
}
