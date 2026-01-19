import React, { forwardRef } from "react";

interface InputFieldProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label: string;
  error?: string;
}

const InputField = forwardRef<HTMLInputElement, InputFieldProps>(
  ({ label, error, ...props }, ref) => {
    return (
      <div>
        <label className="block text-1xl text-black font-medium">{label}</label>
        <input
          ref={ref}
          {...props}
          className="w-full p-4 border rounded mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 text-lg"
        />
        {error && <p className="text-red-500 text-sm">{error}</p>}
      </div>
    );
  }
);

InputField.displayName = "InputField";

export default InputField;
