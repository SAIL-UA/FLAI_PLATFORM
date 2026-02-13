import { Share2, BookOpen, Database } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function KnowledgeGraphCard({ href }: { href: string }) {
    return (
        <DashboardCard title="Knowledge Graph (KG)" className="h-full min-h-[280px]" onClick={() => window.location.href = href}>
            <div className="relative flex h-full items-center justify-center p-4">
                {/* Network Viz Mock */}
                <div className="relative h-40 w-full max-w-[240px]">
                    {/* Nodes */}
                    <div className="absolute top-0 left-1/2 -translate-x-1/2 flex flex-col items-center">
                        <div className="h-3 w-3 rounded-full bg-emerald-400 shadow-[0_0_10px_rgba(52,211,153,0.6)]" />
                        <div className="mt-1 text-[10px] text-emerald-100 font-medium">Flood Ontology</div>
                    </div>

                    <div className="absolute bottom-0 left-0 flex flex-col items-center">
                        <div className="h-3 w-3 rounded-full bg-teal-500 shadow-[0_0_10px_rgba(20,184,166,0.5)]" />
                        <div className="mt-1 text-[10px] text-teal-200/70">Vulnerable Communities</div>
                    </div>

                    <div className="absolute bottom-0 right-0 flex flex-col items-center">
                        <div className="h-3 w-3 rounded-full bg-teal-500 shadow-[0_0_10px_rgba(20,184,166,0.5)]" />
                        <div className="mt-1 text-[10px] text-teal-200/70">Gov Data</div>
                    </div>

                    {/* Edges */}
                    <svg className="absolute inset-0 h-full w-full pointer-events-none">
                        <line x1="50%" y1="10%" x2="10%" y2="90%" stroke="rgba(52,211,153,0.3)" strokeWidth="1" />
                        <line x1="50%" y1="10%" x2="90%" y2="90%" stroke="rgba(52,211,153,0.3)" strokeWidth="1" />
                        <line x1="10%" y1="90%" x2="90%" y2="90%" stroke="rgba(52,211,153,0.1)" strokeWidth="1" />
                    </svg>

                    {/* Floating decorative particles */}
                    <div className="absolute top-1/2 left-1/2 h-1 w-1 bg-white/50 rounded-full animate-ping" style={{ animationDuration: '3s' }} />
                </div>

                <div className="absolute bottom-2 right-2 flex gap-2">
                    <div className="rounded-full bg-slate-800 p-1.5 text-slate-400 border border-slate-700">
                        <Database size={12} />
                    </div>
                </div>
            </div>
            <div className="absolute top-12 right-4 w-24 text-right">
                <div className="text-[10px] text-slate-500 uppercase tracking-wider">Semantic Foundation</div>
            </div>
        </DashboardCard>
    );
}
