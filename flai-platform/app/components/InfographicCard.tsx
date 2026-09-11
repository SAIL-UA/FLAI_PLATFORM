import { BarChart3 } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function InfographicCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="RiskScribe · Infographic Generator"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="relative h-full w-full overflow-hidden rounded-lg bg-[#0f172a] border border-slate-700/50 group-hover:border-cyan-500/30 transition-colors">
        {/* Rendered infographic, framed like a printed sheet on a desk */}
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          src="/riskscribe-sample.png"
          alt="Generated RiskScribe infographic: rainfall record for Jefferson County, AL"
          className="absolute inset-0 h-full w-full object-contain object-top transition-transform duration-500 group-hover:scale-[1.02]"
        />

        {/* Vignette overlay */}
        <div className="absolute inset-0 bg-gradient-to-t from-slate-900/80 via-transparent to-slate-900/20 pointer-events-none" />

        {/* Floating label — top-right */}
        <div className="absolute top-3 right-3">
          <div className="flex items-center gap-1 rounded-full bg-slate-900/80 border border-slate-700/60 px-2 py-0.5">
            <BarChart3 size={10} className="text-cyan-400" />
            <span className="text-[9px] text-slate-300 font-medium">
              Generated infographic
            </span>
          </div>
        </div>

        {/* Floating label — bottom-left */}
        <div className="absolute bottom-2 left-2">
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
