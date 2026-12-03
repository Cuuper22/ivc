#!/usr/bin/env python3
"""
Generate the self-contained, zero-dependency, zero-leakage offline HTML form:
  work_data/knives/human_blind_kit/blind_labeler.html
directly from the anonymized vector sheets G001-G115 in work_data/gap1/sheets/.
"""

from __future__ import annotations

import glob
import json
import re
from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parent.parent
SHEETS_GLOB = str(ROOT_PATH / "work_data/gap1/sheets/blind_sheet_*.html")
OUT_HTML = ROOT_PATH / "work_data/knives/human_blind_kit/blind_labeler.html"
OUT_HTML.parent.mkdir(parents=True, exist_ok=True)


def extract_clean_svgs() -> list[dict[str, str]]:
    svg_map: dict[str, str] = {}
    for fn in sorted(glob.glob(SHEETS_GLOB)):
        txt = Path(fn).read_text(encoding="utf-8")
        for m in re.finditer(r'<div class="lbl">(G\d{3})</div>(<svg[^>]*>.*?</svg>)', txt, re.S):
            code = m.group(1)
            raw_svg = m.group(2)
            # Extract strictly the <path d="..."/> geometry so zero extraneous tags exist
            paths = re.findall(r'<path\s+d="([^"]+)"', raw_svg)
            assert paths, f"No path found for {code}"
            svg_map[code] = paths
    assert len(svg_map) == 115, f"Expected 115 glyphs, got {len(svg_map)}"
    return [{"id": f"G{i:03d}", "paths": svg_map[f"G{i:03d}"]} for i in range(1, 116)]


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ancient Symbol Visual Recognition Study</title>
<style>
  :root {
    --bg: #f6f5f2;
    --surface: #ffffff;
    --surface-2: #f0eee9;
    --ink: #161616;
    --muted: #5c5a55;
    --border: #dcd8cf;
    --border-strong: #b8b2a6;
    --accent: #1d4ed8;
    --accent-soft: #e8effd;
    --ok: #15803d;
    --ok-soft: #e6f6ec;
    --warn: #b45309;
    --warn-soft: #fef3c7;
    --radius: 12px;
    --shadow: 0 2px 10px rgba(20, 18, 14, 0.05);
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    line-height: 1.45;
    -webkit-font-smoothing: antialiased;
  }
  .wrap {
    max-width: 1120px;
    margin: 0 auto;
    padding: 24px 18px 80px;
  }
  header.hero {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px 28px;
    box-shadow: var(--shadow);
    margin-bottom: 18px;
  }
  .eyebrow {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 6px;
  }
  h1 {
    margin: 0 0 10px;
    font-size: 26px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }
  .instructions {
    margin: 0;
    color: var(--muted);
    font-size: 15px;
    max-width: 820px;
  }
  .instructions strong { color: var(--ink); }
  .rules-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 14px;
  }
  .rule-chip {
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 5px 12px;
    font-size: 13px;
    color: var(--ink);
  }

  /* Control bar */
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 16px 20px;
    box-shadow: var(--shadow);
    margin-bottom: 18px;
  }
  .setup-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 12px;
    align-items: end;
  }
  .field label {
    display: block;
    font-size: 12px;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 4px;
  }
  .field input, .field select {
    width: 100%;
    padding: 9px 11px;
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    font-size: 14px;
    background: #fff;
    color: var(--ink);
  }
  .field input:focus, .field select:focus {
    outline: 2px solid var(--accent);
    outline-offset: 1px;
    border-color: var(--accent);
  }

  /* Sticky progress strip */
  .sticky-bar {
    position: sticky;
    top: 10px;
    z-index: 40;
    background: rgba(255, 255, 255, 0.96);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 18px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.07);
    margin-bottom: 18px;
    display: flex;
    flex-wrap: wrap;
    gap: 12px 18px;
    align-items: center;
    justify-content: space-between;
  }
  .prog-left { flex: 1 1 260px; }
  .prog-meta {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 6px;
  }
  .prog-track {
    width: 100%;
    height: 9px;
    border-radius: 999px;
    background: var(--surface-2);
    overflow: hidden;
    border: 1px solid var(--border);
  }
  .prog-fill {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, #1d4ed8, #2563eb);
    transition: width 0.2s ease;
  }
  .bar-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
  }

  /* Buttons */
  button {
    font-family: inherit;
    font-size: 13px;
    font-weight: 600;
    padding: 8px 13px;
    border-radius: 8px;
    border: 1px solid var(--border-strong);
    background: #fff;
    color: var(--ink);
    cursor: pointer;
    transition: background 0.12s, border-color 0.12s, transform 0.05s;
  }
  button:hover:not(:disabled) { background: var(--surface-2); }
  button:active:not(:disabled) { transform: translateY(1px); }
  button:disabled { opacity: 0.45; cursor: not-allowed; }
  button.primary {
    background: var(--accent);
    border-color: var(--accent);
    color: #fff;
  }
  button.primary:hover:not(:disabled) { background: #1e40af; }
  button.success {
    background: var(--ok);
    border-color: var(--ok);
    color: #fff;
  }
  button.success:hover:not(:disabled) { background: #166534; }
  button.active-tab {
    background: var(--accent-soft);
    border-color: var(--accent);
    color: var(--accent);
  }

  /* Grid of glyph cards */
  .glyph-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
    gap: 16px;
  }
  .glyph-grid.focus-mode {
    grid-template-columns: minmax(300px, 520px);
    justify-content: center;
  }
  .card {
    background: var(--surface);
    border: 1.5px solid var(--border);
    border-radius: 14px;
    padding: 15px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    gap: 10px;
    transition: border-color 0.15s, box-shadow 0.15s;
  }
  .card.answered {
    border-color: #86efac;
  }
  .card.is-abstract {
    border-color: #cbd5e1;
    background: #fafaf9;
  }
  .card-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .code-badge {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 13px;
    font-weight: 700;
    background: var(--surface-2);
    border: 1px solid var(--border);
    padding: 3px 8px;
    border-radius: 6px;
    color: var(--ink);
  }
  .status-pill {
    font-size: 11px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 999px;
    color: var(--muted);
    background: var(--surface-2);
  }
  .card.answered .status-pill {
    color: var(--ok);
    background: var(--ok-soft);
  }
  .card.is-abstract .status-pill {
    color: #475569;
    background: #e2e8f0;
  }
  .svg-box {
    display: flex;
    align-items: center;
    justify-content: center;
    background: #ffffff;
    border: 1px solid #e5e2dc;
    border-radius: 10px;
    padding: 10px;
    height: 158px;
  }
  .focus-mode .svg-box {
    height: 220px;
  }
  .svg-box svg {
    width: 134px;
    height: 134px;
    display: block;
  }
  .focus-mode .svg-box svg {
    width: 192px;
    height: 192px;
  }
  .inputs-col {
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .inputs-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
  }
  .word-input {
    width: 100%;
    padding: 8px 10px;
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    font-size: 14px;
    color: var(--ink);
    background: #fff;
  }
  .word-input.primary-word {
    border-width: 1.5px;
    font-weight: 500;
  }
  .word-input:focus {
    outline: 2px solid var(--accent);
    outline-offset: 0px;
    border-color: var(--accent);
  }
  .word-input:disabled {
    background: #f1f5f9;
    color: #94a3b8;
  }
  .card-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .abs-btn {
    font-size: 12px;
    padding: 5px 10px;
    border-radius: 7px;
    color: var(--muted);
  }
  .abs-btn.active {
    background: #334155;
    border-color: #334155;
    color: #fff;
  }
  .hint-txt {
    font-size: 11px;
    color: var(--muted);
  }

  /* Pagination */
  .pager {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-top: 20px;
    padding: 14px 18px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
  }
  .page-dots {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .page-dot {
    min-width: 34px;
    padding: 6px 8px;
    font-size: 12px;
    border-radius: 7px;
  }
  .page-dot.current {
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
  }
  .page-dot.done {
    border-color: var(--ok);
    color: var(--ok);
    background: var(--ok-soft);
  }
  .page-dot.current.done {
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
  }

  /* Export section */
  .export-box {
    margin-top: 24px;
    background: var(--surface);
    border: 1.5px solid var(--border-strong);
    border-radius: 14px;
    padding: 20px 22px;
    box-shadow: var(--shadow);
  }
  .export-box h2 {
    margin: 0 0 8px;
    font-size: 19px;
  }
  .hash-box {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 12.5px;
    word-break: break-all;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    margin: 12px 0;
  }
  .export-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
  }
  .toast {
    position: fixed;
    bottom: 20px;
    right: 20px;
    background: #111827;
    color: #fff;
    padding: 10px 16px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 600;
    box-shadow: 0 8px 24px rgba(0,0,0,0.2);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease;
    z-index: 100;
  }
  .toast.show { opacity: 1; }
  .muted-note { font-size: 13px; color: var(--muted); }
  input[type="file"].hidden-file { display: none; }
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="eyebrow">Visual Perception Study &bull; 115 Black-and-White Shapes</div>
    <h1>Ancient Symbol Visual Recognition Study</h1>
    <p class="instructions">
      Look at each black-and-white shape and type <strong>1 to 3 plain English concrete objects</strong> it looks like
      (for example: <em>cup, fish, ladder, bird, bow, tree, wheel, jar</em>), or leave blank / click
      <strong>Purely abstract</strong> if you do not see a recognizable object.
      Give your immediate visual impression — there are no right or wrong answers, and everything is saved automatically in your browser.
    </p>
    <div class="rules-row">
      <span class="rule-chip">1&ndash;3 concrete nouns per shape</span>
      <span class="rule-chip">Leave blank or mark abstract if unclear</span>
      <span class="rule-chip">Auto-saves locally (works 100% offline)</span>
      <span class="rule-chip">~8&ndash;12 minutes total</span>
    </div>
  </header>

  <section class="panel">
    <div class="setup-grid">
      <div class="field">
        <label for="raterId">Participant ID / Nickname (required for export)</label>
        <input id="raterId" type="text" placeholder="e.g. R01 or Alex" maxlength="40" autocomplete="off">
      </div>
      <div class="field">
        <label for="nativeLang">Native Language (optional)</label>
        <input id="nativeLang" type="text" placeholder="e.g. English, Spanish" maxlength="40" autocomplete="off">
      </div>
      <div class="field">
        <label for="viewMode">Display Mode</label>
        <select id="viewMode">
          <option value="batch15">Grid — 15 shapes per page (8 pages)</option>
          <option value="batch10">Grid — 10 shapes per page (12 pages)</option>
          <option value="focus1">Focus — 1 shape at a time (Enter = next)</option>
          <option value="all">All 115 shapes on one page</option>
        </select>
      </div>
      <div class="field">
        <label for="filterMode">Show Shapes</label>
        <select id="filterMode">
          <option value="all">All 115 shapes</option>
          <option value="unanswered">Only unanswered shapes</option>
        </select>
      </div>
    </div>
  </section>

  <div class="sticky-bar">
    <div class="prog-left">
      <div class="prog-meta">
        <span id="progText">0 / 115 reviewed (0 concrete, 0 abstract)</span>
        <span id="progPct">0%</span>
      </div>
      <div class="prog-track"><div class="prog-fill" id="progFill"></div></div>
    </div>
    <div class="bar-actions">
      <button type="button" id="btnShuffleOrder" title="Randomize presentation order (saved automatically)">Shuffle Order</button>
      <button type="button" id="btnScrollExport" class="primary">Finish &amp; Export JSON</button>
    </div>
  </div>

  <main id="glyphContainer" class="glyph-grid" aria-live="polite"></main>

  <nav class="pager" id="pagerBar">
    <button type="button" id="btnPrev">&larr; Previous</button>
    <div class="page-dots" id="pageDots"></div>
    <button type="button" id="btnNext">Next &rarr;</button>
  </nav>

  <section class="export-box" id="exportSection">
    <h2>Export Completed Responses</h2>
    <p class="muted-note" id="exportSummary">
      When you have reviewed the shapes, enter your Participant ID above and download your JSON file.
      The cryptographic SHA-256 checksum below uniquely fingerprints your submission.
    </p>
    <div class="hash-box">
      <strong>Payload SHA-256:</strong> <span id="sha256Display">computing...</span>
    </div>
    <div class="export-actions">
      <button type="button" id="btnDownload" class="success">Download JSON File</button>
      <button type="button" id="btnCopyJson">Copy JSON to Clipboard</button>
      <button type="button" id="btnImportJson">Load Saved JSON</button>
      <input type="file" id="fileImport" class="hidden-file" accept=".json,application/json">
      <button type="button" id="btnReset" style="margin-left:auto;color:#991b1b;border-color:#fca5a5;">Clear All Answers</button>
    </div>
  </section>
</div>

<div class="toast" id="toast"></div>

<script>
"use strict";

const GLYPHS = __GLYPHS_JSON__;
const STORAGE_KEY = "symbol_visual_study_v1";
const PROTOCOL_VERSION = "human_blind_visual_v1.0";

// Pure-JS SHA-256 (works 100% offline even on file:// origins where crypto.subtle may be unavailable)
function sha256Hex(str) {
  const utf8 = new TextEncoder().encode(str);
  const K = new Uint32Array([
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
  ]);
  const H = new Uint32Array([
    0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19
  ]);
  const bitLen = utf8.length * 8;
  const paddedLen = Math.ceil((utf8.length + 9) / 64) * 64;
  const buf = new Uint8Array(paddedLen);
  buf.set(utf8);
  buf[utf8.length] = 0x80;
  const dv = new DataView(buf.buffer);
  dv.setUint32(paddedLen - 8, Math.floor(bitLen / 0x100000000), false);
  dv.setUint32(paddedLen - 4, bitLen >>> 0, false);

  const W = new Uint32Array(64);
  for (let off = 0; off < paddedLen; off += 64) {
    for (let i = 0; i < 16; i++) W[i] = dv.getUint32(off + i * 4, false);
    for (let i = 16; i < 64; i++) {
      const s0 = ((W[i-15]>>>7)|(W[i-15]<<25)) ^ ((W[i-15]>>>18)|(W[i-15]<<14)) ^ (W[i-15]>>>3);
      const s1 = ((W[i-2]>>>17)|(W[i-2]<<15)) ^ ((W[i-2]>>>19)|(W[i-2]<<13)) ^ (W[i-2]>>>10);
      W[i] = (W[i-16] + s0 + W[i-7] + s1) >>> 0;
    }
    let a=H[0], b=H[1], c=H[2], d=H[3], e=H[4], f=H[5], g=H[6], h=H[7];
    for (let i = 0; i < 64; i++) {
      const S1 = ((e>>>6)|(e<<26)) ^ ((e>>>11)|(e<<21)) ^ ((e>>>25)|(e<<7));
      const ch = (e & f) ^ ((~e) & g);
      const t1 = (h + S1 + ch + K[i] + W[i]) >>> 0;
      const S0 = ((a>>>2)|(a<<30)) ^ ((a>>>13)|(a<<19)) ^ ((a>>>22)|(a<<10));
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;
      h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
    }
    H[0]=(H[0]+a)>>>0; H[1]=(H[1]+b)>>>0; H[2]=(H[2]+c)>>>0; H[3]=(H[3]+d)>>>0;
    H[4]=(H[4]+e)>>>0; H[5]=(H[5]+f)>>>0; H[6]=(H[6]+g)>>>0; H[7]=(H[7]+h)>>>0;
  }
  return Array.from(H).map(x => x.toString(16).padStart(8, "0")).join("");
}

function defaultState() {
  return {
    rater_id: "",
    native_language: "",
    started_at: new Date().toISOString(),
    view_mode: "batch15",
    filter_mode: "all",
    page: 0,
    order: GLYPHS.map(g => g.id),
    order_shuffled: false,
    responses: {}
  };
}

let state = loadState();
const GLYPH_BY_ID = Object.fromEntries(GLYPHS.map(g => [g.id, g]));

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaultState();
    const parsed = JSON.parse(raw);
    const base = defaultState();
    return {
      ...base,
      ...parsed,
      order: Array.isArray(parsed.order) && parsed.order.length === GLYPHS.length ? parsed.order : base.order,
      responses: parsed.responses && typeof parsed.responses === "object" ? parsed.responses : {}
    };
  } catch (e) {
    return defaultState();
  }
}

function saveState() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch (e) {}
  updateProgressAndHash();
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => el.classList.remove("show"), 2600);
}

function getResp(id) {
  const r = state.responses[id];
  if (!r) return { w1: "", w2: "", w3: "", abstract: false, updated_at: null };
  return { w1: r.w1 || "", w2: r.w2 || "", w3: r.w3 || "", abstract: !!r.abstract, updated_at: r.updated_at || null };
}

function cleanWords(r) {
  if (r.abstract) return [];
  const raw = [r.w1, r.w2, r.w3].join(",");
  const toks = raw.split(/[,;/|]+/).map(s => s.trim().toLowerCase()).filter(Boolean);
  const out = [];
  for (const t of toks) {
    const cleaned = t.replace(/[^a-z\s-]/g, "").trim();
    if (cleaned && !out.includes(cleaned)) out.push(cleaned);
    if (out.length >= 3) break;
  }
  return out;
}

function isAnswered(id) {
  const r = getResp(id);
  return r.abstract || cleanWords(r).length > 0;
}

function getFilteredIds() {
  if (state.filter_mode === "unanswered") {
    return state.order.filter(id => !isAnswered(id));
  }
  return state.order.slice();
}

function getPageSize() {
  if (state.view_mode === "batch15") return 15;
  if (state.view_mode === "batch10") return 10;
  if (state.view_mode === "focus1") return 1;
  return GLYPHS.length;
}

function buildCanonicalPayload() {
  const raterClean = (state.rater_id || "").trim() || "ANONYMOUS";
  const responsesObj = {};
  let nConcrete = 0, nAbstract = 0, nBlank = 0;
  for (const g of GLYPHS) {
    const r = getResp(g.id);
    const words = cleanWords(r);
    if (r.abstract) {
      nAbstract++;
      responsesObj[g.id] = { words: [], abstract: true, updated_at: r.updated_at };
    } else if (words.length > 0) {
      nConcrete++;
      responsesObj[g.id] = { words, abstract: false, updated_at: r.updated_at };
    } else {
      nBlank++;
      responsesObj[g.id] = { words: [], abstract: false, updated_at: r.updated_at };
    }
  }
  return {
    protocol: PROTOCOL_VERSION,
    rater_id: raterClean,
    native_language: (state.native_language || "").trim(),
    started_at: state.started_at,
    presentation_order_shuffled: !!state.order_shuffled,
    presentation_order: state.order.slice(),
    n_glyphs: GLYPHS.length,
    summary: { concrete: nConcrete, abstract: nAbstract, blank: nBlank },
    responses: responsesObj
  };
}

function buildExportBundle() {
  const payload = buildCanonicalPayload();
  const canonicalStr = JSON.stringify(payload);
  const hash = sha256Hex(canonicalStr);
  return {
    ...payload,
    exported_at: new Date().toISOString(),
    payload_sha256: hash
  };
}

function updateProgressAndHash() {
  let concrete = 0, abs = 0;
  for (const g of GLYPHS) {
    const r = getResp(g.id);
    if (r.abstract) abs++;
    else if (cleanWords(r).length > 0) concrete++;
  }
  const reviewed = concrete + abs;
  const pct = Math.round((reviewed / GLYPHS.length) * 100);
  document.getElementById("progText").textContent =
    `${reviewed} / ${GLYPHS.length} reviewed (${concrete} concrete, ${abs} abstract)`;
  document.getElementById("progPct").textContent = `${pct}%`;
  document.getElementById("progFill").style.width = `${pct}%`;

  const payload = buildCanonicalPayload();
  const hash = sha256Hex(JSON.stringify(payload));
  document.getElementById("sha256Display").textContent = hash;
  document.getElementById("exportSummary").textContent =
    reviewed === GLYPHS.length
      ? `All ${GLYPHS.length} shapes reviewed (${concrete} concrete, ${abs} abstract). Ready to download!`
      : `${reviewed} of ${GLYPHS.length} shapes reviewed so far (${GLYPHS.length - reviewed} left blank, which will be treated as abstract/unlabeled). You can export anytime.`;
}

function makeGlyphSvg(g) {
  const pathHtml = g.paths.map(d => `<path d="${d}" fill="#111111"/>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Shape ${g.id}">` +
         `<g transform="translate(8,8) scale(0.84)">${pathHtml}</g></svg>`;
}

function render() {
  document.getElementById("raterId").value = state.rater_id;
  document.getElementById("nativeLang").value = state.native_language;
  document.getElementById("viewMode").value = state.view_mode;
  document.getElementById("filterMode").value = state.filter_mode;

  const ids = getFilteredIds();
  const pageSize = getPageSize();
  const totalPages = Math.max(1, Math.ceil(ids.length / pageSize));
  if (state.page >= totalPages) state.page = totalPages - 1;
  if (state.page < 0) state.page = 0;

  const container = document.getElementById("glyphContainer");
  container.className = state.view_mode === "focus1" ? "glyph-grid focus-mode" : "glyph-grid";
  container.innerHTML = "";

  if (ids.length === 0) {
    container.innerHTML = `<div class="panel" style="grid-column:1/-1;text-align:center;padding:36px;">
      <strong>Every shape has been reviewed!</strong><br>
      <span class="muted-note">Switch "Show Shapes" back to "All 115 shapes" to review your entries, or export your JSON below.</span>
    </div>`;
  } else {
    const start = state.page * pageSize;
    const slice = ids.slice(start, start + pageSize);
    for (const id of slice) {
      const g = GLYPH_BY_ID[id];
      const r = getResp(id);
      const words = cleanWords(r);
      const card = document.createElement("article");
      card.className = "card" + (r.abstract ? " is-abstract" : (words.length ? " answered" : ""));
      card.dataset.glyphId = id;

      const statusTxt = r.abstract ? "Abstract" : (words.length ? `${words.length} noun${words.length > 1 ? "s" : ""}` : "Pending");
      card.innerHTML = `
        <div class="card-head">
          <span class="code-badge">${id}</span>
          <span class="status-pill">${statusTxt}</span>
        </div>
        <div class="svg-box">${makeGlyphSvg(g)}</div>
        <div class="inputs-col">
          <input class="word-input primary-word" data-field="w1" type="text" placeholder="1st object (e.g. cup, bird, tree)" value="${escapeAttr(r.w1)}" ${r.abstract ? "disabled" : ""} autocomplete="off">
          <div class="inputs-row">
            <input class="word-input" data-field="w2" type="text" placeholder="2nd (optional)" value="${escapeAttr(r.w2)}" ${r.abstract ? "disabled" : ""} autocomplete="off">
            <input class="word-input" data-field="w3" type="text" placeholder="3rd (optional)" value="${escapeAttr(r.w3)}" ${r.abstract ? "disabled" : ""} autocomplete="off">
          </div>
        </div>
        <div class="card-foot">
          <button type="button" class="abs-btn ${r.abstract ? "active" : ""}">Purely abstract</button>
          <span class="hint-txt">1&ndash;3 concrete objects</span>
        </div>
      `;

      const inputs = card.querySelectorAll(".word-input");
      const pill = card.querySelector(".status-pill");
      const absBtn = card.querySelector(".abs-btn");

      inputs.forEach((inp, idx) => {
        inp.addEventListener("input", () => {
          const cur = getResp(id);
          cur[inp.dataset.field] = inp.value;
          cur.abstract = false;
          cur.updated_at = new Date().toISOString();
          state.responses[id] = cur;
          const ws = cleanWords(cur);
          card.className = "card" + (ws.length ? " answered" : "");
          pill.textContent = ws.length ? `${ws.length} noun${ws.length > 1 ? "s" : ""}` : "Pending";
          saveState();
        });
        inp.addEventListener("keydown", (ev) => {
          if (ev.key === "Enter") {
            ev.preventDefault();
            if (state.view_mode === "focus1") {
              if (state.page < totalPages - 1) {
                state.page++;
                saveState();
                render();
                const firstInp = container.querySelector(".primary-word");
                if (firstInp && !firstInp.disabled) firstInp.focus();
              }
            } else {
              const allPrimary = Array.from(container.querySelectorAll(".primary-word"));
              const curCardIdx = allPrimary.indexOf(card.querySelector(".primary-word"));
              if (curCardIdx >= 0 && curCardIdx + 1 < allPrimary.length) {
                allPrimary[curCardIdx + 1].focus();
              }
            }
          }
        });
      });

      absBtn.addEventListener("click", () => {
        const cur = getResp(id);
        cur.abstract = !cur.abstract;
        if (cur.abstract) { cur.w1 = ""; cur.w2 = ""; cur.w3 = ""; }
        cur.updated_at = new Date().toISOString();
        state.responses[id] = cur;
        saveState();
        render();
        if (state.view_mode === "focus1" && cur.abstract && state.page < totalPages - 1) {
          state.page++;
          saveState();
          render();
        }
      });

      container.appendChild(card);
    }
  }

  // Render pagination
  const pager = document.getElementById("pagerBar");
  if (totalPages <= 1) {
    pager.style.display = "none";
  } else {
    pager.style.display = "flex";
    document.getElementById("btnPrev").disabled = state.page === 0;
    document.getElementById("btnNext").disabled = state.page >= totalPages - 1;
    const dots = document.getElementById("pageDots");
    dots.innerHTML = "";
    if (totalPages <= 15) {
      for (let p = 0; p < totalPages; p++) {
        const pgSlice = ids.slice(p * pageSize, (p + 1) * pageSize);
        const allDone = pgSlice.length > 0 && pgSlice.every(isAnswered);
        const b = document.createElement("button");
        b.type = "button";
        b.className = "page-dot" + (p === state.page ? " current" : "") + (allDone ? " done" : "");
        b.textContent = String(p + 1);
        b.addEventListener("click", () => {
          state.page = p;
          saveState();
          render();
          window.scrollTo({ top: 0, behavior: "smooth" });
        });
        dots.appendChild(b);
      }
    } else {
      const span = document.createElement("span");
      span.className = "muted-note";
      span.style.fontWeight = "600";
      span.textContent = `Shape ${state.page + 1} of ${totalPages}`;
      dots.appendChild(span);
    }
  }

  updateProgressAndHash();
}

function escapeAttr(s) {
  return String(s || "").replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// Event bindings
document.getElementById("raterId").addEventListener("input", (e) => {
  state.rater_id = e.target.value;
  saveState();
});
document.getElementById("nativeLang").addEventListener("input", (e) => {
  state.native_language = e.target.value;
  saveState();
});
document.getElementById("viewMode").addEventListener("change", (e) => {
  state.view_mode = e.target.value;
  state.page = 0;
  saveState();
  render();
});
document.getElementById("filterMode").addEventListener("change", (e) => {
  state.filter_mode = e.target.value;
  state.page = 0;
  saveState();
  render();
});
document.getElementById("btnPrev").addEventListener("click", () => {
  if (state.page > 0) { state.page--; saveState(); render(); window.scrollTo({ top: 0, behavior: "smooth" }); }
});
document.getElementById("btnNext").addEventListener("click", () => {
  state.page++; saveState(); render(); window.scrollTo({ top: 0, behavior: "smooth" });
});
document.getElementById("btnScrollExport").addEventListener("click", () => {
  document.getElementById("exportSection").scrollIntoView({ behavior: "smooth" });
});
document.getElementById("btnShuffleOrder").addEventListener("click", () => {
  const arr = state.order.slice();
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  state.order = arr;
  state.order_shuffled = true;
  state.page = 0;
  saveState();
  render();
  showToast("Display order randomized (your answers are preserved).");
});

document.getElementById("btnDownload").addEventListener("click", () => {
  const rid = (state.rater_id || "").trim();
  if (!rid) {
    document.getElementById("raterId").focus();
    showToast("Please enter a Participant ID / Nickname before downloading.");
    return;
  }
  const safeId = rid.replace(/[^a-zA-Z0-9_-]/g, "_").slice(0, 32) || "rater";
  const bundle = buildExportBundle();
  const blob = new Blob([JSON.stringify(bundle, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `blind_human_${safeId}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  showToast(`Downloaded blind_human_${safeId}.json`);
});

document.getElementById("btnCopyJson").addEventListener("click", async () => {
  const bundle = buildExportBundle();
  const txt = JSON.stringify(bundle, null, 2);
  try {
    await navigator.clipboard.writeText(txt);
    showToast("Copied JSON to clipboard.");
  } catch (e) {
    const ta = document.createElement("textarea");
    ta.value = txt;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
    showToast("Copied JSON to clipboard.");
  }
});

document.getElementById("btnImportJson").addEventListener("click", () => {
  document.getElementById("fileImport").click();
});
document.getElementById("fileImport").addEventListener("change", (ev) => {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const obj = JSON.parse(String(reader.result));
      if (!obj || !obj.responses) throw new Error("Invalid file");
      state.rater_id = obj.rater_id || "";
      state.native_language = obj.native_language || "";
      state.started_at = obj.started_at || state.started_at;
      state.responses = {};
      for (const [gid, entry] of Object.entries(obj.responses)) {
        const ws = Array.isArray(entry.words) ? entry.words : [];
        state.responses[gid] = {
          w1: ws[0] || "", w2: ws[1] || "", w3: ws[2] || "",
          abstract: !!entry.abstract,
          updated_at: entry.updated_at || null
        };
      }
      saveState();
      render();
      showToast("Loaded responses from JSON.");
    } catch (e) {
      showToast("Could not read JSON file.");
    }
  };
  reader.readAsText(file);
});

document.getElementById("btnReset").addEventListener("click", () => {
  if (!confirm("Erase all saved answers in this browser?")) return;
  state = defaultState();
  saveState();
  render();
  showToast("All answers cleared.");
});

// Expose deterministic helpers for automated verification
window.__BLIND_STUDY__ = {
  getGlyphCount: () => GLYPHS.length,
  buildExportBundle,
  buildCanonicalPayload,
  sha256Hex
};

render();
</script>
</body>
</html>
"""


def main() -> None:
    glyphs = extract_clean_svgs()
    glyphs_json = json.dumps(glyphs, separators=(",", ":"))
    html = HTML_TEMPLATE.replace("__GLYPHS_JSON__", glyphs_json)

    # Zero-leakage audit: strip SVG path data (which contains coordinates like M77) before checking text
    html_no_paths = re.sub(r'"paths":\[[^\]]*\]', '"paths":[]', html)
    forbidden = [
        "indus", "india", "harappa", "mohenjo", "dravid", "tamil", "sanskrit", "munda",
        "sumer", "elam", "akkad", "burush", "parpola", "mahadevan", "wells", "fairservis",
        "icit", "archaeolog", "decipher", "rebus", "seal", "bronze age", "pakistan", "south asia",
    ]
    found_leaks = [w for w in forbidden if w in html_no_paths.lower()]
    assert not found_leaks, f"LEAKAGE DETECTED in blind_labeler.html: {found_leaks}"

    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes, {len(glyphs)} glyphs, 0 leakage terms).")


if __name__ == "__main__":
    main()
