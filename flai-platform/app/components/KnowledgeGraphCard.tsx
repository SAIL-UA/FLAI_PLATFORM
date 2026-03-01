import { Database } from "lucide-react";
import { DashboardCard } from "./DashboardCard";

const nodes = [
  { id: "ontology", label: "Flood Ontology", x: 50, y: 12, color: "emerald", size: "lg" },
  { id: "gov", label: "Government\nData", x: 88, y: 32, color: "teal", size: "sm" },
  { id: "vulnerable", label: "Vulnerable\nCommunities", x: 12, y: 45, color: "teal", size: "sm" },
  { id: "narratives", label: "Local\nNarratives", x: 85, y: 70, color: "cyan", size: "sm" },
  { id: "semantic", label: "Semantic\nFoundation", x: 40, y: 85, color: "teal", size: "sm" },
];

const edges: [number, number][] = [
  [0, 1],
  [0, 2],
  [0, 3],
  [0, 4],
  [1, 3],
  [2, 4],
  [3, 4],
];

const colorMap: Record<string, { dot: string; glow: string; text: string }> = {
  emerald: {
    dot: "bg-emerald-400",
    glow: "shadow-[0_0_12px_rgba(52,211,153,0.7)]",
    text: "text-emerald-200",
  },
  teal: {
    dot: "bg-teal-400",
    glow: "shadow-[0_0_10px_rgba(45,212,191,0.5)]",
    text: "text-teal-200/80",
  },
  cyan: {
    dot: "bg-cyan-400",
    glow: "shadow-[0_0_10px_rgba(34,211,238,0.5)]",
    text: "text-cyan-200/80",
  },
};

export function KnowledgeGraphCard({ href }: { href: string }) {
  return (
    <DashboardCard
      title="Knowledge Graph (KG)"
      className="h-full min-h-[280px]"
      onClick={() => (window.location.href = href)}
    >
      <div className="relative flex h-full items-center justify-center p-2">
        <div className="relative h-48 w-full">
          {/* Edge lines */}
          <svg className="absolute inset-0 h-full w-full pointer-events-none">
            {edges.map(([from, to], i) => (
              <line
                key={i}
                x1={`${nodes[from].x}%`}
                y1={`${nodes[from].y}%`}
                x2={`${nodes[to].x}%`}
                y2={`${nodes[to].y}%`}
                stroke="rgba(52,211,153,0.2)"
                strokeWidth="1"
              />
            ))}
            {/* Animated pulse along first edge */}
            <circle r="2" fill="rgba(52,211,153,0.6)">
              <animateMotion
                dur="3s"
                repeatCount="indefinite"
                path={`M ${(nodes[0].x / 100) * 300},${(nodes[0].y / 100) * 192} L ${(nodes[1].x / 100) * 300},${(nodes[1].y / 100) * 192}`}
              />
            </circle>
          </svg>

          {/* Nodes */}
          {nodes.map((node) => {
            const c = colorMap[node.color];
            return (
              <div
                key={node.id}
                className="absolute flex flex-col items-center -translate-x-1/2 -translate-y-1/2"
                style={{ left: `${node.x}%`, top: `${node.y}%` }}
              >
                <div
                  className={`${
                    node.size === "lg" ? "h-4 w-4" : "h-3 w-3"
                  } rounded-full ${c.dot} ${c.glow}`}
                />
                <div
                  className={`mt-1 text-[10px] font-medium ${c.text} text-center leading-tight whitespace-pre-line`}
                >
                  {node.label}
                </div>
              </div>
            );
          })}

          {/* Floating decorative particle */}
          <div
            className="absolute h-1 w-1 bg-white/40 rounded-full animate-ping"
            style={{
              left: "55%",
              top: "50%",
              animationDuration: "3s",
            }}
          />
        </div>

        <div className="absolute bottom-2 right-2">
          <div className="rounded-full bg-slate-800/60 p-1.5 text-slate-400 border border-slate-700/50">
            <Database size={12} />
          </div>
        </div>
      </div>
    </DashboardCard>
  );
}
