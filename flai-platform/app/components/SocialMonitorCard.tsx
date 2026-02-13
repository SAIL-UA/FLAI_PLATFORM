import { MessageSquare, Twitter, Globe, AlertTriangle, TrendingUp } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function SocialMonitorCard({ href }: { href: string }) {
    return (
        <DashboardCard title="Social Media Data Analysis" className="h-full min-h-[280px]" onClick={() => window.location.href = href}>
            <div className="grid h-full grid-cols-2 gap-4">
                {/* Left Column: Stats & Sources */}
                <div className="flex flex-col gap-3">
                    <div className="flex items-center gap-3 rounded-lg bg-slate-800/50 p-3 border border-slate-700/50">
                        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-[#FF4500]/20 text-[#FF4500]">
                            <MessageSquare size={20} />
                        </div>
                        <div>
                            <div className="text-xs text-slate-400">Sources</div>
                            <div className="font-bold text-slate-200">Reddit, X</div>
                        </div>
                    </div>

                    <div className="flex items-center gap-3 rounded-lg bg-slate-800/50 p-3 border border-slate-700/50">
                        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-yellow-500/20 text-yellow-500">
                            <AlertTriangle size={20} />
                        </div>
                        <div>
                            <div className="text-xs text-slate-400">Risk Signals</div>
                            <div className="font-bold text-slate-200">Detected</div>
                        </div>
                    </div>

                    <div className="mt-auto rounded-lg bg-blue-900/20 p-3 border border-blue-500/20">
                        <div className="flex items-center gap-2 text-xs font-medium text-blue-300 mb-1">
                            <Globe size={12} />
                            Linguistic Barriers
                        </div>
                        <div className="h-1.5 w-full rounded-full bg-slate-700 mt-1">
                            <div className="h-1.5 w-3/4 rounded-full bg-blue-500" />
                        </div>
                        <div className="mt-1 text-[10px] text-slate-400 text-right">Identified</div>
                    </div>
                </div>

                {/* Right Column: Sentiment Vis (Mock) */}
                <div className="relative flex flex-col items-center justify-center rounded-xl bg-slate-800/30 p-2 border border-slate-700/30">
                    <div className="text-xs font-medium text-slate-400 mb-2 w-full text-left">Community Sentiment</div>
                    <div className="relative flex h-24 w-24 items-center justify-center">
                        <Globe className="h-16 w-16 text-slate-600 opacity-20 absolute" />
                        {/* Mock Chart Circles */}
                        <div className="absolute h-full w-full rounded-full border-4 border-slate-700 border-t-green-500 transform -rotate-45" />
                        <div className="absolute h-[80%] w-[80%] rounded-full border-4 border-transparent border-r-red-500 transform rotate-12" />
                    </div>
                    <div className="mt-2 flex items-center gap-1 text-xs text-green-400">
                        <TrendingUp size={12} />
                        <span>Positive Trend</span>
                    </div>
                </div>
            </div>
        </DashboardCard>
    );
}
