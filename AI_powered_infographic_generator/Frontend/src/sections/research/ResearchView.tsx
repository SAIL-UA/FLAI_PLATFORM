import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import Sidebar from "../../components/static/sidebar";
import ResizableMap from "../../components/mapbox/ResizableMap";
import { Map } from "lucide-react";
import { DataTypeSelector } from "../../components/ResearchContent/DataTypeSelector";
import { ChartToggle } from "../../components/ResearchContent/ChartToggle";
import { HelpOverlay } from "../../components/static/HelpOverlay";

export function ResearchView() {
  const [isOpen, setIsOpen] = useState(() => {
    return localStorage.getItem("sidebarOpen") === "true";
  });

  const [countyName, setCountyName] = useState<string | null>(null);
  const [countyData, setCountyData] = useState<Record<string, any> | null>(
    null
  );
  const [isDesktop, setIsDesktop] = useState(window.innerWidth >= 768);
  const [showMap, setShowMap] = useState(false);
  const [selectedDataType, setSelectedDataType] = useState("landuse");
  const [activeChart, setActiveChart] = useState<"bar" | "pie">("bar");

  const navigate = useNavigate();

  useEffect(() => {
    const handleResize = () => setIsDesktop(window.innerWidth >= 768);
    window.addEventListener("resize", handleResize);
    return () => window.removeEventListener("resize", handleResize);
  }, []);

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      navigate("/login");
    }
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  const chartData = countyData
    ? Object.entries(countyData)
        .filter(([key]) => key !== "County Name")
        .map(([label, value]) => ({
          label: label.replace(" (mi², 2023)", ""),
          value: typeof value === "number" ? value : parseFloat(value),
        }))
        .filter((d) => !isNaN(d.value) && d.value > 0)
    : [];

  return (
    <div className="flex h-screen w-screen overflow-hidden transition-all duration-300">
      {/* Sidebar */}
      <Sidebar
        handleLogout={handleLogout}
        isOpen={isOpen}
        setIsOpen={setIsOpen}
      />

      {/* Mobile fullscreen map */}
      {!isDesktop && showMap ? (
        <div className="fixed inset-0 z-50 bg-white">
          <ResizableMap
            onSelect={(name, props) => {
              setCountyName(name);
              setCountyData(props);
            }}
          />
          <button
            onClick={() => setShowMap(false)}
            className="fixed top-4 right-4 z-50 bg-blue-600 text-white p-2 rounded-full shadow-lg"
            title="Cerrar mapa"
          >
            <Map size={24} />
          </button>
        </div>
      ) : (
        <div
          className={`flex h-full w-full overflow-hidden transition-all duration-300 ${
            isDesktop ? (isOpen ? "ml-64" : "ml-20") : ""
          }`}
        >
          {/* Charts & UI Section */}
          <div className="flex-1 min-w-0 flex flex-col overflow-y-auto overflow-x-hidden p-6 bg-[#0f172a] items-center">
            <div className="p-6 mb-6 w-full max-w-4xl">
              <h1 className="text-3xl font-bold mb-1 text-white">
                Research Dashboard
              </h1>
              <p className="text-gray-300 mb-4">
                Lead, inform, protect—your community depends on you!
              </p>

              <DataTypeSelector
                selected={selectedDataType}
                onChange={setSelectedDataType}
                options={["landuse", "population", "elevation"]}
              />

              {/* User guidance if no county is selected */}
              {!countyName && (
                <div className="mt-4 bg-blue-100 text-blue-900 p-4 rounded-lg shadow-md w-full text-sm">
                  <strong>Select a county on the map</strong> to display charts
                  related to the selected data type.
                </div>
              )}

              {/* Loading indicator if county selected but no chart data */}
              {countyName && chartData.length === 0 && (
                <div className="text-sm text-gray-400 mt-4">
                  Loading data <strong>{countyName}</strong>...
                </div>
              )}

              {/* Floating map toggle button (mobile only) */}
              {!isDesktop && (
                <button
                  onClick={() => setShowMap(true)}
                  className="fixed top-4 right-4 z-50 bg-blue-600 text-white p-2 rounded-full shadow-lg"
                  title="Ver mapa"
                >
                  <Map size={24} />
                </button>
              )}

              {/* Charts */}
              {countyName && chartData.length > 0 && (
                <ChartToggle
                  activeChart={activeChart}
                  setActiveChart={setActiveChart}
                  countyName={countyName}
                  chartData={chartData}
                />
              )}
            </div>
          </div>

          {/* Map */}
          {isDesktop && (
            <ResizableMap
              onSelect={(name, props) => {
                setCountyName(name);
                setCountyData(props);
              }}
            />
          )}
        </div>
      )}

      {/* Help button */}
      <HelpOverlay>
        <h2 className="text-xl font-semibold mb-4">How to Use the Dashboard</h2>
        <ul className="list-disc pl-5 space-y-2">
          <li>Select a county on the map to begin exploring data.</li>
          <li>
            Use the dropdown to choose the data type you want to visualize
            (e.g., land use, population, elevation).
          </li>
          <li>
            View interactive charts that update based on the selected county.
          </li>
          <li>
            On mobile devices, use the floating map button to toggle between map
            and charts.
          </li>
        </ul>
      </HelpOverlay>
    </div>
  );
}
