"use client";

import { motion } from "framer-motion";

/* ─── animation helpers ─── */
const fadeUp = (delay = 0) => ({
  initial: { opacity: 0, y: 30 } as const,
  whileInView: { opacity: 1, y: 0 } as const,
  viewport: { once: true, margin: "-80px" } as const,
  transition: { duration: 0.6, delay } as const,
});

const fadeIn = (delay = 0) => ({
  initial: { opacity: 0 } as const,
  whileInView: { opacity: 1 } as const,
  viewport: { once: true, margin: "-40px" } as const,
  transition: { duration: 0.8, delay } as const,
});

/* ─── data ─── */
const TEAM = {
  pis: [
    { name: "Dr. Jiaqi Gong", role: "PI / Project Lead" },
    { name: "Dr. Shenglin Li", role: "Co-PI / NLP & Ontology" },
  ],
  ras: [
    "Margulan Baizhakiyp",
    "Spence Hanegan",
    "Austin Schrimsher",
    "Caleb Erickson",
    "Connor Kulawiak",
    "Fabricio Gutierrez Juarez",
    "Andrea Ramirez Molina",
    "Julian Garcia",
  ],
};

const PUBLICATIONS = [
  {
    title:
      "Unifying Flood-Risk Communication: Empowering Community Leaders through AI-Enhanced, Contextualized Storytelling",
    authors: "Gong, J., et al.",
    venue: "Under review",
  },
  {
    title: "Flood Ontology Construction through Human\u2013AI Collaboration",
    authors: "Molnar, Shenglin Li, et al.",
    venue: "Under review",
  },
];

const ARCH_MODULES: {
  label: string;
  title: string;
  accent: string;
  bg: string;
  border: string;
  desc: string;
}[] = [
  {
    label: "A",
    title: "Knowledge Graph",
    accent: "text-cyan-400",
    bg: "from-cyan-500/10 to-cyan-500/0",
    border: "border-cyan-500/30",
    desc: "Human-in-the-loop ontology grounds flood-risk explorations in validated concepts. Seed ontology expanded with LLM extraction and expert refinement.",
  },
  {
    label: "B",
    title: "Social Surveillance",
    accent: "text-amber-400",
    bg: "from-amber-500/10 to-amber-500/0",
    border: "border-amber-500/30",
    desc: "Gathers public discussion to identify trust gaps, barriers, and lived experiences. Extracts semantic triplets to enrich the Knowledge Graph.",
  },
  {
    label: "C",
    title: "Conversational AI",
    accent: "text-emerald-400",
    bg: "from-emerald-500/10 to-emerald-500/0",
    border: "border-emerald-500/30",
    desc: "Shifts users from passive map-viewing to conversational exploration. Aggregates diverse data layers in real time to answer complex queries.",
  },
  {
    label: "D",
    title: "Infographic Generator",
    accent: "text-violet-400",
    bg: "from-violet-500/10 to-violet-500/0",
    border: "border-violet-500/30",
    desc: "Elevates raw data into cohesive narratives for printable public communication. All content is anchored in FLAI KG for accuracy.",
  },
];

/* ─── page ─── */
export default function ResearchPage() {
  return (
    <main className="relative min-h-screen bg-slate-950 text-slate-200 overflow-x-hidden">
      {/* ━━━━━ HERO ━━━━━ */}
      <section className="relative flex min-h-[85vh] items-center justify-center overflow-hidden">
        {/* Animated gradient orbs */}
        <div className="pointer-events-none absolute inset-0">
          <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 h-[700px] w-[700px] rounded-full bg-cyan-500/15 blur-[120px] animate-pulse" />
          <div className="absolute bottom-0 right-1/4 h-[400px] w-[400px] rounded-full bg-teal-500/10 blur-[100px]" />
          <div className="absolute top-1/3 left-0 h-[300px] w-[300px] rounded-full bg-violet-500/8 blur-[100px]" />
        </div>

        {/* Grid pattern */}
        <div className="pointer-events-none absolute inset-0 bg-[linear-gradient(to_right,#0e7490_0.5px,transparent_0.5px),linear-gradient(to_bottom,#0e7490_0.5px,transparent_0.5px)] bg-[size:40px_40px] opacity-[0.04]" />

        {/* Diagonal accent line */}
        <div className="pointer-events-none absolute inset-0 overflow-hidden">
          <div className="absolute -top-20 -right-20 h-[600px] w-[1px] rotate-[35deg] bg-gradient-to-b from-transparent via-cyan-500/30 to-transparent" />
          <div className="absolute -bottom-20 -left-20 h-[400px] w-[1px] rotate-[35deg] bg-gradient-to-b from-transparent via-teal-500/20 to-transparent" />
        </div>

        <div className="relative z-10 mx-auto max-w-4xl px-6 text-center">
          <motion.div
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.8 }}
          >
            <p className="mb-6 font-mono text-xs uppercase tracking-[0.3em] text-cyan-400/70">
              Research Project
            </p>
            <h1 className="text-4xl font-extrabold leading-[1.1] tracking-tight md:text-6xl lg:text-7xl">
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 via-teal-300 to-emerald-400">
                AI-Enhanced
              </span>
              <br />
              <span className="text-slate-100">Flood Storytelling</span>
            </h1>
            <p className="mx-auto mt-8 max-w-xl text-lg leading-relaxed text-slate-400 md:text-xl">
              Mobilizing action and building resilience in underserved
              communities through narrative-driven AI.
            </p>
            <div className="mx-auto mt-6 flex items-center justify-center gap-2 text-sm text-slate-500">
              <span className="h-px w-8 bg-slate-700" />
              The University of Alabama
              <span className="h-px w-8 bg-slate-700" />
            </div>
          </motion.div>

          {/* Scroll indicator */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 1.2 }}
            className="mt-16"
          >
            <div className="mx-auto h-10 w-[1px] bg-gradient-to-b from-slate-600 to-transparent" />
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ MOTIVATION ━━━━━ full-bleed split */}
      <section className="relative">
        <div className="absolute inset-0 bg-gradient-to-b from-slate-950 via-slate-900/50 to-slate-950" />
        <div className="relative mx-auto grid max-w-7xl gap-0 md:grid-cols-2">
          {/* Left — bold statement */}
          <motion.div
            {...fadeUp(0)}
            className="flex items-center px-8 py-20 md:px-16 md:py-32"
          >
            <div>
              <p className="mb-4 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-cyan-500">
                The Problem
              </p>
              <h2 className="text-3xl font-extrabold leading-tight text-slate-100 md:text-4xl lg:text-5xl">
                Warnings don&rsquo;t
                <br />
                <span className="text-transparent bg-clip-text bg-gradient-to-r from-rose-400 to-amber-400">
                  save lives.
                </span>
                <br />
                <span className="text-slate-400">Stories do.</span>
              </h2>
            </div>
          </motion.div>

          {/* Right — details */}
          <motion.div
            {...fadeUp(0.15)}
            className="flex items-center border-l border-slate-800/50 px-8 py-20 md:px-16 md:py-32"
          >
            <div className="space-y-6 text-slate-400 leading-relaxed">
              <p className="text-slate-300">
                Current flood warning systems leave communities vulnerable due
                to a critical breakdown in risk communication. Despite robust
                scientific data, warnings fail to translate into protective
                behavior.
              </p>
              <div className="space-y-3">
                {[
                  {
                    icon: "~",
                    color: "text-rose-400 bg-rose-500/10 border-rose-500/20",
                    text: "Fragmented data siloed across agencies",
                  },
                  {
                    icon: "!",
                    color:
                      "text-amber-400 bg-amber-500/10 border-amber-500/20",
                    text: "Technical jargon that fails to resonate",
                  },
                  {
                    icon: "?",
                    color: "text-slate-400 bg-slate-500/10 border-slate-500/20",
                    text: "No localized, actionable context",
                  },
                ].map((item) => (
                  <div key={item.text} className="flex items-center gap-4">
                    <span
                      className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border font-mono text-sm font-bold ${item.color}`}
                    >
                      {item.icon}
                    </span>
                    <span className="text-sm">{item.text}</span>
                  </div>
                ))}
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ APPROACH — pipeline visual ━━━━━ */}
      <section className="relative py-24 md:py-32">
        <div className="pointer-events-none absolute inset-0">
          <div className="absolute top-0 left-0 h-full w-full bg-[radial-gradient(ellipse_80%_50%_at_50%_-20%,rgba(6,182,212,0.08),transparent)]" />
        </div>

        <div className="relative mx-auto max-w-6xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-teal-500">
              Our Approach
            </p>
            <h2 className="text-3xl font-extrabold text-slate-100 md:text-4xl">
              From data silos to actionable knowledge
            </h2>
            <p className="mx-auto mt-4 max-w-2xl text-slate-400">
              FLAI bridges the information-to-action gap through a closed-loop
              pipeline: listen, explore, broadcast.
            </p>
          </motion.div>

          {/* Three-step pipeline */}
          <div className="relative grid gap-6 md:grid-cols-3">
            {/* Connecting line (desktop) */}
            <div className="pointer-events-none absolute top-1/2 left-[16.6%] right-[16.6%] hidden h-px bg-gradient-to-r from-cyan-500/0 via-cyan-500/40 to-cyan-500/0 md:block" />

            {[
              {
                step: "01",
                title: "Listen",
                color: "cyan",
                desc: "Social Media Analysis maps community sentiment, identifies confusion, and captures lived experiences in real time.",
              },
              {
                step: "02",
                title: "Explore",
                color: "teal",
                desc: "Conversational AI Geospatial Assistant synthesizes map layers on demand through plain-language dialogue.",
              },
              {
                step: "03",
                title: "Broadcast",
                color: "emerald",
                desc: "Automated Infographic Generator produces clear, tailored public warnings grounded in verified data.",
              },
            ].map((item, i) => (
              <motion.div
                key={item.step}
                {...fadeUp(i * 0.12)}
                className="group relative"
              >
                <div className="relative overflow-hidden rounded-2xl border border-slate-700/50 bg-slate-900/60 p-8 backdrop-blur-sm transition-all duration-300 hover:border-slate-600/80 hover:bg-slate-900/80">
                  {/* Glow on hover */}
                  <div
                    className={`absolute inset-0 bg-gradient-to-b ${
                      i === 0
                        ? "from-cyan-500/5"
                        : i === 1
                          ? "from-teal-500/5"
                          : "from-emerald-500/5"
                    } to-transparent opacity-0 transition-opacity group-hover:opacity-100`}
                  />
                  <div className="relative">
                    <span className="font-mono text-[11px] font-bold tracking-wider text-slate-600">
                      {item.step}
                    </span>
                    <h3
                      className={`mt-2 text-2xl font-extrabold ${
                        i === 0
                          ? "text-cyan-400"
                          : i === 1
                            ? "text-teal-400"
                            : "text-emerald-400"
                      }`}
                    >
                      {item.title}
                    </h3>
                    <p className="mt-3 text-sm leading-relaxed text-slate-400">
                      {item.desc}
                    </p>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          {/* Goal callout */}
          <motion.div {...fadeUp(0.3)} className="mt-12 text-center">
            <div className="mx-auto inline-flex items-center gap-3 rounded-full border border-cyan-500/20 bg-cyan-500/5 px-6 py-3">
              <div className="h-2 w-2 rounded-full bg-cyan-400 shadow-[0_0_8px_rgba(6,182,212,0.6)]" />
              <p className="text-sm text-cyan-300">
                <span className="font-semibold">Goal:</span> Empower
                decision-makers to visualize localized risks and mobilize
                equitable community resilience in real time.
              </p>
            </div>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ CORE ARCHITECTURE — 2x2 grid with distinct colors ━━━━━ */}
      <section className="relative py-24 md:py-32">
        <div className="absolute inset-0 bg-gradient-to-b from-slate-950 via-slate-900/30 to-slate-950" />
        <div className="pointer-events-none absolute inset-0 bg-[linear-gradient(to_right,#0e7490_0.5px,transparent_0.5px),linear-gradient(to_bottom,#0e7490_0.5px,transparent_0.5px)] bg-[size:40px_40px] opacity-[0.03]" />

        <div className="relative mx-auto max-w-6xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-cyan-500">
              System Design
            </p>
            <h2 className="text-3xl font-extrabold text-slate-100 md:text-4xl">
              Core Architecture
            </h2>
          </motion.div>

          <div className="grid gap-5 md:grid-cols-2">
            {ARCH_MODULES.map((mod, i) => (
              <motion.div key={mod.label} {...fadeUp(i * 0.08)}>
                <div
                  className={`group relative h-full overflow-hidden rounded-2xl border ${mod.border} bg-slate-900/50 p-1 transition-all duration-300 hover:shadow-lg`}
                >
                  <div
                    className={`absolute inset-0 bg-gradient-to-br ${mod.bg}`}
                  />
                  <div className="relative h-full rounded-xl bg-slate-950/50 p-6">
                    <div className="flex items-center gap-4 mb-4">
                      <span
                        className={`flex h-10 w-10 items-center justify-center rounded-xl bg-slate-800/80 font-mono text-lg font-black ${mod.accent}`}
                      >
                        {mod.label}
                      </span>
                      <h3 className="text-lg font-bold text-slate-100">
                        {mod.title}
                      </h3>
                    </div>
                    <p className="text-sm leading-relaxed text-slate-400">
                      {mod.desc}
                    </p>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          {/* Stats bar */}
          <motion.div
            {...fadeUp(0.3)}
            className="mt-10 grid grid-cols-3 overflow-hidden rounded-2xl border border-slate-700/40"
          >
            {[
              { stat: "350+", label: "Ontology classes", sub: "LLM + expert validated" },
              { stat: "54k+", label: "Relations extracted", sub: "from social media" },
              { stat: "0.89", label: "Relationship Richness", sub: "RR score" },
            ].map((item, i) => (
              <div
                key={item.label}
                className={`relative px-6 py-8 text-center ${
                  i < 2 ? "border-r border-slate-700/40" : ""
                } bg-slate-900/30`}
              >
                <p className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-teal-300 md:text-4xl">
                  {item.stat}
                </p>
                <p className="mt-1 text-sm font-semibold text-slate-300">
                  {item.label}
                </p>
                <p className="text-xs text-slate-500">{item.sub}</p>
              </div>
            ))}
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ CONTRIBUTIONS — large numbered timeline ━━━━━ */}
      <section className="relative py-24 md:py-32">
        <div className="relative mx-auto max-w-3xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-emerald-500">
              Key Contributions
            </p>
            <h2 className="text-3xl font-extrabold text-slate-100 md:text-4xl">
              What we built
            </h2>
          </motion.div>

          <div className="relative">
            {/* Vertical line */}
            <div className="absolute left-6 top-0 bottom-0 w-px bg-gradient-to-b from-cyan-500/40 via-teal-500/20 to-transparent md:left-8" />

            {[
              {
                text: "A novel Human-in-the-Loop Knowledge Graph as the semantic brain for community-level flood resilience.",
                color: "border-cyan-500/40 text-cyan-400",
              },
              {
                text: "Social Media Surveillance pipeline to extract user interests, barriers, and lived experiences.",
                color: "border-amber-500/40 text-amber-400",
              },
              {
                text: "Dual AI Storytelling Modes\u2014Conversational Assistant and Automated Infographic Generator\u2014bridging technical flood data with plain-language narratives.",
                color: "border-emerald-500/40 text-emerald-400",
              },
              {
                text: "End-to-end platform connecting KGs and LLMs to transform scattered flood data into actionable, localized knowledge for underserved communities.",
                color: "border-violet-500/40 text-violet-400",
              },
            ].map((item, i) => (
              <motion.div
                key={i}
                {...fadeUp(i * 0.1)}
                className="relative flex gap-6 pb-12 last:pb-0 md:gap-8"
              >
                <div
                  className={`relative z-10 flex h-12 w-12 shrink-0 items-center justify-center rounded-full border-2 bg-slate-950 font-mono text-lg font-black md:h-16 md:w-16 md:text-xl ${item.color}`}
                >
                  {i + 1}
                </div>
                <p className="pt-2 text-slate-300 leading-relaxed md:pt-4 md:text-lg">
                  {item.text}
                </p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ PUBLICATIONS — minimal cards ━━━━━ */}
      <section className="relative py-24 md:py-32">
        <div className="absolute inset-0 bg-gradient-to-b from-slate-950 via-slate-900/30 to-slate-950" />
        <div className="relative mx-auto max-w-4xl px-6">
          <motion.div {...fadeUp(0)} className="mb-12 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-violet-500">
              Publications
            </p>
            <h2 className="text-3xl font-extrabold text-slate-100 md:text-4xl">
              Research output
            </h2>
          </motion.div>

          <div className="space-y-4">
            {PUBLICATIONS.map((pub, i) => (
              <motion.div key={pub.title} {...fadeUp(i * 0.1)}>
                <div className="group rounded-xl border border-slate-700/40 bg-slate-900/40 p-6 transition-all duration-200 hover:border-slate-600/60 hover:bg-slate-900/60">
                  <div className="flex items-start gap-4">
                    <div className="mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-violet-500/10 text-xs font-bold text-violet-400">
                      {i + 1}
                    </div>
                    <div>
                      <p className="font-semibold leading-snug text-slate-200 group-hover:text-slate-100">
                        {pub.title}
                      </p>
                      <p className="mt-2 text-sm text-slate-500">
                        {pub.authors} &mdash;{" "}
                        <span className="inline-flex items-center gap-1.5 rounded-full border border-slate-700 bg-slate-800/60 px-2.5 py-0.5 text-xs text-slate-400">
                          {pub.venue}
                        </span>
                      </p>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ RESEARCH TEAM — PIs featured, RAs grid ━━━━━ */}
      <section className="relative py-24 md:py-32">
        <div className="relative mx-auto max-w-5xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-teal-500">
              The People
            </p>
            <h2 className="text-3xl font-extrabold text-slate-100 md:text-4xl">
              Research Team
            </h2>
          </motion.div>

          {/* PIs — large featured cards */}
          <div className="mb-10 grid gap-6 md:grid-cols-2">
            {TEAM.pis.map((pi, i) => (
              <motion.div key={pi.name} {...fadeUp(i * 0.1)}>
                <div className="relative overflow-hidden rounded-2xl border border-slate-700/50 bg-slate-900/50 p-1">
                  <div
                    className={`absolute inset-0 bg-gradient-to-br ${
                      i === 0
                        ? "from-cyan-500/8 to-transparent"
                        : "from-teal-500/8 to-transparent"
                    }`}
                  />
                  <div className="relative flex items-center gap-5 rounded-xl bg-slate-950/50 p-6">
                    <div
                      className={`flex h-16 w-16 shrink-0 items-center justify-center rounded-2xl text-2xl font-black ${
                        i === 0
                          ? "bg-cyan-500/10 text-cyan-300 border border-cyan-500/20"
                          : "bg-teal-500/10 text-teal-300 border border-teal-500/20"
                      }`}
                    >
                      {pi.name
                        .split(" ")
                        .filter((n) => n !== "Dr.")
                        .map((n) => n[0])
                        .join("")}
                    </div>
                    <div>
                      <p className="text-lg font-bold text-slate-100">
                        {pi.name}
                      </p>
                      <p className="text-sm text-slate-400">{pi.role}</p>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          {/* RAs — compact inline */}
          <motion.div {...fadeUp(0.2)}>
            <div className="flex flex-wrap justify-center gap-3">
              {TEAM.ras.map((name) => (
                <div
                  key={name}
                  className="flex items-center gap-2.5 rounded-full border border-slate-700/40 bg-slate-900/40 px-4 py-2 transition-colors hover:border-slate-600/60 hover:bg-slate-800/40"
                >
                  <div className="flex h-7 w-7 items-center justify-center rounded-full bg-slate-800 text-[10px] font-bold text-slate-400">
                    {name
                      .split(" ")
                      .map((n) => n[0])
                      .join("")}
                  </div>
                  <span className="text-sm text-slate-300">{name}</span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ FOOTER ━━━━━ */}
      <footer className="relative border-t border-slate-800/50 py-12">
        <motion.div {...fadeIn()} className="text-center">
          <p className="text-xs text-slate-600">
            FLAI Project &middot; Department of Computer Science &middot; The
            University of Alabama
          </p>
        </motion.div>
      </footer>
    </main>
  );
}
