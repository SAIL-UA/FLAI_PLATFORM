import { Link } from "react-router-dom";
import { useForm } from "react-hook-form";
import { useAuth } from "../../hooks/UseAuth";
import InputField from "../../components/InputField";
import PasswordField from "../../components/PasswordField";

const LOGO_SRC = `${import.meta.env.BASE_URL}logo-blue.svg`;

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
    <div className="min-h-screen flex flex-col items-center justify-center p-4 sm:p-6 relative overflow-hidden">
      {/* Gradient background with subtle pattern */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-800 via-blue-900 to-cyan-900" />
      <div
        className="absolute inset-0 opacity-[0.03]"
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='1'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
        }}
      />

      {/* Single card: branding + form */}
      <div className="relative w-full max-w-md">
        <div className="bg-white/95 backdrop-blur-xl rounded-2xl shadow-2xl border border-white/20 overflow-hidden">
          {/* Top brand strip */}
          <div className="bg-gradient-to-r from-blue-600 to-cyan-500 px-8 py-6 flex items-center gap-4">
            <img
              src={LOGO_SRC}
              alt="FLAI Logo"
              className="w-14 h-14 rounded-xl object-contain bg-white/90 p-1.5 shadow-inner"
            />
            <div className="flex flex-col">
              <h1 className="text-xl font-bold text-white leading-tight drop-shadow-sm">
                Flood & AI for Impact
              </h1>
              <p className="text-blue-100 text-sm">Flood Project</p>
            </div>
          </div>

          {/* Form area */}
          <div className="p-8 md:p-10">
            <h2 className="text-2xl font-bold text-slate-800 text-center mb-2">
              Welcome back
            </h2>
            <p className="text-slate-500 text-center text-sm mb-6">
              Sign in to your account
            </p>

            {errorMessage && (
              <div className="mb-4 p-3 rounded-lg bg-red-50 border border-red-200">
                <p className="text-red-600 text-sm text-center">{errorMessage}</p>
              </div>
            )}

            <form onSubmit={handleSubmit(login)} className="space-y-5">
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
                label="Password"
                error={errors.password?.message}
                register={register}
                showPassword={showPassword}
                togglePasswordVisibility={togglePasswordVisibility}
              />

              <button
                type="submit"
                className="w-full bg-gradient-to-r from-blue-600 to-blue-700 text-white py-3.5 text-lg rounded-xl font-semibold shadow-lg shadow-blue-500/30 hover:from-blue-700 hover:to-blue-800 hover:shadow-blue-500/40 transition-all duration-200"
              >
                Sign in
              </button>
            </form>

            <p className="text-center text-sm text-slate-600 mt-6">
              Don't have an account?{" "}
              <Link
                to="/register"
                className="text-blue-600 hover:text-blue-700 font-semibold underline underline-offset-2"
              >
                Register
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
