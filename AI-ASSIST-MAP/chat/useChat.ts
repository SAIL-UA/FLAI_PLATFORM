import { useState, useEffect, useRef } from 'react';
import { Message, MapAction } from './types';

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isBotResponding, setIsBotResponding] = useState(false);
  const [showExamples, setShowExamples] = useState(true);
  const [expandedCategories, setExpandedCategories] = useState<Set<number>>(
    new Set()
  );
  const [lastError, setLastError] = useState<string | null>(null);

  // New state for thinking logs
  const [thinkingLogs, setThinkingLogs] = useState<string[]>([]);

  const messagesEndRef = useRef<HTMLDivElement>(null);
  const lastBotMessageRef = useRef<HTMLDivElement>(null);

  // Auto-scroll effect
  useEffect(() => {
    const scrollToLastBotMessage = () => {
      if (lastBotMessageRef.current) {
        lastBotMessageRef.current.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      } else if (messagesEndRef.current) {
        messagesEndRef.current.scrollIntoView({ behavior: 'smooth' });
      }
    };
    const timeoutId = setTimeout(scrollToLastBotMessage, 100);
    return () => clearTimeout(timeoutId);
  }, [messages, isBotResponding, thinkingLogs]); // Added thinkingLogs dependency

  // Hide examples effect
  useEffect(() => {
    if (messages.length > 0) {
      setShowExamples(false);
    }
  }, [messages.length]);

  const handleSendMessage = async (text: string) => {
    if (!text.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      text: text.trim(),
      isBot: false,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsBotResponding(true);
    setLastError(null);
    setThinkingLogs([]); // Reset logs

    try {
      const base = (typeof window !== 'undefined' && (window as unknown as { MAP_API_BASE?: string }).MAP_API_BASE) || '';

      // --- Pre-flight: lightweight map-action check ---
      try {
        const mapActionRes = await fetch(`${base}/api/chat/map-action`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ query: text.trim() }),
        });
        if (mapActionRes.ok) {
          const mapAction: MapAction = await mapActionRes.json();

          if (mapAction.action === 'show_precipitation' && mapAction.params) {
            // Dispatch event to map to switch layer
            window.dispatchEvent(new CustomEvent('setMapLayer', {
              detail: { layer: 'precipitation', ...mapAction.params }
            }));
            const botMsg: Message = {
              id: (Date.now() + 1).toString(),
              text: mapAction.message || 'Showing precipitation on the map.',
              isBot: true,
              timestamp: new Date(),
            };
            setMessages(prev => [...prev, botMsg]);
            setIsBotResponding(false);
            return;
          }

          if (mapAction.action === 'ask_user' && mapAction.message) {
            const botMsg: Message = {
              id: (Date.now() + 1).toString(),
              text: mapAction.message,
              isBot: true,
              timestamp: new Date(),
            };
            setMessages(prev => [...prev, botMsg]);
            setIsBotResponding(false);
            return;
          }
          // action === 'not_map_action' -> fall through to existing pipeline
        }
      } catch {
        // Map-action check failed silently; fall through to existing pipeline
      }

      const response = await fetch(`${base}/api/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: text.trim() }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
      }

      const reader = response.body?.getReader();
      if (!reader) throw new Error('Response body is missing');

      const decoder = new TextDecoder();
      let buffer = '';
      let currentEvent: string | null = null;
      let accumulatedLogs: string[] = []; // Local accumulator

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split('\n');
        buffer = lines.pop() || ''; // Keep the last incomplete line in buffer

        for (const line of lines) {
          if (line.startsWith('event: ')) {
            currentEvent = line.substring(7).trim();
          } else if (line.startsWith('data: ')) {
            const dataStr = line.substring(6);
            if (!dataStr.trim()) continue;

            try {
              const data = JSON.parse(dataStr);

              if (currentEvent === 'log') {
                accumulatedLogs.push(data.message); // Add to local
                setThinkingLogs(prev => [...prev, data.message]);
              } else if (currentEvent === 'error') {
                console.error('Server reported error:', data.details);
                throw new Error(`${data.error}: ${data.details}`);
              } else if (currentEvent === 'result') {
                // Handle final result
                if (data.county_name) {
                  const highlightEvent = new CustomEvent('highlightCounty', {
                    detail: { countyName: data.county_name }
                  });
                  window.dispatchEvent(highlightEvent);
                }

                if (data.filtered_context) {
                  const popupDataEvent = new CustomEvent('setPopupData', {
                    detail: { data: data.filtered_context }
                  });
                  window.dispatchEvent(popupDataEvent);
                }

                const botMessage: Message = {
                  id: (Date.now() + 1).toString(),
                  text: data.answer || "Sorry, I couldn't get a proper answer.",
                  isBot: true,
                  timestamp: new Date(),
                  sources: null, // Legacy
                  links: null, // Legacy
                  pipelineLog: data.pipeline_log || undefined,
                  thinkingLogs: accumulatedLogs, // Use local accumulator
                  pdf_report_url: data.pdf_report_url || undefined,
                  county: data.county_name || undefined,
                };
                setMessages(prev => [...prev, botMessage]);
                // Only clear logs if you want them to disappear. 
                // User request: "when the ai bot is thinking... visible"
                // Usually logs are hidden or collapsed after done. 
                // We'll leave them in state but `isBotResponding` becoming false 
                // will trigger UI changes (e.g. replacing them with final message).
              }
            } catch (e) {
              console.error('Error parsing SSE data:', e);
            }
          }
        }
      }

    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessageText = 'Sorry, I encountered an error. Please try again later.';
      const errorMsg: Message = {
        id: (Date.now() + 1).toString(),
        text: errorMessageText,
        isBot: true,
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, errorMsg]);
      setLastError(error instanceof Error ? error.message : 'Unknown error occurred');
    } finally {
      setIsBotResponding(false);
    }
  };

  const handleClearChat = () => {
    setMessages([]);
    setShowExamples(true);
    setLastError(null);
    setThinkingLogs([]);
  };

  const handleRetryLastMessage = () => {
    if (lastError && messages.length > 0) {
      const lastUserMessage = [...messages].reverse().find(msg => !msg.isBot);
      if (lastUserMessage) {
        setMessages(prev => prev.slice(0, -1));
        handleSendMessage(lastUserMessage.text);
      }
    }
  };




  const handleToggleCategory = (index: number) => {
    const newExpanded = new Set(expandedCategories);
    if (newExpanded.has(index)) {
      newExpanded.delete(index);
    } else {
      newExpanded.add(index);
    }
    setExpandedCategories(newExpanded);
  };

  const handleShowExamples = () => {
    setShowExamples(true);
  };

  const handleShowChat = () => {
    setShowExamples(false);
  };

  return {
    messages,
    inputValue,
    isBotResponding,
    thinkingLogs, // Exported new state
    showExamples,
    expandedCategories,
    lastError,
    messagesEndRef,
    lastBotMessageRef,
    setInputValue,
    handleSendMessage,
    handleClearChat,
    handleToggleCategory,
    handleShowExamples,
    handleShowChat,
    handleRetryLastMessage,
  };
}