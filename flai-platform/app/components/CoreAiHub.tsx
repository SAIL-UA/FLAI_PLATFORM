import { ShieldCheck } from "lucide-react";

export function CoreAiHub() {
  return (
    <div className="relative flex flex-col items-center justify-center p-6 text-center z-10">
      {/* Central "Brain" Visual */}
      <div className="relative mb-4">
        <div className="absolute inset-0 animate-ping rounded-full bg-cyan-500/20 blur-xl duration-[3s]" />
        <div className="absolute -inset-4 rounded-full bg-cyan-500/5 blur-2xl" />
        <div className="relative flex h-[110px] w-[110px] items-center justify-center rounded-full bg-slate-900 ring-4 ring-cyan-500/50 ring-offset-slate-950 ring-offset-2 shadow-[0_0_60px_-10px_rgba(6,182,212,0.4)] backdrop-blur-xl overflow-hidden">
          <img
            src="/FLAI_logo_2.jpeg"
            alt="FLAI Brain Logo"
            className="absolute h-[120px] w-[120px] max-w-none object-cover opacity-90 transition-opacity hover:opacity-100"
          />
        </div>
      </div>

      <h2 className="mb-3 text-3xl md:text-4xl font-bold tracking-tight text-white drop-shadow-md">
        <span className="text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-teal-300">
          Flood Language
        </span>{" "}
        AI
      </h2>

      {/* Upward Arrow */}
      <div className="relative mb-3">
        <svg
          width="48"
          height="56"
          viewBox="0 0 48 56"
          className="drop-shadow-[0_0_12px_rgba(52,211,153,0.5)]"
        >
          <defs>
            <linearGradient id="arrow-grad" x1="0" y1="1" x2="0" y2="0">
              <stop offset="0%" stopColor="#059669" />
              <stop offset="100%" stopColor="#34d399" />
            </linearGradient>
          </defs>
          <path
            d="M24 0 L48 24 L36 24 L36 56 L12 56 L12 24 L0 24 Z"
            fill="url(#arrow-grad)"
          />
        </svg>
        <div className="absolute inset-0 blur-lg opacity-40">
          <svg width="48" height="56" viewBox="0 0 48 56">
            <path
              d="M24 0 L48 24 L36 24 L36 56 L12 56 L12 24 L0 24 Z"
              fill="#34d399"
            />
          </svg>
        </div>
      </div>

      <div className="flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-950/40 px-4 py-2 text-sm font-bold text-emerald-200 backdrop-blur-sm whitespace-nowrap uppercase tracking-wider shadow-[0_0_20px_-5px_rgba(52,211,153,0.3)]">
        <ShieldCheck className="h-3.5 w-3.5 text-emerald-400" />
        MOBILIZING ACTION &amp; BUILDING RESILIENCE
      </div>

      {/* Decorative connection stubs for the grid (visible on desktop) */}
      <div className="absolute top-0 left-1/2 -mt-8 h-16 w-px bg-gradient-to-b from-transparent via-cyan-500/20 to-cyan-500/40 hidden md:block" />
      <div className="absolute bottom-0 left-1/2 -mb-8 h-16 w-px bg-gradient-to-t from-transparent via-cyan-500/20 to-cyan-500/40 hidden md:block" />
      <div className="absolute left-0 top-1/2 -ml-8 h-px w-16 bg-gradient-to-r from-transparent via-cyan-500/20 to-cyan-500/40 hidden md:block" />
      <div className="absolute right-0 top-1/2 -mr-8 h-px w-16 bg-gradient-to-l from-transparent via-cyan-500/20 to-cyan-500/40 hidden md:block" />
    </div>
  );
}
