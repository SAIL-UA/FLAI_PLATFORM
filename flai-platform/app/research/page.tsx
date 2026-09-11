"use client";

import { motion } from "framer-motion";
import { useEffect, useRef, useState, useCallback } from "react";
import {
  Unplug,
  MessageCircleWarning,
  MapPinOff,
  Brain,
  Radio,
  MessageSquareText,
  FileBarChart2,
  Menu,
  X,
} from "lucide-react";

/* ─── animation helpers ─── */
const fadeUp = (delay = 0) => ({
  initial: { opacity: 0, y: 24 } as const,
  whileInView: { opacity: 1, y: 0 } as const,
  viewport: { once: true, margin: "-60px" } as const,
  transition: { duration: 0.5, delay, ease: "easeOut" } as const,
});

/* ─── data ─── */
const TEAM_MEMBERS = [
  { name: "Dr. Jiaqi Gong", role: "Project Lead", pi: "PI", photo: "/team/placeholder.jpg" },
  { name: "Dr. Shenglin Li", role: "NLP & Ontology", pi: "Co-PI", photo: "/team/placeholder.jpg" },
  { name: "Margulan Baizhakiyp", role: "Research Assistant", pi: "Dr. Jiaqi Gong", photo: "/team/placeholder.jpg" },
  { name: "Spence Hanegan", role: "Research Assistant", pi: "Dr. Jiaqi Gong", photo: "/team/placeholder.jpg" },
  { name: "Austin Schrimsher", role: "Research Assistant", pi: "Dr. Jiaqi Gong", photo: "/team/placeholder.jpg" },
  { name: "Caleb Erickson", role: "Research Assistant", pi: "Dr. Jiaqi Gong", photo: "/team/placeholder.jpg" },
  { name: "Connor Kulawiak", role: "Research Assistant", pi: "Dr. Shenglin Li", photo: "/team/placeholder.jpg" },
  { name: "Fabricio Gutierrez Juarez", role: "Research Assistant", pi: "Dr. Shenglin Li", photo: "/team/placeholder.jpg" },
  { name: "Andrea Ramirez Molina", role: "Research Assistant", pi: "Dr. Shenglin Li", photo: "/team/placeholder.jpg" },
  { name: "Julian Garcia", role: "Research Assistant", pi: "Dr. Jiaqi Gong", photo: "/team/placeholder.jpg" },
];

const PUBLICATIONS = [
  {
    title: "RiskScribe: Verifiable Generative Visualization for High-Stakes Public Communication",
    authors: "Fabricio Joel Gutierrez Juarez, Shenglin Li, Margulan Baizhakyp, Jiaqi Gong",
    venue: "Submitted to AAAI 2027",
  },
  {
    title:
      "Operationalizing Generative Spatial Intelligence: A Conversational GeoAI Framework for Flood Risk Communication",
    authors: "Shenglin Li, Margulan Baizhakyp, Fabricio Gutierrez Juarez, Jiaqi Gong, et al.",
    venue: "Research Square preprint \u00b7 2026",
    href: "https://www.researchsquare.com/article/rs-10216628/v1",
  },
  {
    title: "A Semi-Automated Framework for Flood Ontology Construction with an Application in Risk Communication",
    authors: "Shenglin Li, Jiaqi Gong, et al.",
    venue: "Water 2025 \u00b7 17(19), 2801",
    href: "https://www.mdpi.com/2073-4441/17/19/2801",
  },
  {
    title:
      "Unifying Flood-Risk Communication: Empowering Community Leaders Through AI-Enhanced, Contextualized Storytelling",
    authors: "Shenglin Li, Jiaqi Gong, et al.",
    venue: "Hydrology 2025 \u00b7 12(8), 204",
    href: "https://www.mdpi.com/2306-5338/12/8/204",
  },
];

const ARCH_MODULES = [
  {
    icon: <Brain size={22} />,
    label: "A",
    title: 'Knowledge Graph ("Heart")',
    color: "text-blue-600",
    bg: "bg-blue-50",
    bullets: [
      "Serves as the core repository, grounds flood-risk explanations in validated concepts.",
      "Seed ontology expanded with LLM extraction and expert refinement; normalized structure enables semantic grounding and personalization.",
    ],
  },
  {
    icon: <Radio size={22} />,
    label: "B",
    title: 'Social Media Synthesizer ("Passages")',
    color: "text-amber-600",
    bg: "bg-amber-50",
    bullets: [
      "Automatically gather public discussion based on users\u2019 interests in flood-related topics from platforms such as Reddit and X/Twitter.",
      "Performs thematic + sentiment analysis.",
      "Extracts useful semantic triples to enrich the Knowledge Graph.",
    ],
  },
  {
    icon: <MessageSquareText size={22} />,
    label: "C",
    title: "Storytelling Mode 1: AI-Powered Geospatial Assistant",
    color: "text-emerald-600",
    bg: "bg-emerald-50",
    bullets: [
      "Conversational AI assistant enabling users to perform geospatial and conversational exploration using plain language.",
      "Graph Synthesis: Aggregates diverse data layers in real time to answer complex, multi-variable queries.",
      "Combined Reasoning: Leverages the Knowledge Graph to translate raw spatial data into coherent, context-aware advisories.",
    ],
  },
  {
    icon: <FileBarChart2 size={22} />,
    label: "D",
    title: "Storytelling Mode 2: Automated Infographic Generator",
    color: "text-violet-600",
    bg: "bg-violet-50",
    bullets: [
      "Public Broadcasting: Distills raw data into diverse narratives for immediate public consumption (e.g., situation reports, warnings).",
      "Tailored Synthesis: Users customize tone and content, while the generator arranges synthesis across cards and visuals.",
      "Strictly Grounded: All generated content is anchored in the FLAI KG.",
    ],
  },
];

const PROBLEMS = [
  {
    icon: <Unplug size={20} />,
    color: "text-red-500 bg-red-50",
    text: "Fragmented data siloed across agencies",
  },
  {
    icon: <MessageCircleWarning size={20} />,
    color: "text-amber-500 bg-amber-50",
    text: "Technical jargon that fails to resonate",
  },
  {
    icon: <MapPinOff size={20} />,
    color: "text-slate-500 bg-slate-100",
    text: "No localized, actionable context",
  },
];

const APPROACH_STEPS = [
  {
    step: "01",
    title: "Listen",
    desc: "Social Media Analysis maps community sentiment, identifies confusion, and captures lived experiences in real time.",
  },
  {
    step: "02",
    title: "Explore",
    desc: "Conversational AI Geospatial Assistant synthesizes map layers on demand through plain-language dialogue.",
  },
  {
    step: "03",
    title: "Broadcast",
    desc: "Automated Infographic Generator produces clear, tailored public warnings grounded in verified data.",
  },
];

const CONTRIBUTIONS = [
  "A novel Human-in-the-Loop Knowledge Graph as the semantic brain for community-level flood resilience.",
  "Social Media Surveillance pipeline to extract user interests, barriers, and lived experiences.",
  "Dual AI Storytelling Modes\u2014Conversational Assistant and Automated Infographic Generator\u2014bridging technical flood data with plain-language narratives.",
  "End-to-end platform connecting KGs and LLMs to transform scattered flood data into actionable, localized knowledge for underserved communities.",
];

/* ─── nav sections ─── */
const NAV_LINKS = [
  { label: "Problem", href: "#problem" },
  { label: "Approach", href: "#approach" },
  { label: "Architecture", href: "#architecture" },
  { label: "Contributions", href: "#contributions" },
  { label: "Publications", href: "#publications" },
  { label: "Team", href: "#team" },
];

/* ═══════════════════════════════════════════════
   NAVIGATION BAR
   ═══════════════════════════════════════════════ */
function NavBar() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <nav
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled
          ? "border-b border-slate-200 bg-white/90 backdrop-blur-md shadow-sm"
          : "bg-transparent"
      }`}
    >
      <div className="mx-auto flex max-w-7xl items-center justify-between px-8 py-3">
        {/* Logo + title */}
        <a href="#" className="flex items-center gap-2.5">
          <img
            src="/FLAI_logo_2-removebg-preview.png"
            alt="FLAI"
            className="h-8 w-8"
          />
          <span className="text-base font-bold text-slate-800">FLAI</span>
        </a>

        {/* Desktop links */}
        <div className="hidden items-center gap-1 md:flex">
          {NAV_LINKS.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="rounded-lg px-3 py-2 text-sm font-medium text-slate-600 transition-colors hover:bg-slate-100 hover:text-slate-900"
            >
              {link.label}
            </a>
          ))}
        </div>

        {/* Mobile toggle */}
        <button
          onClick={() => setMobileOpen(!mobileOpen)}
          className="flex h-9 w-9 items-center justify-center rounded-lg text-slate-600 hover:bg-slate-100 md:hidden"
        >
          {mobileOpen ? <X size={20} /> : <Menu size={20} />}
        </button>
      </div>

      {/* Mobile menu */}
      {mobileOpen && (
        <div className="border-t border-slate-100 bg-white px-6 py-3 md:hidden">
          {NAV_LINKS.map((link) => (
            <a
              key={link.href}
              href={link.href}
              onClick={() => setMobileOpen(false)}
              className="block rounded-lg px-3 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50"
            >
              {link.label}
            </a>
          ))}
        </div>
      )}
    </nav>
  );
}

/* ═══════════════════════════════════════════════
   INFINITE TEAM SLIDER
   ═══════════════════════════════════════════════ */
function TeamSlider() {
  const trackRef = useRef<HTMLDivElement>(null);
  const animRef = useRef<number>(0);
  const offsetRef = useRef(0);
  const speedRef = useRef(0.4); // px per frame
  const isDragging = useRef(false);
  const dragStart = useRef(0);
  const dragOffset = useRef(0);
  const [, forceRender] = useState(0);

  // Card width + gap
  const CARD_W = 240;
  const GAP = 20;
  const STEP = CARD_W + GAP;
  const TOTAL = TEAM_MEMBERS.length;
  const SET_W = TOTAL * STEP;

  useEffect(() => {
    const tick = () => {
      if (!isDragging.current) {
        offsetRef.current -= speedRef.current;
        // Seamless loop: when we've scrolled one full set, reset
        if (offsetRef.current <= -SET_W) offsetRef.current += SET_W;
        if (offsetRef.current > 0) offsetRef.current -= SET_W;
      }
      if (trackRef.current) {
        trackRef.current.style.transform = `translateX(${offsetRef.current}px)`;
      }
      animRef.current = requestAnimationFrame(tick);
    };
    animRef.current = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(animRef.current);
  }, [SET_W]);

  const onPointerDown = useCallback((e: React.PointerEvent) => {
    isDragging.current = true;
    dragStart.current = e.clientX;
    dragOffset.current = offsetRef.current;
    (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
  }, []);

  const onPointerMove = useCallback((e: React.PointerEvent) => {
    if (!isDragging.current) return;
    const dx = e.clientX - dragStart.current;
    offsetRef.current = dragOffset.current + dx;
  }, []);

  const onPointerUp = useCallback(() => {
    isDragging.current = false;
  }, []);

  // Render 3 copies for seamless looping
  const cards = [...TEAM_MEMBERS, ...TEAM_MEMBERS, ...TEAM_MEMBERS];

  return (
    <div
      className="relative overflow-hidden cursor-grab active:cursor-grabbing select-none"
      onPointerDown={onPointerDown}
      onPointerMove={onPointerMove}
      onPointerUp={onPointerUp}
      onPointerLeave={onPointerUp}
    >
      {/* Fade edges */}
      <div className="pointer-events-none absolute inset-y-0 left-0 z-10 w-16 bg-gradient-to-r from-blue-50 to-transparent" />
      <div className="pointer-events-none absolute inset-y-0 right-0 z-10 w-16 bg-gradient-to-l from-blue-50 to-transparent" />

      <div
        ref={trackRef}
        className="flex will-change-transform"
        style={{ gap: GAP, paddingLeft: GAP }}
      >
        {cards.map((member, i) => (
          <div
            key={`${member.name}-${i}`}
            className="shrink-0 rounded-xl border border-slate-200 bg-white p-5 transition-shadow hover:shadow-md"
            style={{ width: CARD_W }}
          >
            {/* Photo */}
            <div className="mx-auto mb-4 flex h-24 w-24 items-center justify-center overflow-hidden rounded-full bg-slate-100">
              <div className="flex h-full w-full items-center justify-center text-2xl font-bold text-slate-400">
                {member.name
                  .split(" ")
                  .filter((n) => n !== "Dr.")
                  .map((n) => n[0])
                  .join("")}
              </div>
            </div>
            {/* Info */}
            <div className="text-center">
              <p className="text-base font-bold text-slate-900">{member.name}</p>
              <p className="mt-0.5 text-sm text-slate-500">{member.role}</p>
              <p className="mt-1.5 text-xs text-blue-600">PI: {member.pi}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

/* ═══════════════════════════════════════════════
   PAGE
   ═══════════════════════════════════════════════ */
export default function ResearchPage() {
  return (
    <main className="min-h-screen bg-sky-50 text-slate-800">
      <style>{`
        @keyframes shimmer {
          0% { background-position: -200% 0; }
          100% { background-position: 200% 0; }
        }
      `}</style>

      <NavBar />

      {/* ━━━━━ HERO ━━━━━ */}
      <section className="relative overflow-hidden border-b border-slate-100 bg-gradient-to-b from-blue-50 to-sky-50">
        <div className="mx-auto flex max-w-7xl flex-col items-center px-8 pb-20 pt-32 text-center md:pb-28 md:pt-40">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, ease: "easeOut" }}
          >
            <img
              src="/FLAI_logo_2-removebg-preview.png"
              alt="FLAI Logo"
              className="mx-auto mb-10 h-24 w-24 md:h-32 md:w-32"
            />
            <p className="mb-4 text-sm font-semibold uppercase tracking-widest text-blue-600">
              Research Project
            </p>
            <h1
              className="bg-clip-text text-transparent text-4xl font-bold leading-tight tracking-tight md:text-5xl lg:text-6xl"
              style={{
                backgroundImage: "linear-gradient(135deg, #0891b2, #0d9488, #7c3aed, #0891b2)",
                backgroundSize: "300% 100%",
                animation: "shimmer 8s linear infinite",
              }}
            >
              AI-Enhanced Flood Storytelling
            </h1>
            <p className="mx-auto mt-6 max-w-2xl text-lg leading-relaxed text-slate-500 md:text-xl">
              Mobilizing action and building resilience in underserved
              communities through narrative-driven AI.
            </p>
            <p className="mt-4 text-sm text-slate-400">
              The University of Alabama &middot; Department of Computer Science
            </p>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ THE PROBLEM ━━━━━ */}
      <section id="problem" className="scroll-mt-16 border-b border-slate-100 py-20 md:py-28">
        <div className="mx-auto max-w-7xl px-8">
          <div className="grid items-start gap-12 md:grid-cols-2 md:gap-16">
            <motion.div {...fadeUp(0)}>
              <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-red-500">
                The Problem
              </p>
              <h2 className="text-4xl font-bold leading-tight text-slate-900 md:text-5xl">
                Warnings don&rsquo;t save lives.{" "}
                <span className="text-slate-400">Stories do.</span>
              </h2>
            </motion.div>

            <motion.div {...fadeUp(0.1)}>
              <p className="mb-6 text-lg leading-relaxed text-slate-600 md:text-xl">
                Current flood warning systems leave communities vulnerable due
                to a critical breakdown in risk communication. Despite robust
                scientific data, warnings fail to translate into protective
                behavior.
              </p>
              <div className="space-y-3">
                {PROBLEMS.map((item) => (
                  <div key={item.text} className="flex items-center gap-3">
                    <span
                      className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg ${item.color}`}
                    >
                      {item.icon}
                    </span>
                    <span className="text-lg text-slate-600">{item.text}</span>
                  </div>
                ))}
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* ━━━━━ APPROACH ━━━━━ */}
      <section id="approach" className="scroll-mt-16 border-b border-slate-100 bg-blue-50/50 py-20 md:py-28">
        <div className="mx-auto max-w-7xl px-8">
          <motion.div {...fadeUp(0)} className="mb-14 text-center">
            <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-emerald-600">
              Our Approach
            </p>
            <h2 className="text-4xl font-bold text-slate-900 md:text-5xl">
              From data silos to actionable knowledge
            </h2>
            <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-500 md:text-xl">
              A closed-loop pipeline: listen, explore, broadcast.
            </p>
          </motion.div>

          <div className="grid gap-6 md:grid-cols-3">
            {APPROACH_STEPS.map((item, i) => (
              <motion.div key={item.step} {...fadeUp(i * 0.1)}>
                <div className="h-full rounded-xl border border-slate-200 bg-white p-6 transition-shadow hover:shadow-md">
                  <span className="text-xs font-bold tracking-wider text-slate-400">
                    {item.step}
                  </span>
                  <h3 className="mt-2 text-2xl font-bold text-slate-900">{item.title}</h3>
                  <p className="mt-2 text-lg leading-relaxed text-slate-500">
                    {item.desc}
                  </p>
                </div>
              </motion.div>
            ))}
          </div>

          <motion.div {...fadeUp(0.3)} className="mt-10 text-center">
            <div className="mx-auto inline-flex items-center gap-2 rounded-full border border-emerald-200 bg-emerald-50 px-5 py-2.5">
              <div className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse" />
              <p className="text-sm text-emerald-700">
                <span className="font-semibold">Goal:</span> Empower
                decision-makers to mobilize equitable community resilience in
                real time.
              </p>
            </div>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ CORE ARCHITECTURE ━━━━━ */}
      <section id="architecture" className="scroll-mt-16 border-b border-slate-100 py-20 md:py-28">
        <div className="mx-auto max-w-7xl px-8">
          <motion.div {...fadeUp(0)} className="mb-14 text-center">
            <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-violet-600">
              System Design
            </p>
            <h2 className="text-4xl font-bold text-slate-900 md:text-5xl">
              Core Architecture
            </h2>
          </motion.div>

          {/* Platform overview screenshot */}
          <motion.div {...fadeUp(0.05)} className="mb-10">
            <a
              href="/"
              className="group block overflow-hidden rounded-xl border border-slate-200 transition-all hover:border-slate-300 hover:shadow-lg"
            >
              <img
                src="/project_page.png"
                alt="FLAI Platform Overview"
                className="w-full transition-transform duration-300 group-hover:scale-[1.01]"
              />
              <div className="flex items-center justify-between bg-slate-50 px-5 py-3">
                <span className="text-sm font-medium text-slate-600">
                  FLAI Platform Overview
                </span>
                <span className="text-sm font-medium text-blue-600 group-hover:underline">
                  Open Project Page &rarr;
                </span>
              </div>
            </a>
          </motion.div>

          <div className="grid gap-5 md:grid-cols-2">
            {ARCH_MODULES.map((mod, i) => (
              <motion.div key={mod.title} {...fadeUp(i * 0.08)}>
                <div className="h-full rounded-xl border border-slate-200 bg-white p-6 transition-shadow hover:shadow-md">
                  <div className="mb-3 flex items-center gap-3">
                    <span
                      className={`flex h-10 w-10 items-center justify-center rounded-lg ${mod.bg} ${mod.color}`}
                    >
                      {mod.icon}
                    </span>
                    <h3 className="text-xl font-bold text-slate-900">{mod.title}</h3>
                  </div>
                  <ul className="space-y-2">
                    {mod.bullets.map((bullet, j) => (
                      <li key={j} className="flex gap-2 text-lg leading-relaxed text-slate-500">
                        <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-slate-300" />
                        {bullet}
                      </li>
                    ))}
                  </ul>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ CONTRIBUTIONS ━━━━━ */}
      <section id="contributions" className="scroll-mt-16 border-b border-slate-100 bg-blue-50/50 py-20 md:py-28">
        <div className="mx-auto max-w-5xl px-8">
          <motion.div {...fadeUp(0)} className="mb-14 text-center">
            <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-blue-600">
              Key Contributions
            </p>
            <h2 className="text-4xl font-bold text-slate-900 md:text-5xl">
              What we built
            </h2>
          </motion.div>

          <div className="space-y-5">
            {CONTRIBUTIONS.map((text, i) => (
              <motion.div key={i} {...fadeUp(i * 0.08)} className="flex gap-4">
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-blue-600 text-sm font-bold text-white">
                  {i + 1}
                </div>
                <p className="pt-1 text-lg leading-relaxed text-slate-600 md:text-xl">
                  {text}
                </p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ PUBLICATIONS ━━━━━ */}
      <section id="publications" className="scroll-mt-16 border-b border-slate-100 py-20 md:py-28">
        <div className="mx-auto max-w-6xl px-8">
          <motion.div {...fadeUp(0)} className="mb-12 text-center">
            <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-violet-600">
              Publications
            </p>
            <h2 className="text-4xl font-bold text-slate-900 md:text-5xl">
              Research Output
            </h2>
          </motion.div>

          <div className="space-y-4">
            {PUBLICATIONS.map((pub, i) => (
              <motion.div key={pub.title} {...fadeUp(i * 0.1)}>
                <div className="rounded-xl border border-slate-200 bg-white p-5 transition-shadow hover:shadow-md md:p-6">
                  <p className="text-lg font-semibold leading-snug text-slate-800 md:text-xl">
                    {"href" in pub && pub.href ? (
                      <a href={pub.href} target="_blank" rel="noreferrer" className="hover:text-violet-700 hover:underline">
                        {pub.title} <span aria-hidden className="text-slate-400">&#8599;</span>
                      </a>
                    ) : (
                      pub.title
                    )}
                  </p>
                  <p className="mt-2 text-base text-slate-500">
                    {pub.authors} &mdash;{" "}
                    <span className="inline-flex rounded-full border border-slate-200 bg-slate-50 px-2.5 py-0.5 text-xs text-slate-500">
                      {pub.venue}
                    </span>
                  </p>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ RESEARCH TEAM ━━━━━ */}
      <section id="team" className="scroll-mt-16 border-b border-slate-100 bg-blue-50/50 py-20 md:py-28">
        <div className="mx-auto max-w-7xl px-8">
          <motion.div {...fadeUp(0)} className="mb-14 text-center">
            <p className="mb-3 text-sm font-semibold uppercase tracking-widest text-blue-600">
              The People
            </p>
            <h2 className="text-4xl font-bold text-slate-900 md:text-5xl">
              Research Team
            </h2>
          </motion.div>
        </div>

        <motion.div {...fadeUp(0.1)}>
          <TeamSlider />
        </motion.div>
      </section>

      {/* ━━━━━ FOOTER ━━━━━ */}
      <footer className="py-10">
        <div className="text-center">
          <p className="text-sm text-slate-400">
            FLAI Project &middot; Department of Computer Science &middot; The
            University of Alabama
          </p>
        </div>
      </footer>
    </main>
  );
}
