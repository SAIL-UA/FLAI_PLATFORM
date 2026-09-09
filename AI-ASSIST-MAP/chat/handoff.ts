import type { Message } from './types.ts';

export interface HandoffPayload {
  v: 1;
  source: 'ai-assist-map';
  county?: string;
  question: string;
  messages: { role: 'user' | 'bot'; text: string }[];
}

const MAX_MESSAGES = 20;
const MAX_TEXT = 2000;

export function buildHandoff(messages: Message[]): HandoffPayload {
  const recent = messages.slice(-MAX_MESSAGES);
  const lastUser = [...messages].reverse().find(m => !m.isBot);
  const county = [...messages].reverse().find(m => m.county)?.county;
  return {
    v: 1,
    source: 'ai-assist-map',
    ...(county ? { county } : {}),
    question: lastUser?.text ?? '',
    messages: recent.map(m => ({ role: m.isBot ? 'bot' : 'user', text: m.text.slice(0, MAX_TEXT) })),
  };
}

export function buildHandoffUrl(messages: Message[], base: string): string {
  return `${base}#handoff=${encodeURIComponent(JSON.stringify(buildHandoff(messages)))}`;
}
