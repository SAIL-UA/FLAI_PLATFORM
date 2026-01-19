import React from "react";
import { motion } from "framer-motion";

interface ChartCardProps {
  children: React.ReactNode;
  title?: string;
}

export const ChartCard: React.FC<ChartCardProps> = ({ title, children }) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: "easeOut" }}
      className="bg-gray-900 rounded-xl shadow-md p-5 w-full"
    >
      {title && (
        <h2 className="text-base font-bold mb-3 text-white text-center">
          {title}
        </h2>
      )}
      {children}
    </motion.div>
  );
};
