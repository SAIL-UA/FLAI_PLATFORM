import React, { useState } from "react";

enum FloodStatus {
  Before = "before",
  During = "during",
  After = "after",
}

interface FloodStatusSelectorProps {
  onSelect: (status: FloodStatus) => void;
}

const FloodStatusSelector: React.FC<FloodStatusSelectorProps> = ({
  onSelect,
}) => {
  const [selectedStatus, setSelectedStatus] = useState<FloodStatus>(
    FloodStatus.Before
  );

  const handleSelect = (status: FloodStatus) => {
    setSelectedStatus(status);
    onSelect(status);
  };

  return (
    <div className="flex w-full bg-gray-100 shadow-md rounded-lg overflow-hidden">
      {Object.values(FloodStatus).map((status) => (
        <button
          key={status}
          onClick={() => handleSelect(status)}
          className={`flex-1 text-center py-2 text-lg font-semibold cursor-pointer transition-all 
            ${
              selectedStatus === status
                ? "bg-blue-600 text-white"
                : "bg-white text-gray-700"
            } 
            ${status === FloodStatus.Before ? "rounded-l-lg" : ""} 
            ${status === FloodStatus.After ? "rounded-r-lg" : ""}
          `}
        >
          {status.charAt(0).toUpperCase() + status.slice(1)}
        </button>
      ))}
    </div>
  );
};

export default FloodStatusSelector;
