import { Brain, Cpu, ShieldCheck } from "lucide-react";

export function CoreAiHub() {
    return (
        <div className="relative flex flex-col items-center justify-center p-8 text-center z-10">
            {/* Central "Brain" Visual */}
            <div className="relative mb-6">
                <div className="absolute inset-0 animate-ping rounded-full bg-cyan-500/20 blur-xl duration-[3s]" />
                <div className="relative flex h-[120px] w-[120px] items-center justify-center rounded-full bg-slate-900 ring-4 ring-cyan-500/50 ring-offset-slate-950 ring-offset-2 shadow-[0_0_50px_-10px_rgba(6,182,212,0.3)] backdrop-blur-xl overflow-hidden">
                    <img
                        src="/FLAI_logo_2.jpeg"
                        alt="FLAI Brain Logo"
                        className="absolute h-[128px] w-[128px] max-w-none object-cover opacity-90 transition-opacity hover:opacity-100"
                    />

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

            <div className="flex items-center gap-1.5 rounded-full border border-cyan-500/20 bg-cyan-950/30 px-3 py-1 text-sm font-medium text-cyan-200 backdrop-blur-sm whitespace-nowrap">
                <ShieldCheck className="h-4 w-4 text-cyan-400" />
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
