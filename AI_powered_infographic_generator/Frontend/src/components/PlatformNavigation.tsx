import React from "react";
import { ArrowLeft } from "lucide-react";

export const PlatformNavigation: React.FC = () => {
    return (
        <a
            href={import.meta.env.VITE_HUB_URL || "/"}
            className="fixed top-4 left-4 z-[9999] px-4 py-2 bg-white/90 backdrop-blur-md rounded-full shadow-lg border border-slate-200 text-slate-700 font-medium text-sm flex items-center gap-2 hover:bg-white hover:text-blue-600 transition-colors"
            style={{ textDecoration: "none" }}
        >
            <ArrowLeft size={16} />
            Back to Hub
        </a>
    );
};
