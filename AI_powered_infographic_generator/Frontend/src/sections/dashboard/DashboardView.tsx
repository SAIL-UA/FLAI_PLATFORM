import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import Sidebar from "../../components/static/sidebar";
import UserProfile from "../../components/userProfile";

export function DashboardView() {
  // State to manage sidebar visibility
  const [isOpen, setIsOpen] = useState<boolean>(() => {
    return localStorage.getItem("sidebarOpen") === "true";
  });

  const navigate = useNavigate();

  // Redirect if no token is found
  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      navigate("/login");
    }
  }, [navigate]);

  // Logout function
  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="flex h-screen justify-center">
      <Sidebar
        handleLogout={handleLogout}
        isOpen={isOpen}
        setIsOpen={setIsOpen}
      />

      {/* Main content area */}
      <div
        className={`transition-all duration-300 p-6 flex-grow flex flex-col items-start ${
          isOpen ? "md:ml-64" : "md:ml-16"
        }`}
      >
        <div className="w-full flex justify-center">
          <div className="bg-white p-8 w-full max-w-4xl">
            <h1 className="text-3xl font-bold mb-1">Dashboard</h1>
            <p className="text-gray-600 mb-6">Welcome to your dashboard.</p>

            <UserProfile />
          </div>
        </div>
      </div>
    </div>
  );
}
