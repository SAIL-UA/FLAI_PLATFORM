import React from "react";
import { motion } from "framer-motion";

interface DataTypeSelectorProps {
  selected: string;
  onChange: (value: string) => void;
  options: string[];
}

export const DataTypeSelector: React.FC<DataTypeSelectorProps> = ({
  selected,
  onChange,
  options,
}) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: "easeOut" }}
      className="bg-gray-800 border border-gray-700 rounded-lg p-5 shadow-sm w-full max-w-4xl"
    >
      <label className="block text-sm font-medium text-white mb-3">
        Select Data Type
      </label>
      <div className="flex flex-wrap gap-3">
        {options.map((type) => (
          <motion.button
            key={type}
            whileTap={{ scale: 0.95 }}
            whileHover={{ scale: 1.05 }}
            transition={{ type: "spring", stiffness: 300 }}
            onClick={() => onChange(type)}
            className={`px-5 py-2 rounded-full text-sm font-semibold border transition-all
              ${
                selected === type
                  ? "bg-blue-600 text-white border-blue-600 ring-2 ring-blue-300"
                  : "bg-gray-800 text-gray-200 border-gray-600 hover:bg-gray-700"
              }`}
          >
            {type[0].toUpperCase() + type.slice(1)}
          </motion.button>
        ))}
      </div>
    </motion.div>
  );
};
