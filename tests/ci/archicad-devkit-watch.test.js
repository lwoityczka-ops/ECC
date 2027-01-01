'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const { compareReleases, MAX_BYTES } = require('../../scripts/ci/archicad-devkit-watch');

const release = (tag, draft = false, prerelease = false) =>
  ({ tag_name: tag, draft, prerelease, body: 'synthetic untrusted field' });

test('selects numeric maxima and never uses dates or upstream text', () => {
  const result = compareReleases(
    [release('29.900'), release('29.1000'), release('29.1000'), release('30.3000'),
      release('31.10'), release('28.100'), release('29.9999', true),
      release('29.9998', false, true)], ['27.5000', '28.4001', '29.999', '30.3000']);
  assert.deepEqual(result, [
    { major: 27, baseline: '27.5000', observed: null, status: 'not_observed' },
    { major: 28, baseline: '28.4001', observed: '28.100', status: 'older' },
    { major: 29, baseline: '29.999', observed: '29.1000', status: 'newer' },
    { major: 30, baseline: '30.3000', observed: '30.3000', status: 'unchanged' },
    { major: 31, baseline: null, observed: '31.10', status: 'new_major' },
  ]);
});

test('malformed metadata and baseline fail closed', () => {
  for (const payload of [null, {}, [null], [release('synthetic-bad')], [release('029.100')],
    [release('29.0001')], [release('29.100\n')], [release('29.1234567')], [{ tag_name:'29.100',draft:'false',prerelease:false }],
    Array.from({ length: 101 }, () => release('29.100'))]) {
    assert.throws(() => compareReleases(payload, ['29.100']), /invalid/i);
  }
  for (const baseline of [null, [], ['29.100','29.101'], ['wrong']]) {
    assert.throws(() => compareReleases([], baseline), /invalid/i);
  }
});

const cli = (input) => spawnSync(process.execPath,
  [path.resolve(__dirname, '../../scripts/ci/archicad-devkit-watch.js')],
  { input, encoding:'utf8', timeout:5000 });

test('CLI reports validated metadata using checked-in baseline', () => {
  const { status, stdout, stderr } = cli(JSON.stringify([release('30.3001')]));
  assert.equal(status, 0);
  assert.equal(stderr, '');
  assert.equal(JSON.parse(stdout).find(row => row.major === 30).status, 'newer');
  assert.doesNotMatch(stdout, /synthetic untrusted field/);
});
test('CLI denies malformed and oversized input without echo', () => {
  for (const input of ['synthetic-parse-sentinel', JSON.stringify([release('synthetic-tag-sentinel')]), ' '.repeat(MAX_BYTES + 1)]) {
    const { status, stdout, stderr } = cli(input);
    assert.equal(status, 1);
    assert.equal(stdout, '');
    assert.equal(stderr.trim(), 'DevKit metadata rejected.');
  }
});
