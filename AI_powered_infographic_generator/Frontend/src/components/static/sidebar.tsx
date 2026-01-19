import React from "react";
import { useNavigate } from "react-router-dom";
import {
  Home,
  Settings,
  LogOut,
  Menu,
  DiamondPlus,
  FileText,
} from "lucide-react";

const Sidebar: React.FC<{
  handleLogout: () => void;
  isOpen: boolean;
  setIsOpen: React.Dispatch<React.SetStateAction<boolean>>;
}> = ({ handleLogout, isOpen, setIsOpen }) => {
  const navigate = useNavigate();

  const toggleSidebar = () => {
    const newState = !isOpen;
    setIsOpen(newState);
    localStorage.setItem("sidebarOpen", String(newState));
  };

  const navItems = [
    { icon: <Home size={24} />, label: "Dashboard", route: "/dashboard" },
    {
      icon: <DiamondPlus size={24} />,
      label: "Infographic Lab",
      route: "/infographicsgenerator",
    },
    {
      icon: <FileText size={24} />,
      label: "Researcher Tab",
      route: "/research",
    },
    { icon: <Settings size={24} />, label: "Settings", route: "/settings" },
  ];

  return (
    <>
      {/* Mobile floating button (only when sidebar is closed) */}
      {!isOpen && (
        <button
          onClick={toggleSidebar}
          className="fixed top-4 left-4 z-50 bg-blue-600 text-white p-2 rounded-full shadow-lg md:hidden"
        >
          <Menu size={24} />
        </button>
      )}

      {/* Mobile overlay */}
      <div
        className={`fixed inset-0 bg-black/50 z-30 md:hidden transition-opacity duration-300 ${
          isOpen
            ? "opacity-100 pointer-events-auto"
            : "opacity-0 pointer-events-none"
        }`}
        onClick={() => setIsOpen(false)}
      />

      {/* Sidebar container */}
      <div
        className={`
          h-screen bg-gray-800 text-white flex flex-col z-40 transition-transform duration-300
          fixed top-0 left-0
          ${isOpen ? "translate-x-0" : "-translate-x-full"} 
          md:translate-x-0 
          ${isOpen ? "md:w-64" : "md:w-20"}
          w-64
        `}
      >
        {/* Toggle button inside sidebar */}
        <div className="mt-4 flex justify-center">
          <button className="text-white" onClick={toggleSidebar}>
            <Menu size={28} />
          </button>
        </div>

        {/* Logo */}
        <div className="my-6 flex justify-center cursor-pointer" onClick={() => navigate("/")}>
          <img
            src="/logo-white.svg"
            alt="Logo"
            className={`transition-all duration-300 ${
              isOpen ? "w-24" : "w-10"
            }`}
          />
        </div>

        {/* Navigation */}
        <nav className="flex flex-col flex-grow">
          <ul className="flex flex-col space-y-2">
            {navItems.map(({ icon, label, route }) => (
              <li
                key={label}
                className={`flex items-center p-3 hover:bg-gray-700 cursor-pointer transition-all duration-300 ${
                  isOpen ? "justify-start space-x-4" : "justify-center"
                }`}
                onClick={() => {
                  navigate(route);
                  if (window.innerWidth < 768) setIsOpen(false);
                }}
              >
                {icon}
                {isOpen && (
                  <span className="font-semibold transition-opacity duration-300">
                    {label}
                  </span>
                )}
              </li>
            ))}
          </ul>
        </nav>

        {/* Logout */}
        <div
          className={`mt-auto p-3 hover:bg-red-600 cursor-pointer flex items-center transition-all duration-300 ${
            isOpen ? "justify-start space-x-4" : "justify-center"
          }`}
          onClick={handleLogout}
        >
          <LogOut size={24} />
          {isOpen && (
            <span className="font-semibold transition-opacity duration-300">
              Logout
            </span>
          )}
        </div>
      </div>
    </>
  );
};

export default Sidebar;
