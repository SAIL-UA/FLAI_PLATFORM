import React from "react";

interface InfoSectionProps {
  title: string;
  placeholder: string;
  value: string;
  example: string;
  onChange: (event: React.ChangeEvent<HTMLTextAreaElement>) => void;
}

const InfoSection: React.FC<InfoSectionProps> = ({
  title,
  placeholder,
  value,
  example,
  onChange,
}) => {
  return (
    <div className="flex flex-col p-4 rounded-lg shadow-md bg-white h-[280px] w-full max-w-[420px]">
      {/* Tittle */}
      <div className="border-b pb-1 mb-2">
        <h3 className="text-lg font-semibold text-gray-800 text-center">
          {title}
        </h3>
      </div>

      {/* Question */}
      <label className="text-sm text-gray-600 mb-3 break-words leading-snug">
        {placeholder}
      </label>

      {/* TextArea */}
      <textarea
        className="p-2 border rounded-md focus:ring-2 focus:ring-blue-500 resize-none h-full overflow-y-auto"
        value={value}
        onChange={onChange}
        placeholder={example}
      />
    </div>
  );
};

export default InfoSection;
