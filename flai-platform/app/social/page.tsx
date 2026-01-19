"use client";

import { motion } from "framer-motion";
import { ArrowLeft, MessageSquare, TrendingUp, AlertTriangle, Users, Activity, BarChart3, PieChart } from "lucide-react";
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

export default function SocialPage() {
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

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

                    {/* Sentiment Chart */}
                    <div className="bg-white/60 backdrop-blur-md rounded-3xl border border-white/50 shadow-sm p-8">
                        <div className="flex items-center justify-between mb-8">
                            <div>
                                <h2 className="text-xl font-bold text-slate-800 flex items-center gap-2">
                                    <TrendingUp size={20} className="text-orange-500" /> Sentiment Analysis
                                </h2>
                                <p className="text-sm text-slate-500 mt-1">Distribution of public sentiment scores (1-5)</p>
                            </div>
                            <div className="text-right">
                                <div className="text-2xl font-bold text-red-500">{(325 / 841 * 100).toFixed(1)}%</div>
                                <div className="text-xs text-slate-400 font-medium uppercase tracking-wider">Negativity Rate</div>
                            </div>
                        </div>

                        <div className="h-80 w-full">
                            <ResponsiveContainer width="100%" height="100%">
                                <BarChart data={sentimentData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                                    <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fill: '#64748b', fontSize: 12 }} />
                                    <YAxis axisLine={false} tickLine={false} tick={{ fill: '#64748b', fontSize: 12 }} />
                                    <Tooltip
                                        cursor={{ fill: 'transparent' }}
                                        contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 10px 15px -3px rgb(0 0 0 / 0.1)' }}
                                    />
                                    <Bar dataKey="count" radius={[8, 8, 8, 8]} barSize={50}>
                                        {sentimentData.map((entry, index) => (
                                            <Cell key={`cell-${index}`} fill={entry.color} />
                                        ))}
                                    </Bar>
                                </BarChart>
                            </ResponsiveContainer>
                        </div>
                    </div>

                    {/* Theme Distribution */}
                    <div className="bg-white/60 backdrop-blur-md rounded-3xl border border-white/50 shadow-sm p-8">
                        <div className="flex items-center justify-between mb-8">
                            <div>
                                <h2 className="text-xl font-bold text-slate-800 flex items-center gap-2">
                                    <BarChart3 size={20} className="text-blue-500" /> Thematic Analysis
                                </h2>
                                <p className="text-sm text-slate-500 mt-1">Key topics identified in discussions</p>
                            </div>
                            <div className="text-right">
                                <div className="text-2xl font-bold text-blue-500">7</div>
                                <div className="text-xs text-slate-400 font-medium uppercase tracking-wider">Active Themes</div>
                            </div>
                        </div>

                        <div className="h-80 w-full">
                            <ResponsiveContainer width="100%" height="100%">
                                <BarChart data={themeData} layout="vertical" margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
                                    <CartesianGrid strokeDasharray="3 3" horizontal={true} vertical={false} stroke="#e2e8f0" />
                                    <XAxis type="number" hide />
                                    <YAxis dataKey="name" type="category" width={140} tick={{ fill: '#475569', fontSize: 12, fontWeight: 500 }} axisLine={false} tickLine={false} />
                                    <Tooltip cursor={{ fill: 'transparent' }} contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 10px 15px -3px rgb(0 0 0 / 0.1)' }} />
                                    <Bar dataKey="count" radius={[0, 6, 6, 0]} barSize={24}>
                                        {themeData.map((entry, index) => (
                                            <Cell key={`cell-${index}`} fill={entry.color} />
                                        ))}
                                    </Bar>
                                </BarChart>
                            </ResponsiveContainer>
                        </div>
                    </div>

                    {/* Insight Card */}
                    <div className="col-span-1 md:col-span-2 bg-gradient-to-r from-slate-900 to-slate-800 rounded-3xl shadow-xl p-8 text-white relative overflow-hidden">
                        <div className="absolute top-0 right-0 w-64 h-64 bg-blue-500/20 rounded-full blur-3xl -translate-y-1/2 translate-x-1/2"></div>

                        <h3 className="text-lg font-semibold text-blue-200 mb-4 flex items-center gap-2">
                            <Activity size={18} /> AI Key Insight
                        </h3>
                        <div className="flex flex-col md:flex-row gap-8 items-center">
                            <div className="flex-1">
                                <p className="text-2xl font-medium leading-relaxed">
                                    "Public discourse is heavily focused on <span className="text-blue-300 font-bold">Post-Flood Needs ({((224 / 841) * 100).toFixed(0)}%)</span>, indicating a reactive rather than prepared mindset. High negativity (Sentiment 1 & 2) correlates with discussions on <span className="text-red-300 font-bold">Reported Behavior</span> and <span className="text-red-300 font-bold">Trust</span>."
                                </p>
                            </div>
                            <div className="flex gap-4">
                                <div className="px-6 py-4 bg-white/10 rounded-2xl backdrop-blur-sm border border-white/10 text-center">
                                    <div className="text-3xl font-bold text-white">552</div>
                                    <div className="text-xs text-blue-200/60 uppercase tracking-wider mt-1">Negative Comments</div>
                                </div>
                                <div className="px-6 py-4 bg-white/10 rounded-2xl backdrop-blur-sm border border-white/10 text-center">
                                    <div className="text-3xl font-bold text-white">128</div>
                                    <div className="text-xs text-blue-200/60 uppercase tracking-wider mt-1">Positive Comments</div>
                                </div>
                            </div>
                        </div>
                    </div>

                </div>
            </div>
        </main>
    );
}
