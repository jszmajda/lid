#!/usr/bin/env node

/**
 * LID Coherence Check — optional reference implementation.
 *
 * This script is one way to perform the deterministic checks the arrow-maintenance
 * skill specifies. It is language-neutral in concept: equivalent implementations
 * in Python, bash, Ruby, Go, or any other language are fully acceptable. The
 * arrow-maintenance skill invokes the script a project declares under `## LID Tooling`
 * in its instruction file and treats its output as authoritative for the checks it
 * performs; with no declaration, the skill performs the checks in-prompt (slower,
 * more expensive).
 *
 * Install: copy this file to your project as `bin/coherence-check.mjs`, mark it
 * executable, and run `./bin/coherence-check.mjs` (or `node bin/coherence-check.mjs`).
 * Adjust SOURCE_EXTENSIONS, isTestFile, and the spec-ID patterns to match your
 * project's conventions.
 *
 * Checks performed (aligned with audit-checklist.md):
 *   1. @spec annotation integrity (reverse orphans, gaps with no @spec ref)
 *   2. Requirement lines in a design doc (the mechanical half of misplaced EARS)
 *   3. Implemented specs that no test cites, and what is still marked [inferred]
 *   4. Arrow reference integrity (broken file references in arrow detail docs)
 *   5. Arrow staleness, by date only (audited >30 days ago; UNMAPPED/MAPPED status)
 *   6. Spec counts
 *
 * A Lite project keeps its design and specs in one file, docs/design.md, and has no
 * overlay: each section with a node marker is read as a design doc and a spec file
 * in one, and checks 4 and 5 are left out.
 *
 * Not a blocker. Not a CI gate. Just a fast report. Exit code is always 0.
 */

import { readFileSync, readdirSync, existsSync } from 'fs';
import { basename, dirname, join, relative, resolve } from 'path';
import { execSync } from 'child_process';

const ROOT = resolve(process.cwd());
const INTENT_DIR = join(ROOT, 'docs', 'intent');
const HLD = join(ROOT, 'docs', 'high-level-design.md');
const LITE_DESIGN = join(ROOT, 'docs', 'design.md');
const ARROWS_DIR = join(ROOT, 'docs', 'arrows');
const ARROWS_INDEX = join(ARROWS_DIR, 'index.yaml');
const SOURCE_EXTENSIONS = ['ts', 'tsx', 'js', 'jsx', 'py', 'go', 'rs'];

// ───────── Helpers ─────────

function fileExists(relPath) {
  return existsSync(join(ROOT, relPath));
}

function readFile(absPath) {
  try {
    return readFileSync(absPath, 'utf-8');
  } catch {
    return null;
  }
}

function daysSince(dateStr) {
  if (!dateStr) return Infinity;
  const d = new Date(dateStr);
  if (isNaN(d.getTime())) return Infinity;
  return Math.floor((Date.now() - d.getTime()) / (1000 * 60 * 60 * 24));
}

// The value of the `- Mode:` bullet in the instruction file's `## LID` block, or
// null where there is none or it names no known mode.
function projectMode() {
  const text = readFile(join(ROOT, 'AGENTS.md')) ?? readFile(join(ROOT, 'CLAUDE.md')) ?? '';
  const block = text.match(/^##[ \t]+LID[ \t]*$([\s\S]*?)(?=^#{1,2}[ \t]|(?![\s\S]))/m);
  const mode = block?.[1].match(/^\s*[-*]\s*Mode:\s*(\w+)/mi)?.[1].toLowerCase();
  return ['full', 'lite', 'scoped'].includes(mode) ? mode : null;
}

// ───────── Design docs and spec files ─────────

// A doc's lines as { n, text }, leaving out fenced code, which holds examples.
function docLines(absPath) {
  const lines = [];
  let fence = null;
  (readFile(absPath) ?? '').split('\n').forEach((text, i) => {
    const mark = text.match(/^\s*(`{3,}(?=[^`]*$)|~{3,})(.*)$/); // ```x``` on one line opens no fence
    if (fence) {
      if (mark && mark[1].startsWith(fence) && !mark[2].trim()) fence = null;
    } else if (mark) fence = mark[1];
    else lines.push({ n: i + 1, text });
  });
  return lines;
}

function walk(dir, suffix) {
  if (!existsSync(dir)) return [];
  const out = [];
  for (const ent of readdirSync(dir, { withFileTypes: true })) {
    const p = join(dir, ent.name);
    if (ent.isDirectory()) out.push(...walk(p, suffix));
    else if (ent.name.endsWith(suffix)) out.push(p);
  }
  return out;
}

const NODE_MARKER = /^\s*<!--\s*node:\s*([^,>]+?)\s*(?:,|-->)/i;

// Every node of the design tree, as { name, design, designFile, specs, specFile }:
// `design` and `specs` hold the lines to read as its design doc and as its spec file.
function collectNodes(lite) {
  if (lite) return liteNodes();

  const nodes = new Map();
  const node = (file, suffix, held) => {
    const folder = relative(INTENT_DIR, dirname(file));
    const stem = basename(file, suffix);
    let name = basename(folder) === stem ? folder : join(folder, stem);
    if (nodes.get(name)?.[held]) name = join(folder, stem); // a half-finished move: `a/b-specs.md` beside `a/b/b-specs.md`
    if (nodes.get(name)?.[held]) name = relative(INTENT_DIR, file);
    if (!nodes.has(name)) nodes.set(name, { name, design: [], specs: [], specFile: null, designFile: null });
    return nodes.get(name);
  };
  for (const f of walk(INTENT_DIR, '-design.md')) Object.assign(node(f, '-design.md', 'designFile'), { designFile: f, design: docLines(f) });
  // Spec files live beside their design doc as `*-specs.md` anywhere in the tree.
  for (const f of walk(INTENT_DIR, '-specs.md')) Object.assign(node(f, '-specs.md', 'specFile'), { specFile: f, specs: docLines(f) });
  if (existsSync(HLD)) {
    nodes.set('(high-level design)', { name: '(high-level design)', design: docLines(HLD), specs: [], specFile: null, designFile: HLD });
  }
  return [...nodes.values()];
}

// Lite: a section with a node marker under its heading is that node's design doc and
// spec file in one. It runs to the next heading of its own level or a higher one.
function liteNodes() {
  const rest = { name: '(opening)', design: [], specs: [], specFile: null, designFile: LITE_DESIGN };
  const nodes = [rest];
  const lines = docLines(LITE_DESIGN);
  let current = rest;
  let level = 0;
  lines.forEach((line, i) => {
    const heading = line.text.match(/^(#{1,6})\s/);
    if (heading) {
      const next = lines.slice(i + 1).find(l => l.text.trim());
      const marker = next?.text.match(NODE_MARKER);
      if (marker) {
        current = { name: marker[1], design: [], specs: [], specFile: LITE_DESIGN, designFile: LITE_DESIGN };
        level = heading[1].length;
        nodes.push(current);
      } else if (heading[1].length <= level) {
        current = rest;
        level = 0;
      }
    }
    current.design.push(line);
    if (current !== rest) current.specs.push(line);
  });
  return nodes;
}

// ───────── 1. @spec annotation integrity ─────────

function isTestFile(file) {
  return /(^|\/)(tests?|__tests__|spec|e2e)\//i.test(file)
    || /(^|\/)(test_[^/]*|tests?\.[^./]+)$|([._-]tests?|\.spec)\.[^./]+$/i.test(file);
}

// Rust keeps unit tests in the source file, below `#[cfg(test)]`.
const rustTestsFrom = new Map(); // file -> line number
function isTestLine(file, line) {
  if (isTestFile(file)) return true;
  if (!file.endsWith('.rs')) return false;
  if (!rustTestsFrom.has(file)) {
    const i = (readFile(join(ROOT, file)) ?? '').split('\n').findIndex(l => /#\[cfg\(test\)\]/.test(l));
    rustTestsFrom.set(file, i < 0 ? Infinity : i + 1);
  }
  return line > rustTestsFrom.get(file);
}

function collectSpecIdsFromCode() {
  let output;
  try {
    output = execSync(
      `grep -rn "@spec" ${SOURCE_EXTENSIONS.map(e => `--include="*.${e}"`).join(' ')} --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=dist --exclude-dir=build --exclude-dir=target --exclude-dir=cdk.out --exclude-dir=coverage --exclude-dir=.next --exclude-dir=__pycache__ --exclude-dir=_experiments --exclude-dir=_map-codebase .`,
      { cwd: ROOT, encoding: 'utf-8', maxBuffer: 50 * 1024 * 1024 }
    );
  } catch (e) {
    output = e.stdout || '';
  }

  const codeRefs = new Map(); // specId -> [{file, line, test}]
  // Negative lookahead (?![a-z]) prevents mid-CamelCase matches like "GSI-B" from "GSI-ByReminderDue"
  // Post-filter (below): require at least one digit — excludes "A-Z" and "YYYYMMDD-HHMM" false positives
  const idPattern = /[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+(?![a-z])/g;

  for (const line of output.split('\n').filter(Boolean)) {
    const match = line.match(/^\.\/(.+?):(\d+):(.*)/);
    if (!match) continue;
    const [, file, lineNum, rest] = match;

    if (!/\bspec\b/i.test(rest)) continue; // filter to @spec context

    let m;
    while ((m = idPattern.exec(rest)) !== null) {
      const id = m[0];
      if (!/\d/.test(id)) continue; // skip ID-shaped tokens with no digits
      if (!codeRefs.has(id)) codeRefs.set(id, []);
      const line = parseInt(lineNum);
      codeRefs.get(id).push({ file, line, test: isTestLine(file, line) });
    }
  }

  return codeRefs;
}

const CHECKLIST = /^ {0,3}[-*+]\s+`?\[([ xXD])\]`?\s+\*\*([A-Z][\w-]+):?\*\*/;
// A spec ID has a hyphen and a number, which a heading or a bold label doesn't.
const isSpecId = id => /-/.test(id) && /\d/.test(id);
// `[inferred]` at the end of a spec, with or without formatting, a comment, or a note in
// brackets after it. In code formatting it has to follow a finished sentence: otherwise
// the spec is talking about the marker.
const INFERRED_SPEC = /(?:\s[*_]*\[inferred\][*_]*|[.!?]\s+`\[inferred\]`)\.?\s*(?:<!--.*?-->|\([^()]*\))?\.?\s*$/;

// A spec's whole text: its own line, and the indented lines it wraps onto.
function specText(lines, i) {
  let text = lines[i].text;
  for (let j = i + 1; j < lines.length && lines[j].n === lines[j - 1].n + 1 && /^\s+(?![-*+|#]|\d+\.)\S/.test(lines[j].text); j++) text += ` ${lines[j].text.trim()}`;
  return text;
}

function collectSpecDefs(nodes) {
  const specDefs = new Map(); // specId -> {node, file, line, status, inferred}

  for (const { name, specFile, specs } of nodes) {
    for (const [i, { n, text }] of specs.entries()) {
      const add = (id, status) => {
        // A line without a status marker never replaces the requirement line itself.
        if (!isSpecId(id) || (status === 'defined' && specDefs.has(id))) return;
        specDefs.set(id, { node: name, file: relative(ROOT, specFile), line: n, status, inferred: INFERRED_SPEC.test(specText(specs, i)) });
      };
      // Checklist style: - [x] **SPEC-ID**: description
      const checklist = text.match(CHECKLIST);
      if (checklist) {
        add(checklist[2], { x: 'implemented', X: 'implemented', D: 'deferred', ' ': 'gap' }[checklist[1]]);
        continue;
      }
      // Heading style: ### SPEC-ID
      // Bold style: **SPEC-ID**: description, with optional leading "- " dash-bullet (no checkbox)
      // Table-cell style: | **SPEC-ID** | description | ... | (markdown table row)
      const other = text.match(/^###\s+([A-Z][\w-]+)\b/)
        ?? text.match(/^(?:-\s+)?\*\*([A-Z][\w-]+)(?:\*\*:|:\*\*)/)
        ?? text.match(/^\|\s*\*\*([A-Z][\w-]+)\*\*\s*\|/);
      if (other) add(other[1], 'defined');
    }
  }

  return specDefs;
}

function checkSpecIntegrity(nodes) {
  const codeRefs = collectSpecIdsFromCode();
  const specDefs = collectSpecDefs(nodes);

  const reverseOrphans = [];
  const uncovered = [];

  for (const [id, locations] of codeRefs) {
    if (!specDefs.has(id)) reverseOrphans.push({ id, locations });
  }

  for (const [id, info] of specDefs) {
    if (info.status === 'gap' && !codeRefs.has(id)) {
      uncovered.push({ id, file: info.file });
    }
  }

  return { codeRefs, specDefs, reverseOrphans, uncovered };
}

// ───────── 2. Requirement lines in a design doc ─────────

function checkMisplaced(nodes) {
  const misplaced = [];
  for (const { design, designFile, specFile } of nodes) {
    if (!designFile || designFile === specFile) continue; // a Lite section holds both
    for (const { n, text } of design) {
      const id = text.match(CHECKLIST)?.[2];
      if (id && isSpecId(id)) misplaced.push({ id, file: relative(ROOT, designFile), line: n });
    }
  }
  return misplaced;
}

// ───────── 3. Tests, and what is still inferred ─────────

// The specs a design's Open Questions list as confirmed and not yet tested, on that line
// or in a list under it.
function confirmedNotTested(design) {
  const ids = new Set();
  let section = 0; // level of the Open Questions heading, 0 outside it
  let list = null; // { indent, open, nested } while reading the list's lines
  for (const { text } of design) {
    if (!text.trim()) continue;
    const heading = text.match(/^(#{1,6})\s+(.*)/);
    if (heading && section && heading[1].length <= section) section = 0;
    if (heading && !section && /^open questions/i.test(heading[2])) section = heading[1].length;
    if (!section) continue;

    const indent = text.match(/^\s*/)[0].length;
    if (/^[\W\d]*confirmed\b.*\b(not (yet )?tested|untested|no test)/i.test(text)) {
      list = { indent, open: Boolean(heading) || /:\W*$/.test(text), nested: false };
    } else if (list && indent > list.indent) {
      list.nested = true;
    } else if (list && !(list.open && !list.nested && /^\s*([-*]|\d+\.)\s+[`*]*[A-Z][A-Z0-9]*-/.test(text))) {
      list = null;
    }
    if (list) for (const [id] of text.matchAll(/[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+/g)) if (isSpecId(id)) ids.add(id);
  }
  return ids;
}

// Decision rows whose Rationale column (or, in a decisions table without one, the last
// column) carries `[inferred]`.
function countInferredDecisions(design) {
  let count = 0;
  let rationale = null; // column index; null outside a table, -1 in any other table
  for (const { text } of design) {
    if (!/^\s*\|/.test(text)) { rationale = null; continue; }
    const cells = text.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => c.trim());
    if (rationale === null) {
      rationale = cells.findIndex(c => /rationale/i.test(c));
      if (rationale < 0 && /decision/i.test(cells[0])) rationale = cells.length - 1;
    } else if (/^\W*\[inferred\]|\[inferred\]\W*$/.test(cells[rationale] ?? '')) count++;
  }
  return count;
}

function checkTestsAndMarkers(nodes, specDefs, codeRefs) {
  const confirmed = new Set(nodes.flatMap(n => [...confirmedNotTested(n.design)]));
  const untested = { plain: [], inferred: [], confirmed: [] };
  const markers = new Map(nodes.map(n => [n.name, { decisions: countInferredDecisions(n.design), specs: 0, segment: n.specs.length > 0 }]));

  for (const [id, info] of specDefs) {
    if (info.inferred) markers.get(info.node).specs++;
    if (info.status !== 'implemented' || codeRefs.get(id)?.some(r => r.test)) continue;
    untested[info.inferred ? 'inferred' : confirmed.has(id) ? 'confirmed' : 'plain'].push({ id, ...info });
  }

  return { untested, markers };
}

// ───────── 4. Arrow reference integrity ─────────

function parseArrowsIndex() {
  const content = readFile(ARROWS_INDEX);
  if (!content) return { arrows: {} };

  const arrows = {};
  let currentArrow = null;
  let inArrowsSection = false;

  for (const line of content.split('\n')) {
    if (/^arrows:\s*$/.test(line)) { inArrowsSection = true; continue; }
    if (/^[a-z][\w-]*:/.test(line) && !line.startsWith('  ')) {
      inArrowsSection = false;
      currentArrow = null;
      continue;
    }
    if (/^#/.test(line)) continue;
    if (!inArrowsSection) continue;

    const arrowMatch = line.match(/^  ([a-z][\w-]+):\s*$/);
    if (arrowMatch) {
      currentArrow = arrowMatch[1];
      arrows[currentArrow] = {};
      continue;
    }
    if (!currentArrow) continue;

    const kv = line.match(/^\s{4}(\w+):\s*(.+)/);
    if (kv) {
      let [, key, value] = kv;
      if (!/^["']/.test(value)) value = value.replace(/\s+#.*$/, ''); // a YAML comment
      value = value.replace(/^["']|["']$/g, '').trim();
      if (value === 'null') value = null;
      if (value === '[]') value = [];
      arrows[currentArrow][key] = value;
    }
  }

  return { arrows };
}

function checkArrowReferences() {
  const { arrows } = parseArrowsIndex();
  const issues = [];

  for (const [name, meta] of Object.entries(arrows)) {
    if (!meta.detail) continue;
    const detailPath = join(ARROWS_DIR, meta.detail);
    if (!existsSync(detailPath)) {
      if (meta.status === 'MERGED') continue; // a merged segment's doc may be gone
      issues.push({ arrow: name, type: 'missing_detail', path: meta.detail });
      continue;
    }

    const content = readFile(detailPath);
    if (!content) continue;

    const refPattern = /(?:^[-*]\s+|→\s+|:\s+)`?([a-zA-Z][\w./~-]+\.[a-zA-Z]+)`?/gm;
    let m;
    while ((m = refPattern.exec(content)) !== null) {
      const ref = m[1];
      if (ref.includes('://') || ref.includes('*') || ref.includes('...')) continue;
      if (ref.match(/^\d+\.\d+/) || ref.match(/^[a-z]+\.[a-z]+$/)) continue;
      if (ref.includes('/') && !fileExists(ref)) {
        issues.push({ arrow: name, type: 'broken_ref', path: ref, detail: meta.detail });
      }
    }
  }

  return { arrows, issues };
}

// ───────── 5. Staleness ─────────

function checkStaleness() {
  const { arrows } = parseArrowsIndex();
  const stale = [];
  const needsWork = [];

  for (const [name, meta] of Object.entries(arrows)) {
    const status = meta.status;
    if (status === 'UNMAPPED' || status === 'MAPPED') {
      needsWork.push({ arrow: name, status, reason: `status is ${status}` });
      continue;
    }
    if (['OBSOLETE', 'MERGED', 'OK'].includes(status)) continue;

    const last = meta.audited || meta.sampled;
    const days = daysSince(last);
    if (days > 30) {
      stale.push({ arrow: name, status, lastAudited: last || 'never', daysSince: days === Infinity ? 'never' : days });
    }
  }

  return { stale, needsWork };
}

// ───────── 6. Spec counts ─────────

function coverageSummary(specDefs, codeRefs) {
  const count = status => [...specDefs.values()].filter(v => v.status === status).length;
  return {
    total: specDefs.size,
    implemented: count('implemented'),
    deferred: count('deferred'),
    gaps: count('gap'),
    defined: count('defined'),
    codeRefsTotal: codeRefs.size,
  };
}

// ───────── Report ─────────

function section(title) {
  console.log('');
  console.log('═'.repeat(60));
  console.log(`  ${title}`);
  console.log('═'.repeat(60));
}

// IDs one line per node, for lists that can be long.
function listByNode(specs) {
  const byNode = new Map();
  for (const { id, node } of specs) byNode.set(node, [...(byNode.get(node) ?? []), id]);
  for (const [node, ids] of byNode) console.log(`    ${node}: ${ids.join(', ')}`);
}

function run() {
  console.log('LID Coherence Report');
  console.log(`Generated: ${new Date().toISOString().slice(0, 10)}`);
  console.log(`Root: ${ROOT}`);

  const mode = projectMode();
  const marked = docLines(LITE_DESIGN).some(l => NODE_MARKER.test(l.text));
  const specsInTree = walk(INTENT_DIR, '-specs.md').length > 0;
  if (!mode && marked && !existsSync(HLD)) {
    console.log('\n  No checks run. The instruction file records no mode, and docs/design.md has LID node');
    console.log('  markers. Ask whether this is a Lite project, write `- Mode:` in the `## LID` block,');
    console.log('  and run this again.');
    return;
  }
  const lite = mode === 'lite';
  if (lite) console.log('Mode: Lite (docs/design.md read as the design and the specs; no overlay checks)');
  if (lite && !existsSync(LITE_DESIGN)) {
    console.log('\n  No checks run. There is no docs/design.md, where a Lite project keeps its design.');
    return;
  }
  if (lite ? specsInTree : marked) {
    console.log(`Note: the project also has ${lite ? 'spec files under docs/intent/' : 'LID node markers in docs/design.md'}, which its mode doesn't use and which aren't read here. A move between modes may have been left part-way.`);
  }

  const nodes = collectNodes(lite);

  section('@spec Integrity');
  const { codeRefs, specDefs, reverseOrphans, uncovered } = checkSpecIntegrity(nodes);
  const misplaced = checkMisplaced(nodes);
  console.log(`  @spec annotations in code: ${codeRefs.size} unique IDs (files read: ${SOURCE_EXTENSIONS.map(e => `.${e}`).join(' ')})`);
  console.log(`  Spec definitions: ${specDefs.size} ${lite ? 'in docs/design.md' : 'across docs/intent/'}`);

  if (reverseOrphans.length) {
    console.log(`\n  Reverse orphans (${reverseOrphans.length}) — @spec cites a spec that doesn't exist:`);
    for (const { id, locations } of reverseOrphans.slice(0, 25)) {
      const loc = locations[0];
      const where = misplaced.some(m => m.id === id) ? ' — defined where no spec belongs, see below' : '';
      console.log(`    ${id}  (${loc.file}:${loc.line}${locations.length > 1 ? ` +${locations.length - 1}` : ''})${where}`);
    }
    if (reverseOrphans.length > 25) console.log(`    ... and ${reverseOrphans.length - 25} more`);
  } else {
    console.log('  No reverse orphans.');
  }

  if (uncovered.length) {
    console.log(`\n  Uncovered [ ] specs (${uncovered.length}) — gap markers with no @spec ref:`);
    for (const { id, file } of uncovered.slice(0, 25)) console.log(`    ${id}  (${file})`);
    if (uncovered.length > 25) console.log(`    ... and ${uncovered.length - 25} more`);
  }

  if (misplaced.length) {
    console.log(`\n  Requirement lines ${lite ? 'outside any marked section' : 'in a design doc'} (${misplaced.length}):`);
    for (const { id, file, line } of misplaced) console.log(`    ${id}  (${file}:${line})`);
  } else {
    console.log(`  No requirement lines ${lite ? 'outside a marked section' : 'in a design doc'}.`);
  }

  section('Implemented Specs No Test Cites');
  const { untested, markers } = checkTestsAndMarkers(nodes, specDefs, codeRefs);
  if (untested.plain.length) {
    for (const { id, file, line } of untested.plain) console.log(`    ${id}  (${file}:${line})`);
  } else {
    console.log('  None, apart from any listed below.');
  }
  if (untested.inferred.length) {
    console.log(`\n  Marked [inferred] (${untested.inferred.length}):`);
    listByNode(untested.inferred);
  }
  if (untested.confirmed.length) {
    console.log(`\n  Listed in Open Questions as confirmed and not yet tested (${untested.confirmed.length}):`);
    listByNode(untested.confirmed);
  }

  section('Still Marked [inferred]');
  for (const [name, { decisions, specs, segment }] of markers) {
    if (segment || decisions) console.log(`    ${name}: ${decisions} decision row${decisions === 1 ? '' : 's'}, ${specs} spec${specs === 1 ? '' : 's'}`);
  }

  if (!lite) reportOverlay();

  section('Spec Counts');
  const cov = coverageSummary(specDefs, codeRefs);
  console.log(`  Total specs: ${cov.total}`);
  console.log(`    [x] implemented: ${cov.implemented}`);
  console.log(`    [ ] active gap:  ${cov.gaps}`);
  console.log(`    [D] deferred:    ${cov.deferred}`);
  console.log(`    (defined, no marker): ${cov.defined}`);
  console.log(`  Unique @spec IDs in code: ${cov.codeRefsTotal}`);
  console.log('');
}

function reportOverlay() {
  section('Arrow Reference Integrity');
  const { arrows, issues } = checkArrowReferences();
  console.log(`  Arrows in index: ${Object.keys(arrows).length}`);
  if (issues.length) {
    for (const issue of issues) {
      if (issue.type === 'missing_detail') console.log(`    [MISSING] ${issue.arrow}: ${issue.path}`);
      else console.log(`    [BROKEN]  ${issue.arrow}: ${issue.path} (in ${issue.detail})`);
    }
  } else {
    console.log('  All arrow references valid.');
  }

  section('Staleness');
  const { stale, needsWork } = checkStaleness();
  if (needsWork.length) {
    console.log('  Needs work:');
    for (const w of needsWork) console.log(`    ${w.arrow}: ${w.reason}`);
  }
  if (stale.length) {
    console.log('  Stale (>30 days since audit):');
    for (const s of stale) console.log(`    ${s.arrow}: ${s.status}, ${s.lastAudited} (${s.daysSince} days)`);
  }
  if (!needsWork.length && !stale.length) console.log('  No arrow is overdue by date.');
  console.log('  (By date only: files changed since audited_sha are not checked here.)');

  const statusCounts = {};
  for (const [, meta] of Object.entries(arrows)) {
    const s = meta.status || 'UNKNOWN';
    statusCounts[s] = (statusCounts[s] || 0) + 1;
  }
  if (Object.keys(statusCounts).length) {
    console.log('\n  Status summary:');
    for (const [s, c] of Object.entries(statusCounts).sort()) console.log(`    ${s}: ${c}`);
  }
}

run();
