import { Brain, Cpu, ShieldCheck } from "lucide-react";

export function CoreAiHub() {
    return (
        <div className="relative flex flex-col items-center justify-center p-8 text-center z-10">
            {/* Central "Brain" Visual */}
            <div className="relative mb-6">
                <div className="absolute inset-0 animate-ping rounded-full bg-cyan-500/20 blur-xl duration-[3s]" />
                <div className="relative flex h-32 w-32 items-center justify-center rounded-3xl bg-slate-900 border border-cyan-500/30 shadow-[0_0_50px_-10px_rgba(6,182,212,0.3)] backdrop-blur-xl">
                    <Brain className="h-16 w-16 text-cyan-400 drop-shadow-[0_0_15px_rgba(34,211,238,0.5)]" />

                    {/* Decorative Circuit Lines */}
                    <div className="absolute -top-2 left-1/2 h-4 w-px bg-cyan-500/50" />
                    <div className="absolute -bottom-2 left-1/2 h-4 w-px bg-cyan-500/50" />
                    <div className="absolute -left-2 top-1/2 h-px w-4 bg-cyan-500/50" />
                    <div className="absolute -right-2 top-1/2 h-px w-4 bg-cyan-500/50" />
                </div>
            </div>

            <h2 className="mb-2 text-3xl font-bold tracking-tight text-white drop-shadow-md">
                <span className="text-cyan-400">FLAI</span> CORE AI
            </h2>

            <div className="flex items-center gap-2 rounded-full border border-cyan-500/20 bg-cyan-950/30 px-4 py-1.5 text-xs font-medium text-cyan-200 backdrop-blur-sm">
                <ShieldCheck className="h-3.5 w-3.5 text-cyan-400" />
                MOBILIZING ACTION & BUILDING RESILIENCE
            </div>

            {/* Decorative connection nodes for the grid */}
            <div className="absolute top-0 left-1/2 -mt-12 h-24 w-px bg-gradient-to-b from-transparent via-cyan-500/20 to-cyan-500/50 hidden md:block" />
            <div className="absolute bottom-0 left-1/2 -mb-12 h-24 w-px bg-gradient-to-t from-transparent via-cyan-500/20 to-cyan-500/50 hidden md:block" />
            <div className="absolute left-0 top-1/2 -ml-12 h-px w-24 bg-gradient-to-r from-transparent via-cyan-500/20 to-cyan-500/50 hidden md:block" />
            <div className="absolute right-0 top-1/2 -mr-12 h-px w-24 bg-gradient-to-l from-transparent via-cyan-500/20 to-cyan-500/50 hidden md:block" />
        </div>
    );
}
