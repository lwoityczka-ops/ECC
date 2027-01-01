'use strict';

const MAX_BYTES = 256 * 1024;
const MAX_RELEASES = 100;

function invalid() {
  return new Error('Invalid release metadata.');
}

function parseVersion(tag) {
  if (typeof tag !== 'string') throw invalid();
  const match = /^([1-9][0-9]{0,2})\.([1-9][0-9]{0,5})$/.exec(tag);
  if (!match || match[0] !== tag) throw invalid();
  return { major: Number(match[1]), build: Number(match[2]), tag };
}

function parseBaseline(baseline) {
  if (!Array.isArray(baseline) || baseline.length < 1 || baseline.length > MAX_RELEASES) throw invalid();
  const versions = baseline.map(parseVersion);
  if (new Set(versions.map(v => v.major)).size !== versions.length) throw invalid();
  return new Map(versions.map(v => [v.major, v]));
}

function stableVersions(releases) {
  if (!Array.isArray(releases) || releases.length > MAX_RELEASES) throw invalid();
  const stable = releases.flatMap(row => {
    if (!row || typeof row !== 'object' || Array.isArray(row) ||
        typeof row.draft !== 'boolean' || typeof row.prerelease !== 'boolean') throw invalid();
    return row.draft || row.prerelease ? [] : [parseVersion(row.tag_name)];
  });
  return stable.reduce((versions, version) => {
    const previous = versions.get(version.major);
    return !previous || version.build > previous.build
      ? new Map([...versions, [version.major, version]]) : versions;
  }, new Map());
}

function status(previous, observed) {
  if (!observed) return 'not_observed';
  if (!previous) return 'new_major';
  if (observed.build > previous.build) return 'newer';
  return observed.build < previous.build ? 'older' : 'unchanged';
}

function compareReleases(releases, baseline) {
  const known = parseBaseline(baseline);
  const observed = stableVersions(releases);
  const majors = [...new Set([...known.keys(), ...observed.keys()])].sort((a, b) => a - b);
  return majors.map(major => {
    const old = known.get(major);
    const next = observed.get(major);
    return {
      major, baseline: old ? old.tag : null, observed: next ? next.tag : null,
      status: status(old, next),
    };
  });
}

async function readInput(stream) {
  const chunks = [];
  let length = 0;
  for await (const chunk of stream) {
    length += chunk.length;
    if (length > MAX_BYTES) throw invalid();
    chunks.push(chunk);
  }
  return JSON.parse(Buffer.concat(chunks).toString('utf8'));
}

async function main() {
  try {
    const input = await readInput(process.stdin);
    const baseline = require('../../config/aec/archicad-devkit-baseline.json');
    process.stdout.write(JSON.stringify(compareReleases(input, baseline), null, 2) + '\n');
  } catch {
    process.stderr.write('DevKit metadata rejected.\n');
    process.exitCode = 1;
  }
}

if (require.main === module) main();
module.exports = { compareReleases, MAX_BYTES };
