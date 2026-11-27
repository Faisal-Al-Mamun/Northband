export function drillNeedles(qtype: string): string[] {
  const map: Record<string, string[]> = {
    mcq_multi: ["choosetwo-v1", "choose-two", "choose two", "kiln-table"],
    table_completion: ["ferry-table", "code-table", "wash-table", "kiln-table", "loom-table", "rope-table", "table-v1", "table"],
    flowchart_completion: ["pass-flow", "flow-chart", "flowchart", "locker-flow", "wash-flow", "loom-flow", "grass-flow", "ice-flow", "oyster-flow", "osier-flow"],
    diagram_label: ["diagram-v1", "garden", "map", "wharf", "nursery", "gate", "rain-garden", "pit-map", "mist-map", "bay-map", "porch-map", "loft-map", "hub-map", "dome-map", "stake-diagram", "grass-map", "fog-map", "fog-diagram", "rope-map", "rope-diagram", "salt-map", "osier-diagram", "lime-diagram", "lime-map"],
    map_label: ["garden", "map", "wharf", "nursery", "pit-map", "mist-map", "bay-map", "porch-map", "loft-map", "hub-map", "dome-map", "grass-map", "fog-map", "rope-map", "salt-map", "lime-map"],
    note_completion: ["notes-v1", "fridge-notes", "loft-notes", "hub-notes", "kiln-notes", "grass-notes", "desk", "sports", "form", "museum", "gallery", "kitchen", "pit-v1", "mist-v1", "bay-v1", "fog-form", "ice-notes", "oyster-form", "lime-notes"],
    form_completion: ["desk", "sports", "form", "museum", "gallery", "pit-v1", "mist-v1", "bay-v1", "wash-form", "dome-form", "fog-form"],
    summary_completion: ["summary", "summary-v1", "dome-summary", "loom-summary", "ice-summary", "salt-summary"],
    matching_headings: ["headings"],
    matching_features: ["classify-v1", "features-v1", "features", "notices", "match", "who does", "brief", "classify", "names-v1", "wash-match", "stake-class", "loom-match", "grass-match", "fog-match", "ice-class", "oyster-match", "salt-class", "osier-match", "lime-match"],
    matching_sentence_endings: ["endings-v1", "endings"],
    matching_information: ["information-v1", "matching information", "which paragraph"],
    tfng: ["tfng"],
    ynng: ["ynng"],
    completion: ["sentence-v1", "sentence completion", "mist-sentence", "kiln-sentence", "stake-sentence"],
    short_answer: ["short-v1", "short-drill", "short answer", "stake-short", "salt-short", "osier-short"],
    mcq: ["seminar", "choose-two", "kiln-mcq"],
  };
  return map[qtype] || [qtype.replace(/_/g, "-"), qtype.replace(/_/g, " ")];
}

export function matchesDrill(slug: string, title: string, qtype: string): boolean {
  const hay = `${slug} ${title}`.toLowerCase();
  return drillNeedles(qtype).some((needle) => hay.includes(needle.toLowerCase()));
}

export function qtypeLabel(qtype: string) {
  const map: Record<string, string> = {
    tfng: "True / False / Not Given",
    ynng: "Yes / No / Not Given",
    mcq: "Multiple choice",
    mcq_multi: "Multiple choice (two letters)",
    short_answer: "Short answer",
    completion: "Sentence completion",
    matching: "Matching",
    matching_headings: "Matching headings",
    matching_features: "Matching features",
    matching_information: "Matching information",
    table_completion: "Table completion",
    diagram_label: "Diagram labelling",
    flowchart_completion: "Flow-chart completion",
    summary_completion: "Summary completion",
    note_completion: "Note completion",
    multi_blank: "Notes completion",
    matching_sentence_endings: "Matching sentence endings",
    form_completion: "Form completion",
    map_label: "Map / plan labelling",
  };
  return map[qtype] || qtype.replace(/_/g, " ");
}

export function qtypeInstruction(
  qtype: string,
  skill: "reading" | "listening",
  opts?: { unique?: boolean },
) {
  const source = skill === "listening" ? "the recording" : "the passage";
  const uniqueMatch =
    "Match each item with the correct option. You may use each option only once.";
  const reuseMatch =
    "Match each item with the correct option. You may use any option more than once.";
  const map: Record<string, string> = {
    tfng: `Do the following statements agree with the information given in ${source}?\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this`,
    ynng: `Do the following statements agree with the claims of the writer?\nYES if the statement agrees with the claims of the writer\nNO if the statement contradicts the claims of the writer\nNOT GIVEN if it is impossible to say what the writer thinks about this`,
    mcq: "Choose the correct letter, A, B, C or D.",
    mcq_multi: "Choose TWO letters. Either order is marked.",
    short_answer: `Answer the questions below.\nChoose NO MORE THAN THREE WORDS AND/OR A NUMBER from ${source} for each answer.`,
    completion: `Complete the sentences below.\nChoose NO MORE THAN THREE WORDS from ${source} for each answer.`,
    matching_headings:
      "The passage has several paragraphs. Choose the correct heading for each paragraph from the list of headings. You may use each heading only once.",
    matching_features: opts?.unique ? uniqueMatch : reuseMatch,
    matching: opts?.unique ? uniqueMatch : reuseMatch,
    matching_information:
      "Which paragraph contains the following information? You may use any letter more than once.",
    table_completion: `Complete the table below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from ${source} for each answer.`,
    summary_completion: `Complete the summary below.\nChoose NO MORE THAN TWO WORDS from ${source} for each answer.`,
    note_completion: `Complete the notes below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from ${source} for each answer.`,
    matching_sentence_endings:
      "Complete each sentence with the correct ending. You may use each ending only once.",
    form_completion: `Complete the form below.\nWrite NO MORE THAN THREE WORDS AND/OR A NUMBER for each answer.`,
    map_label: "Label the map. Choose the correct letter for each place.",
    diagram_label: `Label the diagram below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from ${source} for each answer.`,
    flowchart_completion: `Complete the flow-chart below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from ${source} for each answer.`,
  };
  return map[qtype] || qtypeLabel(qtype);
}

export function skillLabel(skill: string) {
  const map: Record<string, string> = {
    writing: "Writing",
    speaking: "Speaking",
    reading: "Reading",
    listening: "Listening",
  };
  return map[skill] || skill;
}

export function moduleLabel(module: string) {
  if (module === "general") return "General Training";
  if (module === "shared") return "Academic & GT";
  return "Academic";
}

export function taskLabel(skill: string, task: string) {
  if (skill === "speaking") {
    if (task === "part1") return "Part 1";
    if (task === "part3") return "Part 3";
    if (task === "full") return "Full test";
    return "Part 2";
  }
  if (skill === "reading" || skill === "listening") {
    return task === "set" ? "Full set" : "Drill";
  }
  return task === "task1" ? "Task 1" : "Task 2";
}

export function attemptTitle(skill: string, module: string, task: string) {
  if (skill === "reading" || skill === "listening") {
    return `${skillLabel(skill)} · ${moduleLabel(module)}`;
  }
  if (skill === "speaking") return `Speaking ${taskLabel(skill, task)}`;
  return `${moduleLabel(module)} Writing ${taskLabel(skill, task)}`;
}

export function statusLabel(status: string, stage?: string | null) {
  if (status === "queued") return "Queued";
  if (status === "running") return stageLabel(stage) || "Scoring";
  if (status === "completed") return "Ready";
  if (status === "failed") return "Failed";
  if (status === "in_progress") return "In progress";
  if (status === "abandoned") return "Abandoned";
  return status.replace(/_/g, " ");
}

export function stageLabel(stage?: string | null) {
  const map: Record<string, string> = {
    queued: "In the queue",
    ingest: "Loading your attempt",
    tools: "Checking length and coverage",
    plan: "Choosing which agents to run",
    transcribe: "Transcribing audio",
    analyzing: "Reading language and criteria",
    verify: "Checking evidence quotes",
    grading: "Marking against keys",
    scoring: "Finalising bands",
    coaching: "Building your study list",
    coach_loop: "Investigating missed items",
    synthesize: "Writing explanations",
    persisting: "Saving the report",
    completed: "Ready",
    failed: "Failed",
  };
  if (!stage) return "";
  return map[stage] || stage.replace(/_/g, " ");
}

export function statusTone(status: string): "ok" | "warn" | "danger" | "muted" {
  if (status === "completed") return "ok";
  if (status === "queued" || status === "running") return "warn";
  if (status === "failed") return "danger";
  return "muted";
}

export function shortDate(value: string) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "";
  return date.toLocaleDateString(undefined, { month: "short", day: "numeric", year: "numeric" });
}

const ANSWER_ALLOWS_NUMBER = new Set([
  "short_answer",
  "table_completion",
  "note_completion",
  "form_completion",
  "diagram_label",
  "flowchart_completion",
]);

const ANSWER_NUMBER = /^[£$€]?\d+(?:[.:]\d+)?(?:st|nd|rd|th|%|p)?$/i;

export function answerAllowsNumber(qtype: string) {
  return ANSWER_ALLOWS_NUMBER.has(qtype);
}

export function wordCount(text: string, allowNumber = false) {
  const cleaned = text
    .trim()
    .toLowerCase()
    .replace(/\u00a0/g, " ")
    .replace(/(?<=\d)[, ](?=\d{3}\b)/g, "");
  if (!cleaned) return 0;
  const words = cleaned.split(/\s+/).filter((word) => /[a-z0-9]/i.test(word));
  if (!allowNumber) return words.length;
  let skipped = false;
  let count = 0;
  for (const word of words) {
    const bare = word.replace(/^[.,;:()[\]]+|[.,;:()[\]]+$/g, "");
    if (!skipped && ANSWER_NUMBER.test(bare)) {
      skipped = true;
      continue;
    }
    count += 1;
  }
  return count;
}

const CANNED_PHRASES = [
  "in this modern era",
  "in this day and age",
  "double-edged sword",
  "every coin has two sides",
  "it is a well-known fact",
  "with the rapid development",
  "to recapitulate",
  "in a nutshell",
  "last but not least",
  "as we all know",
];

const NUMBER_TOKEN = /(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)/g;

function collectNumbers(value: unknown, into: number[] = []): number[] {
  if (value == null) return into;
  if (typeof value === "number" && Number.isFinite(value)) {
    into.push(value);
    return into;
  }
  if (typeof value === "string") {
    for (const match of value.matchAll(NUMBER_TOKEN)) {
      const parsed = Number(match[1].replace(/,/g, ""));
      if (Number.isFinite(parsed)) into.push(parsed);
    }
    return into;
  }
  if (Array.isArray(value)) {
    value.forEach((item) => collectNumbers(item, into));
    return into;
  }
  if (typeof value === "object") {
    Object.values(value).forEach((item) => collectNumbers(item, into));
  }
  return into;
}

function numberKey(value: number) {
  return Number.isInteger(value) ? String(value) : String(Number(value.toFixed(4)));
}

const OVERVIEW_MARKERS = [
  "overall",
  "in general",
  "it is clear",
  "the most",
  "the least",
  "the highest",
  "the lowest",
];

export function writingChecks(opts: {
  text: string;
  module: "academic" | "general";
  task: "task1" | "task2";
  prompt: string;
  visualLabels?: string[];
  visual?: unknown;
}) {
  const words = wordCount(opts.text);
  const min = opts.task === "task1" ? 150 : 250;
  const lowered = opts.text.toLowerCase();
  const paragraphs = opts.text.split(/\n\s*\n/).filter((part) => part.trim()).length;
  const overview =
    opts.module === "academic" && opts.task === "task1"
      ? OVERVIEW_MARKERS.some((marker) => lowered.includes(marker))
      : null;
  const promptBullets = [...opts.prompt.matchAll(/^[-•]\s+(.+)$/gm)].map((match) => match[1].toLowerCase());
  const missingBullets =
    opts.module === "general" && opts.task === "task1"
      ? promptBullets.filter((bullet) => {
          const tokens = bullet.split(/\s+/).filter((token) => token.length > 3);
          return tokens.length > 0 && !tokens.some((token) => lowered.includes(token));
        })
      : [];
  const twoPartPrompt = /discuss both|what problems|what measures|how can they be solved|advantages of this outweigh|advantages and disadvantages/i.test(
    opts.prompt,
  );
  let twoPartCovered: boolean | null = null;
  if (opts.task === "task2" && twoPartPrompt) {
    if (/discuss both/i.test(opts.prompt)) {
      twoPartCovered =
        /(others|on the other|both views|both sides)/.test(lowered) &&
        /(i (agree|think|believe|disagree)|in my (view|opinion))/.test(lowered);
    } else if (/advantages|outweigh/i.test(opts.prompt)) {
      twoPartCovered =
        /(advantage|benefit)/.test(lowered) &&
        /(disadvantage|drawback|cost|harm)/.test(lowered) &&
        /outweigh|on balance|more important|greater than|the (advantages|benefits) (are|do)|i (think|believe).{0,60}(advantage|benefit)|prefer the/i.test(
          opts.text,
        );
    } else {
      twoPartCovered =
        /(problem|cause|pressure|strain)/.test(lowered) && /(measure|solution|should|can reduce|need)/.test(lowered);
    }
  }
  const informalPrompt = /\bfriend\b|write to a friend/i.test(opts.prompt);
  const formalPrompt =
    /manager|council|company|college|hotel|landlord|employer|organiser|organizer|authority|complaint|application|sir or madam|nursery/i.test(
      opts.prompt,
    );
  const letterRegisterExpected =
    opts.module === "general" && opts.task === "task1"
      ? informalPrompt
        ? "informal"
        : formalPrompt
          ? "formal"
          : null
      : null;
  const informalMarkers = /\b(hi |hey |cheers|love,|lots of love|can't wait|thanks a lot|mate\b|see you soon)/i.test(
    opts.text,
  );
  const formalMarkers = /dear sir|dear madam|yours faithfully|yours sincerely|i am writing to|i am writing about/i.test(
    lowered,
  );
  let letterRegisterOk: boolean | null = null;
  if (letterRegisterExpected === "formal") letterRegisterOk = formalMarkers && !informalMarkers;
  if (letterRegisterExpected === "informal") {
    letterRegisterOk = informalMarkers || (!formalMarkers && /dear /i.test(opts.text));
  }
  const letterSignedOff =
    opts.module === "general" && opts.task === "task1" && words >= 80
      ? /yours (sincerely|faithfully)|love,|lots of love|cheers|see you soon|best wishes|kind regards|\bbest,/i.test(
          opts.text,
        )
      : null;
  const letterOpened =
    opts.module === "general" && opts.task === "task1" && words >= 80
      ? letterRegisterExpected === "formal"
        ? /\bdear\b/i.test(opts.text)
        : /\b(dear |hi |hello |hey )\b/i.test(opts.text)
      : null;
  const opinionRequired =
    opts.task === "task2" &&
    /to what extent|do you agree|give your (own )?opinion|what is your opinion|discuss both/i.test(opts.prompt);
  const opinionPresent = opinionRequired
    ? /\bi (agree|disagree|think|believe|feel)\b|in my (view|opinion)|from my perspective/i.test(lowered)
    : null;
  const boilerplate = new Set([
    "should",
    "would",
    "could",
    "people",
    "think",
    "extent",
    "agree",
    "disagree",
    "reasons",
    "examples",
    "knowledge",
    "experience",
    "include",
    "relevant",
    "answer",
    "write",
    "words",
    "least",
    "below",
    "following",
    "about",
    "their",
    "there",
    "which",
    "where",
    "these",
    "those",
    "other",
    "others",
    "some",
    "many",
    "more",
    "most",
    "than",
    "that",
    "this",
    "with",
    "from",
    "have",
    "been",
    "being",
    "they",
    "them",
    "your",
    "give",
    "own",
    "both",
    "views",
    "opinion",
    "discuss",
    "what",
    "measures",
    "problems",
    "advantages",
    "disadvantages",
    "outweigh",
    "whether",
    "because",
  ]);
  const topicKeys = (opts.prompt.toLowerCase().match(/\b[\w']{6,}\b/g) || []).filter((tok) => !boilerplate.has(tok)).slice(0, 12);
  const essayWords = lowered.match(/\b[\w']{4,}\b/g) || [];
  const topicHits = topicKeys.filter((tok) => {
    if (lowered.includes(tok)) return true;
    const stem = tok.slice(0, 4);
    return essayWords.some((word) => word.startsWith(stem) || word.includes(stem));
  }).length;
  const offTopic =
    opts.task === "task2" && words >= 80 && topicKeys.length >= 3 && topicHits / topicKeys.length < 0.2;
  const distinctive = (opts.prompt.toLowerCase().match(/\b[\w']{5,}\b/g) || []).filter((tok) => !boilerplate.has(tok));
  const essayJoined = (opts.text.toLowerCase().match(/\b[\w']{5,}\b/g) || [])
    .filter((tok) => !boilerplate.has(tok))
    .join(" ");
  let copiedHits = 0;
  let copiedTotal = 0;
  for (let index = 0; index <= distinctive.length - 6; index += 1) {
    copiedTotal += 1;
    if (essayJoined.includes(distinctive.slice(index, index + 6).join(" "))) copiedHits += 1;
  }
  const copiedQuestion = opts.task === "task2" && words >= 80 && copiedTotal > 0 && copiedHits / copiedTotal >= 0.4;
  const missingVisualFeatures =
    opts.module === "academic" && opts.task === "task1"
      ? (opts.visualLabels || []).filter((label) => {
          const tokens = label
            .toLowerCase()
            .split(/\s+/)
            .filter((token) => token.length > 3);
          const generic = new Set(["corridor", "loop", "route", "line", "group", "total", "year", "source", "stage", "step"]);
          const core = tokens.filter((token) => !generic.has(token));
          const need = (core.length ? core : tokens).slice(0, 2);
          return need.length > 0 && !need.every((token) => lowered.includes(token));
        })
      : [];
  const task1PersonalOpinion =
    opts.module === "academic" &&
    opts.task === "task1" &&
    /\bi (think|believe|agree|feel|disagree)\b|in my (view|opinion)|personally/i.test(lowered);
  const cannedPhrases = CANNED_PHRASES.filter((phrase) => lowered.includes(phrase));
  const cannedEssay = opts.task === "task2" && words >= 80 && cannedPhrases.length >= 2;
  const hasConclusion =
    opts.task === "task2" && words >= 220
      ? /in conclusion|to conclude|to sum up|in summary|all in all|to summarise|to summarize/i.test(
          opts.text.slice(-500),
        )
      : null;
  const weakParagraphs =
    opts.task === "task2" ? words >= 220 && paragraphs < 3 : opts.task === "task1" && words >= 160 && paragraphs < 2;
  const allowedNumbers = new Set<string>();
  for (const number of collectNumbers(opts.prompt).concat(collectNumbers(opts.visual))) {
    allowedNumbers.add(numberKey(number));
    allowedNumbers.add(numberKey(number * 1000));
    allowedNumbers.add(numberKey(number * 1_000_000));
    if (number >= 1000) allowedNumbers.add(numberKey(number / 1000));
  }
  const inventedFigures =
    opts.module === "academic" && opts.task === "task1"
      ? [...opts.text.matchAll(NUMBER_TOKEN)]
          .map((match) => match[1])
          .filter((raw) => {
            const number = Number(raw.replace(/,/g, ""));
            if (!Number.isFinite(number)) return false;
            if (number < 10 && Number.isInteger(number)) return false;
            return !allowedNumbers.has(numberKey(number));
          })
      : [];
  const chartFigureKeys = [...allowedNumbers].filter((key) => {
    const value = Number(key);
    return Number.isFinite(value) && value >= 10 && (value < 1500 || value > 2100);
  });
  const mentionedChartFigures =
    opts.module === "academic" && opts.task === "task1"
      ? [...opts.text.matchAll(NUMBER_TOKEN)].filter((match) => {
          const number = Number(match[1].replace(/,/g, ""));
          return Number.isFinite(number) && chartFigureKeys.includes(numberKey(number));
        }).length
      : 0;
  const missingChartFigures =
    opts.module === "academic" &&
    opts.task === "task1" &&
    words >= 120 &&
    chartFigureKeys.length >= 3 &&
    mentionedChartFigures < 2;
  const chartUnitRe =
    /\b(cm|mm|km|centimetres?|centimeters?|kilometres?|kilometers?|percent|per cent|%|million|hours?|pounds?|£)\b/i;
  const missingChartUnits =
    opts.module === "academic" &&
    opts.task === "task1" &&
    words >= 120 &&
    chartUnitRe.test(opts.prompt) &&
    /\d/.test(opts.text) &&
    !chartUnitRe.test(opts.text);
  const processPrompt =
    /\b(how .+ (is |are |was |were )?(produced|made|closed|reopened|takes|works)|diagram shows how|process|stages in)\b/i.test(
      opts.prompt,
    ) || (opts.visual && typeof opts.visual === "object" && (opts.visual as { kind?: string }).kind === "process");
  const needsComparison = opts.module === "academic" && opts.task === "task1" && words >= 80 && !processPrompt;
  const hasComparison = needsComparison
    ? /\b(whereas|while|whilst|compared|higher|lower|more|less|greater|fewer|rose|fell|grew|declined|increased|decreased|doubled|halved|similar|difference|contrast|however|respectively|than|stayed|dropped|slipped|went up|went down|larger|smaller)\b/i.test(
        opts.text,
      )
    : null;
  const needsProcessSequence = opts.module === "academic" && opts.task === "task1" && words >= 80 && processPrompt;
  const hasProcessSequence = needsProcessSequence
    ? /\b(first(?:ly)?|then|next|after that|afterwards|subsequently|finally|lastly|following this|the next (?:stage|step))\b/i.test(
        opts.text,
      )
    : null;
  return {
    words,
    min,
    underLength: words > 0 && words < min,
    paragraphs,
    overview,
    missingBullets,
    twoPartCovered,
    letterRegisterExpected,
    letterRegisterOk,
    letterSignedOff,
    letterOpened,
    opinionRequired,
    opinionPresent,
    task1PersonalOpinion,
    offTopic,
    copiedQuestion,
    missingVisualFeatures,
    cannedEssay,
    cannedPhrases,
    hasConclusion,
    weakParagraphs,
    inventedFigures,
    missingChartFigures,
    missingChartUnits,
    needsComparison,
    hasComparison,
    needsProcessSequence,
    hasProcessSequence,
    colloquialEnglish:
      opts.task === "task2" &&
      words >= 80 &&
      /\b(gonna|wanna|kinda|gimme|dunno|ain't|yeah|ok so|you know,|i mean,)\b/i.test(opts.text),
    hasExamples:
      opts.task === "task2" && words >= 220
        ? /\b(for example|for instance|such as|a study|research (shows|found)|in my (own )?(city|hometown|country|school|experience))\b/i.test(
            opts.text,
          )
        : null,
    hasComplexSyntax:
      opts.task === "task2" && words >= 220
        ? /\b(although|though|because|since|while|whereas|which|who |if |unless|despite|however|therefore|moreover)\b/i.test(
            opts.text,
          )
        : null,
  };
}

export function greeting(name?: string) {
  const hour = new Date().getHours();
  const hello = hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";
  const first = name?.trim().split(/\s+/)[0];
  return first ? `${hello}, ${first}` : hello;
}

export function criterionShort(name: string) {
  const map: Record<string, string> = {
    "Task Achievement": "TA",
    "Task Response": "TR",
    "Coherence and Cohesion": "CC",
    "Lexical Resource": "LR",
    "Grammatical Range and Accuracy": "GRA",
    "Fluency and Coherence": "FC",
    Pronunciation: "Pron.",
    "Objective accuracy": "Acc.",
  };
  return map[name] || name.replace(" and ", " & ");
}

export function recommendedMinutes(skill: string, task: string) {
  if (skill === "writing") return task === "task1" ? 20 : task === "full" ? 60 : 40;
  if (skill === "reading") return 60;
  if (skill === "listening") return 30;
  if (task === "part2") return 2;
  return 4;
}

export function formatClock(totalSeconds: number) {
  const sign = totalSeconds < 0 ? "-" : "";
  const abs = Math.abs(totalSeconds);
  const minutes = Math.floor(abs / 60);
  const seconds = abs % 60;
  return `${sign}${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
}

export function bandMeaning(skill: string, band: number) {
  const whole = Math.min(9, Math.max(4, Math.round(band)));
  const writing: Record<number, string> = {
    4: "Limited attempt at the task; ideas are hard to follow; frequent language errors.",
    5: "Partial task coverage, limited development, noticeable language errors.",
    6: "Addresses the task; ideas are generally clear; errors rarely block meaning.",
    7: "Clear position, developed ideas, flexible vocabulary, frequent error-free sentences.",
    8: "Fully developed, precise vocabulary, mostly error-free, natural cohesion.",
    9: "Expert user: fully addresses the task with accurate, flexible language.",
  };
  const speaking: Record<number, string> = {
    4: "Can talk in short bursts on familiar topics; frequent pauses and breakdowns.",
    5: "Can keep going on familiar topics, but hesitation and errors are frequent.",
    6: "Willing to speak at length; generally coherent; some unclear wording.",
    7: "Speaks at length with little effort; flexible vocabulary; easy to follow.",
    8: "Fluent, precise, and easy to understand throughout, with only occasional slips.",
    9: "Expert user: fully operational command, fully appropriate and accurate.",
  };
  const objective: Record<number, string> = {
    4: "Limited user — many misses on paraphrase, numbers, and Not Given traps.",
    5: "Modest user — around half the items. Watch TFNG traps and spelling.",
    6: "Competent user — typically mid-20s / 40. Paraphrase and numbers still cost marks.",
    7: "Good user — typically ~30 / 40 Academic Reading or Listening.",
    8: "Very good user — only a few misses, often Not Given or spelling.",
    9: "Expert user — near-full paper.",
  };
  const table = skill === "speaking" ? speaking : skill === "writing" ? writing : objective;
  return {
    whole,
    meaning: table[whole] || table[6],
  };
}

const CRITERION_BANDS: Record<string, Record<number, string>> = {
  "Task Achievement": {
    4: "Attempts the task but key features are missing or misread; format may be wrong.",
    5: "Partial coverage; format may be wrong; Academic overview missing or unclear.",
    6: "Addresses the task; some features or bullets thinner than others; overview may be limited.",
    7: "Clear overview or purpose; main features or bullets covered and grouped.",
    8: "Selects and groups key features; overview is clear; no irrelevance.",
    9: "Fully satisfies all task requirements with precise selection and a sharp overview.",
  },
  "Task Response": {
    4: "Barely addresses the task; position is unclear; ideas are undeveloped.",
    5: "Position unclear; ideas limited and repetitive; not all parts answered.",
    6: "Relevant position; all parts touched; ideas generally extended but uneven.",
    7: "Clear position throughout; ideas extended and supported.",
    8: "Well-developed, relevant ideas; all parts fully addressed.",
    9: "Fully addresses all parts with a precise, well-supported position throughout.",
  },
  "Coherence and Cohesion": {
    4: "Information is hard to follow; linking is rare or confusing; little paragraphing.",
    5: "Organisation is weak; linking is mechanical; paragraphing may be missing.",
    6: "Generally coherent; linking can be repetitive; paragraphs usually logical.",
    7: "Logical organisation; flexible cohesive devices; each paragraph has a topic.",
    8: "Sequences ideas logically; cohesion is managed; paragraphing is appropriate.",
    9: "Cohesion is seamless; paragraphing and referencing feel effortless.",
  },
  "Lexical Resource": {
    4: "Very limited vocabulary; heavy repetition; frequent wrong word choice.",
    5: "Limited vocabulary; repetition; errors may cause difficulty.",
    6: "Adequate range; less-common words attempted with some inaccuracy.",
    7: "Sufficient range; some less-common items; occasional collocation slips.",
    8: "Wide range used flexibly; skillful collocation; rare slips.",
    9: "Full flexibility and precision; natural idiomatic control throughout.",
  },
  "Grammatical Range and Accuracy": {
    4: "Short, simple sentences dominate; errors often block meaning.",
    5: "Limited range; frequent errors; meaning may be unclear.",
    6: "Mix of simple and complex forms; errors rarely block meaning.",
    7: "Variety of complex structures; frequent error-free sentences.",
    8: "Wide range; most sentences error-free; only occasional slips.",
    9: "Full range used accurately and appropriately; rare non-systematic slips.",
  },
  "Fluency and Coherence": {
    4: "Long pauses and breakdowns; can only manage short turns on familiar topics.",
    5: "Speech is slow; frequent self-correction; can talk but with difficulty.",
    6: "Willing to speak at length; occasional hesitation; generally coherent.",
    7: "Speaks at length with little effort; ideas flow; a range of connectives.",
    8: "Fluent with only occasional hesitation; topics developed coherently.",
    9: "Fully fluent; develops topics coherently with natural discourse markers.",
  },
  Pronunciation: {
    4: "Often unintelligible; the listener has to ask for repetition.",
    5: "Mispronunciations are frequent; the listener often has to adjust.",
    6: "Understood throughout; some sounds reduce clarity at times.",
    7: "Easy to understand; some L1 influence; useful chunking and stress.",
    8: "Easy to understand throughout; L1 influence barely affects meaning.",
    9: "Precise and effortless for the listener; full control of features.",
  },
};

export function criterionDescriptor(criterion: string, band: number) {
  const whole = Math.min(9, Math.max(4, Math.round(band)));
  const table = CRITERION_BANDS[criterion] || CRITERION_BANDS[criterion.replace(" and ", " and ")];
  if (table?.[whole]) return table[whole];
  if (criterion.toLowerCase().includes("task achievement")) return CRITERION_BANDS["Task Achievement"][whole] || "";
  if (criterion.toLowerCase().includes("task response")) return CRITERION_BANDS["Task Response"][whole] || "";
  if (criterion.toLowerCase().includes("fluency")) return CRITERION_BANDS["Fluency and Coherence"][whole] || "";
  if (criterion.toLowerCase().includes("pronunc")) return CRITERION_BANDS.Pronunciation[whole] || "";
  if (criterion.toLowerCase().includes("lexical")) return CRITERION_BANDS["Lexical Resource"][whole] || "";
  if (criterion.toLowerCase().includes("grammar")) return CRITERION_BANDS["Grammatical Range and Accuracy"][whole] || "";
  if (criterion.toLowerCase().includes("coherence")) return CRITERION_BANDS["Coherence and Cohesion"][whole] || "";
  return "";
}

export function drillHref(item: {
  drill_prompt?: string | null;
  drill_task?: string | null;
  drill_skill?: string | null;
  skill_focus?: string | null;
  detail?: string;
  id?: string;
}) {
  const skill = item.drill_skill || "writing";
  const prompt = item.drill_prompt || item.detail || "";
  const task = item.drill_task || (skill === "speaking" ? "part2" : skill === "writing" ? "task2" : "set");
  const path =
    skill === "speaking"
      ? "/app/speaking"
      : skill === "reading"
        ? "/app/reading"
        : skill === "listening"
          ? "/app/listening"
          : "/app/writing";
  const qs = new URLSearchParams();
  if (skill === "reading" || skill === "listening") {
    const qtype = task !== "set" ? task : item.skill_focus;
    if (qtype && qtype !== "set" && qtype !== "accuracy") qs.set("qtype", qtype);
    if (item.id) qs.set("item", item.id);
    return qs.toString() ? `${path}?${qs}` : path;
  }
  if (prompt) qs.set("prompt", prompt);
  if (task) qs.set("task", task);
  if (item.id) qs.set("item", item.id);
  return `${path}?${qs.toString()}`;
}
