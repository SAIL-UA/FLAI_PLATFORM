import { ReactNode } from "react";
import { cn } from "@/lib/utils";

interface DashboardCardProps {
  children: ReactNode;
  className?: string;
  title?: string;
  onClick?: () => void;
}

export function DashboardCard({ children, className, title, onClick }: DashboardCardProps) {
  return (
    <div 
      onClick={onClick}
      className={cn(
        "relative overflow-hidden rounded-2xl border border-slate-700/50 bg-slate-900/40 p-1 backdrop-blur-xl transition-all duration-300 hover:border-cyan-500/50 hover:shadow-[0_0_30px_-5px_rgba(6,182,212,0.15)] group",
        className
      )}
    >
      <div className="absolute inset-0 bg-gradient-to-br from-cyan-500/5 via-transparent to-transparent opacity-0 transition-opacity duration-500 group-hover:opacity-100" />
      
      {/* Corner Accents */}
      <div className="absolute left-0 top-0 h-16 w-16 bg-gradient-to-br from-cyan-500/20 to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100 blur-xl" />
      <div className="absolute right-0 bottom-0 h-16 w-16 bg-gradient-to-tl from-teal-500/20 to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100 blur-xl" />

      <div className="relative h-full w-full rounded-xl bg-slate-950/40 p-5 shadow-inner">
        {title && (
          <div className="mb-4 flex items-center justify-between border-b border-white/5 pb-3">
            <h3 className="font-mono text-sm font-bold uppercase tracking-widest text-cyan-100 drop-shadow-sm">
              {title}
            </h3>
            <div className="h-1.5 w-1.5 rounded-full bg-cyan-500 shadow-[0_0_8px_rgba(6,182,212,0.8)] animate-pulse" />
          </div>
        )}
        {children}
      </div>
    </div>
  );
}
