import { Search, Database, Check } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

const STEPS = [
  { label: "REQUEST", status: "done" },
  { label: "DATA", status: "done" },
  { label: "CHART", status: "done" },
  { label: "STORY", status: "current" },
  { label: "LAYOUT", status: "upcoming" },
  { label: "PREVIEW", status: "upcoming" },
] as const;

export function InfographicCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="RiskScribe · Infographic Generator"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="relative h-full w-full overflow-hidden rounded-lg bg-[#0f172a] border border-slate-700/50 group-hover:border-cyan-500/30 transition-colors">
        <div className="relative z-10 flex h-full flex-col p-[10px]">
          {/* Request bar */}
          <div className="flex items-center gap-1.5 rounded-full bg-slate-800/90 border border-slate-600/60 px-2 py-1">
            <Search size={10} className="shrink-0 text-slate-400" />
            <span className="min-w-0 flex-1 truncate text-[9px] text-slate-200">
              Monthly rainfall, Jefferson County, 2022–2025…
            </span>
            <span className="shrink-0 rounded-full bg-blue-600 px-2 py-0.5 text-[8px] font-medium text-white">
              Parse →
            </span>
          </div>

          {/* Six-step track */}
          <div className="relative mt-3 flex items-start justify-between">
            <div className="absolute left-[6%] right-[6%] top-[7px] h-px bg-slate-600/50" />
            {STEPS.map((step) => (
              <div key={step.label} className="relative flex flex-1 flex-col items-center gap-1">
                {step.status === "done" && (
                  <div className="flex h-3.5 w-3.5 items-center justify-center rounded-full border border-blue-500 bg-[#0f172a] text-blue-400">
                    <Check size={8} strokeWidth={3} />
                  </div>
                )}
                {step.status === "current" && (
                  <div className="flex h-3.5 w-3.5 items-center justify-center rounded-full bg-blue-600 text-white">
                    <div className="h-1 w-1 rounded-full bg-white" />
                  </div>
                )}
                {step.status === "upcoming" && (
                  <div className="h-3.5 w-3.5 rounded-full border border-slate-600" />
                )}
                <span
                  className={
                    "text-[7px] uppercase tracking-wider " +
                    (step.status === "upcoming"
                      ? "hidden text-slate-400 sm:inline"
                      : step.status === "current"
                        ? "text-white"
                        : "text-blue-400")
                  }
                >
                  {step.label}
                </span>
              </div>
            ))}
          </div>

          {/* Dotted arrow from track to output sheet */}
          <svg
            className="pointer-events-none absolute left-0 top-0 h-full w-full"
            viewBox="0 0 100 100"
            preserveAspectRatio="none"
          >
            <path
              d="M52,20 Q78,40 70,58"
              fill="none"
              stroke="#22d3ee"
              strokeOpacity="0.4"
              strokeWidth="0.6"
              strokeDasharray="2 2"
              markerEnd="url(#arrowhead)"
            />
            <defs>
              <marker
                id="arrowhead"
                markerWidth="4"
                markerHeight="4"
                refX="2"
                refY="2"
                orient="auto"
              >
                <path d="M0,0 L4,2 L0,4 Z" fill="#22d3ee" fillOpacity="0.4" />
              </marker>
            </defs>
          </svg>
        </div>

        {/* Vignette overlay — painted before the sheet/labels so it never washes them out */}
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-t from-slate-900/70 via-transparent to-transparent" />

        {/* Output sheet — mini generated infographic */}
        <div className="absolute bottom-[7.5rem] right-[-4px] w-[64%] rotate-[-3deg] rounded-md border border-blue-900/40 bg-[#172554] p-2 shadow-xl shadow-black/50 transition-transform duration-500 group-hover:-translate-y-1 group-hover:rotate-[-2deg]">
          {/* Headline bars */}
          <div className="mb-1.5 flex flex-col gap-1">
            <div className="h-1 w-full rounded-full bg-slate-200/80" />
            <div className="h-1 w-4/5 rounded-full bg-slate-200/80" />
            <div className="h-1 w-3/5 rounded-full bg-slate-200/80" />
          </div>

          <div className="flex items-end gap-2">
            {/* KPI tile */}
            <div className="shrink-0">
              <div className="font-serif text-[13px] font-bold leading-none text-cyan-100">
                208 in
              </div>
              <div className="mt-0.5 text-[6px] text-slate-400">total · 2022–2025</div>
            </div>

            {/* Mini bar chart */}
            <svg viewBox="0 0 60 24" className="h-6 w-16">
              {[6, 10, 8, 14, 11, 18, 15].map((h, i) => (
                <rect
                  key={i}
                  x={i * 8.5}
                  y={24 - h}
                  width="5"
                  height={h}
                  fill="#7dd3fc"
                  opacity={0.85}
                />
              ))}
            </svg>
          </div>

          <div className="mt-1 truncate text-[5px] text-slate-500">
            Source: NOAA GHCN-Daily · Jefferson County stations
          </div>
        </div>

        {/* Floating label — top-right (sits below the request bar / step track) */}
        <div className="absolute top-20 right-3">
          <div className="flex items-center gap-1 rounded-full bg-slate-900/80 border border-slate-700/60 px-2 py-0.5">
            <Database size={10} className="text-cyan-400" />
            <span className="text-[9px] text-slate-300 font-medium">
              Data-grounded · PostGIS
            </span>
          </div>
        </div>

        {/* Floating label — bottom-left (kept clear of the output sheet's left edge) */}
        <div className="absolute bottom-24 left-2">
          <div className="flex items-center gap-1 rounded-full bg-slate-900/80 border border-slate-700/60 px-2 py-0.5">
            <span className="text-[9px] text-slate-400 font-medium">
              Facts immutable · design generated
            </span>
          </div>
        </div>
      </div>
    </DashboardCard>
  );
}
