import React, { useState } from 'react';
// MessageList.tsx

import { Bot, User, ChevronDown, ChevronRight } from 'lucide-react';
import { MessageListProps, PipelineLog } from './types';
import { formatUrlsAsHtml, formatSourcesAsHtml } from '../utils.js';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

function ProcessLog({ log, isDarkMode, messageId }: { log: PipelineLog; isDarkMode: boolean; messageId: string }) {
  const [isOpen, setIsOpen] = useState(false);
  const [expandedStages, setExpandedStages] = useState<Record<number, boolean>>(() => {
    // Default all stages to expanded
    const init: Record<number, boolean> = {};
    log.stages.forEach((_, i) => { init[i] = true; });
    return init;
  });

  const toggleStage = (idx: number) => {
    setExpandedStages(prev => ({ ...prev, [idx]: !prev[idx] }));
  };

  return (
    <div className={`mt-3 text-xs rounded border ${isDarkMode
      ? 'border-gray-600 bg-gray-800/50'
      : 'border-gray-300 bg-gray-50'
      }`}>
      <button
        onClick={() => setIsOpen(!isOpen)}
        className={`w-full flex items-center gap-1.5 px-3 py-2 font-medium transition-colors ${isDarkMode
          ? 'text-gray-300 hover:text-gray-100'
          : 'text-gray-600 hover:text-gray-900'
          }`}
      >
        {isOpen ? <ChevronDown className="h-3.5 w-3.5" /> : <ChevronRight className="h-3.5 w-3.5" />}
        Process Log
      </button>

      {isOpen && (
        <div className={`px-3 pb-3 space-y-2 border-t ${isDarkMode ? 'border-gray-600' : 'border-gray-200'
          }`}>
          {log.stages.map((stage, stageIdx) => (
            <div key={stageIdx} className="pt-2">
              <button
                onClick={() => toggleStage(stageIdx)}
                className={`flex items-center gap-1.5 font-semibold mb-1 ${isDarkMode ? 'text-blue-400' : 'text-blue-600'
                  }`}
              >
                {expandedStages[stageIdx] ? <ChevronDown className="h-3 w-3" /> : <ChevronRight className="h-3 w-3" />}
                {stage.name}
              </button>

              {expandedStages[stageIdx] && (
                <div className="ml-4 space-y-1.5">
                  {stage.steps.map((step, stepIdx) => (
                    <div key={stepIdx}>
                      <div className={`font-medium ${isDarkMode ? 'text-gray-300' : 'text-gray-700'}`}>
                        {step.label}
                      </div>
                      <div className={isDarkMode ? 'text-gray-400' : 'text-gray-500'}>
                        {step.detail}
                      </div>

                      {step.concepts && step.concepts.length > 0 && (
                        <div className={`mt-0.5 ${isDarkMode ? 'text-gray-400' : 'text-gray-500'}`}>
                          Concepts: {step.concepts.join(', ')}
                        </div>
                      )}

                      {step.matched_classes && step.matched_classes.length > 0 && (
                        <div className={`mt-0.5 ${isDarkMode ? 'text-gray-400' : 'text-gray-500'}`}>
                          Matched classes: {step.matched_classes.join(', ')}
                        </div>
                      )}

                      {step.graph_paths && step.graph_paths.length > 0 && (
                        <div className="mt-1 space-y-0.5">
                          {step.graph_paths.map((path, pathIdx) => (
                            <div
                              key={pathIdx}
                              className={`font-mono text-[11px] px-1.5 py-0.5 rounded ${isDarkMode
                                ? 'text-green-400 bg-gray-900/50'
                                : 'text-green-700 bg-green-50'
                                }`}
                            >
                              {path}
                            </div>
                          ))}
                        </div>
                      )}

                      {step.data_types && step.data_types.length > 0 && (
                        <div className={`mt-0.5 ${isDarkMode ? 'text-gray-400' : 'text-gray-500'}`}>
                          Data types: {step.data_types.join(', ')}
                        </div>
                      )}

                      {step.kept && step.kept.length > 0 && (
                        <div className={`mt-0.5 ${isDarkMode ? 'text-green-400' : 'text-green-600'}`}>
                          Kept: {step.kept.join(', ')}
                        </div>
                      )}

                      {step.removed && step.removed.length > 0 && (
                        <div className={`mt-0.5 ${isDarkMode ? 'text-red-400' : 'text-red-500'}`}>
                          Removed: {step.removed.join(', ')}
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

// ... (previous imports)
import { useEffect, useRef } from 'react'; // Add useEffect, useRef

function ThinkingProcessLog({ logs, isDarkMode }: { logs: string[]; isDarkMode: boolean }) {
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [logs]);

  if (!logs || logs.length === 0) return null;

  return (
    <div className={`mt-2 p-3 rounded-md text-xs font-mono max-h-60 overflow-y-auto border ${isDarkMode
      ? 'bg-gray-900/50 border-gray-700 text-gray-300'
      : 'bg-white border-gray-200 text-gray-600 shadow-sm'
      }`}>
      <div className="flex items-center gap-2 mb-2 opacity-70">
        <div className={`h-1.5 w-1.5 rounded-full animate-pulse ${isDarkMode ? 'bg-green-400' : 'bg-green-600'}`} />
        <span className="uppercase tracking-wider text-[10px] font-bold">Process Log</span>
      </div>
      <div className="space-y-1">
        {logs.map((log, i) => {
          const isStep = log.includes('[') && log.includes(']');
          const isSuccess = log.includes('✓');
          const isError = log.includes('✗') || log.toLowerCase().includes('error');

          return (
            <div key={i} className={`whitespace-pre-wrap break-words border-l-2 pl-2 ${isError ? 'border-red-500 text-red-500' :
              isSuccess ? 'border-green-500 text-green-600 dark:text-green-400' :
                isStep ? 'border-blue-400 font-semibold' :
                  'border-transparent opacity-80'
              }`}>
              {log}
            </div>
          );
        })}
      </div>
      <div ref={endRef} />
    </div>
  );
}

// ... (existing ProcessLog component)

export function MessageList({
  messages,
  isBotResponding,
  thinkingLogs,
  isDarkMode,
  lastBotMessageRef,
}: MessageListProps) {
  return (
    <div className="space-y-6">
      {messages.map((message, index) => {
        const isLastBotMessage = message.isBot && index === messages.length - 1;
        const isUser = !message.isBot;

        return (
          <div
            key={message.id}
            ref={isLastBotMessage ? lastBotMessageRef : null}
            className={`flex items-start gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'
              }`}
          >
            {/* Avatar */}
            <div
              className={`h-8 w-8 rounded-full flex items-center justify-center flex-shrink-0 ${isUser
                ? 'bg-primary-100'
                : isDarkMode
                  ? 'bg-gray-700'
                  : 'bg-gray-200'
                }`}
            >
              {isUser ? (
                <User className="h-5 w-5 text-primary-600" />
              ) : (
                <Bot
                  className={`h-5 w-5 ${isDarkMode ? 'text-gray-300' : 'text-gray-600'
                    }`}
                />
              )}
            </div>

            {/* Message Bubble & Content */}
            {/* --- CHANGED: Reduced max-width and moved bubble "tail" to the top --- */}
            <div
              className={`max-w-[75%] p-3 rounded-xl message-container ${isUser
                ? 'bg-primary-600 text-white rounded-tr-none'
                : isDarkMode
                  ? 'bg-gray-700 text-gray-100 rounded-tl-none'
                  : 'bg-gray-100 text-gray-900 rounded-tl-none'
                }`}
            >
              <div
                className={`text-sm chat-message ${
                  // Only add extra padding/space for non-user messages if needed
                  !isUser ? 'markdown-content' : ''
                  }`}
              >
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  components={{
                    p: ({ node, ...props }) => <p className="mb-2 last:mb-0 leading-relaxed" {...props} />,
                    a: ({ node, ...props }) => (
                      <a
                        className="text-blue-500 hover:underline break-all"
                        target="_blank"
                        rel="noopener noreferrer"
                        {...props}
                      />
                    ),
                    ul: ({ node, ...props }) => <ul className="list-disc list-outside ml-4 mb-2 space-y-1" {...props} />,
                    ol: ({ node, ...props }) => <ol className="list-decimal list-outside ml-4 mb-2 space-y-1" {...props} />,
                    li: ({ node, ...props }) => <li className="pl-1" {...props} />,
                    strong: ({ node, ...props }) => <span className="font-semibold" {...props} />,
                    b: ({ node, ...props }) => <span className="font-semibold" {...props} />,
                    table: ({ node, ...props }) => <div className="overflow-x-auto my-2"><table className="min-w-full divide-y divide-gray-300 border border-gray-300 rounded-lg text-xs" {...props} /></div>,
                    thead: ({ node, ...props }) => <thead className="bg-gray-100" {...props} />,
                    tbody: ({ node, ...props }) => <tbody className="divide-y divide-gray-200 bg-white" {...props} />,
                    tr: ({ node, ...props }) => <tr {...props} />,
                    th: ({ node, ...props }) => <th className="px-3 py-2 text-left font-semibold text-gray-900" {...props} />,
                    td: ({ node, ...props }) => <td className="px-3 py-2 whitespace-pre-wrap text-gray-700" {...props} />,
                    code: ({ node, ...props }) => <code className="bg-gray-200/50 px-1 py-0.5 rounded font-mono text-xs" {...props} />,
                  }}
                >
                  {message.text}
                </ReactMarkdown>
              </div>
              {message.isBot &&
                message.sources &&
                !message.text
                  .toLowerCase()
                  .includes(
                    'i cannot answer the question with the information given'
                  ) && (
                  <div
                    className={`text-xs mt-3 p-2 rounded border-l-2 w-full message-container ${isDarkMode
                      ? 'bg-gray-800/50 border-gray-500 text-gray-300'
                      : 'bg-gray-50 border-gray-300 text-gray-600'
                      }`}
                  >
                    <div className="font-medium mb-1">Sources:</div>
                    <div
                      className="chat-sources"
                      dangerouslySetInnerHTML={{
                        __html: formatSourcesAsHtml(
                          message.sources,
                          message.links
                        ),
                      }}
                    />
                  </div>
                )}

              {/* Show Thinking Log for completed messages if available */}
              {message.isBot && message.thinkingLogs && message.thinkingLogs.length > 0 && (
                <div className="mt-3">
                  <details className="group">
                    <summary className={`flex items-center gap-1.5 px-3 py-2 text-xs font-medium rounded border cursor-pointer transition-colors ${isDarkMode
                      ? 'border-gray-600 bg-gray-800/50 text-gray-300 hover:text-gray-100'
                      : 'border-gray-300 bg-gray-50 text-gray-600 hover:text-gray-900'
                      }`}>
                      <ChevronRight className="h-3.5 w-3.5 transition-transform group-open:rotate-90" />
                      Process Log
                    </summary>
                    <div className="mt-2">
                      <ThinkingProcessLog logs={message.thinkingLogs} isDarkMode={isDarkMode} />
                    </div>
                  </details>
                </div>
              )}
              {/* Fallback to old ProcessLog if thinkingLogs are missing but pipelineLog exists (backward compatibility) */}
              {message.isBot && !message.thinkingLogs && message.pipelineLog && (
                <ProcessLog
                  log={message.pipelineLog}
                  isDarkMode={isDarkMode}
                  messageId={message.id}
                />
              )}

              {/* PDF Download Button */}
              {message.isBot && message.pdf_report_url && (
                <div className="mt-3">
                  <a
                    href={message.pdf_report_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className={`inline-flex items-center gap-2 px-3 py-2 text-xs font-medium rounded-md transition-colors ${isDarkMode
                      ? 'bg-blue-600/20 text-blue-400 hover:bg-blue-600/30'
                      : 'bg-blue-50 text-blue-700 hover:bg-blue-100'
                      }`}
                  >
                    <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                      <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                      <polyline points="7 10 12 15 17 10"></polyline>
                      <line x1="12" y1="15" x2="12" y2="3"></line>
                    </svg>
                    Download PDF Report
                  </a>
                </div>
              )}
            </div>
          </div>
        );
      })}

      {isBotResponding && (
        <div className="flex flex-col gap-2"> {/* Changed to flex-col to stack bubble and logs */}
          <div className="flex items-start gap-3">
            <div
              className={`h-8 w-8 rounded-full flex items-center justify-center flex-shrink-0 ${isDarkMode ? 'bg-gray-700' : 'bg-gray-200'
                }`}
            >
              <Bot
                className={`h-5 w-5 ${isDarkMode ? 'text-gray-300' : 'text-gray-600'
                  }`}
              />
            </div>
            {/* --- CHANGED: Also updated the typing indicator bubble --- */}
            <div
              className={`p-3 rounded-xl rounded-tl-none ${isDarkMode ? 'bg-gray-700' : 'bg-gray-100'
                }`}
            >
              <div className="flex items-center justify-center space-x-1.5">
                <div
                  className={`h-2 w-2 rounded-full animate-bounce ${isDarkMode ? 'bg-gray-300' : 'bg-gray-400'
                    }`}
                />
                <div
                  className={`h-2 w-2 rounded-full animate-bounce ${isDarkMode ? 'bg-gray-300' : 'bg-gray-400'
                    }`}
                  style={{ animationDelay: '0.1s' }}
                />
                <div
                  className={`h-2 w-2 rounded-full animate-bounce ${isDarkMode ? 'bg-gray-300' : 'bg-gray-400'
                    }`}
                  style={{ animationDelay: '0.2s' }}
                />
              </div>
            </div>
          </div>

          {/* Render Thinking Logs if available */}
          {thinkingLogs && thinkingLogs.length > 0 && (
            <div className="ml-11 max-w-[75%]"> {/* Indent to align with bubble */}
              <ThinkingProcessLog logs={thinkingLogs} isDarkMode={isDarkMode} />
            </div>
          )}
        </div>
      )}
    </div>
  );
}
