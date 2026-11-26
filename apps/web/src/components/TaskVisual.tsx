"use client";

import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { TaskVisualSpec } from "@/lib/taskVisuals";

const PIE_COLORS = ["#1b4d4a", "#8a6328", "#3d6b7a", "#6b4f3a", "#4a6b52"];

function SitePlan({
  title,
  places,
}: {
  title: string;
  places: { id: string; label: string; x: number; y: number; note?: string }[];
}) {
  return (
    <div>
      <p className="muted">{title}</p>
      <svg viewBox="0 0 100 72" role="img" aria-label={title}>
        <ellipse cx="50" cy="36" rx="44" ry="30" fill="#e7eef5" stroke="#3d5270" strokeWidth="0.8" />
        {places.map((place) => (
          <g key={place.id}>
            <rect x={place.x - 8} y={place.y - 4} width="16" height="8" rx="1" fill="#fff" stroke="#1b4d4a" strokeWidth="0.6" />
            <text x={place.x} y={place.y + 1.4} textAnchor="middle" fontSize="3.2" fill="#1b4d4a">
              {place.label}
            </text>
          </g>
        ))}
      </svg>
    </div>
  );
}

export function TaskVisual({ spec }: { spec: TaskVisualSpec }) {
  if (spec.kind === "combo" && spec.panels?.length) {
    return (
      <figure className="task-figure">
        <div className="grid-2">
          {spec.panels.map((panel) => (
            <TaskVisual key={panel.id} spec={panel} />
          ))}
        </div>
        <figcaption>{spec.title}</figcaption>
      </figure>
    );
  }
  if (spec.kind === "map") {
    return (
      <figure className="task-figure">
        <div className="site-map">
          <SitePlan title="Before" places={spec.before || spec.locations || []} />
          <SitePlan title="After" places={spec.after || []} />
        </div>
        <figcaption>{spec.title}</figcaption>
      </figure>
    );
  }
  if (spec.kind === "process") {
    return (
      <figure className="task-figure">
        <div className="process-steps" role="img" aria-label={spec.title}>
          {(spec.steps || []).map((step, index) => (
            <span className="process-step" key={step.id}>
              {index + 1}. {step.label}
            </span>
          ))}
        </div>
        <figcaption>{spec.title}</figcaption>
      </figure>
    );
  }
  const series = spec.series || [];
  const rows = spec.rows || [];
  const keys = series.map((item) => item.key);
  const xKey = spec.xKey || "label";
  if (spec.kind === "table") {
    return (
      <figure className="task-figure">
        <div className="figure-table-wrap">
          <table className="figure-table">
            <thead>
              <tr>
                <th>{xKey}</th>
                {series.map((item) => (
                  <th key={item.key}>{item.label}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {rows.map((row) => (
                <tr key={String(row[xKey])}>
                  <th scope="row">{row[xKey]}</th>
                  {keys.map((key) => (
                    <td key={key}>{row[key]}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <figcaption>{spec.title}</figcaption>
      </figure>
    );
  }
  return (
    <figure className="task-figure">
      <div className={`task-chart${spec.kind === "pie" ? " is-pie" : ""}`} role="img" aria-label={spec.title}>
        <ResponsiveContainer width="100%" height={spec.kind === "pie" ? 300 : 280}>
          {spec.kind === "line" ? (
            <LineChart data={rows} margin={{ top: 8, right: 12, left: 8, bottom: 4 }}>
              <CartesianGrid stroke="#ddd8ce" vertical={false} />
              <XAxis dataKey={xKey} tick={{ fill: "#5c6b73", fontSize: 12 }} />
              <YAxis domain={[0, 100]} ticks={[0, 20, 40, 60, 80, 100]} tick={{ fill: "#5c6b73", fontSize: 12 }} />
              <Tooltip />
              <Legend />
              {series.map((item) => (
                <Line
                  key={item.key}
                  type="monotone"
                  dataKey={item.key}
                  name={item.label}
                  stroke={item.color}
                  strokeWidth={2.2}
                  dot={{ r: 3.5 }}
                />
              ))}
            </LineChart>
          ) : spec.kind === "bar" ? (
            <BarChart data={rows} margin={{ top: 8, right: 12, left: 8, bottom: 4 }}>
              <CartesianGrid stroke="#ddd8ce" vertical={false} />
              <XAxis dataKey={xKey} tick={{ fill: "#5c6b73", fontSize: 12 }} interval={0} />
              <YAxis domain={[0, 100]} ticks={[0, 20, 40, 60, 80, 100]} tick={{ fill: "#5c6b73", fontSize: 12 }} />
              <Tooltip />
              {series.map((item) => (
                <Bar key={item.key} dataKey={item.key} name={item.label} fill={item.color} radius={[6, 6, 0, 0]} />
              ))}
            </BarChart>
          ) : (
            <PieChart>
              <Pie
                data={rows}
                dataKey={series[0]?.key}
                nameKey={xKey}
                cx="50%"
                cy="48%"
                innerRadius={46}
                outerRadius={82}
                paddingAngle={2}
              >
                {rows.map((row, index) => (
                  <Cell key={String(row[xKey])} fill={PIE_COLORS[index % PIE_COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          )}
        </ResponsiveContainer>
      </div>
      <div className="figure-table-wrap">
        <table className="figure-table">
          <thead>
            <tr>
              <th>{xKey.charAt(0).toUpperCase() + xKey.slice(1)}</th>
              {series.map((item) => (
                <th key={item.key}>{item.label}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr key={String(row[xKey])}>
                <th scope="row">{row[xKey]}</th>
                {keys.map((key) => (
                  <td key={key}>{row[key]}{typeof row[key] === "number" ? "%" : ""}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <figcaption>{spec.title}{spec.yLabel ? ` (${spec.yLabel.toLowerCase()})` : ""}</figcaption>
    </figure>
  );
}
