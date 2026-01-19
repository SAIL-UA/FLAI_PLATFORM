import {
  BarChart as ReBarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  Cell,
} from "recharts";
import { ChartCard } from "../static/ChartCard";
type BarChartProps = {
  title?: string;
  data: { label: string; value: number }[];
  barColor?: string;
  maxBarCount?: number;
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
];

export default function BarChart({
  title,
  data,
  barColor,
  maxBarCount,
}: BarChartProps) {
  const chartData = data
    .filter((d) => d.value > 0)
    .sort((a, b) => b.value - a.value)
    .slice(0, maxBarCount ?? data.length);

  return (
    <ChartCard title={title}>
      <ResponsiveContainer width="100%" height={chartData.length * 40}>
        <ReBarChart layout="vertical" data={chartData}>
          <XAxis type="number" stroke="#ffffff" />
          <YAxis
            type="category"
            dataKey="label"
            width={200}
            stroke="#ffffff"
            tick={{ fontSize: 12 }}
          />
          <Tooltip
            contentStyle={{ backgroundColor: "#1f2937", border: "none" }}
            labelStyle={{ color: "#ffffff" }}
            itemStyle={{ color: "#ffffff" }}
          />
          <Bar dataKey="value">
            {chartData.map((_, i) => (
              <Cell key={i} fill={barColor || COLORS[i % COLORS.length]} />
            ))}
          </Bar>
        </ReBarChart>
      </ResponsiveContainer>
    </ChartCard>
  );
}
