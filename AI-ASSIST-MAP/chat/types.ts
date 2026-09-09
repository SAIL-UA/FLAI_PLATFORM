export interface PipelineLogStep {
  label: string;
  detail: string;
  data_types?: string[];
  concepts?: string[];
  matched_classes?: string[];
  graph_paths?: string[];
  kept?: string[];
  removed?: string[];
}

export interface PipelineLogStage {
  name: string;
  steps: PipelineLogStep[];
}

export interface PipelineLog {
  stages: PipelineLogStage[];
}

export interface Message {
  id: string;
  text: string;
  isBot: boolean;
  timestamp: Date;
  sources?: string | string[];
  links?: string | string[];
  pipelineLog?: PipelineLog;
  thinkingLogs?: string[]; // Store thinking logs in the message
  pdf_report_url?: string; // URL to the generated PDF report
  county?: string;
}

export interface ExampleQuestion {
  category: string;
  questions: string[];
}

export interface ExampleQuestionsProps {
  questions: ExampleQuestion[];
  expandedCategories: Set<number>;
  isBotResponding: boolean;
  onToggleCategory: (index: number) => void;
  onQuestionClick: (question: string) => void;
  isDarkMode: boolean;
}

export interface ChatPanelProps {
  isOpen: boolean;
  onClose: () => void;
}

export interface MessageListProps {
  messages: Message[];
  isBotResponding: boolean;
  thinkingLogs?: string[];
  isDarkMode: boolean;
  lastBotMessageRef?: React.RefObject<HTMLDivElement>;
}


export interface ChatHeaderProps {
  showExamples: boolean;
  onShowExamples: () => void;
  onShowChat: () => void;
  onClearChat: () => void;
  onClose: () => void;
  isDarkMode: boolean;
  onToggleDarkMode: () => void;
}

export interface ChatInputProps {
  inputValue: string;
  isBotResponding: boolean;
  onInputChange: (value: string) => void;
  onSendMessage: (message: string) => void;
  isDarkMode: boolean;
}

export interface MapAction {
  action: 'show_precipitation' | 'ask_user' | 'not_map_action';
  params?: { year?: number; month?: number };
  message?: string;
}
