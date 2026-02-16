import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import Sidebar from "../../components/static/sidebar";
import { DiamondPlus, ArrowRight } from "lucide-react";

export function DashboardView() {
  const [isOpen, setIsOpen] = useState<boolean>(() => {
    return localStorage.getItem("sidebarOpen") === "true";
  });

  const navigate = useNavigate();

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

  return (
    <div className="flex h-screen">
      <Sidebar
        handleLogout={handleLogout}
        isOpen={isOpen}
        setIsOpen={setIsOpen}
      />

      <main
        className={`flex-1 transition-all duration-300 overflow-y-auto ${
          isOpen ? "md:ml-56" : "md:ml-16"
        }`}
      >
        <div className="max-w-3xl mx-auto px-6 py-10">
          <h1 className="text-3xl font-bold text-slate-800 mb-2">
            How to use the Infographic Generator
          </h1>
          <p className="text-slate-600 mb-8">
            Create shareable flood-risk infographics in a few steps. Use this guide to get started.
          </p>

          <div className="space-y-6 mb-10">
            <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm">
              <div className="flex items-start gap-4">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-blue-100 text-blue-600">
                  <span className="text-lg font-bold">1</span>
                </span>
                <div>
                  <h2 className="font-semibold text-slate-800 mb-1">Open the Infographic Generator</h2>
                  <p className="text-slate-600 text-sm">
                    Click <strong>Infographic Generator</strong> in the sidebar (or the button below) to open the tool. You’ll see options for flood status and style.
                  </p>
                </div>
              </div>
            </section>

            <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm">
              <div className="flex items-start gap-4">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-blue-100 text-blue-600">
                  <span className="text-lg font-bold">2</span>
                </span>
                <div>
                  <h2 className="font-semibold text-slate-800 mb-1">Choose flood status and style</h2>
                  <p className="text-slate-600 text-sm">
                    Select whether the infographic is for <strong>Before</strong>, <strong>During</strong>, or <strong>After</strong> a flood. Then pick a visual style (e.g. Original, Modern). The generator will use templates suited to your choice.
                  </p>
                </div>
              </div>
            </section>

            <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm">
              <div className="flex items-start gap-4">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-blue-100 text-blue-600">
                  <span className="text-lg font-bold">3</span>
                </span>
                <div>
                  <h2 className="font-semibold text-slate-800 mb-1">Generate content (optional)</h2>
                  <p className="text-slate-600 text-sm">
                    You can use the AI-assisted option to generate warming text, call-to-action, date/duration, and story from your inputs. Or enter and edit the text fields manually.
                  </p>
                </div>
              </div>
            </section>

            <section className="bg-white rounded-xl border border-slate-200 p-6 shadow-sm">
              <div className="flex items-start gap-4">
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-blue-100 text-blue-600">
                  <span className="text-lg font-bold">4</span>
                </span>
                <div>
                  <h2 className="font-semibold text-slate-800 mb-1">Preview and download</h2>
                  <p className="text-slate-600 text-sm">
                    Preview the infographic on the canvas. When you’re happy with it, download the image to share (e.g. on social media or in reports).
                  </p>
                </div>
              </div>
            </section>
          </div>

          <button
            onClick={() => navigate("/infographicsgenerator")}
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-blue-600 px-6 py-3.5 text-white font-semibold shadow-lg shadow-blue-500/30 hover:bg-blue-700 transition"
          >
            <DiamondPlus size={22} />
            Open Infographic Generator
            <ArrowRight size={18} />
          </button>
        </div>
      </main>
    </div>
  );
}
