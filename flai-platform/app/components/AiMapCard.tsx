import { Send, MapPin, Plus, Minus, MessageCircle } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

export function AiMapCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="FLAI-Geo: Geospatial Intelligence"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="relative h-full w-full overflow-hidden rounded-lg bg-[#1a2332] border border-slate-700/50 group-hover:border-cyan-500/30 transition-colors">
        {/* Realistic Map SVG */}
        <svg
          viewBox="0 0 400 280"
          className="absolute inset-0 w-full h-full"
          preserveAspectRatio="xMidYMid slice"
        >
          <defs>
            {/* Water pattern */}
            <linearGradient id="river-grad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#1e3a5f" />
              <stop offset="100%" stopColor="#1a4a6e" />
            </linearGradient>
            {/* Terrain tones */}
            <radialGradient id="terrain1" cx="25%" cy="35%" r="40%">
              <stop offset="0%" stopColor="#1f3328" />
              <stop offset="100%" stopColor="#172a20" />
            </radialGradient>
            <radialGradient id="terrain2" cx="70%" cy="60%" r="35%">
              <stop offset="0%" stopColor="#1e3025" />
              <stop offset="100%" stopColor="#15261c" />
            </radialGradient>
            {/* Flood zone gradient */}
            <radialGradient id="flood-zone" cx="40%" cy="50%" r="25%">
              <stop offset="0%" stopColor="rgba(239,68,68,0.25)" />
              <stop offset="50%" stopColor="rgba(251,146,60,0.12)" />
              <stop offset="100%" stopColor="transparent" />
            </radialGradient>
          </defs>

          {/* Base terrain */}
          <rect width="400" height="280" fill="#14231f" />
          <rect width="400" height="280" fill="url(#terrain1)" />
          <rect width="400" height="280" fill="url(#terrain2)" />

          {/* County / region boundaries */}
          <path
            d="M0,90 L95,85 L160,95 L220,80 L290,92 L400,85"
            stroke="#2d4a3e"
            strokeWidth="0.8"
            fill="none"
          />
          <path
            d="M0,180 L110,175 L190,190 L270,172 L350,185 L400,178"
            stroke="#2d4a3e"
            strokeWidth="0.8"
            fill="none"
          />
          <path
            d="M130,0 L125,70 L140,140 L128,210 L135,280"
            stroke="#2d4a3e"
            strokeWidth="0.8"
            fill="none"
          />
          <path
            d="M280,0 L275,65 L285,130 L270,200 L278,280"
            stroke="#2d4a3e"
            strokeWidth="0.8"
            fill="none"
          />

          {/* River */}
          <path
            d="M0,130 C40,125 70,140 110,128 C150,116 170,145 210,135 C250,125 280,150 320,138 C350,128 380,142 400,136"
            stroke="url(#river-grad)"
            strokeWidth="8"
            fill="none"
            strokeLinecap="round"
            opacity="0.9"
          />
          <path
            d="M0,130 C40,125 70,140 110,128 C150,116 170,145 210,135 C250,125 280,150 320,138 C350,128 380,142 400,136"
            stroke="#2a5a7a"
            strokeWidth="3"
            fill="none"
            strokeLinecap="round"
            opacity="0.5"
          />
          {/* Tributary */}
          <path
            d="M180,0 C175,30 185,60 190,90 C195,108 200,118 210,135"
            stroke="#1e4a60"
            strokeWidth="4"
            fill="none"
            strokeLinecap="round"
            opacity="0.7"
          />

          {/* Roads — major */}
          <path
            d="M0,60 L100,58 L200,65 L300,55 L400,62"
            stroke="#3a4a42"
            strokeWidth="1.5"
            fill="none"
          />
          <path
            d="M0,210 L120,215 L240,205 L360,212 L400,208"
            stroke="#3a4a42"
            strokeWidth="1.5"
            fill="none"
          />
          <path
            d="M60,0 L55,70 L65,140 L58,210 L62,280"
            stroke="#3a4a42"
            strokeWidth="1.5"
            fill="none"
          />
          <path
            d="M340,0 L335,80 L342,160 L338,240 L340,280"
            stroke="#3a4a42"
            strokeWidth="1.5"
            fill="none"
          />
          {/* Roads — minor */}
          <path
            d="M200,0 L195,60 L205,140 L198,200 L202,280"
            stroke="#2e3d36"
            strokeWidth="0.8"
            fill="none"
          />
          <path
            d="M0,155 L90,150 L180,160 L280,148 L400,155"
            stroke="#2e3d36"
            strokeWidth="0.8"
            fill="none"
          />

          {/* Flood risk zone overlay */}
          <rect width="400" height="280" fill="url(#flood-zone)" />

          {/* City/town blocks (subtle) */}
          <rect
            x="55"
            y="50"
            width="20"
            height="16"
            rx="2"
            fill="#2a3d33"
            opacity="0.6"
          />
          <rect
            x="190"
            y="195"
            width="25"
            height="20"
            rx="2"
            fill="#2a3d33"
            opacity="0.6"
          />
          <rect
            x="330"
            y="48"
            width="18"
            height="14"
            rx="2"
            fill="#2a3d33"
            opacity="0.6"
          />

          {/* Map pin markers */}
          {/* Red flood alert pin */}
          <g transform="translate(155,100)">
            <circle
              r="8"
              fill="rgba(239,68,68,0.2)"
              stroke="none"
              className="animate-ping"
              style={{ animationDuration: "2s" } as React.CSSProperties}
            />
            <circle r="4" fill="#ef4444" stroke="#fca5a5" strokeWidth="1" />
          </g>
          {/* Cyan pin */}
          <g transform="translate(260,160)">
            <circle r="3.5" fill="#06b6d4" stroke="#67e8f9" strokeWidth="0.8" />
          </g>
          {/* Teal pin */}
          <g transform="translate(90,200)">
            <circle r="3" fill="#14b8a6" stroke="#5eead4" strokeWidth="0.8" />
          </g>
          {/* Amber pin */}
          <g transform="translate(320,110)">
            <circle r="3" fill="#f59e0b" stroke="#fcd34d" strokeWidth="0.8" />
          </g>

          {/* Text labels */}
          <text
            x="62"
            y="46"
            fill="#64748b"
            fontSize="6"
            fontFamily="monospace"
          >
            Tuscaloosa
          </text>
          <text
            x="195"
            y="191"
            fill="#64748b"
            fontSize="6"
            fontFamily="monospace"
          >
            Montgomery
          </text>
          <text
            x="330"
            y="44"
            fill="#64748b"
            fontSize="5.5"
            fontFamily="monospace"
          >
            Huntsville
          </text>
        </svg>

        {/* Vignette overlay */}
        <div className="absolute inset-0 bg-gradient-to-t from-slate-900/70 via-transparent to-slate-900/30 pointer-events-none" />

        {/* Zoom controls */}
        <div className="absolute top-3 left-3 flex flex-col gap-1">
          <div className="flex h-6 w-6 items-center justify-center rounded bg-slate-900/80 border border-slate-600/60 text-slate-400">
            <Plus size={12} />
          </div>
          <div className="flex h-6 w-6 items-center justify-center rounded bg-slate-900/80 border border-slate-600/60 text-slate-400">
            <Minus size={12} />
          </div>
        </div>

        {/* Floating labels */}
        <div className="absolute top-3 right-3">
          <div className="flex items-center gap-1 rounded-full bg-slate-900/80 border border-slate-700/60 px-2 py-0.5">
            <MapPin size={10} className="text-red-400" />
            <span className="text-[9px] text-slate-300 font-medium">
              Flood Zones
            </span>
          </div>
        </div>

        {/* Chat widget — bottom-right corner */}
        <div className="absolute bottom-2 right-2 w-[55%] max-w-[180px] rounded-lg bg-slate-900/95 border border-slate-700/80 shadow-xl backdrop-blur-md overflow-hidden transform translate-y-1 group-hover:translate-y-0 transition-transform">
          {/* Chat header */}
          <div className="flex items-center gap-1.5 bg-cyan-900/30 border-b border-slate-700/50 px-2 py-1">
            <MessageCircle size={10} className="text-cyan-400" />
            <span className="text-[9px] font-semibold text-cyan-200">
              AI Chat
            </span>
            <div className="ml-auto h-1.5 w-1.5 rounded-full bg-emerald-400 animate-pulse" />
          </div>
          {/* Messages */}
          <div className="flex flex-col gap-1.5 p-1.5">
            <div className="self-end rounded-md rounded-tr-none bg-cyan-600/20 px-2 py-1 text-[9px] text-cyan-100 border border-cyan-500/20">
              How can I prepare?
            </div>
            <div className="self-start rounded-md rounded-tl-none bg-slate-700/50 px-2 py-1 text-[9px] text-slate-300 border border-slate-600/20">
              View personalized route...
            </div>
            {/* Input */}
            <div className="flex items-center gap-1.5 rounded bg-black/40 px-1.5 py-1 border border-white/5">
              <div className="h-1 w-1 animate-pulse rounded-full bg-cyan-500" />
              <span className="text-[8px] text-slate-500">Ask anything...</span>
              <Send size={8} className="ml-auto text-cyan-600" />
            </div>
          </div>
        </div>

        {/* Community Leaders label — bottom-left */}
        <div className="absolute bottom-2 left-2">
          <div className="flex items-center gap-1 rounded-full bg-slate-900/80 border border-slate-700/60 px-2 py-0.5">
            <span className="text-[9px] text-slate-400 font-medium">
              Interactive Comprehension
            </span>
          </div>
        </div>
      </div>
    </DashboardCard>
  );
}
