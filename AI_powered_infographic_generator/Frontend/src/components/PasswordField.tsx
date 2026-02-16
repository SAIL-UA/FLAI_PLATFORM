import { Eye, EyeOff } from "lucide-react";

interface PasswordFieldProps {
  label: string;
  error?: string;
  register: any;
  showPassword: boolean;
  togglePasswordVisibility: () => void;
}

const PasswordField = ({
  label,
  error,
  register,
  showPassword,
  togglePasswordVisibility,
}: PasswordFieldProps) => {
  return (
    <div>
      <label className="block text-sm font-medium text-slate-700 mb-1">{label}</label>
      <div className="relative flex items-center">
        <input
          type={showPassword ? "text" : "password"}
          className="w-full p-3.5 border border-slate-200 rounded-xl bg-slate-50/50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-slate-800 placeholder-slate-400 pr-12 transition"
          {...register("password", {
            required: "Password is required",
            pattern: {
              value: /^[A-Za-z0-9!@#%^&*]{6,30}$/,
              message:
                "Only letters, numbers and !@#%^&*; 6 to 30 characters",
            },
          })}
        />
        <span
          className="absolute right-4 top-1/2 transform -translate-y-1/2 cursor-pointer text-gray-500 hover:text-black"
          onClick={togglePasswordVisibility}
        >
          {showPassword ? <EyeOff size={25} /> : <Eye size={25} />}
        </span>
      </div>
      {error && <p className="text-red-500 text-sm">{error}</p>}
    </div>
  );
};

export default PasswordField;
