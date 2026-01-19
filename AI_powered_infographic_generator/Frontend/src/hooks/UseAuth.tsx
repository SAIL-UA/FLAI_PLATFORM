import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { api, setAuthToken } from "../utils/api";

export function useAuth() {
  const [errorMessage, setErrorMessage] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const navigate = useNavigate();

  const togglePasswordVisibility = () => {
    setShowPassword((prev) => !prev);
  };

  const login = async (data: { email: string; password: string }) => {
    setErrorMessage("");

    try {
      const response = await api.post("/auth/login", {
        email: data.email,
        password: data.password,
      });

      const { access_token, user } = response.data;
      setAuthToken(access_token);
      localStorage.setItem("token", access_token);

      if (user && user.profile) {
        // Ensure full user profile is saved
        localStorage.setItem("userProfile", JSON.stringify(user));
      } else {
        console.warn("User profile data is missing from API response.");
      }

      navigate("/dashboard");
    } catch (error: any) {
      console.error("Login error:", error.response?.data || error.message);
      setErrorMessage(
        error.response?.data?.detail || "Invalid email or password"
      );
    }
  };

  return { login, errorMessage, showPassword, togglePasswordVisibility };
}
