import React from "react";
import { useNavigate, useLocation } from "react-router-dom";
import { assetUrl } from "../../utils/assets";
import {
  BookOpen,
  LogOut,
  Menu,
  DiamondPlus,
  Layout,
} from "lucide-react";

const Sidebar: React.FC<{
  handleLogout: () => void;
  isOpen: boolean;
  setIsOpen: React.Dispatch<React.SetStateAction<boolean>>;
}> = ({ handleLogout, isOpen, setIsOpen }) => {
  const navigate = useNavigate();
  const location = useLocation();

  const toggleSidebar = () => {
    const newState = !isOpen;
    setIsOpen(newState);
    localStorage.setItem("sidebarOpen", String(newState));
  };

  const navItems = [
    { icon: BookOpen, label: "Guide", route: "/dashboard" },
    { icon: DiamondPlus, label: "Infographic Generator", route: "/infographicsgenerator" },
    { icon: Layout, label: "Template Editor", route: "/template-editor" },
  ];

  return (
    <>
      {!isOpen && (
        <button
          onClick={toggleSidebar}
          className="fixed top-4 left-4 z-50 bg-slate-800 text-white p-2.5 rounded-xl shadow-lg md:hidden hover:bg-slate-700 transition-colors"
          aria-label="Open menu"
        >
          <Menu size={22} />
        </button>
      )}

      <div
        className={`fixed inset-0 bg-black/40 z-30 md:hidden transition-opacity duration-300 ${
          isOpen ? "opacity-100 pointer-events-auto" : "opacity-0 pointer-events-none"
        }`}
        onClick={() => setIsOpen(false)}
        aria-hidden
      />

      <aside
        className={`
          h-screen flex flex-col z-40 fixed top-0 left-0
          bg-slate-900 text-white
          border-r border-slate-700/50
          shadow-xl
          transition-all duration-300 ease-out
          ${isOpen ? "translate-x-0" : "-translate-x-full"} 
          md:translate-x-0 
          ${isOpen ? "md:w-56" : "md:w-16"}
          w-72
          md:rounded-r-2xl
        `}
      >
        <div className="p-3 flex justify-center border-b border-slate-700/50">
          <button
            onClick={toggleSidebar}
            className="p-2 rounded-lg text-slate-300 hover:text-white hover:bg-slate-700/50 transition-colors"
            aria-label={isOpen ? "Collapse menu" : "Expand menu"}
          >
            <Menu size={24} />
          </button>
        </div>

        <div className="my-4 flex justify-center">
          <img
            src={assetUrl("logo-white.svg")}
            alt="FLAI"
            className={`transition-all duration-300 ${isOpen ? "w-20" : "w-9"}`}
          />
        </div>

        <nav className="flex-1 px-2 space-y-1">
          {navItems.map(({ icon: Icon, label, route }) => {
            const isActive = location.pathname === route;
            return (
              <button
                key={route}
                onClick={() => {
                  navigate(route);
                  if (window.innerWidth < 768) setIsOpen(false);
                }}
                className={`
                  w-full flex items-center gap-3 rounded-xl px-3 py-2.5 text-left transition-all duration-200
                  ${isOpen ? "justify-start" : "justify-center px-0"}
                  ${isActive
                    ? "bg-blue-600 text-white shadow-lg shadow-blue-500/25"
                    : "text-slate-300 hover:text-white hover:bg-slate-700/60"
                  }
                `}
              >
                <Icon size={22} className="shrink-0" />
                {isOpen && <span className="font-medium text-sm truncate">{label}</span>}
              </button>
            );
          })}
        </nav>

        <div className="p-2 border-t border-slate-700/50">
          <button
            onClick={handleLogout}
            className="w-full flex items-center gap-3 rounded-xl px-3 py-2.5 text-slate-300 hover:text-white hover:bg-red-500/20 transition-colors"
            style={isOpen ? {} : { justifyContent: "center", paddingLeft: 0, paddingRight: 0 }}
          >
            <LogOut size={22} className="shrink-0" />
            {isOpen && <span className="font-medium text-sm">Logout</span>}
          </button>
        </div>
      </aside>
    </>
  );
};

export default Sidebar;
