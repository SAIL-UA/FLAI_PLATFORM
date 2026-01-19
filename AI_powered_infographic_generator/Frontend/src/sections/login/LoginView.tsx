import { useForm } from "react-hook-form";
import { useAuth } from "../../hooks/UseAuth";
import InputField from "../../components/InputField";
import PasswordField from "../../components/PasswordField";

type LoginFormInputs = {
  email: string;
  password: string;
};

export function LoginView() {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<LoginFormInputs>();

  const { login, errorMessage, showPassword, togglePasswordVisibility } =
    useAuth();

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center justify-center p-6">
      {/* Header */}
      <div className="bg-white shadow-md py-6 px-8 flex items-center gap-4 rounded-xl w-full max-w-md">
        <img
          src="logo-blue.svg"
          alt="Logo"
          className="w-12 h-12 md:w-14 md:h-14 rounded-md object-contain"
        />
        <div className="flex flex-col">
          <h1 className="text-2xl font-bold text-gray-800 leading-tight">
            Flood & AI for Impact
          </h1>
          <p className="text-gray-500 text-sm">Flood Project</p>
        </div>
      </div>

      {/* Login card */}
      <div className="bg-white mt-8 p-8 md:p-10 rounded-xl shadow-lg w-full max-w-md">
        <h2 className="text-2xl font-bold text-gray-800 text-center mb-6">
          Login
        </h2>

        {errorMessage && (
          <p className="text-red-500 text-center mb-4">{errorMessage}</p>
        )}

        <form onSubmit={handleSubmit(login)} className="space-y-6">
          <InputField
            label="Email"
            type="email"
            error={errors.email?.message as string}
            {...register("email", {
              required: "Email is required",
              pattern: {
                value: /^\S+@\S+\.\S+$/,
                message: "Invalid email format",
              },
            })}
          />

          <PasswordField
            label="Contraseña"
            error={errors.password?.message}
            register={register}
            showPassword={showPassword}
            togglePasswordVisibility={togglePasswordVisibility}
          />

          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-3 text-lg rounded-lg hover:bg-blue-700 transition font-semibold"
          >
            Login
          </button>
        </form>

        <p className="text-center text-sm text-gray-700 mt-6">
          Don't have an account?{" "}
          <a
            href="/register"
            className="text-blue-600 hover:underline font-medium"
          >
            Register
          </a>
        </p>
      </div>
    </div>
  );
}
