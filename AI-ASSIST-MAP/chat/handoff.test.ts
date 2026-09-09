import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildHandoff, buildHandoffUrl } from './handoff.ts';

const msg = (text: string, isBot: boolean, county?: string) =>
  ({ id: text, text, isBot, timestamp: new Date(), county }) as any;

test('question is the last user message, county from latest bot answer, cap 20', () => {
  const many = Array.from({ length: 25 }, (_, i) => msg(`m${i}`, i % 2 === 1, i === 23 ? 'Mobile' : undefined));
  const h = buildHandoff(many);
  assert.equal(h.messages.length, 20);
  assert.equal(h.question, 'm24');
  assert.equal(h.county, 'Mobile');
});

test('url round-trips through the hash', () => {
  const url = buildHandoffUrl([msg('rain in Tuscaloosa?', false), msg('It rained.', true)], 'http://x/');
  const json = decodeURIComponent(url.split('#handoff=')[1]);
  assert.equal(JSON.parse(json).question, 'rain in Tuscaloosa?');
});
