import { Map, Send } from "lucide-react";
import { DashboardCard } from "./DashboardCard";
import Image from "next/image";

export function AiMapCard({ href }: { href: string }) {
    return (
        <DashboardCard title="AI Map & Geospatial Assistant" className="h-full min-h-[280px]" onClick={() => window.location.href = href}>
            <div className="relative h-full w-full overflow-hidden rounded-lg bg-slate-800/50 border border-slate-700/50 group-hover:border-cyan-500/30 transition-colors">
                {/* Map Background Pattern (Abstract) */}
                <div className="absolute inset-0 bg-[url('https://api.mapbox.com/styles/v1/mapbox/dark-v10/static/-86.9023,32.3182,6,0/400x300?access_token=pk.eyJ1IjoiZXhhbXBsZSIsImEiOiJYYXXXIn0')] bg-cover bg-center opacity-40 mix-blend-luminosity" />
                <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-transparent to-transparent" />

                {/* Flood Zone Overlay Mock */}
                <div className="absolute inset-0 flex items-center justify-center opacity-60">
                    <svg viewBox="0 0 100 100" className="w-full h-full text-cyan-500 fill-current opacity-20">
                        <path d="M20,50 Q40,20 60,50 T100,50" stroke="currentColor" strokeWidth="0.5" fill="none" />
                        <path d="M0,60 Q30,40 60,70 T100,60" stroke="currentColor" strokeWidth="0.5" fill="none" />
                    </svg>
                </div>

                {/* Chat Interface Mockup */}
                <div className="absolute bottom-3 right-3 left-8 rounded-lg bg-slate-900/90 border border-slate-700 p-2 shadow-xl backdrop-blur-md transform translate-y-2 group-hover:translate-y-0 transition-transform">
                    <div className="flex flex-col gap-2">
                        <div className="self-end rounded-lg rounded-tr-none bg-cyan-600/20 px-2 py-1 text-[10px] text-cyan-100 border border-cyan-500/30">
                            How can I prepare?
                        </div>
                        <div className="self-start rounded-lg rounded-tl-none bg-slate-700/50 px-2 py-1 text-[10px] text-slate-300 border border-slate-600/30 mb-1">
                            View personalized route...
                        </div>

                        {/* Input Fake */}
                        <div className="mt-1 flex items-center gap-2 rounded bg-black/40 px-2 py-1.5 border border-white/5">
                            <div className="h-1 w-1.5 animate-pulse rounded-full bg-cyan-500" />
                            <div className="text-[9px] text-slate-500">AI Chat...</div>
                            <Send size={10} className="ml-auto text-slate-600" />
                        </div>
                    </div>
                </div>

                {/* Floating Icons */}
                <div className="absolute top-3 left-3 flex flex-col gap-2">
                    <div className="rounded p-1.5 bg-slate-900/80 border border-slate-600 text-cyan-400 shadow-lg">
                        <Map size={16} />
                    </div>
                </div>
            </div>
        </DashboardCard>
    );
}
