import {
  Globe,
  AlertTriangle,
  TrendingUp,
} from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function SocialMonitorCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="Social Media Data Analysis"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="relative flex h-full flex-col gap-3">
        {/* Source Icons Row */}
        <div className="flex items-center gap-3">
          {/* Reddit */}
          <div className="flex items-center gap-2 rounded-full bg-[#FF4500]/10 border border-[#FF4500]/20 px-3 py-1.5">
            <div className="flex h-7 w-7 items-center justify-center rounded-full bg-[#FF4500]/20">
              <svg viewBox="0 0 24 24" className="h-4 w-4 fill-[#FF4500]">
                <path d="M12 0C5.373 0 0 5.373 0 12s5.373 12 12 12 12-5.373 12-12S18.627 0 12 0zm6.066 13.71c.044.296.07.598.07.904 0 3.088-3.695 5.594-8.258 5.594-4.563 0-8.258-2.506-8.258-5.594 0-.306.026-.608.07-.904a1.748 1.748 0 01-.632-1.34c0-.968.786-1.754 1.754-1.754.46 0 .878.178 1.19.47 1.16-.832 2.76-1.37 4.56-1.428l.89-4.148a.314.314 0 01.373-.235l2.96.66a1.24 1.24 0 012.27.544c0 .684-.556 1.24-1.24 1.24-.68 0-1.233-.55-1.24-1.23l-2.64-.588-.78 3.67c1.76.07 3.32.61 4.46 1.43.312-.292.73-.47 1.19-.47.968 0 1.754.786 1.754 1.754 0 .534-.24 1.012-.618 1.334zM8.4 12.93c0 .684.556 1.24 1.24 1.24.684 0 1.24-.556 1.24-1.24 0-.684-.556-1.24-1.24-1.24-.684 0-1.24.556-1.24 1.24zm6.77 3.26a.314.314 0 00-.444 0c-.036.036-.87.87-2.726.87-1.856 0-2.69-.834-2.726-.87a.314.314 0 00-.444.444c.048.048 1.03 1.04 3.17 1.04 2.14 0 3.122-.992 3.17-1.04a.314.314 0 000-.444zm-.41-2.02c-.684 0-1.24.556-1.24 1.24 0 .684.556 1.24 1.24 1.24.684 0 1.24-.556 1.24-1.24 0-.684-.556-1.24-1.24-1.24z" />
              </svg>
            </div>
            <span className="text-xs font-medium text-[#FF4500]/80">
              Reddit
            </span>
          </div>
        </div>

        {/* Floating Badges */}
        <div className="flex flex-wrap gap-2 mt-1">
          <div className="flex items-center gap-1.5 rounded-lg bg-blue-900/30 border border-blue-500/20 px-3 py-2">
            <Globe size={14} className="text-blue-400" />
            <div>
              <div className="text-[11px] font-semibold text-blue-200">
                Linguistic Barriers
              </div>
              <div className="text-[10px] text-blue-300/60">Identified</div>
            </div>
          </div>

          <div className="flex items-center gap-1.5 rounded-lg bg-amber-900/20 border border-amber-500/20 px-3 py-2">
            <AlertTriangle size={14} className="text-amber-400" />
            <div>
              <div className="text-[11px] font-semibold text-amber-200">
                Real-time Gaps
              </div>
            </div>
          </div>
        </div>

        {/* Community Sentiment */}
        <div className="mt-auto rounded-xl bg-slate-800/40 border border-slate-700/40 p-3">
          <div className="flex items-center justify-between mb-2">
            <div className="flex items-center gap-1.5">
              <TrendingUp size={14} className="text-emerald-400" />
              <span className="text-xs font-semibold text-slate-200">
                Community Sentiment
              </span>
            </div>
          </div>
          {/* Mini chart bars */}
          <div className="flex items-end gap-1 h-8">
            {[40, 65, 50, 80, 70, 90, 60, 75, 85].map((h, i) => (
              <div
                key={i}
                className="flex-1 rounded-sm bg-gradient-to-t from-emerald-600/60 to-emerald-400/40"
                style={{ height: `${h}%` }}
              />
            ))}
          </div>
        </div>
      </div>
    </DashboardCard>
  );
}
