"use client";

import { motion } from "framer-motion";
import { useEffect, useRef, useCallback, useState } from "react";
import { Unplug, MessageCircleWarning, MapPinOff, Brain, Radio, MessageSquareText, FileBarChart2 } from "lucide-react";

/* ═══════════════════════════════════════════════
   INTERACTIVE PARTICLE NETWORK CANVAS
   ═══════════════════════════════════════════════ */
function ParticleNetwork() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const mouse = useRef({ x: -1000, y: -1000 });
  const ripples = useRef<{ x: number; y: number; t: number; r: number }[]>([]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let w = (canvas.width = window.innerWidth);
    let h = (canvas.height = document.documentElement.scrollHeight);
    let animId: number;

    const COUNT = Math.min(120, Math.floor((w * h) / 12000));
    const CONNECT_DIST = 160;
    const MOUSE_DIST = 200;

    type P = { x: number; y: number; vx: number; vy: number; r: number; hue: number };
    const particles: P[] = Array.from({ length: COUNT }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      vx: (Math.random() - 0.5) * 0.4,
      vy: (Math.random() - 0.3) * 0.3,
      r: 1.2 + Math.random() * 1.8,
      hue: 190 + Math.random() * 30,
    }));

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      const scrollY = window.scrollY;
      const mx = mouse.current.x;
      const my = mouse.current.y + scrollY;

      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        const dmx = p.x - mx;
        const dmy = p.y - my;
        const distM = Math.sqrt(dmx * dmx + dmy * dmy);
        if (distM < MOUSE_DIST && distM > 0) {
          const force = (1 - distM / MOUSE_DIST) * 0.8;
          p.vx += (dmx / distM) * force;
          p.vy += (dmy / distM) * force;
        }
        p.vx *= 0.98;
        p.vy *= 0.98;
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < -20) p.x = w + 20;
        if (p.x > w + 20) p.x = -20;
        if (p.y < -20) p.y = h + 20;
        if (p.y > h + 20) p.y = -20;

        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `hsla(${p.hue}, 55%, 45%, 0.35)`;
        ctx.fill();
      }

      ctx.lineWidth = 0.5;
      for (let i = 0; i < particles.length; i++) {
        for (let j = i + 1; j < particles.length; j++) {
          const dx = particles[i].x - particles[j].x;
          const dy = particles[i].y - particles[j].y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < CONNECT_DIST) {
            const alpha = (1 - dist / CONNECT_DIST) * 0.1;
            ctx.beginPath();
            ctx.moveTo(particles[i].x, particles[i].y);
            ctx.lineTo(particles[j].x, particles[j].y);
            ctx.strokeStyle = `hsla(200, 50%, 40%, ${alpha})`;
            ctx.stroke();
          }
        }
        const dmx2 = particles[i].x - mx;
        const dmy2 = particles[i].y - my;
        const distM2 = Math.sqrt(dmx2 * dmx2 + dmy2 * dmy2);
        if (distM2 < MOUSE_DIST) {
          const alpha = (1 - distM2 / MOUSE_DIST) * 0.2;
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(mx, my);
          ctx.strokeStyle = `hsla(200, 60%, 45%, ${alpha})`;
          ctx.lineWidth = 1;
          ctx.stroke();
          ctx.lineWidth = 0.5;
        }
      }

      const now = Date.now();
      ripples.current = ripples.current.filter((r) => now - r.t < 800);
      for (const rip of ripples.current) {
        const age = (now - rip.t) / 800;
        const radius = rip.r + age * 120;
        ctx.beginPath();
        ctx.arc(rip.x, rip.y, radius, 0, Math.PI * 2);
        ctx.strokeStyle = `hsla(200, 60%, 45%, ${0.3 * (1 - age)})`;
        ctx.lineWidth = 2 * (1 - age);
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(rip.x, rip.y, radius * 0.6, 0, Math.PI * 2);
        ctx.strokeStyle = `hsla(260, 50%, 55%, ${0.15 * (1 - age)})`;
        ctx.lineWidth = 1.5 * (1 - age);
        ctx.stroke();
      }

      animId = requestAnimationFrame(draw);
    };

    const onResize = () => {
      w = canvas.width = window.innerWidth;
      h = canvas.height = document.documentElement.scrollHeight;
    };
    const onMouse = (e: MouseEvent) => {
      mouse.current = { x: e.clientX, y: e.clientY };
    };
    const onClick = (e: MouseEvent) => {
      ripples.current.push({ x: e.clientX, y: e.clientY + window.scrollY, t: Date.now(), r: 5 });
      const sx = e.clientX;
      const sy = e.clientY + window.scrollY;
      for (const p of particles) {
        const dx = p.x - sx;
        const dy = p.y - sy;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 200 && dist > 0) {
          const force = (1 - dist / 200) * 4;
          p.vx += (dx / dist) * force;
          p.vy += (dy / dist) * force;
        }
      }
    };

    const resizeObs = new ResizeObserver(onResize);
    resizeObs.observe(document.body);
    window.addEventListener("mousemove", onMouse);
    window.addEventListener("click", onClick);
    animId = requestAnimationFrame(draw);

    return () => {
      cancelAnimationFrame(animId);
      resizeObs.disconnect();
      window.removeEventListener("mousemove", onMouse);
      window.removeEventListener("click", onClick);
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      className="pointer-events-none fixed inset-0 z-0"
      style={{ opacity: 0.45 }}
    />
  );
}

/* ═══════════════════════════════════════════════
   FLOATING GRADIENT BLOBS — bolder, more variety
   ═══════════════════════════════════════════════ */
function FloatingBlobs() {
  return (
    <div className="pointer-events-none fixed inset-0 z-0 overflow-hidden">
      <div className="absolute -top-[200px] left-[5%] h-[700px] w-[700px] rounded-full bg-cyan-300/[0.15] blur-[100px] animate-[drift_25s_ease-in-out_infinite]" />
      <div className="absolute top-[30%] -right-[100px] h-[600px] w-[600px] rounded-full bg-violet-300/[0.12] blur-[100px] animate-[drift_30s_ease-in-out_infinite_reverse]" />
      <div className="absolute bottom-[5%] left-[15%] h-[500px] w-[500px] rounded-full bg-teal-300/[0.12] blur-[90px] animate-[drift_20s_ease-in-out_infinite_2s]" />
      <div className="absolute top-[15%] right-[20%] h-[450px] w-[450px] rounded-full bg-rose-300/[0.10] blur-[90px] animate-[drift_22s_ease-in-out_infinite_reverse_1s]" />
      <div className="absolute top-[60%] left-[40%] h-[500px] w-[500px] rounded-full bg-amber-200/[0.10] blur-[100px] animate-[drift_28s_ease-in-out_infinite_3s]" />
      <div className="absolute top-[5%] left-[50%] h-[400px] w-[400px] rounded-full bg-sky-300/[0.10] blur-[80px] animate-[drift_18s_ease-in-out_infinite_reverse_2s]" />
    </div>
  );
}

/* ═══════════════════════════════════════════════
   ANIMATED TOPOGRAPHIC CONTOUR LINES (flood theme)
   ═══════════════════════════════════════════════ */
function TopoLines() {
  return (
    <div className="pointer-events-none fixed inset-0 z-0 overflow-hidden opacity-[0.07]">
      <svg width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="topo" x="0" y="0" width="200" height="200" patternUnits="userSpaceOnUse">
            <ellipse cx="100" cy="100" rx="90" ry="60" fill="none" stroke="#0891b2" strokeWidth="0.5" />
            <ellipse cx="100" cy="100" rx="70" ry="45" fill="none" stroke="#0891b2" strokeWidth="0.5" />
            <ellipse cx="100" cy="100" rx="50" ry="30" fill="none" stroke="#0891b2" strokeWidth="0.5" />
            <ellipse cx="100" cy="100" rx="30" ry="18" fill="none" stroke="#0891b2" strokeWidth="0.5" />
            <ellipse cx="100" cy="100" rx="12" ry="7" fill="none" stroke="#0891b2" strokeWidth="0.5" />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#topo)" />
      </svg>
    </div>
  );
}

/* ═══════════════════════════════════════════════
   ANIMATED COUNTER
   ═══════════════════════════════════════════════ */
function AnimatedStat({ value, suffix = "" }: { value: string; suffix?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [displayed, setDisplayed] = useState("0");
  const hasAnimated = useRef(false);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const obs = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting && !hasAnimated.current) {
          hasAnimated.current = true;
          const numeric = parseFloat(value.replace(/[^0-9.]/g, ""));
          const isFloat = value.includes(".");
          const duration = 1200;
          const start = performance.now();
          const tick = (now: number) => {
            const t = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - t, 3);
            const current = numeric * eased;
            setDisplayed(isFloat ? current.toFixed(2) : Math.floor(current).toString());
            if (t < 1) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
        }
      },
      { threshold: 0.5 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, [value]);

  return (
    <span ref={ref}>
      {displayed}
      {suffix}
    </span>
  );
}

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
    title: "Unifying Flood-Risk Communication: Empowering Community Leaders through AI-Enhanced, Contextualized Storytelling",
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
  icon: React.ReactNode;
  title: string;
  accent: string;
  iconBg: string;
  glow: string;
  border: string;
  desc: string;
}[] = [
  {
    icon: <Brain size={24} />,
    title: "Knowledge Graph",
    accent: "text-cyan-600",
    iconBg: "bg-cyan-50 ring-cyan-200",
    glow: "shadow-cyan-200/40",
    border: "border-cyan-200 hover:border-cyan-300",
    desc: "Human-in-the-loop ontology grounds flood-risk explorations in validated concepts. Seed ontology expanded with LLM extraction and expert refinement.",
  },
  {
    icon: <Radio size={24} />,
    title: "Social Surveillance",
    accent: "text-amber-600",
    iconBg: "bg-amber-50 ring-amber-200",
    glow: "shadow-amber-200/40",
    border: "border-amber-200 hover:border-amber-300",
    desc: "Gathers public discussion to identify trust gaps, barriers, and lived experiences. Extracts semantic triplets to enrich the Knowledge Graph.",
  },
  {
    icon: <MessageSquareText size={24} />,
    title: "Conversational AI",
    accent: "text-emerald-600",
    iconBg: "bg-emerald-50 ring-emerald-200",
    glow: "shadow-emerald-200/40",
    border: "border-emerald-200 hover:border-emerald-300",
    desc: "Shifts users from passive map-viewing to conversational exploration. Aggregates diverse data layers in real time to answer complex queries.",
  },
  {
    icon: <FileBarChart2 size={24} />,
    title: "Infographic Generator",
    accent: "text-violet-600",
    iconBg: "bg-violet-50 ring-violet-200",
    glow: "shadow-violet-200/40",
    border: "border-violet-200 hover:border-violet-300",
    desc: "Elevates raw data into cohesive narratives for printable public communication. All content is anchored in FLAI KG for accuracy.",
  },
];

/* ═══════════════════════════════════════════════
   MOUSE GLOW
   ═══════════════════════════════════════════════ */
function useMouseGlow() {
  const ref = useRef<HTMLDivElement>(null);
  const [pos, setPos] = useState({ x: 0, y: 0, visible: false });

  const onMove = useCallback((e: React.MouseEvent) => {
    const rect = ref.current?.getBoundingClientRect();
    if (!rect) return;
    setPos({ x: e.clientX - rect.left, y: e.clientY - rect.top, visible: true });
  }, []);

  const onLeave = useCallback(() => {
    setPos((p) => ({ ...p, visible: false }));
  }, []);

  return { ref, pos, onMove, onLeave };
}

/* ─── page ─── */
export default function ResearchPage() {
  const archGlow = useMouseGlow();

  return (
    <main className="relative min-h-screen bg-[#f8fafc] text-slate-800 overflow-x-hidden">
      <style>{`
        @keyframes drift {
          0%, 100% { transform: translate(0, 0) scale(1); }
          25% { transform: translate(40px, -30px) scale(1.05); }
          50% { transform: translate(-20px, 20px) scale(0.95); }
          75% { transform: translate(30px, 40px) scale(1.02); }
        }
        @keyframes shimmer {
          0% { background-position: -200% 0; }
          100% { background-position: 200% 0; }
        }
        @keyframes meshMove {
          0%, 100% { background-position: 0% 50%; }
          50% { background-position: 100% 50%; }
        }
      `}</style>

      {/* Animated mesh gradient background */}
      <div
        className="pointer-events-none fixed inset-0 z-0 opacity-30"
        style={{
          background: "linear-gradient(-45deg, #e0f2fe, #f0fdf4, #faf5ff, #fff1f2, #ecfeff, #fefce8)",
          backgroundSize: "400% 400%",
          animation: "meshMove 20s ease infinite",
        }}
      />

      <ParticleNetwork />
      <FloatingBlobs />
      <TopoLines />

      {/* Dot grid */}
      <div
        className="pointer-events-none fixed inset-0 z-[1] opacity-[0.04]"
        style={{
          backgroundImage: "radial-gradient(circle, #0891b2 0.8px, transparent 0.8px)",
          backgroundSize: "24px 24px",
        }}
      />

      {/* ━━━━━ HERO ━━━━━ */}
      <section className="relative z-10 flex min-h-screen items-center justify-center overflow-hidden">
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_60%_50%_at_50%_40%,rgba(6,182,212,0.08),transparent_70%)]" />
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_40%_30%_at_70%_60%,rgba(124,58,237,0.05),transparent_70%)]" />
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_35%_35%_at_30%_30%,rgba(20,184,166,0.05),transparent_70%)]" />

        <div className="relative mx-auto max-w-4xl px-6 text-center">
          <motion.div
            initial={{ opacity: 0, y: 40 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 1, ease: [0.22, 1, 0.36, 1] }}
          >
            <img
              src="/FLAI_logo_2-removebg-preview.png"
              alt="FLAI Logo"
              className="mx-auto mb-8 h-28 w-28 drop-shadow-[0_0_20px_rgba(6,182,212,0.2)] md:h-36 md:w-36"
            />
            <p className="mb-6 font-mono text-xs uppercase tracking-[0.3em] text-cyan-600/60">
              Research Project
            </p>
            <h1 className="text-4xl font-extrabold leading-[1.1] tracking-tight md:text-6xl lg:text-7xl">
              <span
                className="text-transparent bg-clip-text"
                style={{
                  backgroundImage: "linear-gradient(135deg, #0891b2, #0d9488, #7c3aed, #0891b2)",
                  backgroundSize: "300% 100%",
                  animation: "shimmer 8s linear infinite",
                }}
              >
                AI-Enhanced
              </span>
              <br />
              <span className="text-slate-800">Flood Storytelling</span>
            </h1>
            <p className="mx-auto mt-8 max-w-xl text-lg leading-relaxed text-slate-500 md:text-xl">
              Mobilizing action and building resilience in underserved
              communities through narrative-driven AI.
            </p>
            <div className="mx-auto mt-6 flex items-center justify-center gap-3 text-sm text-slate-400">
              <span className="h-px w-8 bg-gradient-to-r from-transparent to-slate-300" />
              The University of Alabama
              <span className="h-px w-8 bg-gradient-to-l from-transparent to-slate-300" />
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 0.5 }}
            transition={{ delay: 1.5 }}
            className="mt-20 flex flex-col items-center gap-2"
          >
            <span className="text-[10px] uppercase tracking-[0.2em] text-slate-400">
              scroll
            </span>
            <div className="h-12 w-px bg-gradient-to-b from-slate-300 to-transparent" />
          </motion.div>
        </div>
      </section>

      {/* Wave divider */}
      <div className="relative z-10 -mb-1">
        <svg viewBox="0 0 1440 80" fill="none" xmlns="http://www.w3.org/2000/svg" className="w-full" preserveAspectRatio="none">
          <path d="M0 40C240 80 480 0 720 40C960 80 1200 0 1440 40V80H0V40Z" fill="rgb(255 241 242 / 0.4)" />
          <path d="M0 50C300 20 600 70 900 40C1100 20 1300 60 1440 50V80H0V50Z" fill="rgb(255 241 242 / 0.25)" />
        </svg>
      </div>

      {/* ━━━━━ MOTIVATION ━━━━━ */}
      <section className="relative z-10">
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-b from-rose-50/50 via-rose-50/60 to-rose-50/30" />

        <div className="relative mx-auto grid max-w-7xl gap-0 md:grid-cols-2">
          <motion.div
            {...fadeUp(0)}
            className="flex items-center px-8 py-20 md:px-16 md:py-32"
          >
            <div>
              <p className="mb-4 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-rose-500/70">
                The Problem
              </p>
              <h2 className="text-3xl font-extrabold leading-tight text-slate-800 md:text-4xl lg:text-5xl">
                Warnings don&rsquo;t
                <br />
                <span
                  className="text-transparent bg-clip-text"
                  style={{
                    backgroundImage: "linear-gradient(135deg, #e11d48, #d97706)",
                  }}
                >
                  save lives.
                </span>
                <br />
                <span className="text-slate-400">Stories do.</span>
              </h2>
            </div>
          </motion.div>

          <motion.div
            {...fadeUp(0.15)}
            className="flex items-center border-l border-slate-200 px-8 py-20 md:px-16 md:py-32"
          >
            <div className="space-y-6 leading-relaxed">
              <p className="text-lg text-slate-600 md:text-xl">
                Current flood warning systems leave communities vulnerable due
                to a critical breakdown in risk communication. Despite robust
                scientific data, warnings fail to translate into protective
                behavior.
              </p>
              <div className="space-y-4">
                {[
                  {
                    icon: <Unplug size={20} />,
                    color: "text-rose-500 bg-rose-50 border-rose-200 shadow-rose-100",
                    text: "Fragmented data siloed across agencies",
                  },
                  {
                    icon: <MessageCircleWarning size={20} />,
                    color: "text-amber-500 bg-amber-50 border-amber-200 shadow-amber-100",
                    text: "Technical jargon that fails to resonate",
                  },
                  {
                    icon: <MapPinOff size={20} />,
                    color: "text-slate-500 bg-slate-50 border-slate-200 shadow-slate-100",
                    text: "No localized, actionable context",
                  },
                ].map((item) => (
                  <div key={item.text} className="flex items-center gap-4">
                    <span
                      className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-lg border shadow-sm ${item.color}`}
                    >
                      {item.icon}
                    </span>
                    <span className="text-base text-slate-600 md:text-lg">{item.text}</span>
                  </div>
                ))}
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Wave divider */}
      <div className="relative z-10 -mb-1">
        <svg viewBox="0 0 1440 60" fill="none" xmlns="http://www.w3.org/2000/svg" className="w-full" preserveAspectRatio="none">
          <path d="M0 30C360 60 720 0 1080 30C1260 45 1380 15 1440 30V60H0V30Z" fill="rgb(204 251 241 / 0.25)" />
        </svg>
      </div>

      {/* ━━━━━ APPROACH ━━━━━ */}
      <section className="relative z-10 py-24 md:py-32">
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_80%_50%_at_50%_0%,rgba(20,184,166,0.06),transparent)]" />

        <div className="relative mx-auto max-w-6xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-teal-600/70">
              Our Approach
            </p>
            <h2 className="text-3xl font-extrabold text-slate-800 md:text-4xl">
              From data silos to actionable knowledge
            </h2>
            <p className="mx-auto mt-4 max-w-2xl text-lg text-slate-500 md:text-xl">
              A closed-loop pipeline: listen, explore, broadcast.
            </p>
          </motion.div>

          <div className="relative grid gap-6 md:grid-cols-3">
            <div className="pointer-events-none absolute top-1/2 left-[16.6%] right-[16.6%] hidden h-px md:block">
              <div className="h-full w-full bg-gradient-to-r from-cyan-200/0 via-cyan-300/50 to-cyan-200/0" />
            </div>

            {(
              [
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
              ] as const
            ).map((item, i) => (
              <motion.div
                key={item.step}
                {...fadeUp(i * 0.12)}
                className="group relative"
              >
                <div
                  className={`relative h-full overflow-hidden rounded-2xl border bg-white/70 p-8 backdrop-blur-sm transition-all duration-500 hover:bg-white hover:shadow-xl ${
                    i === 0
                      ? "border-cyan-200/60 hover:shadow-cyan-100/50 hover:border-cyan-300"
                      : i === 1
                        ? "border-teal-200/60 hover:shadow-teal-100/50 hover:border-teal-300"
                        : "border-emerald-200/60 hover:shadow-emerald-100/50 hover:border-emerald-300"
                  }`}
                >
                  <div className="relative">
                    <span className="font-mono text-[11px] font-bold tracking-wider text-slate-400">
                      {item.step}
                    </span>
                    <h3
                      className={`mt-2 text-2xl font-extrabold ${
                        i === 0
                          ? "text-cyan-600"
                          : i === 1
                            ? "text-teal-600"
                            : "text-emerald-600"
                      }`}
                    >
                      {item.title}
                    </h3>
                    <p className="mt-3 text-base leading-relaxed text-slate-500">
                      {item.desc}
                    </p>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          <motion.div {...fadeUp(0.3)} className="mt-12 text-center">
            <div className="mx-auto inline-flex items-center gap-3 rounded-full border border-cyan-200 bg-cyan-50/60 px-6 py-3 backdrop-blur-sm">
              <div className="h-2 w-2 rounded-full bg-cyan-500 shadow-[0_0_8px_rgba(6,182,212,0.5)] animate-pulse" />
              <p className="text-base text-cyan-700">
                <span className="font-semibold">Goal:</span> Empower
                decision-makers to mobilize equitable community resilience in
                real time.
              </p>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Wave divider */}
      <div className="relative z-10 -mb-1">
        <svg viewBox="0 0 1440 60" fill="none" xmlns="http://www.w3.org/2000/svg" className="w-full" preserveAspectRatio="none">
          <path d="M0 20C200 50 500 10 800 35C1100 55 1300 15 1440 30V60H0V20Z" fill="rgb(237 233 254 / 0.3)" />
        </svg>
      </div>

      {/* ━━━━━ CORE ARCHITECTURE ━━━━━ */}
      <section className="relative z-10 py-24 md:py-32">
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-b from-violet-50/30 via-violet-50/40 to-violet-50/20" />

        <div className="relative mx-auto max-w-6xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-violet-500/70">
              System Design
            </p>
            <h2 className="text-3xl font-extrabold text-slate-800 md:text-4xl">
              Core Architecture
            </h2>
          </motion.div>

          <div
            ref={archGlow.ref}
            onMouseMove={archGlow.onMove}
            onMouseLeave={archGlow.onLeave}
            className="relative grid gap-5 md:grid-cols-2"
          >
            {archGlow.pos.visible && (
              <div
                className="pointer-events-none absolute z-10 h-[300px] w-[300px] -translate-x-1/2 -translate-y-1/2 rounded-full bg-cyan-300/[0.08] blur-[60px] transition-opacity duration-300"
                style={{ left: archGlow.pos.x, top: archGlow.pos.y }}
              />
            )}

            {ARCH_MODULES.map((mod, i) => (
              <motion.div key={mod.title} {...fadeUp(i * 0.08)}>
                <div
                  className={`group relative h-full overflow-hidden rounded-2xl border bg-white/70 p-1 backdrop-blur-sm transition-all duration-500 hover:bg-white hover:shadow-xl ${mod.border} hover:${mod.glow}`}
                >
                  <div className="relative h-full rounded-xl bg-white/50 p-6">
                    <div className="flex items-center gap-4 mb-4">
                      <span
                        className={`flex h-12 w-12 items-center justify-center rounded-xl ring-1 ${mod.iconBg} ${mod.accent}`}
                      >
                        {mod.icon}
                      </span>
                      <h3 className="text-lg font-bold text-slate-800">
                        {mod.title}
                      </h3>
                    </div>
                    <p className="text-base leading-relaxed text-slate-500">
                      {mod.desc}
                    </p>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          <motion.div
            {...fadeUp(0.3)}
            className="mt-10 grid grid-cols-3 overflow-hidden rounded-2xl border border-slate-200 bg-white/70 backdrop-blur-sm"
          >
            {[
              { value: "350", suffix: "+", label: "Ontology classes", sub: "LLM + expert validated" },
              { value: "54000", suffix: "+", label: "Relations extracted", sub: "from social media" },
              { value: "0.89", suffix: "", label: "Relationship Richness", sub: "RR score" },
            ].map((item, i) => (
              <div
                key={item.label}
                className={`relative px-6 py-8 text-center ${
                  i < 2 ? "border-r border-slate-200" : ""
                }`}
              >
                <p className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-cyan-600 to-teal-500 md:text-4xl">
                  <AnimatedStat value={item.value} suffix={item.suffix} />
                </p>
                <p className="mt-1 text-sm font-semibold text-slate-700">
                  {item.label}
                </p>
                <p className="text-xs text-slate-400">{item.sub}</p>
              </div>
            ))}
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ CONTRIBUTIONS ━━━━━ */}
      <section className="relative z-10 py-24 md:py-32">
        <div className="relative mx-auto max-w-3xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-emerald-500/70">
              Key Contributions
            </p>
            <h2 className="text-3xl font-extrabold text-slate-800 md:text-4xl">
              What we built
            </h2>
          </motion.div>

          <div className="relative">
            <div className="absolute left-6 top-0 bottom-0 w-px bg-gradient-to-b from-cyan-300 via-violet-200 to-transparent md:left-8" />

            {[
              {
                text: "A novel Human-in-the-Loop Knowledge Graph as the semantic brain for community-level flood resilience.",
                color: "border-cyan-300 text-cyan-600 shadow-cyan-100 bg-white",
              },
              {
                text: "Social Media Surveillance pipeline to extract user interests, barriers, and lived experiences.",
                color: "border-amber-300 text-amber-600 shadow-amber-100 bg-white",
              },
              {
                text: "Dual AI Storytelling Modes\u2014Conversational Assistant and Automated Infographic Generator\u2014bridging technical flood data with plain-language narratives.",
                color: "border-emerald-300 text-emerald-600 shadow-emerald-100 bg-white",
              },
              {
                text: "End-to-end platform connecting KGs and LLMs to transform scattered flood data into actionable, localized knowledge for underserved communities.",
                color: "border-violet-300 text-violet-600 shadow-violet-100 bg-white",
              },
            ].map((item, i) => (
              <motion.div
                key={i}
                {...fadeUp(i * 0.1)}
                className="relative flex gap-6 pb-12 last:pb-0 md:gap-8"
              >
                <div
                  className={`relative z-10 flex h-12 w-12 shrink-0 items-center justify-center rounded-full border-2 font-mono text-lg font-black shadow-sm md:h-16 md:w-16 md:text-xl ${item.color}`}
                >
                  {i + 1}
                </div>
                <p className="pt-2 text-base text-slate-600 leading-relaxed md:pt-4 md:text-lg">
                  {item.text}
                </p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ━━━━━ PUBLICATIONS ━━━━━ */}
      <section className="relative z-10 py-24 md:py-32">
        <div className="pointer-events-none absolute inset-0 bg-gradient-to-b from-transparent via-cyan-50/40 to-transparent" />
        <div className="relative mx-auto max-w-4xl px-6">
          <motion.div {...fadeUp(0)} className="mb-12 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-violet-500/70">
              Publications
            </p>
            <h2 className="text-3xl font-extrabold text-slate-800 md:text-4xl">
              Research output
            </h2>
          </motion.div>

          <div className="space-y-4">
            {PUBLICATIONS.map((pub, i) => (
              <motion.div key={pub.title} {...fadeUp(i * 0.1)}>
                <div className="group rounded-xl border border-slate-200 bg-white/70 p-6 backdrop-blur-sm transition-all duration-300 hover:border-violet-300 hover:bg-white hover:shadow-lg hover:shadow-violet-100/50">
                  <div className="flex items-start gap-4">
                    <div className="mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-violet-50 text-xs font-bold text-violet-500 ring-1 ring-violet-200">
                      {i + 1}
                    </div>
                    <div>
                      <p className="text-base font-semibold leading-snug text-slate-700 group-hover:text-slate-900 md:text-lg">
                        {pub.title}
                      </p>
                      <p className="mt-2 text-base text-slate-400">
                        {pub.authors} &mdash;{" "}
                        <span className="inline-flex items-center gap-1.5 rounded-full border border-slate-200 bg-slate-50 px-2.5 py-0.5 text-xs text-slate-500">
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

      {/* ━━━━━ RESEARCH TEAM ━━━━━ */}
      <section className="relative z-10 py-24 md:py-32">
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(ellipse_60%_40%_at_50%_100%,rgba(6,182,212,0.04),transparent)]" />

        <div className="relative mx-auto max-w-5xl px-6">
          <motion.div {...fadeUp(0)} className="mb-16 text-center">
            <p className="mb-3 font-mono text-[10px] font-bold uppercase tracking-[0.3em] text-teal-500/70">
              The People
            </p>
            <h2 className="text-3xl font-extrabold text-slate-800 md:text-4xl">
              Research Team
            </h2>
          </motion.div>

          <div className="mb-10 grid gap-6 md:grid-cols-2">
            {TEAM.pis.map((pi, i) => (
              <motion.div key={pi.name} {...fadeUp(i * 0.1)}>
                <div
                  className={`group relative overflow-hidden rounded-2xl border bg-white/70 p-1 backdrop-blur-sm transition-all duration-500 hover:bg-white hover:shadow-lg ${
                    i === 0
                      ? "border-cyan-200 hover:border-cyan-300 hover:shadow-cyan-100/50"
                      : "border-teal-200 hover:border-teal-300 hover:shadow-teal-100/50"
                  }`}
                >
                  <div className="relative flex items-center gap-5 rounded-xl bg-white/50 p-6">
                    <div
                      className={`flex h-16 w-16 shrink-0 items-center justify-center rounded-2xl text-2xl font-black ring-1 ${
                        i === 0
                          ? "bg-cyan-50 text-cyan-600 ring-cyan-200"
                          : "bg-teal-50 text-teal-600 ring-teal-200"
                      }`}
                    >
                      {pi.name
                        .split(" ")
                        .filter((n) => n !== "Dr.")
                        .map((n) => n[0])
                        .join("")}
                    </div>
                    <div>
                      <p className="text-lg font-bold text-slate-800">
                        {pi.name}
                      </p>
                      <p className="text-sm text-slate-500">{pi.role}</p>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          <motion.div {...fadeUp(0.2)}>
            <div className="flex flex-wrap justify-center gap-3">
              {TEAM.ras.map((name) => (
                <div
                  key={name}
                  className="flex items-center gap-2.5 rounded-full border border-slate-200 bg-white/70 px-4 py-2 backdrop-blur-sm transition-all duration-300 hover:border-slate-300 hover:bg-white hover:shadow-md"
                >
                  <div className="flex h-7 w-7 items-center justify-center rounded-full bg-slate-100 text-[10px] font-bold text-slate-500">
                    {name
                      .split(" ")
                      .map((n) => n[0])
                      .join("")}
                  </div>
                  <span className="text-sm text-slate-600">{name}</span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>
      </section>

      {/* ━━━━━ FOOTER ━━━━━ */}
      <footer className="relative z-10 border-t border-slate-200 py-12">
        <motion.div {...fadeIn()} className="text-center">
          <p className="text-xs text-slate-400">
            FLAI Project &middot; Department of Computer Science &middot; The
            University of Alabama
          </p>
        </motion.div>
      </footer>
    </main>
  );
}
