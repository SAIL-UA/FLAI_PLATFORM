"use client";

import { motion } from "framer-motion";
import { CoreAiHub } from "./components/CoreAiHub";
import { SocialMonitorCard } from "./components/SocialMonitorCard";
import { AiMapCard } from "./components/AiMapCard";
import { KnowledgeGraphCard } from "./components/KnowledgeGraphCard";
import { InfographicCard } from "./components/InfographicCard";

export default function Home() {
  const mapUrl = process.env.NEXT_PUBLIC_MAP_URL ?? "http://localhost:3001";
  const knowledgeGraphUrl = process.env.NEXT_PUBLIC_KNOWLEDGE_GRAPH_URL ?? "http://localhost:7474";
  const infographicsUrl = process.env.NEXT_PUBLIC_INFографиICS_URL ?? "http://localhost:5173/login";

  return (
    <main className="relative flex min-h-screen flex-col items-center justify-center overflow-hidden bg-slate-950 px-4 py-8 md:px-8">

      {/* Background Ambience */}
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 h-[500px] w-[1000px] bg-cyan-500/10 blur-[120px] rounded-full mix-blend-screen" />
        <div className="absolute bottom-0 right-0 h-[400px] w-[400px] bg-indigo-500/10 blur-[100px] rounded-full mix-blend-screen" />
      </div>

      {/* Grid Pattern Mesh */}
      <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-20 mix-blend-overlay pointer-events-none" />
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#80808012_1px,transparent_1px),linear-gradient(to_bottom,#80808012_1px,transparent_1px)] bg-[size:24px_24px] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_50%,#000_70%,transparent_100%)] pointer-events-none" />


      <div className="relative z-10 w-full max-w-7xl">
        <div className="mb-4 flex items-center gap-4 text-emerald-400">
          <div className="h-12 w-12 bg-red-800 text-white font-serif text-3xl flex items-center justify-center rounded-sm font-bold shadow-md">
            A
          </div>
          <h1 className="text-xl md:text-3xl font-bold tracking-tight text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-cyan-400 drop-shadow-sm">
            FLAI PLATFORM: <span className="text-slate-200">AI-Enhanced Flood Storytelling & Resilience</span>
          </h1>
        </div>

        {/* Hub & Spoke Grid Layout */}
        <div className="grid grid-cols-1 gap-6 md:grid-cols-3 md:grid-rows-2 lg:gap-8 min-h-[600px]">

          {/* Top Left: Social Analysis */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="md:col-start-1 md:row-start-1"
          >
            <SocialMonitorCard href="/social" />
          </motion.div>

          {/* Center: CORE AI HUB */}
          <motion.div
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.6 }}
            className="flex items-center justify-center md:col-start-2 md:row-span-2 md:row-start-1"
          >
            <CoreAiHub />
          </motion.div>

          {/* Top Right: Knowledge Graph */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="md:col-start-3 md:row-start-1"
          >
            <KnowledgeGraphCard href={knowledgeGraphUrl} />
          </motion.div>

          {/* Bottom Left: Map Assistant */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.3 }}
            className="md:col-start-1 md:row-start-2"
          >
            <AiMapCard href={mapUrl} />
          </motion.div>

          {/* Bottom Right: Infographic Generator */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5, delay: 0.4 }}
            className="md:col-start-3 md:row-start-2"
          >
            <InfographicCard href={infographicsUrl} />
          </motion.div>

        </div>
      </div>
    </main>
  );
}
