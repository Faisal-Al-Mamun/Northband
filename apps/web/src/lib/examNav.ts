export type NavQuestion = { id: string };

/** Next/previous unanswered blank from the current question, wrapping at the ends. */
export function unansweredFrom<T extends NavQuestion>(
  questions: T[],
  unanswered: T[],
  fromId: string | undefined,
  direction: 1 | -1,
): T | null {
  if (!questions.length || !unanswered.length) return null;
  const ids = questions.map((question) => question.id);
  const start = fromId ? ids.indexOf(fromId) : -1;
  if (start < 0) return direction === 1 ? unanswered[0] : unanswered[unanswered.length - 1];
  if (direction === 1) {
    return unanswered.find((question) => ids.indexOf(question.id) > start) || unanswered[0];
  }
  const before = unanswered.filter((question) => ids.indexOf(question.id) < start);
  return before[before.length - 1] || unanswered[unanswered.length - 1];
}
