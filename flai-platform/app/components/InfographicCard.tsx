import {
  FileText,
  ArrowRight,
  Home,
  ShieldAlert,
  BarChart,
  Waves,
} from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function InfographicCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="RiskScribe · Infographic Generator"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="flex h-full flex-col justify-between p-1">
        {/* Header Banner */}
        <div className="relative mb-2 overflow-hidden rounded-lg bg-gradient-to-br from-slate-800 to-slate-900 border border-slate-700 p-3">
          <div className="mb-3 text-center text-xs font-bold text-white uppercase tracking-wider border-b border-white/10 pb-2">
            Data-grounded infographics from plain-English requests
          </div>

          {/* Flow Diagram */}
          <div className="flex items-center justify-around">
            <div className="flex flex-col items-center gap-1">
              <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-cyan-900/40 border border-cyan-500/20">
                <Home size={18} className="text-cyan-300" />
              </div>
            </div>

            <ArrowRight size={14} className="text-slate-600 shrink-0" />

            <div className="flex flex-col items-center gap-1 relative">
              <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-orange-900/30 border border-orange-500/20">
                <ShieldAlert
                  size={20}
                  className="text-orange-400 animate-pulse"
                />
              </div>
            </div>

            <ArrowRight size={14} className="text-slate-600 shrink-0" />

            <div className="flex flex-col items-center gap-1">
              <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-emerald-900/30 border border-emerald-500/20">
                <FileText size={18} className="text-emerald-300" />
              </div>
            </div>
          </div>

          {/* Visual Flow Path */}
          <div className="absolute bottom-0 left-0 right-0 h-8 bg-gradient-to-t from-cyan-900/15 to-transparent" />
        </div>

        {/* Generated Infographic label */}
        <div className="flex items-center gap-2 mb-2 rounded-lg bg-slate-800/30 border border-slate-700/30 px-3 py-2">
          <div className="flex h-7 w-7 items-center justify-center rounded bg-teal-900/40 border border-teal-500/20">
            <Waves size={14} className="text-teal-400" />
          </div>
          <span className="text-xs text-slate-300 font-medium">
            Generated Infographic
          </span>
        </div>

        {/* Footer: Actionable Recommendations */}
        <div className="flex items-center justify-between rounded-lg bg-slate-800/30 p-2.5 border border-slate-700/30">
          <div className="flex items-center gap-2">
            <div className="rounded bg-emerald-500/20 p-1 text-emerald-400">
              <BarChart size={14} />
            </div>
            <span className="text-xs text-slate-300 font-medium">
              Facts immutable · design generated
            </span>
          </div>
        </div>
      </div>
    </DashboardCard>
  );
}
