import React, { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import FloodStatusSelector from "./FloodStatusSelector";
import StyleSelector from "../InfographicLayouts/StyleSelector";
import InfoSection from "../InfoSection";
import TextInput from "../TextInput";
import { FloodStatusContentProps } from "./types";
import { textConfig } from "./FloodStatusConfig";

const FloodStatusContent: React.FC<FloodStatusContentProps> = ({
  floodStatus,
  setFloodStatus,
  onSelectStyle,
  selectedStyle,
  values,
  setters,
  onStepChange,
  resetTrigger,
}) => {
  const [step, setStep] = useState(0);

  const {
    title,
    location,
    language,
    floodDates,
    targetAudience,
    socioEconomicInfo,
    warning,
    actionCall,
  } = values;

  const {
    setTitle,
    setLocation,
    setLanguage,
    setFloodDates,
    setTargetAudience,
    setSocioEconomicInfo,
    setWarning,
    setActionCall,
  } = setters;

  const config = textConfig[floodStatus];

  const nextStep = () => {
    if (step === 1 && !isStepValid()) {
      setAttemptedNext(true);
      return;
    }
    setAttemptedNext(false);
    setStep((s) => Math.min(s + 1, 2));
  };

  const prevStep = () => setStep((s) => Math.max(s - 1, 0));
  const [, setAttemptedNext] = useState(false);

  useEffect(() => {
    setStep(0);
  }, [resetTrigger]);

  useEffect(() => {
    onStepChange?.(step);
  }, [step]);

  const isStepValid = () => {
    if (step === 0) {
      return selectedStyle && selectedStyle.trim() !== "";
    }
    if (step === 1) {
      return (
        title.trim() && location.trim() && language.trim() && floodDates.trim()
      );
    }
    return true;
  };

  const stepContent = [
    // STEP 0: Flood Status + StyleSelector
    <motion.div
      key="step-0"
      initial={{ opacity: 0, x: -50 }}
      animate={{ opacity: 1, x: 0 }}
      exit={{ opacity: 0, x: 50 }}
      transition={{ duration: 0.4 }}
    >
      <h2 className="text-2xl font-bold mt-6">Flood Status</h2>
      <FloodStatusSelector onSelect={setFloodStatus} />

      <div className="mt-6 p-4 rounded-lg shadow-md bg-white">
        <StyleSelector
          floodStatus={floodStatus}
          onSelectStyle={onSelectStyle}
        />
      </div>
    </motion.div>,

    // STEP 1: Title, Location, Language, Dates
    <motion.div
      key="step-1"
      initial={{ opacity: 0, x: 50 }}
      animate={{ opacity: 1, x: 0 }}
      exit={{ opacity: 0, x: -50 }}
      transition={{ duration: 0.4 }}
    >
      <div className="bg-white rounded-lg shadow-lg p-4 mt-5">
        <h2 className="text-2xl text-center font-bold">Information Input</h2>
        <p className="text-sm text-center text-gray-500 mt-1">
          These details are required .
        </p>
      </div>

      <div className="flex flex-col md:flex-row w-full gap-4 mt-5">
        <TextInput
          label="Title"
          value={title}
          placeholder={config.titlePlaceholder}
          onChange={setTitle}
        />
        <TextInput
          label="Location"
          value={location}
          placeholder={config.locationPlaceholder}
          onChange={setLocation}
        />
      </div>

      <div className="flex flex-col md:flex-row w-full gap-4 mt-5">
        <TextInput
          label="Language for Audience"
          value={language}
          placeholder={config.languagePlaceholder}
          onChange={setLanguage}
        />
        <TextInput
          label="Flood Dates"
          value={floodDates}
          placeholder={config.floodDatesPlaceholder}
          onChange={setFloodDates}
        />
      </div>
    </motion.div>,

    // STEP 2: Context + Purpose InfoSections
    <motion.div
      key="step-2"
      initial={{ opacity: 0, y: 30 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -30 }}
      transition={{ duration: 0.4 }}
    >
      <div className="bg-white rounded-lg shadow-lg p-4 mt-5">
        <h2 className="text-2xl text-center font-bold">
          {config.contextTitle}
        </h2>
        <p className="text-sm text-center text-gray-500 mt-1">
          These details help enrich the infographic but are optional.
        </p>
      </div>

      <div className="flex flex-col md:flex-row w-full gap-4 mt-5">
        <InfoSection
          title="Target Audience"
          placeholder={config.audiencePlaceholder}
          value={targetAudience}
          example={config.audienceExample}
          onChange={(e) => setTargetAudience(e.target.value)}
        />
        <InfoSection
          title="Socioeconomic Info"
          placeholder={config.socioeconomicPlaceholder}
          value={socioEconomicInfo}
          example={config.socioeconomicExample}
          onChange={(e) => setSocioEconomicInfo(e.target.value)}
        />
      </div>

      <div className="bg-white rounded-lg shadow-lg p-4 mt-5">
        <h2 className="text-2xl text-center font-bold">Purpose</h2>
      </div>

      <div className="flex flex-col md:flex-row w-full gap-4 mt-5">
        <InfoSection
          title="Warning at Target Audience"
          placeholder={config.warningPlaceholder}
          value={warning}
          example={config.warningExample}
          onChange={(e) => setWarning(e.target.value)}
        />
        <InfoSection
          title="Action Call"
          placeholder={config.actionPlaceholder}
          value={actionCall}
          example={config.actionExample}
          onChange={(e) => setActionCall(e.target.value)}
        />
      </div>
    </motion.div>,
  ];

  return (
    <div>
      <AnimatePresence mode="wait">{stepContent[step]}</AnimatePresence>

      <div className="flex justify-between mt-8">
        {step > 0 && (
          <button
            onClick={prevStep}
            className="px-4 py-2 bg-gray-200 rounded hover:bg-gray-300 transition"
          >
            Back
          </button>
        )}
        {step < stepContent.length - 1 && (
          <button
            onClick={nextStep}
            disabled={!isStepValid()}
            className={`ml-auto px-4 py-2 rounded transition ${
              !isStepValid()
                ? "bg-gray-400 text-white cursor-not-allowed"
                : "bg-blue-600 text-white hover:bg-blue-700"
            }`}
          >
            Next
          </button>
        )}
      </div>
    </div>
  );
};

export default FloodStatusContent;
