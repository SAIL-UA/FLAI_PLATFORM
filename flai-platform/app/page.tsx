"use client";

import { motion } from "framer-motion";
import { CoreAiHub } from "./components/CoreAiHub";
import { AiMapCard } from "./components/AiMapCard";
import { InfographicCard } from "./components/InfographicCard";

export default function Home() {
  const mapUrl = process.env.NEXT_PUBLIC_MAP_URL ?? "http://localhost:3001";
  const riskscribeUrl =
    process.env.NEXT_PUBLIC_RISKSCRIBE_URL ?? "http://localhost:3002";

  return (
    <main className="relative flex min-h-screen flex-col items-center justify-center overflow-hidden bg-slate-950 px-4 py-8 md:px-8">
      {/* Background Ambience */}
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 h-[600px] w-[1200px] bg-cyan-500/8 blur-[150px] rounded-full mix-blend-screen" />
        <div className="absolute bottom-0 right-0 h-[400px] w-[400px] bg-teal-500/8 blur-[120px] rounded-full mix-blend-screen" />
        <div className="absolute bottom-0 left-0 h-[400px] w-[400px] bg-cyan-500/6 blur-[120px] rounded-full mix-blend-screen" />
      </div>

      {/* Circuit Board Grid Pattern */}
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#0e7490_0.5px,transparent_0.5px),linear-gradient(to_bottom,#0e7490_0.5px,transparent_0.5px)] bg-[size:40px_40px] opacity-[0.04] pointer-events-none" />
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#80808012_1px,transparent_1px),linear-gradient(to_bottom,#80808012_1px,transparent_1px)] bg-[size:24px_24px] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_70%,transparent_100%)] pointer-events-none" />

      <div className="relative z-10 w-full max-w-7xl">
        {/* Title */}
        <motion.h1
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="mb-6 text-center text-2xl md:text-3xl lg:text-[2.75rem] font-bold tracking-tight"
        >
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 via-teal-300 to-emerald-400 drop-shadow-sm">
            FLAI PLATFORM:
          </span>{" "}
          <span className="text-slate-200">
            AI-Enhanced Flood Storytelling &amp; Resilience
          </span>
        </motion.h1>

        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="mb-4 flex justify-center"
        >
          <a
            href="/research"
            className="inline-flex items-center gap-2 rounded-full border border-cyan-500/30 bg-cyan-500/10 px-5 py-2 text-sm font-medium text-cyan-300 backdrop-blur-sm transition-all hover:border-cyan-400/50 hover:bg-cyan-500/20 hover:text-cyan-200"
          >
            View Research
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </a>
        </motion.div>

        {/* Hub & Spoke Grid Layout with Connection Lines */}
        <div className="relative grid grid-cols-1 gap-6 md:grid-cols-3 md:grid-rows-1 lg:gap-8 min-h-[420px]">
          {/* SVG Connection Lines — Desktop only */}
          <svg
            className="absolute inset-0 w-full h-full pointer-events-none hidden md:block z-0"
            viewBox="0 0 1200 400"
            preserveAspectRatio="xMidYMid meet"
            fill="none"
          >
            <defs>
              <filter id="line-glow">
                <feGaussianBlur stdDeviation="3" result="blur" />
                <feMerge>
                  <feMergeNode in="blur" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>
              <linearGradient
                id="line-grad-l"
                x1="560"
                y1="200"
                x2="320"
                y2="200"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
              <linearGradient
                id="line-grad-r"
                x1="640"
                y1="200"
                x2="880"
                y2="200"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
            </defs>

            {/* Center to Left (AI Map) */}
            <path
              d="M 560,200 C 480,200 400,200 320,200"
              stroke="url(#line-grad-l)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 550,210 C 460,210 370,210 290,210"
              stroke="url(#line-grad-l)"
              strokeWidth="1"
              opacity="0.5"
            />

            {/* Center to Right (RiskScribe) */}
            <path
              d="M 640,200 C 720,200 800,200 880,200"
              stroke="url(#line-grad-r)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 650,210 C 740,210 830,210 910,210"
              stroke="url(#line-grad-r)"
              strokeWidth="1"
              opacity="0.5"
            />
          </svg>

          {/* Left: AI Map & Geospatial Assistant */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="md:col-start-1 md:row-start-1 z-10"
          >
            <AiMapCard href={mapUrl} />
          </motion.div>

          {/* Center: CORE AI HUB */}
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.6 }}
            className="flex items-center justify-center md:col-start-2 md:row-start-1 z-10"
          >
            <CoreAiHub />
          </motion.div>

          {/* Right: RiskScribe Infographic Generator */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="md:col-start-3 md:row-start-1 z-10"
          >
            <InfographicCard href={riskscribeUrl} />
          </motion.div>
        </div>
      </div>
    </main>
  );
}
