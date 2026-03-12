"use client";

import { motion } from "framer-motion";
import { CoreAiHub } from "./components/CoreAiHub";
import { SocialMonitorCard } from "./components/SocialMonitorCard";
import { AiMapCard } from "./components/AiMapCard";
import { KnowledgeGraphCard } from "./components/KnowledgeGraphCard";
import { InfographicCard } from "./components/InfographicCard";

export default function Home() {
  const mapUrl = process.env.NEXT_PUBLIC_MAP_URL ?? "http://localhost:3001";
  const knowledgeGraphUrl =
    process.env.NEXT_PUBLIC_KNOWLEDGE_GRAPH_URL ?? "http://localhost:7474";
  const infographicsUrl =
    process.env.NEXT_PUBLIC_INFографиICS_URL ?? "http://localhost:5173/login";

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
        <div className="relative grid grid-cols-1 gap-6 md:grid-cols-3 md:grid-rows-2 lg:gap-8 min-h-[600px]">
          {/* SVG Connection Lines — Desktop only */}
          <svg
            className="absolute inset-0 w-full h-full pointer-events-none hidden md:block z-0"
            viewBox="0 0 1200 700"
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
                id="line-grad-tl"
                x1="600"
                y1="320"
                x2="320"
                y2="160"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
              <linearGradient
                id="line-grad-tr"
                x1="600"
                y1="320"
                x2="880"
                y2="160"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
              <linearGradient
                id="line-grad-bl"
                x1="600"
                y1="380"
                x2="320"
                y2="540"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
              <linearGradient
                id="line-grad-br"
                x1="600"
                y1="380"
                x2="880"
                y2="540"
                gradientUnits="userSpaceOnUse"
              >
                <stop offset="0%" stopColor="rgba(6,182,212,0.5)" />
                <stop offset="100%" stopColor="rgba(6,182,212,0.08)" />
              </linearGradient>
            </defs>

            {/* Center to Top-Left (Social Media) */}
            <path
              d="M 560,310 C 480,280 400,230 320,175"
              stroke="url(#line-grad-tl)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 550,320 C 460,300 370,260 290,200"
              stroke="url(#line-grad-tl)"
              strokeWidth="1"
              opacity="0.5"
            />

            {/* Center to Top-Right (Knowledge Graph) */}
            <path
              d="M 640,310 C 720,280 800,230 880,175"
              stroke="url(#line-grad-tr)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 650,320 C 740,300 830,260 910,200"
              stroke="url(#line-grad-tr)"
              strokeWidth="1"
              opacity="0.5"
            />

            {/* Center to Bottom-Left (AI Map) */}
            <path
              d="M 560,390 C 480,420 400,470 320,525"
              stroke="url(#line-grad-bl)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 550,380 C 460,400 370,440 290,500"
              stroke="url(#line-grad-bl)"
              strokeWidth="1"
              opacity="0.5"
            />

            {/* Center to Bottom-Right (Infographic) */}
            <path
              d="M 640,390 C 720,420 800,470 880,525"
              stroke="url(#line-grad-br)"
              strokeWidth="2"
              filter="url(#line-glow)"
            />
            <path
              d="M 650,380 C 740,400 830,440 910,500"
              stroke="url(#line-grad-br)"
              strokeWidth="1"
              opacity="0.5"
            />

            {/* Small glowing dots at connection endpoints */}
            <circle cx="320" cy="175" r="3" fill="rgba(6,182,212,0.4)" />
            <circle cx="880" cy="175" r="3" fill="rgba(6,182,212,0.4)" />
            <circle cx="320" cy="525" r="3" fill="rgba(6,182,212,0.4)" />
            <circle cx="880" cy="525" r="3" fill="rgba(6,182,212,0.4)" />
          </svg>

          {/* Top Left: Knowledge Graph */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="md:col-start-1 md:row-start-1 z-10"
          >
            <KnowledgeGraphCard href={knowledgeGraphUrl} />
          </motion.div>

          {/* Center: CORE AI HUB */}
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.6 }}
            className="flex items-center justify-center md:col-start-2 md:row-span-2 md:row-start-1 z-10"
          >
            <CoreAiHub />
          </motion.div>

          {/* Top Right: AI Map & Geospatial Assistant */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="md:col-start-3 md:row-start-1 z-10"
          >
            <AiMapCard href={mapUrl} />
          </motion.div>

          {/* Bottom Left: Social Media Data Analysis */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.3 }}
            className="md:col-start-1 md:row-start-2 z-10"
          >
            <SocialMonitorCard href="/social" />
          </motion.div>

          {/* Bottom Right: Infographic Generator */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.4 }}
            className="md:col-start-3 md:row-start-2 z-10"
          >
            <InfographicCard href={infographicsUrl} />
          </motion.div>
        </div>
      </div>
    </main>
  );
}
