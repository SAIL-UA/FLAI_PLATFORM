import React from "react";
import BarChart from "./BarChartProps";
import PieChart from "./PieChart";
import { motion } from "framer-motion";

type ChartToggleProps = {
  activeChart: "bar" | "pie";
  setActiveChart: (chart: "bar" | "pie") => void;
  countyName: string;
  chartData: { label: string; value: number }[];
};

export const ChartToggle: React.FC<ChartToggleProps> = ({
  activeChart,
  setActiveChart,
  countyName,
  chartData,
}) => {
  return (
    <div className="mt-6 w-full max-w-5xl">
      {/* Toggle buttons */}
      <div className="flex gap-3 mb-6">
        <button
          onClick={() => setActiveChart("bar")}
          className={`px-4 py-1.5 rounded-md text-sm font-medium transition ${
            activeChart === "bar"
              ? "bg-blue-600 text-white"
              : "bg-gray-800 text-gray-200 hover:bg-gray-700"
          }`}
        >
          Bar Chart
        </button>
        <button
          onClick={() => setActiveChart("pie")}
          className={`px-4 py-1.5 rounded-md text-sm font-medium transition ${
            activeChart === "pie"
              ? "bg-blue-600 text-white"
              : "bg-gray-800 text-gray-200 hover:bg-gray-700"
          }`}
        >
          Pie Chart
        </button>
      </div>

      {/* Chart container */}
      <motion.div
        key={activeChart}
        initial={{ opacity: 0, y: 15 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3, ease: "easeOut" }}
      >
        {activeChart === "bar" ? (
          <BarChart
            title={`Land Cover in ${countyName} — mi² (2023)`}
            data={chartData}
            maxBarCount={15}
          />
        ) : (
          <PieChart
            title={`Land Cover Distribution in ${countyName}`}
            data={chartData}
          />
        )}
      </motion.div>
    </div>
  );
};
