import axios from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000",
  timeout: 300_000,
});

// Get stored token
export const getAuthToken = () => {
  return localStorage.getItem("token");
};

// Establishing Token Headers in Axios
export const setAuthToken = (token: string | null) => {
  if (token) {
    api.defaults.headers.common["Authorization"] = `Bearer ${token}`;
  } else {
    delete api.defaults.headers.common["Authorization"];
  }
};

// Initialize with stored Token (when page reloads)
setAuthToken(getAuthToken());
