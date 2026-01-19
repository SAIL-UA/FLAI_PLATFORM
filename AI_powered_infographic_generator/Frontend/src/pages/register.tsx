import { useState } from "react";
import { useForm } from "react-hook-form";
import { Eye, EyeOff } from "lucide-react";
import { api } from "../utils/api";

const Register = () => {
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

      console.log("Registro exitoso:", response.data);

      setTimeout(() => {
        window.location.href = "/login";
      }, 2000);
    } catch (error: any) {
      console.error(
        "Error en el registro:",
        error.response?.data || error.message
      );

      if (error.response?.data?.detail === "Username or Email already exists") {
        setErrorMessage("Email already registered. Please log in.");
      } else {
        setErrorMessage(error.response?.data?.detail || "Registration failed.");
      }

      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center justify-center p-6">
      {/* Header (logo and title) */}
      <div className="bg-white shadow-md py-6 px-8 flex items-center gap-4 rounded-xl w-full max-w-md">
        <img
          src="/logo-blue.svg"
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

      {/* Loading Screen */}
      {isLoading && (
        <div className="fixed inset-0 bg-gray-900 bg-opacity-50 flex justify-center items-center z-50">
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <p className="text-black text-lg font-bold animate-pulse">
              Processing Registration...
            </p>
          </div>
        </div>
      )}

      {/* Register Form */}
      <div
        className={`bg-white mt-8 p-8 md:p-10 rounded-xl shadow-lg w-full max-w-md ${
          isLoading ? "opacity-50 pointer-events-none" : ""
        }`}
      >
        <h2 className="text-2xl font-bold text-gray-800 text-center mb-6">
          Register
        </h2>

        {errorMessage && (
          <p className="text-red-500 text-center mb-4">{errorMessage}</p>
        )}

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          {/* Name Field */}
          <div>
            <label className="block text-base text-black font-medium">
              Nickname
            </label>
            <input
              type="text"
              className="w-full p-4 border rounded mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 text-lg"
              {...register("name", { required: "Name is required" })}
              disabled={isLoading}
            />
            <div className="h-5">
              {errors.name?.message && (
                <p className="text-red-500 text-sm">
                  {String(errors.name.message)}
                </p>
              )}
            </div>
          </div>

          {/* Email Field */}
          <div>
            <label className="block text-base text-black font-medium">
              Email
            </label>
            <input
              type="email"
              className="w-full p-4 border rounded mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 text-lg"
              {...register("email", {
                required: "Email is required",
                pattern: {
                  value: /^\S+@\S+\.\S+$/,
                  message: "Invalid email format",
                },
              })}
              disabled={isLoading}
            />
            <div className="h-5">
              {errors.email?.message && (
                <p className="text-red-500 text-sm">
                  {String(errors.email.message)}
                </p>
              )}
            </div>
          </div>

          {/* Password Field */}
          <div>
            <label className="block text-base text-black font-medium">
              Password
            </label>
            <div className="relative flex items-center">
              <input
                type={showPassword ? "text" : "password"}
                className="w-full p-4 border rounded mt-1 focus:outline-none focus:ring-2 focus:ring-blue-500 text-lg pr-12"
                {...register("password", {
                  required: "Password is required",
                  minLength: {
                    value: 6,
                    message: "Password must be at least 6 characters long",
                  },
                  pattern: {
                    value: /^[A-Za-z0-9!@#%^&*]{6,30}$/,
                    message:
                      "Only letters, numbers, and !@#%^&* allowed (no spaces, ':' or '-')",
                  },
                })}
                disabled={isLoading}
              />
              <span
                className="absolute right-4 top-1/2 transform -translate-y-1/2 cursor-pointer text-gray-500 hover:text-black"
                onClick={togglePasswordVisibility}
              >
                {showPassword ? <Eye size={25} /> : <EyeOff size={25} />}
              </span>
            </div>
            <div className="h-5">
              {errors.password?.message && (
                <p className="text-red-500 text-sm">
                  {String(errors.password.message)}
                </p>
              )}
            </div>
          </div>

          {/* Register Button */}
          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-3 text-lg rounded-lg hover:bg-blue-700 transition font-semibold"
            disabled={isLoading}
          >
            Register
          </button>
        </form>

        <p className="text-center text-sm text-gray-700 mt-6">
          Already have an account?{" "}
          <a
            href="/login"
            className="text-blue-600 hover:underline font-medium"
          >
            Login
          </a>
        </p>
      </div>
    </div>
  );
};

export default Register;
