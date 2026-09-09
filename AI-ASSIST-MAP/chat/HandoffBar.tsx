import React from 'react';
import { LayoutTemplate } from 'lucide-react';

export function HandoffBar({ href, isDarkMode }: { href: string; isDarkMode: boolean }) {
  return (
    <a
      href={href}
      onMouseDown={e => e.stopPropagation()}
      className={`flex items-center justify-center gap-2 border-t px-4 py-2 text-xs font-semibold transition-colors ${
        isDarkMode ? 'border-white/10 text-primary-300 hover:bg-white/5' : 'border-black/10 text-primary-700 hover:bg-primary-50'
      }`}
      title="Open RiskScribe with this conversation as context"
    >
      <LayoutTemplate className="h-4 w-4" />
      Build an infographic from this chat →
    </a>
  );
}
