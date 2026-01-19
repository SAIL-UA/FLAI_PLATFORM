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
      <label className="block text-1xl text-black font-medium">{label}</label>
      <div className="relative flex items-center">
        <input
          type={showPassword ? "text" : "password"}
          className="w-full p-4 border rounded mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 text-lg pr-12"
          {...register("password", {
            required: "La contraseña es obligatoria",
            pattern: {
              value: /^[A-Za-z0-9!@#%^&*]{6,30}$/,
              message:
                "Solo letras, números y !@#%^&*; entre 8 y 30 caracteres",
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
