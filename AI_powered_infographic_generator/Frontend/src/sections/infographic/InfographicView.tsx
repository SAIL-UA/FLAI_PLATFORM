import { useState } from "react";
import Sidebar from "../../components/static/sidebar";
import FloodStatusContent from "../../components/FloodStatusManager/FloodStatusContent";
import LoadingSpinner from "../../components/LoadingSpinner";
import InfographicModal from "../../components/InfographicModal/InfographicModal";
import { useInfographicLogic } from "../../hooks/useInfographicLogic";

export const InfographicView = () => {
  const [floodStatus, setFloodStatus] = useState<"before" | "during" | "after">(
    "before"
  );
  const [currentStep, setCurrentStep] = useState(0);
  const [resetStepTrigger, setResetStepTrigger] = useState(false);
  const {
    isOpen,
    setIsOpen,
    loading,
    showModal,
    setShowModal,
    setLoading,
    canvasRef,
    formData,
    errors,
    handleLogout,
    updateFormData,
    handleGenerate,
    handleTemplateSelection,
    downloadInfographic,
    selectedTemplate,
  } = useInfographicLogic();

  const resetToStepZero = () => {
    setCurrentStep(0);
    setResetStepTrigger((prev) => !prev);

    updateFormData("title", "");
    updateFormData("location", "");
    updateFormData("language", "");
    updateFormData("floodDates", "");
    updateFormData("targetAudience", "");
    updateFormData("socioEconomicInfo", "");
    updateFormData("warning", "");
    updateFormData("actionCall", "");
  };

  return (
    <div className="flex min-h-screen justify-center">
      {loading && <LoadingSpinner />}

      <InfographicModal
        showModal={showModal}
        setShowModal={setShowModal}
        setLoading={setLoading}
        downloadInfographic={downloadInfographic}
        canvasRef={canvasRef}
        resetStep={resetToStepZero}
      />

      <Sidebar
        handleLogout={handleLogout}
        isOpen={isOpen}
        setIsOpen={setIsOpen}
      />

      <div
        className={`transition-all duration-300 p-6 flex-grow flex flex-col items-start ${isOpen ? "md:ml-56" : "md:ml-16"
          }`}
      >
        <div className="w-full flex justify-center">
          <div className="bg-white p-8 w-full max-w-4xl">
            <div className="flex justify-between items-center mb-6">
              <div>
                <h1 className="text-3xl font-bold mb-1">Infographic Lab</h1>
                <p className="text-gray-600">
                  Lead, inform, protect—your community depends on you!
                </p>
              </div>
              <button
                onClick={() => {
                  updateFormData("title", "Flood Emergency Preparation");
                  updateFormData("location", "Tuscaloosa, Alabama");
                  updateFormData("language", "English");
                  updateFormData("floodDates", "2/20/26");
                  updateFormData("targetAudience", "Residents in flood-prone and low-lying areas, including families, renters, and people living near rivers or poor drainage zones.");
                  updateFormData("socioEconomicInfo", "Elderly residents, people without transportation, low-income households, and individuals with disabilities may need additional evacuation and emergency support.");
                  updateFormData("warning", "Prepare an emergency kit, identify evacuation routes, safeguard important documents, and stay informed through official weather and emergency alerts.");
                  updateFormData("actionCall", "Secure outdoor belongings, elevate valuables, clear drainage areas around homes, and monitor local flood warnings and evacuation instructions.");
                }}
                className="bg-indigo-50 text-indigo-600 px-4 py-2 rounded-lg text-sm font-semibold hover:bg-indigo-100 transition shadow-sm border border-indigo-200"
              >
                Autofill Defaults
              </button>
            </div>

            <FloodStatusContent
              floodStatus={floodStatus}
              setFloodStatus={setFloodStatus}
              selectedStyle={selectedTemplate}
              onSelectStyle={handleTemplateSelection}
              values={formData}
              setters={{
                setTitle: (value) => updateFormData("title", value),
                setLocation: (value) => updateFormData("location", value),
                setLanguage: (value) => updateFormData("language", value),
                setFloodDates: (value) => updateFormData("floodDates", value),
                setTargetAudience: (value) =>
                  updateFormData("targetAudience", value),
                setSocioEconomicInfo: (value) =>
                  updateFormData("socioEconomicInfo", value),
                setWarning: (value) => updateFormData("warning", value),
                setActionCall: (value) => updateFormData("actionCall", value),
              }}
              errors={errors}
              onStepChange={setCurrentStep}
              resetTrigger={resetStepTrigger}
            />

            {currentStep === 2 && (
              <div className="flex justify-center mt-10">
                <button
                  onClick={handleGenerate}
                  className="bg-blue-600 text-white px-10 py-3 rounded-2xl text-lg font-semibold shadow-md hover:bg-blue-700 transition transform hover:scale-105 active:scale-95 w-64"
                >
                  Generate
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
