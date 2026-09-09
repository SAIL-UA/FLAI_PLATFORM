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

test('zero messages yields empty question and empty messages array', () => {
  const h = buildHandoff([]);
  assert.equal(h.question, '');
  assert.deepEqual(h.messages, []);
  assert.equal(h.county, undefined);
});

test('only bot messages yields an empty question', () => {
  const h = buildHandoff([msg('hello', true), msg('anything else?', true)]);
  assert.equal(h.question, '');
  assert.equal(h.messages.length, 2);
});

test('county comes from the latest message that has one, even if a later message lacks it', () => {
  const h = buildHandoff([msg('a', false, 'Mobile'), msg('b', true), msg('c', true, 'Selma'), msg('d', true)]);
  assert.equal(h.county, 'Selma');
});

test('text is truncated at exactly 2000 chars', () => {
  const h = buildHandoff([msg('x'.repeat(2500), false)]);
  assert.equal(h.messages[0].text.length, 2000);
  assert.equal(h.messages[0].text, 'x'.repeat(2000));
});

test('buildHandoffUrl escapes "#" so the encoded payload has no raw hash inside it', () => {
  const url = buildHandoffUrl([msg('what about #floods?', false)], 'http://x/');
  assert.equal(url.split('#').length, 2);
  const json = decodeURIComponent(url.split('#handoff=')[1]);
  assert.equal(JSON.parse(json).question, 'what about #floods?');
});

test('messages with isBot undefined are treated as user', () => {
  const withUndefinedIsBot = { id: 'u1', text: 'hi', timestamp: new Date() } as any;
  const h = buildHandoff([withUndefinedIsBot]);
  assert.equal(h.messages[0].role, 'user');
  assert.equal(h.question, 'hi');
});
