"use client";

import { motion } from "framer-motion";
import { Map, MessageSquare, Network, BarChart3, ArrowRight } from "lucide-react";
import Link from "next/link";
import clsx from "clsx";

export default function Home() {
  const mapUrl = process.env.NEXT_PUBLIC_MAP_URL ?? "http://localhost:3001";
  const knowledgeGraphUrl = process.env.NEXT_PUBLIC_KNOWLEDGE_GRAPH_URL ?? "http://localhost:7474";
  const infographicsUrl = process.env.NEXT_PUBLIC_INFографиICS_URL ?? "http://localhost:5173/login";

  const modules = [
    {
      title: "Live Flood Map",
      description: "Real-time hydrological data, gauge forecasts, and geospatial risk analysis.",
      icon: Map,
      href: mapUrl,
      color: "from-blue-500 to-cyan-400",
      external: !mapUrl.startsWith("/"),
    },
    {
      title: "Social Monitor",
      description: "AI-driven sentiment analysis of public discourse on flood risks.",
      icon: MessageSquare,
      href: "/social",
      color: "from-purple-500 to-pink-400",
      external: false,
    },
    {
      title: "Knowledge Graph",
      description: "Neuro-symbolic reasoning engine for trusted flood intelligence.",
      icon: Network,
      href: knowledgeGraphUrl,
      color: "from-emerald-500 to-teal-400",
      external: !knowledgeGraphUrl.startsWith("/"),
    },
    {
      title: "Infographic Studio",
      description: "Automated generation of stakeholder-ready reports and visuals.",
      icon: BarChart3,
      href: infographicsUrl,
      color: "from-orange-500 to-amber-400",
      external: !infographicsUrl.startsWith("/"),
    },
  ];

  return (
    <main className="min-h-screen bg-sky-50 text-slate-900 selection:bg-cyan-200 selection:text-slate-900 overflow-hidden relative">
      {/* Light Ocean Ambience */}
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-cyan-100/60 via-sky-50 to-white pointer-events-none" />
      <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-cyan-400/30 to-transparent opacity-50" />

      {/* Subtle Texture */}
      <div className="absolute inset-0 opacity-40 pointer-events-none bg-[url('https://grainy-gradients.vercel.app/noise.svg')] mix-blend-overlay"></div>

      <div className="container mx-auto px-6 py-24 relative z-10 flex flex-col items-center justify-center min-h-screen">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="text-center mb-16 max-w-3xl"
        >
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/60 border border-cyan-200 text-cyan-700 text-sm font-medium mb-6 backdrop-blur-md shadow-sm">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-cyan-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-cyan-500"></span>
            </span>
            FLAI Platform Active
          </div>
          <h1 className="text-5xl md:text-7xl font-bold tracking-tight mb-6 bg-clip-text text-transparent bg-gradient-to-b from-cyan-600 to-blue-800 drop-shadow-sm">
            Flood Language AI
          </h1>
          <p className="text-lg md:text-xl text-slate-600 leading-relaxed font-medium">
            The central command for hydrological intelligence. Bridging the gap between raw data, social sentiment, and actionable insights.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 w-full max-w-5xl">
          {modules.map((mod, index) => (
            <Link
              key={mod.title}
              href={mod.href}
              className="group"
            >
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className="relative h-full p-8 rounded-3xl bg-white/60 border border-white/40 shadow-xl shadow-cyan-900/5 hover:border-cyan-300 hover:shadow-cyan-500/20 transition-all duration-300 backdrop-blur-xl overflow-hidden group-hover:bg-white/80"
              >
                <div className={clsx("absolute inset-0 bg-gradient-to-br opacity-0 group-hover:opacity-10 transition-opacity duration-500", mod.color)} />

                <div className="relative z-10 flex flex-col h-full">
                  <div className={clsx("mb-6 p-3 rounded-2xl w-fit bg-white border border-slate-100 shadow-md group-hover:scale-110 transition-transform duration-300",
                    "text-slate-900"
                  )}>
                    <mod.icon size={28} className={clsx("text-cyan-600", mod.color.replace('from-', 'text-').split(' ')[0])} />
                  </div>

                  <h3 className="text-2xl font-semibold mb-3 text-slate-800 group-hover:text-cyan-900 transition-colors">
                    {mod.title}
                  </h3>
                  <p className="text-slate-500 mb-8 flex-grow group-hover:text-slate-600 transition-colors">
                    {mod.description}
                  </p>

                  <div className="flex items-center text-sm font-bold text-cyan-600 group-hover:text-cyan-800 transition-colors mt-auto">
                    {mod.external ? "Open Portal" : "Enter Module"}
                    <ArrowRight size={16} className="ml-2 group-hover:translate-x-1 transition-transform" />
                  </div>
                </div>
              </motion.div>
            </Link>
          ))}
        </div>

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1, duration: 1 }}
          className="absolute bottom-8 text-slate-400 text-sm font-medium"
        >
          System v1.0 • Connected to CIROH Cloud
        </motion.div>
      </div>
    </main>
  );
}
