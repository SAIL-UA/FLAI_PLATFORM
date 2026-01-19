import { useState } from "react";

const allStyles = {
  before: [
    {
      name: "Original",
      preview: "/images/infograph_templates/Infographic1.jpg",
    },
    {
      name: "Modern",
      preview: "/images/infograph_templates/Infographic2.jpg",
    },
  ],
  during: [
    {
      name: "Modern",
      preview: "/images/infograph_templates/Infographic2.jpg",
    },
    {
      name: "Futuristic",
      preview: "/images/modern-preview.jpg",
    },
  ],
  after: [
    {
      name: "Bohemian",
      preview: "/images/testInfographic-preview.jpg",
    },
    {
      name: "Gothic",
      preview: "/images/abstract-preview.jpeg",
    },
  ],
};

interface StyleSelectorProps {
  floodStatus: "before" | "during" | "after";
  onSelectStyle: (templateName: string) => void;
}

export default function StyleSelector({
  floodStatus,
  onSelectStyle,
}: StyleSelectorProps) {
  const [selectedStyle, setSelectedStyle] = useState<string | null>(null);
  const styles = allStyles[floodStatus] || [];

  return (
    <div className="p-0 min-h-[260px] flex flex-col">
      <h2 className="text-xl text-center font-semibold mb-1">
        Select Your Style
      </h2>

      <div className="w-full h-[0.9px] bg-gray-300 mb-4"></div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 flex-grow">
        {styles.map((style) => (
          <div
            key={style.name}
            className={`p-2 rounded-lg cursor-pointer transition flex flex-col items-center ${
              selectedStyle === style.name
                ? "bg-blue-500 text-white"
                : "bg-white hover:bg-gray-200"
            }`}
            onClick={() => {
              console.log("Selected Template Name:", style.name);
              setSelectedStyle(style.name);
              onSelectStyle(style.name);
            }}
          >
            <div className="w-full max-w-[300px] sm:max-w-[380px] h-auto aspect-[3/2] overflow-hidden rounded-md flex items-center justify-center bg-white">
              <img
                src={style.preview}
                alt={style.name}
                className="w-full h-auto max-h-full object-contain"
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
