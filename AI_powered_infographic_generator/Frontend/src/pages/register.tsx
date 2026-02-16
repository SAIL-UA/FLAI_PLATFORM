import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useForm } from "react-hook-form";
import { Eye, EyeOff } from "lucide-react";
import { api } from "../utils/api";

const LOGO_SRC = `${import.meta.env.BASE_URL}logo-blue.svg`;

const Register = () => {
  const navigate = useNavigate();
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm();
  const [showPassword, setShowPassword] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  const togglePasswordVisibility = () => {
    setShowPassword((prev) => !prev);
  };

  const onSubmit = async (data: any) => {
    setErrorMessage("");
    setIsLoading(true);

    try {
      const response = await api.post("/auth/register", {
        username: data.name,
        email: data.email,
        password: data.password,
      });

      console.log("Registration successful:", response.data);

      setTimeout(() => {
        navigate("/login");
      }, 2000);
    } catch (error: any) {
      console.error(
        "Registration error:",
        error.response?.data ?? error.message
      );

      const detail = error.response?.data?.detail;
      if (detail === "Username or Email already exists") {
        setErrorMessage("Email already registered. Please log in.");
      } else if (typeof detail === "string") {
        setErrorMessage(detail);
      } else if (Array.isArray(detail)) {
        // FastAPI validation errors: [{ loc, msg }, ...]
        const messages = detail.map((e: { msg?: string }) => e.msg || "").filter(Boolean);
        setErrorMessage(messages.length ? messages.join(". ") : "Invalid input. Check your fields.");
      } else if (error.response?.status === 500) {
        setErrorMessage("Server error. The database may not be ready yet. Try again in a moment.");
      } else if (!error.response) {
        setErrorMessage("Cannot reach the server. Is the platform running? Check that the API is at " + (import.meta.env.VITE_API_URL || "default URL"));
      } else {
        setErrorMessage(detail?.toString() || "Registration failed. Try again.");
      }

      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center p-4 sm:p-6 relative overflow-hidden">
      {/* Same gradient background as login */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-800 via-blue-900 to-cyan-900" />
      <div
        className="absolute inset-0 opacity-[0.03]"
        style={{
          backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='1'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
        }}
      />

      <div className="relative w-full max-w-md">
        <div className="bg-white/95 backdrop-blur-xl rounded-2xl shadow-2xl border border-white/20 overflow-hidden">
          {/* Top brand strip - same as login, using logo-blue.svg */}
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

          {/* Loading overlay */}
          {isLoading && (
            <div className="absolute inset-0 bg-white/80 backdrop-blur-sm flex justify-center items-center z-10 rounded-2xl">
              <div className="bg-white p-6 rounded-xl shadow-xl border border-slate-200">
                <p className="text-slate-800 font-semibold animate-pulse">
                  Processing registration...
                </p>
              </div>
            </div>
          )}

          <div
            className={`p-8 md:p-10 ${isLoading ? "opacity-60 pointer-events-none" : ""}`}
          >
            <h2 className="text-2xl font-bold text-slate-800 text-center mb-2">
              Create an account
            </h2>
            <p className="text-slate-500 text-center text-sm mb-6">
              Join to create and share flood infographics
            </p>

            {errorMessage && (
              <div className="mb-4 p-3 rounded-lg bg-red-50 border border-red-200">
                <p className="text-red-600 text-sm text-center">{errorMessage}</p>
              </div>
            )}

            <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">
                  Nickname
                </label>
                <input
                  type="text"
                  className="w-full p-3.5 border border-slate-200 rounded-xl bg-slate-50/50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-slate-800 placeholder-slate-400 transition"
                  placeholder="Your display name"
                  {...register("name", { required: "Name is required" })}
                  disabled={isLoading}
                />
                {errors.name?.message && (
                  <p className="text-red-500 text-sm mt-1">
                    {String(errors.name.message)}
                  </p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">
                  Email
                </label>
                <input
                  type="email"
                  className="w-full p-3.5 border border-slate-200 rounded-xl bg-slate-50/50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-slate-800 placeholder-slate-400 transition"
                  placeholder="you@example.com"
                  {...register("email", {
                    required: "Email is required",
                    pattern: {
                      value: /^\S+@\S+\.\S+$/,
                      message: "Invalid email format",
                    },
                  })}
                  disabled={isLoading}
                />
                {errors.email?.message && (
                  <p className="text-red-500 text-sm mt-1">
                    {String(errors.email.message)}
                  </p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">
                  Password
                </label>
                <div className="relative">
                  <input
                    type={showPassword ? "text" : "password"}
                    className="w-full p-3.5 border border-slate-200 rounded-xl bg-slate-50/50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-slate-800 placeholder-slate-400 pr-12 transition"
                    placeholder="At least 6 characters"
                    {...register("password", {
                      required: "Password is required",
                      minLength: {
                        value: 6,
                        message: "Password must be at least 6 characters long",
                      },
                      pattern: {
                        value: /^[A-Za-z0-9!@#%^&*]{6,30}$/,
                        message:
                          "Only letters, numbers, and !@#%^&* allowed (no spaces)",
                      },
                    })}
                    disabled={isLoading}
                  />
                  <span
                    className="absolute right-3 top-1/2 -translate-y-1/2 cursor-pointer text-slate-400 hover:text-slate-600"
                    onClick={togglePasswordVisibility}
                  >
                    {showPassword ? <EyeOff size={22} /> : <Eye size={22} />}
                  </span>
                </div>
                {errors.password?.message && (
                  <p className="text-red-500 text-sm mt-1">
                    {String(errors.password.message)}
                  </p>
                )}
              </div>

              <button
                type="submit"
                className="w-full bg-gradient-to-r from-blue-600 to-blue-700 text-white py-3.5 text-lg rounded-xl font-semibold shadow-lg shadow-blue-500/30 hover:from-blue-700 hover:to-blue-800 hover:shadow-blue-500/40 transition-all duration-200 disabled:opacity-70"
                disabled={isLoading}
              >
                Create account
              </button>
            </form>

            <p className="text-center text-sm text-slate-600 mt-6">
              Already have an account?{" "}
              <Link
                to="/login"
                className="text-blue-600 hover:text-blue-700 font-semibold underline underline-offset-2"
              >
                Sign in
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Register;
