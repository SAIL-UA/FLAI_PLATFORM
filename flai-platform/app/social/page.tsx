"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import { ArrowLeft, MessageSquare, TrendingUp, AlertTriangle, Users, Activity, BarChart3, PieChart, Search, ArrowRight, Loader2, Sparkles, X } from "lucide-react";
import Link from "next/link";
import {
    BarChart, Bar,
    XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
    Cell, PieChart as RechartsPieChart, Pie
} from "recharts";

// REAL DATA from final_themes_with_sentiment.jsonl
const totalComments = 841;

// Sentiment Distribution (1=Negative, 5=Positive)
const sentimentData = [
    { name: "Very Negative", score: 1, count: 325, color: "#f87171" }, // Red-400
    { name: "Negative", score: 2, count: 227, color: "#fb923c" }, // Orange-400
    { name: "Neutral", score: 3, count: 161, color: "#94a3b8" }, // Slate-400
    { name: "Positive", score: 4, count: 95, color: "#a3e635" }, // Lime-400
    { name: "Very Positive", score: 5, count: 33, color: "#4ade80" }, // Green-400
];

// Theme Distribution
const themeData = [
    { name: "Post-Flood Needs", count: 224, color: "#60a5fa" }, // Blue-400
    { name: "Pre-Flood Needs", count: 180, color: "#22d3ee" }, // Cyan-400
    { name: "Reported Behavior", count: 160, color: "#818cf8" }, // Indigo-400
    { name: "During Flood Needs", count: 110, color: "#c084fc" }, // Purple-400
    { name: "Trust & Credibility", count: 68, color: "#f472b6" }, // Pink-400
    { name: "Info Quality", count: 52, color: "#fb7185" }, // Rose-400
    { name: "Clarity & Jargon", count: 47, color: "#e879f9" }, // Fuchsia-400
];

const Chart = ({ data, colorKey }: { data: any[], colorKey: string }) => (
    <div className="h-48 w-full">
        <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data} layout="vertical" margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" horizontal={false} />
                <XAxis type="number" hide />
                <YAxis dataKey="name" type="category" width={100} tick={{ fontSize: 10 }} />
                <Tooltip
                    contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                    cursor={{ fill: 'transparent' }}
                />
                <Bar dataKey="count" radius={[0, 4, 4, 0]}>
                    {data.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry[colorKey] || '#8884d8'} />
                    ))}
                </Bar>
            </BarChart>
        </ResponsiveContainer>
    </div>
);

const PostCard = ({ post }: { post: any }) => {
    const [expanded, setExpanded] = useState(false);

    // Transform data for charts - Ensure ALL categories are present even if count is 0
    const sentimentChartData = sentimentData.map(s => {
        const count = post.sentiment_counts?.[s.name] || 0;
        return { name: s.name, count, color: s.color };
    });

    const themeChartData = themeData.map(t => {
        const count = post.theme_counts?.[t.name] || 0;
        return { name: t.name, count, color: t.color };
    });


    return (
        <div className="bg-white rounded-xl border border-slate-100 shadow-sm hover:shadow-md transition-all overflow-hidden">
            <div className="p-5">
                <div className="flex justify-between items-start gap-4 mb-3">
                    <h4 className="font-semibold text-slate-800 text-lg leading-tight">{post.post_title}</h4>
                    <span className="flex-shrink-0 text-xs font-bold text-indigo-600 bg-indigo-50 px-2.5 py-1 rounded-lg border border-indigo-100">
                        {Math.round((post.score || 0) * 100)}% Match
                    </span>
                </div>
                <div className="flex items-center gap-2 mb-3 text-xs text-slate-500">
                    <MessageSquare size={14} />
                    <span>{post.comment_count || 0} Comments</span>
                </div>
                <p className="text-slate-600 text-sm mb-4 line-clamp-3">{post.text}</p>

                <button
                    onClick={() => setExpanded(!expanded)}
                    className="flex items-center gap-2 text-sm font-medium text-slate-500 hover:text-indigo-600 transition-colors"
                >
                    {expanded ? "Hide Analysis" : "View Analysis"}
                    <TrendingUp size={16} className={expanded ? "rotate-180 transition-transform" : "transition-transform"} />
                </button>
            </div>

            {expanded && (
                <motion.div
                    initial={{ height: 0, opacity: 0 }}
                    animate={{ height: "auto", opacity: 1 }}
                    className="border-t border-slate-100 bg-slate-50/50 p-5"
                >
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        <div>
                            <h5 className="text-xs font-bold uppercase tracking-wider text-slate-400 mb-3">Sentiment Analysis</h5>
                            {sentimentChartData.length > 0 ? (
                                <Chart data={sentimentChartData} colorKey="color" />
                            ) : (
                                <p className="text-sm text-slate-400 italic">No sentiment data available</p>
                            )}
                        </div>
                        <div>
                            <h5 className="text-xs font-bold uppercase tracking-wider text-slate-400 mb-3">Thematic Analysis</h5>
                            {themeChartData.length > 0 ? (
                                <Chart data={themeChartData} colorKey="color" />
                            ) : (
                                <p className="text-sm text-slate-400 italic">No thematic data available</p>
                            )}
                        </div>
                    </div>
                </motion.div>
            )}
        </div>
    );
};

export default function SocialPage() {


    const [query, setQuery] = useState("");
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState<{ posts: any[] } | null>(null);

    const handleSearch = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!query.trim()) return;

        setLoading(true);
        setResult(null);

        try {
            const res = await fetch('/api/social/search', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query }),
            });
            const data = await res.json();
            setResult(data);
        } catch (error) {
            console.error("Search failed", error);
        } finally {
            setLoading(false);
        }
    };

    const handleClear = () => {
        setQuery("");
        setResult(null);
    };

    return (
        <main className="min-h-screen bg-sky-50 text-slate-900 p-6 relative overflow-hidden">
            {/* Background Gradients */}
            <div className="absolute top-0 right-0 w-1/3 h-1/3 bg-purple-200/50 blur-[120px] rounded-full pointing-events-none" />
            <div className="absolute bottom-0 left-0 w-1/3 h-1/3 bg-blue-200/40 blur-[120px] rounded-full pointing-events-none" />

            <div className="container mx-auto max-w-7xl relative z-10">
                <Link href="/" className="inline-flex items-center text-slate-500 hover:text-slate-900 mb-8 transition-colors group">
                    <ArrowLeft className="mr-2 group-hover:-translate-x-1 transition-transform" size={20} />
                    Back to Hub
                </Link>

                <header className="mb-8 p-6 bg-white/60 backdrop-blur-md rounded-3xl border border-white/50 shadow-sm">
                    <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                        <div className="flex items-center gap-4">
                            <div className="p-3 bg-white rounded-xl border border-blue-200 shadow-sm">
                                <MessageSquare size={32} className="text-blue-500" />
                            </div>
                            <div>
                                <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-indigo-600">Social Monitor</h1>
                                <p className="text-slate-500">Analysis of {totalComments} Relevant Comments</p>
                            </div>
                        </div>
                        <div className="flex gap-3">
                            <div className="px-4 py-2 bg-white rounded-full border border-slate-200 text-sm font-medium text-slate-600 flex items-center gap-2">
                                <Activity size={16} className="text-green-500" /> System Online
                            </div>
                            <div className="px-4 py-2 bg-white rounded-full border border-slate-200 text-sm font-medium text-slate-600 flex items-center gap-2">
                                <Users size={16} className="text-blue-500" /> Source: Reddit
                            </div>
                        </div>
                    </div>
                </header>

                {/* SEARCH SECTION */}
                <section className="mb-8">
                    <div className="relative bg-white/80 backdrop-blur-xl rounded-3xl shadow-lg border border-white/50 p-6 md:p-8 transition-all duration-300 hover:shadow-xl">
                        {/* Clear Button */}
                        {query && (
                            <button
                                type="button"
                                onClick={handleClear}
                                className="absolute top-6 right-6 md:top-8 md:right-8 p-2 text-slate-400 hover:text-red-500 transition-colors z-10 flex items-center gap-1"
                            >
                                <X size={16} />
                                <span className="text-xs font-bold uppercase tracking-wider">Clear</span>
                            </button>
                        )}
                        <h2 className="text-xl font-bold text-slate-800 mb-4 flex items-center gap-2">
                            <Search size={22} className="text-indigo-500" /> Topic Search
                        </h2>
                        <form onSubmit={handleSearch} className="relative flex items-center w-full max-w-3xl mx-auto">
                            <input
                                type="text"
                                name="searchQuery"
                                autoComplete="off"
                                value={query}
                                onChange={(e) => setQuery(e.target.value)}
                                placeholder="Ask about specific topics (e.g., 'water shortage', 'looting', 'power outage')..."
                                className="w-full px-6 py-4 pr-16 text-lg rounded-2xl border border-slate-200 focus:border-indigo-500 focus:ring-4 focus:ring-indigo-500/10 outline-none transition-all shadow-sm placeholder:text-slate-400"
                            />


                            <button
                                type="submit"
                                disabled={loading || !query.trim()}
                                className="absolute right-2 p-3 bg-indigo-600 text-white rounded-xl hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                            >
                                {loading ? <Loader2 className="animate-spin" size={20} /> : <ArrowRight size={20} />}
                            </button>
                        </form>

                        {/* Search Results */}
                        {result && (
                            <motion.div
                                initial={{ opacity: 0, y: 10 }}
                                animate={{ opacity: 1, y: 0 }}
                                className="mt-8 bg-slate-50 rounded-2xl border border-slate-200 p-6"
                            >
                                <h3 className="text-lg font-semibold text-slate-800 mb-4 flex items-center gap-2">
                                    <Sparkles size={18} className="text-indigo-500" /> Top Relevant Posts
                                </h3>

                                <div className="space-y-4">
                                    {(result.posts || []).map((post: any, idx: number) => (
                                        <PostCard key={idx} post={post} />
                                    ))}
                                </div>
                            </motion.div>
                        )}
                    </div>
                </section>

                {/* STATIC ANALYSIS REMOVED AS REQUESTED */}
            </div>
        </main>
    );
}
