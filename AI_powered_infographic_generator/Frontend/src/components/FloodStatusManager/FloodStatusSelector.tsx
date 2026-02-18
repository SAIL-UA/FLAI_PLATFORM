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
      {Object.values(FloodStatus).map((status) => {
        const disabled = status !== FloodStatus.Before;
        return (
          <button
            key={status}
            onClick={() => !disabled && handleSelect(status)}
            disabled={disabled}
            className={`flex-1 text-center py-2 text-lg font-semibold transition-all 
              ${
                disabled
                  ? "bg-gray-100 text-gray-400 cursor-not-allowed"
                  : selectedStatus === status
                    ? "bg-blue-600 text-white cursor-pointer"
                    : "bg-white text-gray-700 cursor-pointer"
              } 
              ${status === FloodStatus.Before ? "rounded-l-lg" : ""} 
              ${status === FloodStatus.After ? "rounded-r-lg" : ""}
            `}
            title={disabled ? "Coming soon" : undefined}
          >
            {status.charAt(0).toUpperCase() + status.slice(1)}
          </button>
        );
      })}
    </div>
  );
};

export default FloodStatusSelector;
