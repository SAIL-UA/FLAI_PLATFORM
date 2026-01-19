import React from "react";

interface TextInputProps {
  label: string;
  value: string;
  placeholder: string;
  onChange: (value: string) => void;
}

const TextInput: React.FC<TextInputProps> = ({
  label,
  value,
  placeholder,
  onChange,
}) => {
  return (
    <div className="w-full bg-white p-3 rounded-lg shadow-md">
      <label className="block text-gray-700 font-semibold">{label}</label>
      <textarea
        className="w-full p-2 border rounded-md resize-none h-10 overflow-hidden focus:outline-none focus:ring-2 focus:ring-blue-400"
        placeholder={placeholder}
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
    </div>
  );
};

export default TextInput;
