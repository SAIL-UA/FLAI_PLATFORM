import { FileText, ArrowRight, Home, ShieldAlert, BarChart } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function InfographicCard({ href }: { href: string }) {
    return (
        <DashboardCard title="Infographic Generator" className="h-full min-h-[280px]" onClick={() => window.location.href = href}>
            <div className="flex h-full flex-col justify-between p-2">

                {/* Header/Preview */}
                <div className="relative mb-2 flex-1 overflow-hidden rounded-lg bg-gradient-to-br from-slate-800 to-slate-900 border border-slate-700 p-3">
                    <div className="mb-2 text-center text-xs font-bold text-white uppercase tracking-wider border-b border-white/10 pb-1">
                        Clear, Personalized Public Alerts
                    </div>

                    <div className="flex items-center justify-around mt-4">
                        <div className="flex flex-col items-center gap-1 opacity-80">
                            <Home size={20} className="text-cyan-300" />
                            <div className="h-1 w-6 bg-cyan-900/50 rounded-full" />
                        </div>

                        <ArrowRight size={16} className="text-slate-600" />

                        <div className="flex flex-col items-center gap-1 relative">
                            <ShieldAlert size={24} className="text-orange-400 animate-pulse" />
                        </div>

                        <ArrowRight size={16} className="text-slate-600" />

                        <div className="flex flex-col items-center gap-1 opacity-80">
                            <FileText size={20} className="text-emerald-300" />
                            <div className="h-1 w-6 bg-emerald-900/50 rounded-full" />
                        </div>
                    </div>

                    {/* Visual Flow Path */}
                    <div className="absolute bottom-0 left-0 right-0 h-10 bg-gradient-to-t from-cyan-900/20 to-transparent" />
                </div>

                {/* Footer Actions */}
                <div className="flex items-center justify-between rounded-lg bg-slate-800/30 p-2 border border-slate-700/30">
                    <div className="flex items-center gap-2">
                        <div className="rounded bg-emerald-500/20 p-1 text-emerald-400">
                            <BarChart size={14} />
                        </div>
                        <span className="text-xs text-slate-300 font-medium">Actionable Recommendations</span>
                    </div>
                </div>
            </div>
        </DashboardCard>
    );
}
