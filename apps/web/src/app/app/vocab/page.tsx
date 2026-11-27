"use client";

import { useEffect, useMemo, useState } from "react";
import { api } from "@/lib/api";
import type { VocabCard, VocabDeck } from "@/lib/types";
import { Button, Chip } from "@/components/ui/Button";
import { EmptyState, ErrorCard, PageHeader, PageSkeleton } from "@/components/ui/PageHeader";

type Grade = "again" | "hard" | "good" | "easy";

function isDue(card: VocabCard) {
  if (!card.due_at) return true;
  const due = Date.parse(card.due_at);
  return !Number.isFinite(due) || due <= Date.now();
}

export default function VocabPage() {
  const [deck, setDeck] = useState<VocabDeck | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [index, setIndex] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [pending, setPending] = useState(false);
  const [reloadToken, setReloadToken] = useState(0);

  useEffect(() => {
    setLoading(true);
    setError("");
    api
      .vocab()
      .then((next) => {
        setDeck(next);
        setIndex(0);
        setRevealed(false);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Could not load vocabulary"))
      .finally(() => setLoading(false));
  }, [reloadToken]);

  const dueCards = useMemo(() => (deck?.cards || []).filter(isDue), [deck]);
  const card = dueCards[index] || null;

  async function grade(next: Grade) {
    if (!card || pending) return;
    setPending(true);
    setError("");
    try {
      await api.reviewVocab(card.id, next);
      const refreshed = await api.vocab();
      setDeck(refreshed);
      setRevealed(false);
      const remaining = refreshed.cards.filter(isDue);
      setIndex((value) => Math.min(value, Math.max(0, remaining.length - 1)));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save review");
    } finally {
      setPending(false);
    }
  }

  if (loading) return <PageSkeleton />;
  if (error && !deck) {
    return (
      <ErrorCard message={error}>
        <Button onClick={() => setReloadToken((value) => value + 1)}>Try again</Button>
      </ErrorCard>
    );
  }

  return (
    <div className="section-gap">
      <PageHeader
        eyebrow="Vocabulary"
        title="Upgrade the words that cost you marks"
        lede="Cards come from your Writing and Speaking feedback — weak → stronger pairs and recurring grammar patterns. Review due cards with spaced repetition."
        action={
          <Chip selected>
            {deck?.due || 0} due · {deck?.total || 0} saved
          </Chip>
        }
      />

      {error && <p className="error">{error}</p>}

      {!deck?.total ? (
        <EmptyState
          title="No cards yet"
          body="Hand in a Writing or Speaking task. Vocabulary upgrades and recurring patterns land here automatically."
        >
          <div className="btn-row">
            <Button href="/app/writing">Writing</Button>
            <Button href="/app/speaking" variant="secondary">
              Speaking
            </Button>
          </div>
        </EmptyState>
      ) : !card ? (
        <EmptyState
          title="Caught up"
          body="Nothing is due. Sit another paper or come back tomorrow — new upgrades keep the deck moving."
        >
          <Button href="/app/coach" variant="secondary">
            Open coach lessons
          </Button>
        </EmptyState>
      ) : (
        <div className="card vocab-card section-gap">
          <p className="muted">
            {card.kind === "pattern" ? "Grammar pattern" : "Lexical upgrade"} · {card.skill}
          </p>
          <p className="vocab-front">{card.front}</p>
          {revealed ? (
            <p className="vocab-back">{card.back}</p>
          ) : (
            <Button onClick={() => setRevealed(true)}>Show stronger form</Button>
          )}
          {revealed && (
            <div className="btn-row vocab-grades">
              <Button variant="secondary" disabled={pending} onClick={() => void grade("again")}>
                Again
              </Button>
              <Button variant="secondary" disabled={pending} onClick={() => void grade("hard")}>
                Hard
              </Button>
              <Button disabled={pending} onClick={() => void grade("good")}>
                Good
              </Button>
              <Button variant="amber" disabled={pending} onClick={() => void grade("easy")}>
                Easy
              </Button>
            </div>
          )}
          <p className="muted">
            Card {Math.min(index + 1, dueCards.length)} of {dueCards.length} due
          </p>
        </div>
      )}
    </div>
  );
}
