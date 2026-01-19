import {
  PieChart as RePieChart,
  Pie,
  Cell,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { ChartCard } from "../static/ChartCard";

type PieChartProps = {
  title?: string;
  data: { label: string; value: number }[];
  colors?: string[];
};

const COLORS = [
  "#3b82f6",
  "#10b981",
  "#f59e0b",
  "#ef4444",
  "#8b5cf6",
  "#14b8a6",
  "#6366f1",
  "#ec4899",
  "#f472b6",
  "#34d399",
  "#60a5fa",
  "#facc15",
];

export default function PieChart({
  title,
  data,
  colors = COLORS,
}: PieChartProps) {
  const pieData = data.filter((d) => d.value > 0);
  const total = pieData.reduce((sum, d) => sum + d.value, 0);

  return (
    <ChartCard title={title}>
      <div className="flex-1 flex flex-col items-center justify-center">
        <ResponsiveContainer width="100%" height={400}>
          <RePieChart>
            <Pie
              data={pieData}
              dataKey="value"
              nameKey="label"
              cx="50%"
              cy="50%"
              outerRadius={90}
              labelLine={false}
              label={false}
            >
              {pieData.map((_, i) => (
                <Cell key={i} fill={colors[i % colors.length]} />
              ))}
            </Pie>
            <Tooltip
              contentStyle={{ backgroundColor: "#1f2937", border: "none" }}
              labelStyle={{ color: "#ffffff" }}
              itemStyle={{ color: "#ffffff" }}
            />
          </RePieChart>
        </ResponsiveContainer>
      </div>
      {/* Legend */}
      <div className="mt-3 overflow-y-auto max-h-[120px] pr-1 text-sm text-white space-y-1">
        {pieData
          .sort((a, b) => b.value - a.value)
          .map((entry, i) => {
            const percent = ((entry.value / total) * 100).toFixed(1);
            return (
              <div key={i} className="flex items-center gap-2">
                <span
                  className="inline-block w-3 h-3 rounded-full"
                  style={{ backgroundColor: colors[i % colors.length] }}
                />
                <span className="truncate">{entry.label}</span>
                <span className="ml-auto">{percent}%</span>
              </div>
            );
          })}
      </div>
    </ChartCard>
  );
}
