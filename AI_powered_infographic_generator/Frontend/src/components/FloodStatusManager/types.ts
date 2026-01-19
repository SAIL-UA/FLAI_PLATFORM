export interface FormValues {
    title: string;
    location: string;
    language: string;
    floodDates: string;
    targetAudience: string;
    socioEconomicInfo: string;
    warning: string;
    actionCall: string;
  }
  
  export interface FormSetters {
    setTitle: (value: string) => void;
    setLocation: (value: string) => void;
    setLanguage: (value: string) => void;
    setFloodDates: (value: string) => void;
    setTargetAudience: (value: string) => void;
    setSocioEconomicInfo: (value: string) => void;
    setWarning: (value: string) => void;
    setActionCall: (value: string) => void;
  }
  
  export interface FloodStatusContentProps {
    floodStatus: "before" | "during" | "after";
    setFloodStatus: (status: "before" | "during" | "after") => void;
    onSelectStyle: (image: string) => void;
    selectedStyle: string;
    values: FormValues;
    setters: FormSetters;
    errors: {
      title: boolean;
      location: boolean;
      language: boolean;
      floodDates: boolean;
    };
    onStepChange?: (step: number) => void;
    resetTrigger?: boolean;
  }
  