"use client";

import type { ReactNode } from "react";
import type { ContentQuestion } from "@/lib/types";

export type AnswerValue = string | Record<string, string>;

export type MapPlace = {
  id: string;
  label: string;
  x: number;
  y: number;
  name?: string;
};

export type FormSpec = {
  id?: string;
  title?: string;
  field?: string;
};

export type NotesSpec = {
  id?: string;
  title?: string;
  field?: string;
};

export type MapSpec = {
  id?: string;
  title?: string;
  places?: MapPlace[];
};

export type TableSpec = {
  id?: string;
  title?: string;
  headers?: string[];
  row_label?: string;
  blank_col?: number;
};

export type FlowSpec = {
  id?: string;
  title?: string;
  steps?: { id: string; label: string; blank?: boolean }[];
};

export type DiagramPart = {
  id: string;
  label: string;
  x: number;
  y: number;
  name?: string;
};

export type DiagramSpec = {
  id?: string;
  title?: string;
  parts?: DiagramPart[];
};

export type QuestionLayout = {
  kind: "form" | "notes" | "map" | "table" | "flowchart" | "diagram";
  id: string;
  spec: FormSpec | NotesSpec | MapSpec | TableSpec | FlowSpec | DiagramSpec;
};

export function isFilled(value: AnswerValue | undefined): boolean {
  if (value == null) return false;
  if (typeof value === "string") return Boolean(value.trim());
  return Object.values(value).some((item) => Boolean(item?.trim()));
}

export function asString(value: AnswerValue | undefined): string {
  if (value == null) return "";
  if (typeof value === "string") return value;
  return Object.values(value).filter(Boolean).join(" ");
}

export function layoutMeta(question: ContentQuestion): QuestionLayout | null {
  const opt = question.options || {};
  const notes = opt.notes;
  if (notes && typeof notes === "object") {
    const spec = notes as NotesSpec;
    return { kind: "notes", id: String(spec.id || "notes"), spec };
  }
  const form = opt.form;
  if (form && typeof form === "object") {
    const spec = form as FormSpec;
    return { kind: "form", id: String(spec.id || "form"), spec };
  }
  const diagram = opt.diagram;
  if (diagram && typeof diagram === "object") {
    const spec = diagram as DiagramSpec;
    return { kind: "diagram", id: String(spec.id || "diagram"), spec };
  }
  const map = opt.map;
  if (map && typeof map === "object") {
    const spec = map as MapSpec;
    return { kind: "map", id: String(spec.id || "map"), spec };
  }
  const table = opt.table;
  if (table && typeof table === "object") {
    const spec = table as TableSpec;
    return { kind: "table", id: String(spec.id || "table"), spec };
  }
  const flow = opt.flowchart;
  if (flow && typeof flow === "object") {
    const spec = flow as FlowSpec;
    return { kind: "flowchart", id: String(spec.id || "flow"), spec };
  }
  return null;
}

export function clusterItems(items: ContentQuestion[]) {
  const clusters: { layout: QuestionLayout | null; items: ContentQuestion[] }[] = [];
  for (const item of items) {
    const layout = layoutMeta(item);
    const last = clusters[clusters.length - 1];
    if (last && layout && last.layout && last.layout.kind === layout.kind && last.layout.id === layout.id) {
      last.items.push(item);
      continue;
    }
    clusters.push({ layout, items: [item] });
  }
  return clusters;
}

export function uniqueMatching(qtype: string, options: ContentQuestion["options"]) {
  if (options?.unique === false) return false;
  if (options?.unique === true) return true;
  return (
    qtype === "matching_headings" ||
    qtype === "matching_sentence_endings" ||
    qtype === "diagram_label" ||
    qtype === "map_label"
  );
}

export function usedChoices(
  items: ContentQuestion[],
  answers: Record<string, AnswerValue>,
  currentId: string,
): Set<string> {
  const used = new Set<string>();
  for (const item of items) {
    if (item.id === currentId) continue;
    const value = answers[item.id];
    if (typeof value === "string" && value.trim()) used.add(value.trim());
  }
  return used;
}

export function ExamForm({ title, children }: { title?: string; children: ReactNode }) {
  return (
    <div className="exam-form">
      {title ? <h4>{title}</h4> : null}
      <div className="exam-form-grid">{children}</div>
    </div>
  );
}

export function ExamFormRow({
  number,
  label,
  children,
}: {
  number: number;
  label?: string;
  children: ReactNode;
}) {
  return (
    <label className="exam-form-row">
      <span className="exam-form-label">
        <strong>{number}</strong>
        {label || "Answer"}
      </span>
      {children}
    </label>
  );
}

export function ExamNotes({ title, children }: { title?: string; children: ReactNode }) {
  return (
    <div className="exam-notes-sheet">
      {title ? <h4>{title}</h4> : null}
      <ul className="exam-notes-list">{children}</ul>
    </div>
  );
}

export function ExamNotesRow({
  number,
  label,
  children,
}: {
  number: number;
  label?: string;
  children: ReactNode;
}) {
  return (
    <li className="exam-notes-row">
      <label>
        <span className="exam-notes-label">
          <strong>{number}</strong>
          {label || "Answer"}
        </span>
        {children}
      </label>
    </li>
  );
}

export function ExamMap({
  title,
  places,
  answers,
  items,
  locked,
  onSelect,
}: {
  title?: string;
  places: MapPlace[];
  answers: Record<string, AnswerValue>;
  items: ContentQuestion[];
  locked: boolean;
  onSelect: (questionId: string, placeId: string) => void;
}) {
  const selectedForPlace = (placeId: string) =>
    items.find((item) => asString(answers[item.id]).toUpperCase() === placeId.toUpperCase());
  const takenPlaces = new Set(
    items
      .map((item) => asString(answers[item.id]).toUpperCase())
      .filter(Boolean),
  );

  function assignPlace(placeId: string) {
    if (locked) return;
    const owner = selectedForPlace(placeId);
    if (owner) {
      onSelect(owner.id, placeId);
      return;
    }
    const target = items.find((item) => !asString(answers[item.id])) || items[items.length - 1];
    if (target) onSelect(target.id, placeId);
  }

  return (
    <figure className="exam-map">
      <svg viewBox="0 0 100 72" role="img" aria-label={title || "Plan"}>
        <rect x="1.2" y="1.2" width="97.6" height="69.6" rx="1.2" fill="#eef3ef" stroke="#1b4d4a" strokeWidth="0.6" />
        <path d="M8 64 H92" stroke="#c5d0c8" strokeWidth="2.4" />
        {places.map((place) => {
          const owner = selectedForPlace(place.id);
          return (
            <g
                key={place.id}
                style={{ cursor: locked ? "default" : "pointer" }}
                tabIndex={locked ? undefined : 0}
                role="button"
                aria-label={`Label ${place.label || place.id}${place.name ? `, ${place.name}` : ""}`}
                onClick={() => assignPlace(place.id)}
                onKeyDown={(event) => {
                  if (event.key === "Enter" || event.key === " ") {
                    event.preventDefault();
                    assignPlace(place.id);
                  }
                }}
              >
              <circle
                cx={place.x}
                cy={place.y}
                r="5.2"
                fill={owner ? "#1b4d4a" : "#fff"}
                stroke="#1b4d4a"
                strokeWidth="0.7"
              />
              <text
                x={place.x}
                y={place.y + 1.4}
                textAnchor="middle"
                fontSize="4.2"
                fontWeight="700"
                fill={owner ? "#fff" : "#1b4d4a"}
              >
                {place.label || place.id}
              </text>
              {place.name ? (
                <text x={place.x} y={place.y + 9} textAnchor="middle" fontSize="3.1" fill="#3d4a46">
                  {place.name}
                </text>
              ) : null}
              {owner ? (
                <text x={place.x} y={place.y - 7} textAnchor="middle" fontSize="3" fill="#8a6328">
                  Q{owner.number}
                </text>
              ) : null}
            </g>
          );
        })}
      </svg>
      {title ? <figcaption>{title}</figcaption> : null}
      <div className="exam-map-keys">
        {items.map((item) => (
          <div key={item.id} className="exam-map-key">
            <span>Q{item.number}</span>
            <div className="option-list is-inline" role="radiogroup" aria-label={`Question ${item.number} map label`}>
              {places.map((place) => {
                const selected = asString(answers[item.id]).toUpperCase() === place.id.toUpperCase();
                const taken = takenPlaces.has(place.id.toUpperCase()) && !selected;
                return (
                  <button
                    key={place.id}
                    type="button"
                    className={`option-row is-compact${selected ? " is-on" : ""}`}
                    role="radio"
                    aria-checked={selected}
                    disabled={locked || taken}
                    onClick={() => !locked && !taken && onSelect(item.id, place.id)}
                  >
                    <span className="option-letter">{place.label || place.id}</span>
                    <span>{place.name || place.label || place.id}</span>
                  </button>
                );
              })}
            </div>
          </div>
        ))}
      </div>
    </figure>
  );
}

export function ExamTableFrame({
  title,
  headers,
  children,
}: {
  title?: string;
  headers: string[];
  children: ReactNode;
}) {
  return (
    <div className="exam-table">
      {title ? <h4>{title}</h4> : null}
      <table>
        <thead>
          <tr>
            {headers.map((header) => (
              <th key={header}>{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}

export function ExamDiagram({ title, parts }: { title?: string; parts: DiagramPart[] }) {
  return (
    <figure className="exam-diagram">
      <svg viewBox="0 0 100 72" role="img" aria-label={title || "Diagram"}>
        <rect x="1.2" y="1.2" width="97.6" height="69.6" rx="1.2" fill="#eef3ef" stroke="#1b4d4a" strokeWidth="0.6" />
        <path d="M4 60 H40" stroke="#3d6b7a" strokeWidth="3.2" />
        <rect x="38" y="22" width="8" height="38" fill="#1b4d4a" />
        <path d="M46 28 L62 40 L46 52 Z" fill="#8a6328" opacity="0.85" />
        <path d="M62 52 H96" stroke="#c5d0c8" strokeWidth="2.2" />
        {parts.map((part) => (
          <g key={part.id}>
            <circle cx={part.x} cy={part.y} r="5" fill="#fff" stroke="#1b4d4a" strokeWidth="0.7" />
            <text
              x={part.x}
              y={part.y + 1.5}
              textAnchor="middle"
              fontSize="4.2"
              fontWeight="700"
              fill="#1b4d4a"
            >
              {part.label || part.id}
            </text>
            {part.name ? (
              <text x={part.x} y={part.y + 9} textAnchor="middle" fontSize="2.8" fill="#3d4a46">
                {part.name}
              </text>
            ) : null}
          </g>
        ))}
      </svg>
      {title ? <figcaption>{title}</figcaption> : null}
    </figure>
  );
}

export function ExamFlow({ title, steps }: { title?: string; steps: { id: string; label: string; blank?: boolean }[] }) {
  return (
    <figure className="exam-flow">
      <ol>
        {steps.map((step, index) => (
          <li key={step.id} className={step.blank ? "is-blank" : undefined}>
            <span>{step.blank ? `${step.label || "______"}` : step.label}</span>
            {index < steps.length - 1 ? <span className="exam-flow-arrow" aria-hidden="true">↓</span> : null}
          </li>
        ))}
      </ol>
      {title ? <figcaption>{title}</figcaption> : null}
    </figure>
  );
}
