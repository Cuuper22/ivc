/* =========================================================================
   IVC Decipherment · Visual-First Guide & Interactive Audit Lab (docs/app.js)
   Renders real vector Indus glyphs (window.IVC_GLYPHS) and real CISI / Bisht
   excavation photographs (window.IVC_DATA.photos) everywhere a sign or
   artifact is discussed. Zero external dependencies.
   ========================================================================= */
(() => {
  "use strict";

  const D = window.IVC_DATA;
  const G = window.IVC_GLYPHS || {};
  if (!D) {
    console.error("IVC_DATA missing. Run python3 work_scripts/build_docs_site.py");
    return;
  }

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const reducedMotion =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function uiIcon(name) {
    const paths = {
      search: '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.35-4.35"/><path d="M11 8v6M8 11h6"/>',
      camera: '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
      flip: '<path d="M7 16V4m0 0L3 8m4-4l4 4M17 8v12m0 0l4-4m-4 4l-4-4"/>',
      play: '<polygon points="6 4 20 12 6 20 6 4"/>',
      pause: '<rect x="6" y="4" width="4" height="16"/><rect x="14" y="4" width="4" height="16"/>',
      close: '<path d="M18 6L6 18M6 6l12 12"/>',
    };
    return `<svg class="ui-ico" viewBox="0 0 24 24" aria-hidden="true">${paths[name] || ""}</svg>`;
  }

  function fmtP(p) {
    if (p == null || Number.isNaN(Number(p))) return "-";
    const v = Number(p);
    if (v === 0) return "< 0.0002";
    if (v < 0.0001) {
      const [m, e] = v.toExponential(2).split("e");
      return `${m}×10<sup>${Number(e)}</sup>`;
    }
    if (v < 0.01) return v.toFixed(4);
    return v.toFixed(3);
  }

  function fmtPText(p) {
    if (p == null || Number.isNaN(Number(p))) return "-";
    const v = Number(p);
    if (v < 0.0001) return v.toExponential(2);
    if (v < 0.01) return v.toFixed(4);
    return v.toFixed(3);
  }

  // Build quick sign lookup map from the 272-sign glossary (+ special monument/structural signs)
  const SIGN_MAP = new Map();
  (D.glossary || []).forEach((g) => SIGN_MAP.set(String(g.id), g));
  if (!SIGN_MAP.has("611")) {
    SIGN_MAP.set("611", { id: "611", m77: "M256", sound: "*nukam/*kuṭai", gloss: "gate-portal lintel", dom: "Architecture", wave: "Key8A", n: 14 });
  }
  if (!SIGN_MAP.has("645")) {
    SIGN_MAP.set("645", { id: "645", m77: "M137", sound: "*kaṭa/*kaṭam", gloss: "passage-tax tally", dom: "Tax/Toll", wave: "Key8A", n: 22 });
  }
  if (!SIGN_MAP.has("824")) {
    SIGN_MAP.set("824", { id: "824", m77: "M373", sound: "*kāṇam/*nāl", gloss: "4-share / split sign", dom: "Share", wave: "Key8A", n: 64 });
  }

  function normSignCode(code) {
    const clean = String(code ?? "").trim().replace(/\?+$/, "");
    if (G[clean]) return clean;
    const base = clean.replace(/[a-zA-Z]+$/, "");
    if (G[base]) return base;
    return clean;
  }

  function glyphSvg(code, sizeCls = "md", extraAttr = "") {
    const key = normSignCode(code);
    const dPath = G[key];
    const g = SIGN_MAP.get(String(code).replace(/\?+$/, "")) || SIGN_MAP.get(key);
    const title = g
      ? `${g.sound}: ${g.gloss} (ICIT ${code})`
      : `Indus sign ${code}`;
    if (!dPath) {
      return `<span class="mono" title="${esc(title)}" style="font-size:0.75em;opacity:0.8">[${esc(code)}]</span>`;
    }
    return `<svg class="indus-glyph ${sizeCls}" viewBox="0 0 100 100" role="img" aria-label="${esc(title)}" ${extraAttr}><title>${esc(title)}</title><path d="${dPath}"/></svg>`;
  }

  function inlineGlyphBadge(code, customLabel = null) {
    const clean = String(code).replace(/\?+$/, "");
    const g = SIGN_MAP.get(clean) || SIGN_MAP.get(normSignCode(clean));
    const lbl = customLabel || (g ? `${g.sound} (${g.gloss.split(/[(/,;]/)[0].trim()})` : `Sign ${clean}`);
    const title = g ? `${g.sound} · ${g.gloss} · Catalogue ID ${clean} (${g.m77 || ""})` : `Catalogue ID ${clean}`;
    return `<span class="g-inline" data-inspect-sign="${esc(clean)}" title="${esc(title)}">${glyphSvg(clean, "sm")}<span>${esc(lbl)}</span></span>`;
  }

  // Replace standalone 3-digit known sign IDs in arch-lock / null labels with inline glyphs
  function enhanceInlineSignCodes(text) {
    let out = esc(text);
    // Match 3-digit tokens like 692, 585, 824a, 923, 341, 407, 405, 890, 167, 868 when in our glyph set
    out = out.replace(/\b(\d{3}[ab]?)\b/g, (match, code) => {
      const k = normSignCode(code);
      if (!G[k] || !SIGN_MAP.has(code) && !SIGN_MAP.has(k)) return match;
      const g = SIGN_MAP.get(code) || SIGN_MAP.get(k);
      // Avoid converting counts like 500 or years unless clearly a known sign in SIGN_MAP with glyph
      const title = g ? `${g.sound} · ${g.gloss} (ICIT ${code})` : `Sign ${code}`;
      return `<span class="g-inline" data-inspect-sign="${esc(code)}" title="${esc(title)}">${glyphSvg(code, "sm")}<span class="g-id">${esc(code)}</span></span>`;
    });
    return out;
  }

  // Brand icon = real Indus jar-house glyph (740)
  const brandGlyph = $("#brandGlyph");
  if (brandGlyph) brandGlyph.innerHTML = glyphSvg("740", "md");

  // Hydrate all static <span data-glyph="XXX"></span> placeholders in index.html
  $$("[data-glyph]").forEach((el) => {
    const code = el.dataset.glyph;
    el.outerHTML = inlineGlyphBadge(code);
  });

  /* =========================================================================
     MUSEUM PHOTO LIGHTBOX MODAL
     ========================================================================= */
  const lightbox = $("#photoLightbox");
  const lbTitle = $("#lbTitle");
  const lbImg = $("#lbImg");
  const lbControls = $("#lbControls");
  const lbGlyphs = $("#lbGlyphs");
  const lbCaption = $("#lbCaption");
  const lbCredit = $("#lbCredit");
  const PHOTOS = D.photos || {};

  function openLightbox({ title, photoKeys, labels, signs, caption }) {
    if (!lightbox || !photoKeys || !photoKeys.length) return;
    let activeIdx = 0;

    function showIdx(idx) {
      activeIdx = idx;
      const pk = photoKeys[idx];
      const meta = PHOTOS[pk];
      if (!meta) return;
      lbImg.src = meta.src;
      lbImg.alt = meta.caption || title;
      lbCaption.textContent = caption || meta.caption || "";
      lbCredit.textContent = `Source: ${meta.credit || "CISI / ASI"}`;
      $$(".lb-sw-btn", lbControls).forEach((b, i) => b.classList.toggle("active", i === idx));
    }

    lbTitle.textContent = title || "Excavated Artifact";
    if (photoKeys.length > 1) {
      lbControls.innerHTML = photoKeys
        .map(
          (_, i) =>
            `<button type="button" class="tab-btn lb-sw-btn ${i === 0 ? "active" : ""}" data-i="${i}">${esc((labels && labels[i]) || `View ${i + 1}`)}</button>`
        )
        .join("");
      lbControls.onclick = (e) => {
        const b = e.target.closest(".lb-sw-btn");
        if (b) showIdx(Number(b.dataset.i));
      };
    } else {
      lbControls.innerHTML = "";
    }

    if (signs && signs.length) {
      lbGlyphs.style.display = "grid";
      lbGlyphs.innerHTML = signs
        .map((code, i) => {
          const g = SIGN_MAP.get(String(code)) || SIGN_MAP.get(normSignCode(code));
          return `
          <div class="decode-tile lit">
            <div class="glyph-box">${glyphSvg(code, "md")}</div>
            <span class="root">${esc(g ? g.sound : code)}</span>
            <span class="gloss">${esc(g ? g.gloss.split(/[(/,;]/)[0].trim() : "")}</span>
            <span class="code">#${i + 1} · ${esc(code)}</span>
          </div>`;
        })
        .join("");
    } else {
      lbGlyphs.style.display = "none";
      lbGlyphs.innerHTML = "";
    }

    showIdx(0);
    lightbox.classList.add("open");
  }

  function closeLightbox() {
    lightbox?.classList.remove("open");
  }
  $("#lbCloseBtn")?.addEventListener("click", closeLightbox);
  lightbox?.addEventListener("click", (e) => {
    if (e.target === lightbox) closeLightbox();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeLightbox();
  });

  // Global click delegation for any inline glyph badge to jump/show inspector tooltip
  document.addEventListener("click", (e) => {
    const badge = e.target.closest("[data-inspect-sign]");
    if (!badge) return;
    const code = badge.dataset.inspectSign;
    const g = SIGN_MAP.get(code) || SIGN_MAP.get(normSignCode(code));
    const insp = $("#signInspector");
    if (insp && g) {
      insp.style.display = "flex";
      insp.style.alignItems = "center";
      insp.style.gap = "0.85rem";
      insp.innerHTML = `
        <div style="color:var(--patina)">${glyphSvg(code, "lg")}</div>
        <div>
          <strong style="color:var(--gold)">${esc(g.sound)}</strong> · Meaning: <strong>${esc(g.gloss)}</strong><br/>
          <span style="color:var(--muted)">Domain: ${esc(g.dom)} · Wave: ${esc(g.wave)} · Corpus freq: ${g.n || "-"} · Catalogue: ICIT ${esc(g.id)} / ${esc(g.m77 || "-")}</span>
        </div>`;
    }
  });

  /* =========================================================================
     0. CHROME: SCROLL PROGRESS, REVEAL OBSERVER, NAV HIGHLIGHT, EXPERT MODE
     ========================================================================= */
  const progressBar = $("#progress");
  const navLinks = $$(".nav-links a");
  const sections = navLinks
    .map((a) => ({ a, el: $(a.getAttribute("href")) }))
    .filter((x) => x.el);

  function updateScroll() {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    const pct = h > 0 ? Math.min(100, Math.max(0, (window.scrollY / h) * 100)) : 0;
    if (progressBar) progressBar.style.width = `${pct}%`;

    const mid = window.scrollY + window.innerHeight * 0.35;
    let activeId = null;
    for (const s of sections) {
      if (s.el.offsetTop <= mid) activeId = s.el.id;
    }
    navLinks.forEach((a) => {
      a.classList.toggle("active", a.getAttribute("href") === `#${activeId}`);
    });
  }
  window.addEventListener("scroll", updateScroll, { passive: true });
  updateScroll();

  if ("IntersectionObserver" in window && !reducedMotion) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: "0px 0px -30px 0px" }
    );
    $$(".reveal").forEach((el) => io.observe(el));
  } else {
    $$(".reveal").forEach((el) => el.classList.add("in"));
  }

  const expertToggle = $("#expertToggle");
  if (expertToggle) {
    expertToggle.addEventListener("click", () => {
      const on = document.body.classList.toggle("expert-mode");
      expertToggle.setAttribute("aria-pressed", String(on));
      expertToggle.classList.toggle("on", on);
      expertToggle.textContent = on ? "Expert stats: on" : "Expert stats: off";
    });
  }

  /* =========================================================================
     HERO KPI STRIP
     ========================================================================= */
  const heroKpis = $("#heroKpis");
  if (heroKpis) {
    const m = D.meta || {};
    const t1 = D.tiers?.tier1 || {};
    const kpis = [
      { v: `${t1.n_signs || 89} / ${m.locked_signs || 272}`, l: "Tier-1 core / total locked signs" },
      { v: `${m.token_coverage_pct || 93.29}%`, l: "Intact token coverage" },
      { v: `${m.unseen_token_pct || 96.44}%`, l: "Unseen holdout coverage" },
      { v: "2.13×10⁻¹⁰", l: "6-wave disjoint Fisher P" },
      { v: "r = +0.986", l: "Blade mass & jar vol (+0.987)" },
    ];
    heroKpis.innerHTML = kpis
      .map(
        (k) =>
          `<div class="kpi"><span class="v">${k.v}</span><span class="l">${esc(k.l)}</span></div>`
      )
      .join("");
  }

  /* =========================================================================
     ACT 1: REAL EXCAVATED PHOTO 3D SEAL STAMPER
     ========================================================================= */
  const STAMP_PRESETS = [
    {
      label: "Mohenjo-daro M-651 (Unicorn Seal)",
      id: "M-651",
      site: "Mohenjo-daro · 1,568 mm² steatite",
      title: "Mohenjo-daro Square Unicorn Seal M-651",
      explain:
        "Real pair of CISI Vol. 2 photographs: the original carved soapstone (unicorn facing left, wheel sign on left) flips in clay to the upright embossed impression (unicorn facing right, reading right-to-left).",
      stoneKey: "M-651_stone",
      clayKey: "M-651_clay",
      wide: false,
      // Measured directly off CISI Vol. 2 photographs [left%, top%, width%, height%]
      clayBoxes: [
        [67, 2, 22, 27], [56, 2, 11, 15], [41, 2, 15, 26], [26, 2, 15, 27], [17, 2, 10, 27], [7, 2, 11, 27],
      ],
      stoneBoxes: [
        [10, 3, 22, 27], [32, 3, 10, 15], [42, 3, 16, 27], [58, 3, 15, 27], [73, 3, 10, 27], [83, 3, 13, 27],
      ],
      signs: [
        { code: "820", root: "*kāl", gloss: "Quarter / Ward" },
        { code: "002", root: "*iru", gloss: "Two Shares" },
        { code: "240", root: "*cūṭu-mīṉ", gloss: "Rayed-Star" },
        { code: "220", root: "*mīṉ", gloss: "Star-Clan" },
        { code: "717", root: "*aṭi", gloss: "Foundational / Base" },
        { code: "740", root: "*kuṭi", gloss: "House / Lineage" },
      ],
      translation:
        "“2 quarter-shares: Of the Rayed-Star, Star-Clan Foundational House (*aṭikkuṭi).”",
    },
    {
      label: "Harappa H-134 (Orion Weaving Bar Seal)",
      id: "H-134",
      site: "Harappa · Steatite Bar Seal",
      title: "Harappa Bar Seal H-134: Three-Star (Orion) Weaving House",
      explain:
        "One of the sharpest carved Harappan inscriptions ever excavated. Read the seven glyphs right-to-left straight off the photograph: Diamond-Share, 2, 3, Fish (Star), Tied Sack (Bale), Weaving Comb, and Handled Jar (House).",
      stoneKey: "H-134_stone",
      clayKey: "H-134_clay",
      wide: true,
      clayBoxes: [
        [79, 14, 19, 51], [70, 14, 10, 25], [56, 24, 15, 29], [41, 14, 15, 51], [28, 14, 13, 51], [14, 14, 14, 51], [1, 14, 13, 51],
      ],
      stoneBoxes: [
        [2, 14, 19, 51], [20, 14, 10, 25], [29, 24, 15, 29], [44, 14, 15, 51], [59, 14, 13, 51], [72, 14, 14, 51], [86, 14, 13, 51],
      ],
      signs: [
        { code: "861", root: "*kāṇam", gloss: "Share / Levy" },
        { code: "002", root: "*iru", gloss: "Two (2)" },
        { code: "003", root: "*mū", gloss: "Three (3)" },
        { code: "220", root: "*mīṉ", gloss: "Star (*mummīṉ = Orion)" },
        { code: "590", root: "*mūṭai", gloss: "Cargo Bale" },
        { code: "405", root: "*tai", gloss: "Weaving / Cloth" },
        { code: "740", root: "*kuṭi", gloss: "House / Lineage" },
      ],
      translation:
        "“2 kāṇam-shares: Of the Three-Star (Orion / *mummīṉ) Bale-Weaving House.”",
    },
    {
      label: "Harappa H-408 (Elite 778 mm² Unicorn)",
      id: "H-408",
      site: "Harappa · 778.4 mm² (Exact Elite Median)",
      title: "Harappa Elite Unicorn Seal H-408: Tribute House",
      explain:
        "Carved at the exact median area of Elite Harappan seals (778.4 mm²). Switch to the clay impression to view the crisp embossed signs above the unicorn and ritual stand.",
      stoneKey: "H-408_stone",
      clayKey: "H-408_clay",
      wide: false,
      clayBoxes: [
        [75, 1, 16, 25], [62, 1, 13, 27], [52, 1, 10, 15], [38, 1, 14, 29], [20, 1, 18, 30], [6, 1, 14, 30],
      ],
      stoneBoxes: [
        [11, 2, 15, 25], [26, 2, 11, 27], [37, 2, 10, 14], [47, 2, 14, 29], [61, 2, 18, 30], [79, 2, 14, 30],
      ],
      signs: [
        { code: "503", root: "*mālai", gloss: "Garland / Bead-Strand" },
        { code: "702", root: "*iru-aḷa", gloss: "2-Cup Measure" },
        { code: "002", root: "*iru", gloss: "Two (2×)" },
        { code: "240", root: "*cūṭu-mīṉ", gloss: "Rayed-Star" },
        { code: "176", root: "*iṟai", gloss: "Tax / Tribute" },
        { code: "740", root: "*kuṭi", gloss: "House (*iṟaikkuṭi)" },
      ],
      translation:
        "“Of the Garland/Bead-Strand, 2×2-cup measures: Rayed-Star Tribute-House (*iṟaikkuṭi).”",
    },
    {
      label: "Lothal L-45 (Dockyard Bull Seal)",
      id: "L-45",
      site: "Lothal (Gujarat) · 1,011 mm² steatite",
      title: "Lothal Short-Horned Bull Seal L-45: Granary Depot",
      explain:
        "Excavated at the maritime port of Lothal: original carved stone (bull facing left) vs. embossed clay impression (bull facing right) naming a Star-Clan granary house.",
      stoneKey: "L-45_stone",
      clayKey: "L-45_clay",
      wide: false,
      clayBoxes: [
        [77, 3, 18, 32], [62, 3, 14, 32], [49, 3, 13, 32], [33, 3, 16, 32], [20, 3, 13, 32], [6, 3, 14, 32],
      ],
      stoneBoxes: [
        [6, 4, 18, 33], [24, 4, 14, 33], [38, 4, 13, 33], [51, 4, 16, 33], [67, 4, 13, 33], [80, 4, 14, 33],
      ],
      signs: [
        { code: "634", root: "*kaḷam", gloss: "Granary Depot" },
        { code: "741", root: "*orukuṭi", gloss: "Single-House" },
        { code: "220", root: "*mīṉ", gloss: "Star-Clan" },
        { code: "236", root: "*oḷi-mīṉ", gloss: "Caged Bright-Star" },
        { code: "440", root: "*kōṭi", gloss: "Goblet / Corner" },
        { code: "411", root: "*kōtumai", gloss: "Wheat-Pot" },
      ],
      translation:
        "“Granary-Depot Single-House: Star / Bright-Star Goblet Wheat-Pot.”",
    },
  ];

  let activeStampIdx = 0;
  let isStamped = true; // Start stamped (upright clay impression) so first glance is immediately readable!
  let isXray = false;
  let stampTimers = [];

  function clearStampTimers() {
    stampTimers.forEach((t) => clearTimeout(t));
    stampTimers = [];
  }

  function highlightSealSlot(signIdx) {
    const card = $("#sealPhotoCard");
    if (!card) return;
    card.classList.toggle("has-hl", signIdx >= 0);
    $$(".seal-overlay-slot", card).forEach((slot) => {
      slot.classList.toggle("lit", Number(slot.dataset.signIdx) === signIdx);
    });
    $$("#decodeStrip .decode-tile").forEach((tile) => {
      tile.classList.toggle("active-hl", Number(tile.dataset.step) === signIdx);
    });
  }

  function renderStampPreset(idx, stamped = true, animateFlip = false) {
    clearStampTimers();
    activeStampIdx = idx;
    isStamped = stamped;
    const p = STAMP_PRESETS[idx];
    const photoMeta = PHOTOS[stamped ? p.clayKey : p.stoneKey];

    $$("#stampPresets .tab-btn").forEach((b, i) => b.classList.toggle("active", i === idx));

    const card = $("#sealPhotoCard");
    const media = $("#sealPhotoMedia");
    const img = $("#sealImg");
    const band = $("#sealOverlayBand");

    if (animateFlip && !reducedMotion && card) {
      card.classList.add("flipping");
      setTimeout(() => card.classList.remove("flipping"), 260);
    }

    if (card) {
      card.classList.toggle("stamped", stamped);
      card.classList.toggle("xray", isXray);
      card.classList.remove("has-hl");
    }
    if (media) media.classList.toggle("wide", !!p.wide);
    if (img && photoMeta) {
      img.src = photoMeta.src;
      img.alt = photoMeta.caption;
    }

    $("#sealModeLabel").textContent = stamped
      ? "Clay impression · Reads right to left"
      : "Carved stone · Mirrored left to right";
    $("#sealIdLabel").textContent = p.id;
    $("#sealSiteLabel").textContent = p.site;
    $("#sealDirLabel").textContent = stamped ? "Hover any glyph below" : "Click to stamp into clay";
    $("#sealCredit").textContent = photoMeta ? `Photo source: ${photoMeta.credit}` : "";

    // Position each overlay box directly over its exact pixel-measured carved sign
    if (band) {
      const boxes = stamped ? p.clayBoxes : p.stoneBoxes;
      band.innerHTML = p.signs
        .map((s, origIdx) => {
          const [l, t, w, h] = boxes[origIdx] || [0, 0, 15, 25];
          return `<div class="seal-overlay-slot" data-sign-idx="${origIdx}" style="left:${l}%;top:${t}%;width:${w}%;height:${h}%">${glyphSvg(s.code, "md")}</div>`;
        })
        .join("");
    }

    $("#stampTitle").textContent = p.title;
    $("#stampExplain").textContent = p.explain;
    $("#stampStatus").textContent = stamped
      ? "Stamped clay impression · Reading right to left"
      : "Carved mirror stone · Press into clay to flip";
    $("#stampStatus").className = stamped ? "pill ok" : "pill warn";

    const strip = $("#decodeStrip");
    strip.innerHTML = p.signs
      .map(
        (s, i) => `
      <div class="decode-tile ${stamped && reducedMotion ? "lit" : ""}" data-step="${i}" tabindex="0">
        <div class="glyph-box">${glyphSvg(s.code, "lg")}</div>
        <span class="root">${esc(s.root)}</span>
        <span class="gloss">${esc(s.gloss)}</span>
        <span class="code">#${i + 1} · ICIT ${esc(s.code)}</span>
      </div>`
      )
      .join("");

    const transEl = $("#stampTranslation");
    if (stamped) {
      if (reducedMotion) {
        transEl.innerHTML = `<strong class="patina">English reading:</strong> ${esc(p.translation)}`;
      } else {
        transEl.innerHTML = `<span class="mono" style="color:var(--muted)">Reading right-to-left off the clay impression…</span>`;
        p.signs.forEach((_, i) => {
          const t = setTimeout(() => {
            const tile = strip.querySelector(`[data-step="${i}"]`);
            if (tile) tile.classList.add("lit");
            if (i === p.signs.length - 1) {
              transEl.innerHTML = `<strong class="patina">English reading:</strong> ${esc(p.translation)}`;
            }
          }, 140 + i * 130);
          stampTimers.push(t);
        });
      }
    } else {
      $$(".decode-tile", strip).forEach((t) => t.classList.add("lit"));
      transEl.innerHTML = `<span style="color:var(--muted)">Select <strong>Clay impression</strong> to flip this carved soapstone seal into its upright clay impression.</span>`;
    }
  }

  const stampPresetsEl = $("#stampPresets");
  if (stampPresetsEl) {
    stampPresetsEl.innerHTML = STAMP_PRESETS.map(
      (p, i) => `<button type="button" class="tab-btn ${i === 0 ? "active" : ""}" data-idx="${i}">${esc(p.label)}</button>`
    ).join("");
    stampPresetsEl.addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (!btn) return;
      renderStampPreset(Number(btn.dataset.idx), true, true);
    });
    $("#stampBtn")?.addEventListener("click", () => renderStampPreset(activeStampIdx, true, true));
    $("#resetStampBtn")?.addEventListener("click", () => renderStampPreset(activeStampIdx, false, true));
    $("#sealPhotoCard")?.addEventListener("click", () =>
      renderStampPreset(activeStampIdx, !isStamped, true)
    );
    $("#xrayBtn")?.addEventListener("click", (e) => {
      isXray = !isXray;
      e.currentTarget.setAttribute("aria-pressed", String(isXray));
      e.currentTarget.textContent = isXray ? "X-ray glyphs: on" : "X-ray glyphs: off";
      $("#sealPhotoCard")?.classList.toggle("xray", isXray);
    });
    $("#zoomSealBtn")?.addEventListener("click", () => {
      const p = STAMP_PRESETS[activeStampIdx];
      openLightbox({
        title: `${p.title} (${p.site})`,
        photoKeys: [p.clayKey, p.stoneKey],
        labels: ["Clay Impression (Upright R→L)", "Carved Stone (Mirror L→R)"],
        signs: p.signs.map((s) => s.code),
        caption: p.translation,
      });
    });

    // Hover/click decoded tile -> glow exact sign position right over the real seal photo!
    const decodeStrip = $("#decodeStrip");
    decodeStrip?.addEventListener("mouseover", (e) => {
      const tile = e.target.closest(".decode-tile");
      if (tile) highlightSealSlot(Number(tile.dataset.step));
    });
    decodeStrip?.addEventListener("mouseleave", () => highlightSealSlot(-1));
    decodeStrip?.addEventListener("click", (e) => {
      const tile = e.target.closest(".decode-tile");
      if (tile) highlightSealSlot(Number(tile.dataset.step));
    });

    renderStampPreset(0, true, false);
  }

  /* =========================================================================
     ACT 2A: SOUND-FREE SLOT SORTER (WITH REAL VECTOR GLYPHS)
     ========================================================================= */
  const SLOT_PRESETS = [
    {
      label: "Tax-House Officer",
      opener: [{ c: "060", r: "*uḷ (In / Of)" }],
      name: [
        { c: "176", r: "*iṟai (Tribute)" },
        { c: "740", r: "*kuṭi (House)" },
      ],
      ending: [{ c: "100", r: "*āḷ (Officer)" }],
    },
    {
      label: "Star-Clan Chief",
      opener: [{ c: "002", r: "*iru (Two-share)" }],
      name: [
        { c: "220", r: "*mīṉ (Star)" },
        { c: "740", r: "*kuṭi (House)" },
      ],
      ending: [{ c: "520", r: "*vēḷ (Chief)" }],
    },
    {
      label: "Quarter-Ward Weaver",
      opener: [{ c: "820", r: "*kāl (Quarter)" }],
      name: [
        { c: "390", r: "*tai (Weave)" },
        { c: "740", r: "*kuṭi (House)" },
      ],
      ending: [{ c: "400", r: "*cikka (Junior)" }],
    },
    {
      label: "Port Measure Docket",
      opener: [
        { c: "003", r: "*mū (3)" },
        { c: "700", r: "*aḷa (Cup)" },
      ],
      name: [
        { c: "416", r: "*tuṟai (Port)" },
        { c: "740", r: "*kuṭi (House)" },
      ],
      ending: [{ c: "154", r: "*kā (Guard)" }],
    },
  ];

  function renderSlots(idx) {
    const p = SLOT_PRESETS[idx];
    $$("#slotPresets .tab-btn").forEach((b, i) => b.classList.toggle("active", i === idx));
    const mk = (arr) =>
      arr
        .map(
          (x) =>
            `<span class="slot-chip" title="ICIT ${esc(x.c)}">${glyphSvg(x.c, "sm")}<span>${esc(x.r)}</span></span>`
        )
        .join("");
    $("#laneOpener").innerHTML = mk(p.opener);
    $("#laneName").innerHTML = mk(p.name);
    $("#laneEnding").innerHTML = mk(p.ending);
  }

  const slotPresetsEl = $("#slotPresets");
  if (slotPresetsEl) {
    slotPresetsEl.innerHTML = SLOT_PRESETS.map(
      (p, i) => `<button type="button" class="tab-btn ${i === 0 ? "active" : ""}" data-idx="${i}">${esc(p.label)}</button>`
    ).join("");
    slotPresetsEl.addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (btn) renderSlots(Number(btn.dataset.idx));
    });
    renderSlots(0);
  }

  /* =========================================================================
     ACT 2B: 12-CUP VESSEL METROLOGY LADDER + REAL CUP TABLET PHOTOS
     ========================================================================= */
  const CUP_DATA = {
    1: { pct: 8.33, l: "9.24 L", frac: "1/12 kalam (1 aḷa-cup)", attest: "Attested on cup-measure tablets · Divisor of 12" },
    2: { pct: 16.67, l: "18.48 L", frac: "1/6 kalam (2 aḷa-cups)", attest: "Attested on cup-measure tablets · Divisor of 12" },
    3: { pct: 25.0, l: "27.72 L", frac: "1/4 kalam (3 aḷa-cups · measured pot 27.30 L)", attest: "Most common quarter-vessel measure · Divisor of 12" },
    4: { pct: 33.33, l: "36.96 L", frac: "1/3 kalam (4 aḷa-cups)", attest: "Attested on multi-face ration tablets · Divisor of 12" },
    5: { pct: 41.67, l: "46.20 L", frac: "Not a divisor of 12 (0 / 438 tablets)", attest: "Not valid: 5 does not divide a 12-cup kalam. Harappan scribes wrote 437/438 (99.77%) strictly from {1, 2, 3, 4, 6}." },
    6: { pct: 50.0, l: "55.44 L", frac: "1/2 kalam (6 aḷa-cups · measured pot 55.56 L)", attest: "Half-kalam standard · Matches Old Tamil (8,4,3) ladder (z = +5.30, P = 0.00040)" },
  };

  // Inject real numeral + U-cup vector glyphs into the cup buttons
  $$("#cupButtons .cup-btn").forEach((btn) => {
    const n = Number(btn.dataset.cups);
    const code = btn.dataset.cupCode;
    btn.innerHTML = `${glyphSvg(code, "sm")}${glyphSvg("700", "sm")}<span>${n}</span>${n === 5 ? uiIcon("close") : ""}`;
  });

  function selectCups(n) {
    const info = CUP_DATA[n];
    if (!info) return;
    $$("#cupButtons .cup-btn").forEach((b) => {
      const isMe = Number(b.dataset.cups) === n;
      b.classList.toggle("active", isMe);
      b.classList.remove("shake");
      if (isMe && n === 5) {
        void b.offsetWidth;
        b.classList.add("shake");
      }
    });
    const fill = $("#vesselFill");
    fill.style.width = `${info.pct}%`;
    fill.classList.toggle("bad", n === 5);

    const readout = $("#cupReadout");
    readout.style.color = n === 5 ? "var(--crimson)" : "var(--patina)";
    readout.textContent = `${n} cup${n > 1 ? "s" : ""} = ${info.l} · ${info.frac}. ${info.attest}`;
  }

  const cupButtons = $("#cupButtons");
  if (cupButtons) {
    cupButtons.addEventListener("click", (e) => {
      const btn = e.target.closest(".cup-btn");
      if (btn) selectCups(Number(btn.dataset.cups));
    });
    selectCups(3);
  }

  // Real cup-measure tablet photos inside Act 2B
  const metroPhotosEl = $("#metroPhotos");
  if (metroPhotosEl) {
    const metroExamples = [
      {
        key: "M-511_A",
        title: "Mohenjo-daro M-511",
        sub: "3 cups (27.7 L) · Month",
        signs: ["003", "700", "900", "165"],
      },
      {
        key: "M-478_A",
        title: "Mohenjo-daro M-478",
        sub: "4 cups (37.0 L) · Junior",
        signs: ["004", "700", "097", "400"],
      },
    ];
    metroPhotosEl.innerHTML = metroExamples
      .filter((x) => PHOTOS[x.key])
      .map(
        (x, i) => `
      <button type="button" class="mini-photo-card" data-mi="${i}">
        <img src="${PHOTOS[x.key].src}" alt="${esc(x.title)}" loading="lazy" />
        <div>
          <div style="font-weight:500;font-size:13px">${esc(x.title)}</div>
          <div style="font-size:12px;color:var(--patina)">${esc(x.sub)}</div>
          <div style="font-size:11px;color:var(--muted)">Click to inspect real tablet</div>
        </div>
      </button>`
      )
      .join("");
    metroPhotosEl.addEventListener("click", (e) => {
      const btn = e.target.closest(".mini-photo-card");
      if (!btn) return;
      const item = metroExamples[Number(btn.dataset.mi)];
      openLightbox({
        title: `${item.title}: Real cup-measure tablet`,
        photoKeys: [item.key],
        signs: item.signs,
      });
    });
  }

  /* =========================================================================
     ACT 3A: 8 INTERACTIVE REBUS MORPH CARDS (LARGE REAL INDUS GLYPHS)
     ========================================================================= */
  const REBUS_CARDS = [
    { code: "220", pic: "Fish", slot: "Star / Clan / Astral Title", root: "*mīṉ", dedr: "DEDR 4885 ↔ 4876" },
    { code: "740", pic: "Handled Jar", slot: "House / Lineage (1,499×)", root: "*kuṭi / *kuṭam", dedr: "DEDR 1655 ↔ 1651" },
    { code: "520", pic: "Spear / Trident", slot: "Chief / Lord (Elite seals)", root: "*vēḷ / *vēl", dedr: "DEDR 5545 ↔ 5535" },
    { code: "820", pic: "6-Spoke Wheel", slot: "Quarter / City Ward (1/4)", root: "*kāl", dedr: "DEDR 1479" },
    { code: "390", pic: "Comb / Loom-Fork", slot: "Weaving / Textile Guild", root: "*tai", dedr: "DEDR 3447" },
    { code: "154", pic: "Carrying Yoke", slot: "Guard / Protector", root: "*kā / *kāvu", dedr: "DEDR 1416 ↔ 1417" },
    { code: "320", pic: "Raised Step / Platform", slot: "Daily Ration / Measure", root: "*paṭi", dedr: "DEDR 3850" },
    { code: "590", pic: "Tied Sack", slot: "Cargo Bale / Tax Bundle", root: "*mūṭai", dedr: "DEDR 5037" },
  ];

  const rebusGrid = $("#rebusGrid");
  if (rebusGrid) {
    rebusGrid.innerHTML = REBUS_CARDS.map(
      (c, i) => `
      <button type="button" class="rebus-card" data-idx="${i}" aria-pressed="false">
        <div class="rebus-glyph-hero">
          <div class="rebus-glyph-badge">${glyphSvg(c.code, "lg")}</div>
          <div style="text-align:right">
            <div class="rebus-root">${esc(c.root)}</div>
            <div class="mono" style="font-size:11px;color:var(--muted)">${esc(c.dedr)}</div>
          </div>
        </div>
        <div class="rebus-stage">
          <strong class="rebus-label" style="color:var(--clay);font-weight:500">Drawn:</strong>
          <span class="rebus-val">${esc(c.pic)}</span>
        </div>
        <div class="rebus-hint">Click glyph to reveal grammar slot</div>
      </button>`
    ).join("");

    rebusGrid.addEventListener("click", (e) => {
      const card = e.target.closest(".rebus-card");
      if (!card) return;
      const idx = Number(card.dataset.idx);
      const c = REBUS_CARDS[idx];
      const flipped = card.classList.toggle("flipped");
      card.setAttribute("aria-pressed", String(flipped));
      const lbl = card.querySelector(".rebus-label");
      const val = card.querySelector(".rebus-val");
      const hint = card.querySelector(".rebus-hint");
      if (flipped) {
        lbl.textContent = "Grammar slot:";
        lbl.style.color = "var(--patina)";
        val.textContent = c.slot;
        hint.textContent = `Exact homophone in Proto-Dravidian (${c.root}). Click to flip back`;
      } else {
        lbl.textContent = "Drawn:";
        lbl.style.color = "var(--clay)";
        val.textContent = c.pic;
        hint.textContent = "Click glyph to reveal grammar slot";
      }
    });
  }

  /* =========================================================================
     ACT 3B: LIVE ANIMATED 5,000-SHUFFLE SHOWDOWN CANVAS
     ========================================================================= */
  const raceCanvas = $("#raceCanvas");
  const raceCaption = $("#raceCaption");
  let raceMode = "phon_stem";
  let raceAnimId = null;

  function getRaceRows(mode) {
    const sh = D.showdown || {};
    if (mode === "daughters") {
      return (sh.daughters || []).map((r) => ({
        label: r.label,
        is_drav: !!r.is_drav,
        obs: r.obs_st,
        null_mean: r.null_st,
        null_sd: Math.max(0.4, r.sd_st || 1),
        z: r.z_st,
        p: r.p_st,
      }));
    }
    return (sh[mode] || []).map((r) => ({
      label: r.label,
      is_drav: !!r.is_drav,
      obs: r.obs,
      null_mean: r.null_mean,
      null_sd: Math.max(0.4, r.null_sd || 1),
      z: r.z_pool,
      p: r.bonf7_p != null ? r.bonf7_p : r.p_pool,
      fisher_p: r.fisher_p,
    }));
  }

  function setupHiDPI(canvas, logicalW, logicalH) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(logicalW * dpr);
    canvas.height = Math.round(logicalH * dpr);
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return ctx;
  }

  function drawRaceFrame(rows, t) {
    if (!raceCanvas) return;
    const W = 1080;
    const rowH = rows.length > 8 ? 38 : 48;
    const padTop = 36;
    const padBot = 36;
    const H = padTop + rows.length * rowH + padBot;
    raceCanvas.style.height = `${Math.round(H * 0.92)}px`;
    const ctx = setupHiDPI(raceCanvas, W, H);
    ctx.clearRect(0, 0, W, H);

    const padL = 230;
    const padR = 230;
    const plotW = W - padL - padR;
    const maxX = Math.max(15, ...rows.map((r) => Math.max(r.obs, r.null_mean + 3.2 * r.null_sd))) * 1.08;
    const xOf = (v) => padL + (v / maxX) * plotW;

    ctx.font = '11px "Space Mono", monospace';
    ctx.textAlign = "center";
    const step = maxX > 60 ? 15 : maxX > 30 ? 10 : 5;
    for (let v = 0; v <= maxX; v += step) {
      const x = xOf(v);
      ctx.strokeStyle = "rgba(255,255,255,0.06)";
      ctx.beginPath();
      ctx.moveTo(x, padTop - 8);
      ctx.lineTo(x, H - padBot + 4);
      ctx.stroke();
      ctx.fillStyle = "rgba(180,175,165,0.65)";
      ctx.fillText(String(v), x, H - 14);
    }

    ctx.fillStyle = "rgba(178, 171, 160, 0.85)";
    ctx.textAlign = "left";
    ctx.fillText("Language / lexicon", 16, 20);
    ctx.fillText("5,000-shuffle null bell curve vs. observed hits (115 disjoint signs)", padL, 20);
    ctx.textAlign = "right";
    ctx.fillText("Obs · Z-score · P", W - 16, 20);

    const ease = 1 - Math.pow(1 - Math.min(1, t), 3);

    rows.forEach((r, idx) => {
      const yMid = padTop + idx * rowH + rowH * 0.54;
      const barH = Math.min(14, rowH * 0.34);

      if (r.is_drav) {
        ctx.fillStyle = "rgba(86, 203, 184, 0.08)";
        ctx.fillRect(6, padTop + idx * rowH + 2, W - 12, rowH - 4);
      }

      ctx.textAlign = "left";
      ctx.font = r.is_drav ? '500 13px "Space Grotesk", sans-serif' : '400 12.5px "Space Grotesk", sans-serif';
      ctx.fillStyle = r.is_drav ? "#efe9de" : "#b2aba0";
      ctx.fillText(r.label, 16, yMid + 4);

      const sd = Math.max(0.5, r.null_sd);
      const bellH = rowH * 0.42;
      const minB = Math.max(0, r.null_mean - 3.3 * sd);
      const maxB = Math.min(maxX, r.null_mean + 3.3 * sd);

      ctx.beginPath();
      ctx.moveTo(xOf(minB), yMid + barH * 0.5);
      for (let s = 0; s <= 40; s++) {
        const vx = minB + (s / 40) * (maxB - minB);
        const g = Math.exp(-0.5 * Math.pow((vx - r.null_mean) / sd, 2));
        ctx.lineTo(xOf(vx), yMid + barH * 0.5 - g * bellH * ease);
      }
      ctx.lineTo(xOf(maxB), yMid + barH * 0.5);
      ctx.closePath();
      ctx.fillStyle = r.is_drav ? "rgba(86, 203, 184, 0.18)" : "rgba(178, 171, 160, 0.14)";
      ctx.fill();
      ctx.strokeStyle = r.is_drav ? "rgba(86, 203, 184, 0.48)" : "rgba(178, 171, 160, 0.32)";
      ctx.stroke();

      const xNull = xOf(r.null_mean);
      ctx.strokeStyle = "#d9b36c";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(xNull, yMid - bellH * 0.9);
      ctx.lineTo(xNull, yMid + barH * 0.6);
      ctx.stroke();
      ctx.lineWidth = 1;

      const xObs = xOf(r.obs * ease);
      ctx.fillStyle = r.is_drav ? "#56cbb8" : "rgba(201, 131, 91, 0.62)";
      ctx.fillRect(padL, yMid - barH * 0.35, Math.max(2, xObs - padL), barH * 0.78);

      ctx.beginPath();
      ctx.arc(xObs, yMid + barH * 0.04, r.is_drav ? 4.5 : 3.2, 0, Math.PI * 2);
      ctx.fillStyle = r.is_drav ? "#efe9de" : "#c9835b";
      ctx.fill();

      ctx.textAlign = "right";
      ctx.font = '11.5px "Space Mono", monospace';
      ctx.fillStyle = r.is_drav ? "#56cbb8" : "#8a847a";
      const zStr = `${r.z >= 0 ? "+" : ""}${Number(r.z).toFixed(2)}σ`;
      const pTxt = r.fisher_p != null && r.is_drav ? `P=${fmtPText(r.fisher_p)}` : `P=${fmtPText(r.p)}`;
      ctx.fillText(`${r.obs} (${zStr} · ${pTxt})`, W - 16, yMid + 4);
    });

    ctx.textAlign = "left";
    ctx.font = '11px "Space Mono", monospace';
    ctx.fillStyle = "#b2aba0";
    ctx.fillText("Gold tick: 5,000-shuffle null mean · Shaded curve: null distribution · Dot: real observed hits", padL, H - 14);
  }

  function runRaceAnimation(mode) {
    raceMode = mode;
    $$("#raceModeTabs .tab-btn").forEach((b) => b.classList.toggle("active", b.dataset.mode === mode));
    const rows = getRaceRows(mode);

    const captions = {
      phon_stem:
        "PhonSt (Primary 6-Wave Stem Match): Proto-Dravidian scores 72/115 (null 38.9, z=+6.08, pooled P=0.00020, 6-wave Fisher P=2.13e-10, Bonf-7 P=1.49e-9). All 6 rival families sit inside their shuffled null bells (0/6 pass Bonf-7).",
      phon_exact:
        "PhonEx (Consonant-Frame Exact): Proto-Dravidian scores 45/115 (null 19.7, z=+5.53, pooled P=0.00020, 6-wave Fisher P=2.74e-8, Bonf-7 P=1.92e-7). Every rival family has >0 eligible pairs and fails Bonf-7.",
      blind_svg_stem:
        "Blinded Raw-SVG Iconography (G001–G115, zero catalogue IDs or glosses shown): Proto-Dravidian scores 79/115 (null 50.0, z=+4.93, pooled P=0.00020, Bonf-7 P=0.0014, 6-wave Fisher P=3.85e-8); PhonEx 54/115 (z=+4.90, Fisher P=1.03e-7). 0/6 rival families pass Bonf-7.",
      krishnamurti_zerofold_blind:
        "Strict Zero-Folding Krishnamurti Phonology (V≠V̄, l≠ḷ≠ḻ, r≠ṟ, n≠ṇ≠ṉ, t≠ṭ≠ṟ, k≠c, p≠v on Blinded SVGs): 0-feature exact Proto-Dravidian hits 41/115 (null 20.9, z=+3.92, pooled P=0.00020, Bonf-7 P=0.0014, 6-wave Fisher Bonf-7 P=0.00010); Original 115 hits 31/115 (Fisher Bonf-7 P=9.60e-5, 6/6 jackknife). Reversing late Tamil *k->c- strengthens Z to +4.05/+4.01 while late Tamil drops to +1.57 (P=0.069). 0/6 rival families pass.",
      phon_exact_vl:
        "Strict Vowel-Length-Preserving Exact (PhonEx_VL): Retaining short vs. long vowels (a ≠ ā, i ≠ ī, u ≠ ū, e ≠ ē, o ≠ ō), Dravidian still wins cleanly: 31/115 (null 14.3, z=+4.36, pooled P=0.00060, 6-wave Fisher P=1.86e-5, Bonf-7 P=1.30e-4; 6/6 jackknife drops pass Bonf-7).",
      phon_stem_vl:
        "Strict Vowel-Length-Preserving Stem (PhonSt_VL): Dravidian scores 58/115 (null 31.1, z=+5.26, pooled P=0.00020, 6-wave Fisher P=4.84e-9, Bonf-7 P=3.39e-8). Every rival fails Bonf-7.",
      daughters:
        "14-Lexicon Daughter Controls: Proto-Dravidian 2-br (+6.08σ), RawPDrav (+6.59σ), and Tamil DEDR (+5.44σ) lead cleanly; Santali Munda (1,444 eligible exact / 3,111 stem pairs), Turner OIA, Halloran Sumerian, and Hinz-Koch Elamite all fail.",
    };
    if (raceCaption) raceCaption.textContent = captions[mode] || "";

    if (raceAnimId) cancelAnimationFrame(raceAnimId);
    if (reducedMotion) {
      drawRaceFrame(rows, 1);
      return;
    }
    const start = performance.now();
    function step(now) {
      const t = Math.min(1, (now - start) / 820);
      drawRaceFrame(rows, t);
      if (t < 1) raceAnimId = requestAnimationFrame(step);
    }
    raceAnimId = requestAnimationFrame(step);
  }

  if (raceCanvas) {
    $("#raceModeTabs")?.addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (btn) runRaceAnimation(btn.dataset.mode);
    });
    $("#replayRaceBtn")?.addEventListener("click", () => runRaceAnimation(raceMode));
    runRaceAnimation("phon_stem");
  }

  /* =========================================================================
     ACT 3C: STRICT PHONOLOGY, ANTI-LEAKAGE ABLATIONS & ANTI-ELASTICITY
     ========================================================================= */
  const robustnessGrid = $("#robustnessGrid");
  if (robustnessGrid && D.blind_ablations && D.elasticity && D.morphosyntax) {
    const ba = D.blind_ablations;
    const ph = D.phonology_strict || {};
    const al = D.anti_leakage || {};
    const el = D.elasticity;
    const mo = D.morphosyntax;
    robustnessGrid.innerHTML = `
      <div class="card">
        <span class="pill ok">Strict phonology &amp; anti-leakage · 0/6 rivals pass</span>
        <h3 style="margin-top:12px">Zero-fold Krishnamurti &amp; famous-sign ablations</h3>
        <p style="font-size:15px;color:var(--muted);margin-top:8px">
          Enforcing zero consonant or vowel-length folding and stripping all classic textbook signs, Wave 1–2 anchors, and highest-leverage signs leaves Proto-Dravidian locked on blinded raw SVGs while late Tamil drops to null.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Zero-fold Krishnamurti (Blind SVG / Orig.)</span>
            <span class="mv">${ph.blind_obs || 41}/115 / ${ph.orig_obs || 31}/115 (Fisher B7=${fmtP(ph.blind_fisher_bonf7)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">De-palatalized *k- vs. late Tamil (Blind SVG)</span>
            <span class="mv gold">z=+${ph.depalat_blind_z} vs. Tamil +${ph.tamil_blind_z} (P=${ph.tamil_blind_p})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Drop all 24 famous signs (K=${al.drop24_K || 91}, Blind SVG)</span>
            <span class="mv">${al.drop24_st_obs}/${al.drop24_K} (z=+${al.drop24_st_z} / +${al.drop24_ex_z}, B7=${fmtPText(al.drop24_bonf7)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Drop Waves 1–2 (K=${al.drop_w12_K || 79} obscure, med freq 18)</span>
            <span class="mv">${al.drop_w12_st_obs}/${al.drop_w12_K} (z=+${al.drop_w12_st_z} / +${al.drop_w12_ex_z}, P=0.0002)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Drop Top-10 leverage &amp; 115/115 LOO (Blind SVG)</span>
            <span class="mv">z=+${al.drop_top10_st_z} / +${al.drop_top10_ex_z} (B7=${fmtPText(al.drop_top10_st_b7)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Verified-63 only &amp; 1-word primary noun (Blind)</span>
            <span class="mv">${ba.verified_63.ps_obs}/63 (B7=0.0014) · ${ba.one_word_blind.pe_obs}/115 (B7=${fmtPText(ba.one_word_blind.pe_bonf7)})</span>
          </div>
        </div>
      </div>

      <div class="card">
        <span class="pill ok">Anti-gloss-elasticity · 1,000 within-slot shuffles</span>
        <h3 style="margin-top:12px">Shuffle collapse, homophone locks &amp; WALS syntax</h3>
        <p style="font-size:15px;color:var(--muted);margin-top:8px">
          Permuting decoded labels strictly inside their own grammatical slots collapses every downstream benchmark by 84% to 111%. Meanwhile unrelated pictographs sharing a Proto-Dravidian root converge on the exact same Sangam compounds.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Multi-branch Proto-Dravidian Tier-1 core</span>
            <span class="mv">87/89 (97.8%, 75.4% comb / 80.9% unseen)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Sangam compounds &amp; uncurated DEDR+Wikt collapse</span>
            <span class="mv">-${el.sangam_t2_words.collapse_drop_pct.toFixed(1)}% / -${el.uncurated_t4_words.collapse_drop_pct.toFixed(1)}% (P=${fmtPText(el.sangam_t2_words.p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Seal area, 10-anchor arch &amp; morphosyntax collapse</span>
            <span class="mv">-${el.seal_area_z.collapse_drop_pct.toFixed(1)}% / -${el.arch_logodds.collapse_drop_pct.toFixed(1)}% / -${el.morph_logodds.collapse_drop_pct.toFixed(1)}%</span>
          </div>
          <div class="metric-row">
            <span class="mk">Unrelated homophones → exact same Sangam word</span>
            <span class="mv">${mo.homophone_identical.obs}/10 (z=+${mo.homophone_identical.z.toFixed(2)}, P=${fmtPText(mo.homophone_identical.p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">5-language WALS syntax (Unseen holdout rank #1)</span>
            <span class="mv">${mo.wals_unseen_drav.weighted_agreement.toFixed(3)} (z=+${mo.wals_unseen_drav.perm_z.toFixed(2)}, P=${fmtPText(mo.wals_unseen_drav.perm_p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Script typology: phonetic-complement echoing</span>
            <span class="mv muted">Null (P=0.22–0.37 · morpho-logographic)</span>
          </div>
        </div>
      </div>`;
  }

  /* =========================================================================
     ACT 4: UNSEEN HOLDOUT PARITY + REAL UNSEEN SEAL (MAHADEVAN 1942)
     ========================================================================= */
  const parityCanvas = $("#parityCanvas");
  const paritySlider = $("#paritySlider");
  const parityBadge = $("#parityBadge");
  const playParityBtn = $("#playParityBtn");
  const unseenSealStrip = $("#unseenSealStrip");
  const unseenDecodedCount = $("#unseenDecodedCount");

  // Real 10-sign unseen Mahadevan 1942 Harappa seal (strictly held-out, never in Lipi training)
  const UNSEEN_M1942 = [
    { code: "806", root: "*kampu", gloss: "Millet / Grain", minSigns: 138 },
    { code: "415", root: "*kavar", gloss: "Branch / Control", minSigns: 84 },
    { code: "220", root: "*mīṉ", gloss: "Star-Clan", minSigns: 33 },
    { code: "717", root: "*aṭi", gloss: "Foundational", minSigns: 110 },
    { code: "740", root: "*kuṭi", gloss: "House (*aṭikkuṭi)", minSigns: 33 },
    { code: "705", root: "*kalam", gloss: "Kalam Vessel", minSigns: 51 },
    { code: "033", root: "*mū", gloss: "Three (333 L)", minSigns: 33 },
    { code: "520", root: "*vēḷ", gloss: "Chief / Lord", minSigns: 33 },
    { code: "097", root: "*kūṭṭu-āḷ", gloss: "Bracketed Manager", minSigns: 163 },
    { code: "161", root: "*kāval", gloss: "Keeper / Guard", minSigns: 227 },
  ];

  let parityTimer = null;

  function drawParity(stepIdx) {
    const pts = D.parity || [];
    if (!parityCanvas || !pts.length) return;
    const idx = Math.max(0, Math.min(pts.length - 1, stepIdx));
    const cur = pts[idx];

    if (paritySlider) {
      paritySlider.max = String(pts.length - 1);
      paritySlider.value = String(idx);
    }
    if (parityBadge) {
      parityBadge.textContent = `${cur.signs} signs · Lipi ${cur.lipi_pct.toFixed(2)}% · Unseen ${cur.unseen_pct.toFixed(2)}% (+${cur.diff_pp.toFixed(2)} pp)`;
    }

    if (unseenSealStrip) {
      let decoded = 0;
      unseenSealStrip.innerHTML = UNSEEN_M1942.map((s) => {
        const known = cur.signs >= s.minSigns;
        if (known) decoded += 1;
        return `
        <div class="decode-tile ${known ? "lit" : ""}" style="${known ? "" : "opacity:0.42;border-style:dashed"}">
          <div class="glyph-box">${glyphSvg(s.code, "md")}</div>
          <span class="root">${known ? esc(s.root) : "???"}</span>
          <span class="gloss">${known ? esc(s.gloss) : `Locked at ${s.minSigns}`}</span>
        </div>`;
      }).join("");
      if (unseenDecodedCount) {
        unseenDecodedCount.textContent = `${decoded} / ${UNSEEN_M1942.length} glyphs decoded at ${cur.signs}-sign lexicon`;
      }
    }

    const W = 1080;
    const H = 290;
    const ctx = setupHiDPI(parityCanvas, W, H);
    ctx.clearRect(0, 0, W, H);

    const padL = 62, padR = 36, padT = 30, padB = 46;
    const plotW = W - padL - padR;
    const plotH = H - padT - padB;
    const xOf = (i) => padL + (i / Math.max(1, pts.length - 1)) * plotW;
    const yOf = (pct) => padT + ((100 - pct) / 60) * plotH;

    ctx.font = '11px "Space Mono", monospace';
    for (let p = 40; p <= 100; p += 10) {
      const y = yOf(p);
      ctx.strokeStyle = p === 90 ? "rgba(86, 203, 184, 0.22)" : "rgba(239, 233, 222, 0.07)";
      ctx.beginPath();
      ctx.moveTo(padL, y);
      ctx.lineTo(W - padR, y);
      ctx.stroke();
      ctx.fillStyle = "rgba(178, 171, 160, 0.75)";
      ctx.textAlign = "right";
      ctx.fillText(`${p}%`, padL - 10, y + 4);
    }

    pts.forEach((pt, i) => {
      const x = xOf(i);
      ctx.textAlign = "center";
      ctx.fillStyle = i === idx ? "#56cbb8" : "rgba(178, 171, 160, 0.65)";
      ctx.fillText(`${pt.signs}`, x, H - 16);
    });
    ctx.fillStyle = "rgba(178, 171, 160, 0.6)";
    ctx.textAlign = "left";
    ctx.fillText("Locked signs", padL, H - 2);

    if (idx > 0) {
      ctx.beginPath();
      for (let i = 0; i <= idx; i++) {
        const x = xOf(i), y = yOf(pts[i].unseen_pct);
        i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      }
      for (let i = idx; i >= 0; i--) ctx.lineTo(xOf(i), yOf(pts[i].lipi_pct));
      ctx.closePath();
      ctx.fillStyle = "rgba(86, 203, 184, 0.14)";
      ctx.fill();
    }

    ctx.beginPath();
    for (let i = 0; i <= idx; i++) {
      const x = xOf(i), y = yOf(pts[i].lipi_pct);
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.strokeStyle = "#c9835b";
    ctx.lineWidth = 2.5;
    ctx.stroke();

    ctx.beginPath();
    for (let i = 0; i <= idx; i++) {
      const x = xOf(i), y = yOf(pts[i].unseen_pct);
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.strokeStyle = "#56cbb8";
    ctx.lineWidth = 2.5;
    ctx.stroke();

    for (let i = 0; i <= idx; i++) {
      const x = xOf(i);
      ctx.beginPath();
      ctx.arc(x, yOf(pts[i].lipi_pct), i === idx ? 5 : 3, 0, Math.PI * 2);
      ctx.fillStyle = "#c9835b";
      ctx.fill();

      ctx.beginPath();
      ctx.arc(x, yOf(pts[i].unseen_pct), i === idx ? 5.5 : 3.2, 0, Math.PI * 2);
      ctx.fillStyle = "#56cbb8";
      ctx.fill();
    }

    ctx.font = '11.5px "Space Mono", monospace';
    ctx.textAlign = "left";
    ctx.fillStyle = "#56cbb8";
    ctx.fillText("Unseen Mahadevan holdout (563 intact faces)", padL + 8, 18);
    ctx.fillStyle = "#c9835b";
    ctx.fillText("Lipi training corpus (3,600 intact faces)", padL + 370, 18);
  }

  if (parityCanvas && D.parity) {
    const playLabel = `${uiIcon("play")}Play growth`;
    const pauseLabel = `${uiIcon("pause")}Pause`;
    paritySlider?.addEventListener("input", () => {
      if (parityTimer) {
        clearInterval(parityTimer);
        parityTimer = null;
        if (playParityBtn) playParityBtn.innerHTML = playLabel;
      }
      drawParity(Number(paritySlider.value));
    });
    playParityBtn?.addEventListener("click", () => {
      if (parityTimer) {
        clearInterval(parityTimer);
        parityTimer = null;
        playParityBtn.innerHTML = playLabel;
        return;
      }
      let cur = 0;
      playParityBtn.innerHTML = pauseLabel;
      drawParity(cur);
      parityTimer = setInterval(() => {
        cur += 1;
        if (cur >= D.parity.length) {
          clearInterval(parityTimer);
          parityTimer = null;
          playParityBtn.innerHTML = playLabel;
          return;
        }
        drawParity(cur);
      }, 450);
    });
    drawParity(D.parity.length - 1);
  }

  /* =========================================================================
     ACT 5A: PROPORTIONAL REAL-SEAL PHOTO SCALE
     ========================================================================= */
  const SEAL_SIZES = [
    {
      label: "Subordinate",
      ref: "M-1224",
      area: 524.4,
      cls: "sub",
      photoKey: "M-1224_a",
      signs: ["840", "032", "740", "090", "400"],
      shortProto: "*iṇai *iru *kuṭi *āḷ *cikka",
      shortTrans: "“Two-House Manager, Junior”",
      info: "Mohenjo-daro M-1224 (524.4 mm²): Pair/Pact Two-House Manager, Junior (*cikka). Matches Subordinate median 531.2 mm² (len+site P = 0.00020).",
    },
    {
      label: "Corpus Median",
      ref: "M-118",
      area: 645.2,
      cls: "",
      photoKey: "M-118_a",
      signs: ["861", "002", "803", "233", "705", "033", "772", "740"],
      shortProto: "*iru-kāṇam *kampu *mīṉ 3-kalam *kuṭi",
      shortTrans: "“2 Shares: Millet Dawn-Star 3-Kalam House”",
      info: "Mohenjo-daro M-118 (645.2 mm²): 2 kāṇam-shares, Millet Dawn-Star 3-kalam House. Exact baseline median across 1,070 square seals.",
    },
    {
      label: "Elite Median",
      ref: "H-408",
      area: 778.4,
      cls: "elite",
      photoKey: "H-408_clay",
      signs: ["503", "702", "002", "240", "176", "740"],
      shortProto: "*mālai 2×2-aḷa *cūṭu-mīṉ *iṟaikkuṭi",
      shortTrans: "“Garland Rayed-Star Tribute-House”",
      info: "Harappa H-408 (778.4 mm²): Exact Elite median (+46.5% larger than Subordinate seals, P = 0.00020). Rayed-Star Tribute-House (*iṟaikkuṭi).",
    },
    {
      label: "Precinct Giant",
      ref: "M-739",
      area: 976.5,
      cls: "elite",
      photoKey: "M-739_A",
      signs: ["692", "550", "350", "031", "002", "415", "100", "740", "090"],
      shortProto: "[Precinct] *nāṭu *toḻu *kavar *kuṭi *āḷ",
      shortTrans: "“Precinct District Enclosure Manager”",
      info: "Mohenjo-daro M-739 (976.5 mm²): Precinct-Header District Cattle-Enclosure Manager (OR = 1.95 on seals, P = 0.0030).",
    },
  ];

  const sealScaleRow = $("#sealScaleRow");
  const sealScaleInfo = $("#sealScaleInfo");
  if (sealScaleRow) {
    sealScaleRow.innerHTML = SEAL_SIZES.map((s, i) => {
      const px = Math.round(Math.sqrt(s.area) * 3.35);
      const pm = PHOTOS[s.photoKey];
      return `
      <div class="scale-item" data-idx="${i}" tabindex="0">
        <div class="scale-photo-frame ${s.cls}" style="width:${px}px;height:${px}px">
          ${pm ? `<img src="${pm.src}" alt="${esc(s.ref)}" loading="lazy" />` : ""}
          <span class="scale-area-tag">${s.area.toFixed(0)} mm²</span>
        </div>
        <span class="lbl"><strong>${esc(s.label)}</strong> · ${esc(s.ref)}</span>
        <div class="scale-trans">
          <span>${esc(s.shortTrans)}</span>
          <em>${esc(s.shortProto)}</em>
        </div>
      </div>`;
    }).join("");

    const showScale = (idx) => {
      const s = SEAL_SIZES[idx];
      if (s && sealScaleInfo) sealScaleInfo.textContent = s.info;
    };
    sealScaleRow.addEventListener("mouseover", (e) => {
      const item = e.target.closest(".scale-item");
      if (item) showScale(Number(item.dataset.idx));
    });
    sealScaleRow.addEventListener("click", (e) => {
      const item = e.target.closest(".scale-item");
      if (!item) return;
      const s = SEAL_SIZES[Number(item.dataset.idx)];
      showScale(Number(item.dataset.idx));
      openLightbox({
        title: `${s.label} Seal ${s.ref} (${s.area} mm²)`,
        photoKeys: [s.photoKey],
        signs: s.signs,
        caption: s.info,
      });
    });
  }

  /* =========================================================================
     ACT 5B: 3D MULTI-FACE REAL TABLET FLIPPER (FRONT _A ↔ BACK _B PHOTOS)
     ========================================================================= */
  const mfList = (D.multiface_top || []).filter((x) => x.faces && x.faces.length >= 2).slice(0, 5);
  const tabletSelector = $("#tabletSelector");
  const tabletCard = $("#tabletCard");
  const tabletFront = $("#tabletFront");
  const tabletBack = $("#tabletBack");
  let activeTabletIdx = 0;

  function renderTablet(idx) {
    const obj = mfList[idx];
    if (!obj) return;
    activeTabletIdx = idx;
    $$("#tabletSelector .tab-btn").forEach((b, i) => b.classList.toggle("active", i === idx));
    tabletCard?.classList.remove("flipped");

    const f0 = obj.faces.find((f) => /WHO/i.test(f.cls)) || obj.faces[0];
    const f1 = obj.faces.find((f) => /MEASURE/i.test(f.cls) && f !== f0) || obj.faces[obj.faces.length - 1];

    const photoA = obj.photo_a && PHOTOS[obj.photo_a];
    const photoB = obj.photo_b && PHOTOS[obj.photo_b];

    const fmtFace = (side, f, color, photoMeta) => {
      const signList = String(f.signs || "").split("-").filter(Boolean);
      const glyphStrip = signList.map((s) => glyphSvg(s, "sm")).join("");
      return `
      <div class="tablet-face-grid">
        <div class="tablet-photo-box">
          ${photoMeta ? `<img src="${photoMeta.src}" alt="${esc(obj.ref)} ${side}" loading="lazy" />` : `<div style="padding:1rem;font-size:0.7rem;color:var(--muted)">${esc(obj.ref)}</div>`}
        </div>
        <div>
          <div class="mono" style="font-size:11px;color:${color}">${side} · ${esc(f.cls)} · ${esc(obj.ref)} (${esc(obj.site)})</div>
          <div class="tablet-glyph-row">${glyphStrip}</div>
          <div style="font-style:italic;color:var(--gold);font-size:14px">${esc(f.proto)}</div>
          <div style="color:var(--ink-soft);font-size:14px;margin-top:4px">${esc(f.eng)}</div>
        </div>
      </div>`;
    };

    if (tabletFront) tabletFront.innerHTML = fmtFace("Face A (Obverse)", f0, "var(--patina)", photoA);
    if (tabletBack) tabletBack.innerHTML = fmtFace("Face B (Reverse)", f1, "var(--clay)", photoB);
  }

  if (tabletSelector && mfList.length) {
    tabletSelector.innerHTML = mfList
      .map(
        (m, i) =>
          `<button type="button" class="tab-btn ${i === 0 ? "active" : ""}" data-idx="${i}">${esc(m.ref)} (${esc(m.site)})</button>`
      )
      .join("");
    tabletSelector.addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (btn) renderTablet(Number(btn.dataset.idx));
    });
    const flip = () => tabletCard?.classList.toggle("flipped");
    $("#flipTabletBtn")?.addEventListener("click", flip);
    $("#tabletFlipWrap")?.addEventListener("click", flip);
    $("#zoomTabletBtn")?.addEventListener("click", () => {
      const obj = mfList[activeTabletIdx];
      if (!obj || !obj.photo_a) return;
      const f0 = obj.faces.find((f) => /WHO/i.test(f.cls)) || obj.faces[0];
      openLightbox({
        title: `Two-sided Harappan tablet ${obj.ref} (${obj.site})`,
        photoKeys: [obj.photo_a, obj.photo_b].filter(Boolean),
        labels: ["Face A (WHO / Office)", "Face B (MEASURE / Ration)"],
        signs: String(f0.signs || "").split("-").filter(Boolean),
        caption: `Face A: ${f0.eng}`,
      });
    });
    renderTablet(0);
  }

  /* =========================================================================
     ACT 5C: DHOLAVIRA SIGNBOARD (REAL BISHT 2015 PHOTO + 10-HOTSPOT PLATE)
     ========================================================================= */
  const dholPhotoStage = $("#dholPhotoStage");
  const dholStrip = $("#dholStrip");
  const dholDetailBox = $("#dholDetailBox");
  const dholSigns = (D.dholavira && D.dholavira.signs) || [];

  if (dholPhotoStage && PHOTOS.dholavira_drawing && PHOTOS.dholavira_insitu) {
    // Note: Bisht Fig 8.4 drawing shows the 10 signs left-to-right in physical reading order #1 to #10
    dholPhotoStage.innerHTML = `
      <div class="dhol-plate-wrap">
        <div class="dhol-plate-stage">
          <img src="${PHOTOS.dholavira_drawing.src}" alt="Bisht 2015 Dholavira North Gate 10-sign signboard drawing" />
          <div class="dhol-hotspots" id="dholHotspots">
            ${dholSigns
              .map(
                (s, i) =>
                  `<button type="button" class="dhol-hotspot ${i === 0 ? "active" : ""}" data-idx="${i}" title="Position #${s.pos}: ${esc(s.reading)}"></button>`
              )
              .join("")}
          </div>
        </div>
        <div class="dhol-insitu-cap" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px">
          <span>Bisht (2015) ASI Fig. 8.4: Click directly on any of the 10 gypsum-inlay signs above</span>
          <span>300 × 37 cm · North Gate</span>
        </div>
      </div>
      <div class="dhol-insitu-box" id="dholInsituBtn" title="Click to zoom real in-situ excavation photograph">
        <img src="${PHOTOS.dholavira_insitu.src}" alt="Dholavira signboard in situ as excavated (Bisht 2015 ASI)" />
        <div class="dhol-insitu-cap" style="display:flex;align-items:center;gap:6px">${uiIcon("camera")}<span>In-situ excavation photo (Bisht 2015 ASI). Click to zoom</span></div>
      </div>
    `;
    $("#dholHotspots")?.addEventListener("click", (e) => {
      const h = e.target.closest(".dhol-hotspot");
      if (h) selectDholTile(Number(h.dataset.idx));
    });
    $("#dholInsituBtn")?.addEventListener("click", () => {
      openLightbox({
        title: "Dholavira 3-meter North Gate signboard (Bisht 2015 ASI)",
        photoKeys: ["dholavira_insitu", "dholavira_drawing", "L-116_A"],
        labels: ["In-situ excavation photo", "Fig. 8.4 full 10-sign survey", "Lothal L-116 opening bigram parallel"],
        signs: dholSigns.map((s) => String(s.sign).replace(/\?+$/, "")),
        caption: D.dholavira.full_gloss_reading,
      });
    });
  }

  function selectDholTile(idx) {
    const s = dholSigns[idx];
    if (!s || !dholDetailBox) return;
    $$("#dholStrip .dhol-tile").forEach((t, i) => t.classList.toggle("active", i === idx));
    $$("#dholHotspots .dhol-hotspot").forEach((h, i) => h.classList.toggle("active", i === idx));
    const isCaveat = /CAVEAT|TESTING/i.test(s.status || "");
    const cleanSign = String(s.sign).replace(/\?+$/, "");
    const lothalPhoto = PHOTOS["L-116_A"];

    dholDetailBox.innerHTML = `
      <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between">
        <div style="display:flex;gap:12px;align-items:center;flex:1;min-width:240px">
          <div class="rebus-glyph-badge" style="flex-shrink:0">${glyphSvg(cleanSign, "lg")}</div>
          <div>
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
              <span class="mono" style="font-size:12px;color:var(--patina)">Sign #${s.pos} / 10</span>
              <span class="pill ${isCaveat ? "warn" : "ok"}">${esc(s.status)}</span>
            </div>
            <h4 style="margin-top:6px;font-size:18px;color:var(--gold)">${esc(s.reading)}</h4>
            <p style="margin-top:4px;font-size:14px;color:var(--ink-soft)">${esc(s.gloss)}</p>
          </div>
        </div>
        ${
          lothalPhoto
            ? `<button type="button" class="mini-photo-card" id="lothalParallelBtn" style="max-width:260px">
                 <img src="${lothalPhoto.src}" alt="Lothal L-116 parallel" />
                 <div>
                   <div style="font-size:12px;font-weight:500;color:var(--patina)">Lothal L-116 parallel</div>
                   <div style="font-size:11px;color:var(--muted)">Opens with exact ${glyphSvg("820", "sm")}${glyphSvg("611", "sm")} bigram (OR=23.2, P=0.0013)</div>
                 </div>
               </button>`
            : ""
        }
      </div>
    `;
    $("#lothalParallelBtn")?.addEventListener("click", () => {
      openLightbox({
        title: "Lothal L-116: Opening bigram parallel to Dholavira North Gate",
        photoKeys: ["L-116_A", "dholavira_drawing"],
        labels: ["Lothal L-116 (CISI Vol. 1)", "Dholavira Signboard Fig. 8.4"],
        signs: ["820", "611"],
        caption: D.dholavira.lothal_L116_parallel,
      });
    });
  }

  const DHOL_SHORT = [
    "Quarter",
    "Gate-Lintel",
    "Royal Pipal",
    "Quarter",
    "Copper / Eye",
    "Passage-Toll?",
    "One (1)",
    "Quarter",
    "Quarter",
    "House-Guild",
  ];

  const dholFullBar = $("#dholFullBar");
  if (dholFullBar) {
    dholFullBar.innerHTML = `<strong class="patina" style="font-weight:500">Full signboard translation:</strong> “Quarter Gate-Lintel · Royal Pipal Emblem | Quarter of the Copper/Jewel Precinct · Passage-Toll (1) · Twin-Quarters Bound House-Guild.”`;
  }

  if (dholStrip && dholSigns.length) {
    dholStrip.innerHTML = dholSigns
      .map((s, i) => {
        const caveat = /CAVEAT|TESTING/i.test(s.status || "");
        const cleanSign = String(s.sign).replace(/\?+$/, "");
        return `
        <button type="button" class="dhol-tile ${caveat ? "caveat" : ""} ${i === 0 ? "active" : ""}" data-idx="${i}">
          <span class="pos">#${s.pos}</span>
          <div class="glyph-slot">${glyphSvg(cleanSign, "md")}</div>
          <span class="rt">${esc(s.reading.split(" ")[0])}</span>
          <span class="gl-short">${esc(DHOL_SHORT[i] || "")}</span>
        </button>`;
      })
      .join("");
    dholStrip.addEventListener("click", (e) => {
      const t = e.target.closest(".dhol-tile");
      if (t) selectDholTile(Number(t.dataset.idx));
    });
    selectDholTile(0);
  }

  /* =========================================================================
     ACT 5C-2: DIRECT PHYSICAL HARDWARE & OVERSEAS PACKAGING LOCKS
     ========================================================================= */
  const hardwareLocksGrid = $("#hardwareLocksGrid");
  if (hardwareLocksGrid && D.hardware) {
    const hw = D.hardware;
    const bl = hw.blades;
    const vs = hw.vessels;
    const sl = hw.sealings;
    const ov = hw.overseas;
    hardwareLocksGrid.innerHTML = `
      <div class="card">
        <span class="pill ok">Hardware lock · Copper &amp; bronze blades</span>
        <h3 style="margin-top:12px">Inscribed numerals track physical metal mass</h3>
        <p style="font-size:14px;color:var(--muted);margin-top:8px">
          Across ${bl.n} weighed Harappan copper/bronze blades, chiseled numerals scale linearly with physical mass near the ${bl.harappan_double_g} g double-unit standard, while non-Harappan Copper Hoard dot counts show no mass lock.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Numeral vs. mass (n=${bl.n})</span>
            <span class="mv">r=+${bl.pearson_r}, ρ=+${bl.spearman_rho} (P=${fmtPText(bl.perm_p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Tens-arch copper exclusivity</span>
            <span class="mv">${bl.tens_arch_pct.toFixed(0)}% (6/6, P=${fmtP(bl.tens_arch_p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">OLS mass slope vs. double-unit</span>
            <span class="mv">${bl.ols_g_per_u} vs. ${bl.harappan_double_g} g/u</span>
          </div>
          <div class="metric-row">
            <span class="mk">Hansi incised axes (na₄ Tilmun mina)</span>
            <span class="mv gold">${bl.hansi_mean_g} g (${bl.hansi_mina_pct}%)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Yule Copper Hoard control (n=${bl.yule_n})</span>
            <span class="mv muted">Null (P=${bl.yule_p})</span>
          </div>
        </div>
      </div>

      <div class="card">
        <span class="pill ok">Hardware lock · Out-of-sample storage jars</span>
        <h3 style="margin-top:12px">Mackay 1938 jars confirm 9.24 L per cup</h3>
        <p style="font-size:14px;color:var(--muted);margin-top:8px">
          Calibrated only on Harappa vessels, the 9.24 L/cup ruler predicts unpublished internal capacities of Mohenjo-daro inscribed storage jars from Mackay's 1:12 scale section drawings.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Clean complete jars (n=${vs.n_clean})</span>
            <span class="mv">r=+${vs.pearson_r}, ρ=+${vs.spearman_rho}</span>
          </div>
          <div class="metric-row">
            <span class="mk">Pooled OLS capacity &amp; MAE</span>
            <span class="mv">${vs.ols_l_per_cup} L/cup (MAE=${vs.mae_l} L, P=${vs.mae_p})</span>
          </div>
          <div class="metric-row">
            <span class="mk">M-2060 (4 strokes) pred vs. traced</span>
            <span class="mv gold">36.96 L vs. 36.72 L (-0.65%)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Black-Slipped Transport Jars</span>
            <span class="mv">${vs.bsj_mean_l} L (Oman/Bagasra 30–40 L)</span>
          </div>
        </div>
      </div>

      <div class="card">
        <span class="pill ok">Hardware lock · Clay reverses &amp; sea trade</span>
        <h3 style="margin-top:12px">Woven-cloth backs predict textile &amp; export signs</h3>
        <p style="font-size:14px;color:var(--muted);margin-top:8px">
          Across ${sl.dedup_n} stamp-deduplicated clay sealings, woven-cloth impressions on the reverse predict front-face cargo/export signs while granary terms invert; overseas seals confirm the same textile trade.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Cloth backs → cargo/export signs</span>
            <span class="mv">${sl.cloth_hits}/${sl.cloth_n} vs. ${sl.ctrl_hits}/${sl.ctrl_n} (OR=${sl.cloth_or}, P=${sl.cloth_p})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Granary terms on cloth backs</span>
            <span class="mv muted">Inverted (${sl.granary_cloth_pct}% vs. ${sl.granary_ctrl_pct}%)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Lothal #1 bulk stamp (*kalam *pāy)</span>
            <span class="mv">11/12 corpus (dedup P=${sl.sea_voyage_p})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Overseas *tai (Tell Umma 4/4 Tier 1)</span>
            <span class="mv">${ov.abroad_tai_hits}/${ov.abroad_tai_n} (OR=${ov.abroad_tai_or}, P=${fmtP(ov.abroad_tai_p)})</span>
          </div>
          <div class="metric-row">
            <span class="mk">Gulf round seals *āḷ calque</span>
            <span class="mv gold">${ov.gulf_al_hits}/${ov.gulf_al_n} (OR=${ov.gulf_al_or}, P=${fmtP(ov.gulf_al_p)})</span>
          </div>
        </div>
      </div>`;
  }

  /* =========================================================================
     ACT 5D: SANGAM BARS + REAL FLIPPABLE COPPER TABLET & W-STAND ARTIFACTS
     ========================================================================= */
  const sangamBarsEl = $("#sangamBars");
  if (sangamBarsEl && D.sangam_bars) {
    const maxV = Math.max(10, ...D.sangam_bars.map((b) => Math.max(b.obs, b.null || 0)));
    sangamBarsEl.innerHTML = D.sangam_bars
      .map((b) => {
        const wPct = Math.min(100, (b.obs / maxV) * 100);
        const nullPct = Math.min(100, ((b.null || 0) / maxV) * 100);
        const cls = b.kind === "drav" ? "drav" : b.kind === "caveat" ? "caveat" : "rival";
        return `
        <div class="bar-row">
          <span class="bar-lbl">${esc(b.lbl)}</span>
          <div class="bar-track">
            <div class="bar-fill ${cls}" style="width:${wPct.toFixed(1)}%"></div>
            <div class="bar-null-tick" style="left:${nullPct.toFixed(1)}%" title="Null mean: ${b.null}"></div>
          </div>
          <span class="bar-val">${b.obs} <span style="color:var(--muted)">(P=${fmtPText(b.p)})</span></span>
        </div>`;
      })
      .join("");
  }

  const extEl = $("#externalHighlights");
  if (extEl) {
    const cp = D.copper || {};
    const artifacts = [
      {
        pill: "ok",
        tag: `Independent Stag Lock · P = ${fmtPText(cp.stag_341_p)}`,
        title: "Mohenjo-daro Copper Tablet M-516 (Text ↔ Horned Stag)",
        desc: `Click photo to flip between chiseled text and the engraved horned stag matching ${inlineGlyphBadge("341", "*māṉ (stag)")}.`,
        photoA: "M-516_B",
        photoB: "M-516_A",
        labels: ["Engraved Horned Stag (Reverse)", "Chiseled Text (Obverse)"],
        signs: ["503", "615", "740", "341"],
      },
      {
        pill: "ok",
        tag: `Independent Plant-Vessel Lock · P = ${fmtPText(cp.plant_407_p)}`,
        title: "Mohenjo-daro Copper Tablet M-547 (Text ↔ Plant-Vessel Animal)",
        desc: `Text ends with ${inlineGlyphBadge("407", "*kōṭi (plant/new-cloth)")} directly opposite the engraved animal + plant-vessel reverse.`,
        photoA: "M-547_B",
        photoB: "M-547_A",
        labels: ["Engraved Animal & Plant-Vessel (Reverse)", "Chiseled Text ending in 407 (Obverse)"],
        signs: ["231", "017", "585", "095", "520", "032", "407"],
      },
      {
        pill: "warn",
        tag: "Key #3A Discovery Bilingual · 11/11 Lipi Elephants",
        title: "Mohenjo-daro Copper Tablet M-527 (Text ↔ Engraved Elephant)",
        desc: `Text carries ${inlineGlyphBadge("923", "*maruppu (tusk/ivory)")} opposite an engraved elephant (disclosed as discovery bilingual, not independent replication).`,
        photoA: "M-527_B",
        photoB: "M-527_A",
        labels: ["Engraved Elephant (Reverse)", "Chiseled Ivory-House Text (Obverse)"],
        signs: ["706", "033", "923", "740", "001"],
      },
      {
        pill: "ok",
        tag: "W-Stand Unicorn Lock · 22/329 vs 0/496 (P = 1.06×10⁻⁹)",
        title: "Harappa Giant W-Stand Unicorn Seal H-8 (4,356 mm²)",
        desc: `Weaving sign ${inlineGlyphBadge("405", "*tai (weave/cloth)")} occurs exclusively on W-stand cult-brazier unicorn seals across Harappa & Mohenjo-daro.`,
        photoA: "H-8_a",
        photoB: null,
        labels: ["Harappa Giant Seal H-8 (CISI Vol. 1)"],
        signs: ["921", "690", "002", "706", "033", "590", "405", "740", "001", "354"],
      },
    ];

    extEl.innerHTML = artifacts
      .map((a, i) => {
        const pA = PHOTOS[a.photoA];
        return `
        <div class="bridge-card" data-bi="${i}" data-side="A">
          <div class="bridge-thumb" data-action="flip" title="${a.photoB ? "Click to flip obverse and reverse" : "Click to zoom"}">
            ${pA ? `<img src="${pA.src}" alt="${esc(a.title)}" loading="lazy" />` : ""}
            <span class="bridge-flip-badge">${a.photoB ? "Flip" : "Zoom"}</span>
          </div>
          <div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <span class="pill ${a.pill}">${esc(a.tag)}</span>
              <button type="button" class="btn btn-sm" data-action="zoom" style="height:26px;padding:0 8px;font-size:12px">${uiIcon("search")}Inspect</button>
            </div>
            <div style="font-family:var(--font-display);font-weight:500;font-size:15px;margin-top:6px;color:var(--ink)">${esc(a.title)}</div>
            <div style="font-size:14px;color:var(--muted);margin-top:4px">${a.desc}</div>
          </div>
        </div>`;
      })
      .join("");

    extEl.addEventListener("click", (e) => {
      const card = e.target.closest(".bridge-card");
      if (!card) return;
      const a = artifacts[Number(card.dataset.bi)];
      if (e.target.closest('[data-action="zoom"]') || !a.photoB) {
        openLightbox({
          title: a.title,
          photoKeys: [a.photoA, a.photoB].filter(Boolean),
          labels: a.labels,
          signs: a.signs,
        });
        return;
      }
      if (e.target.closest('[data-action="flip"]')) {
        const nextSide = card.dataset.side === "A" ? "B" : "A";
        card.dataset.side = nextSide;
        const pm = PHOTOS[nextSide === "A" ? a.photoA : a.photoB];
        const img = card.querySelector("img");
        const badge = card.querySelector(".bridge-flip-badge");
        if (img && pm) img.src = pm.src;
        if (badge) badge.textContent = nextSide === "A" ? "Flip to text" : "Flip to art";
      }
    });
  }

  /* =========================================================================
     ACT 6: 4-TAB INTERACTIVE AUDIT LAB (ACTUAL GLYPHS IN EVERY ROW)
     ========================================================================= */
  const labTabs = $("#labTabs");
  if (labTabs) {
    labTabs.addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-btn");
      if (!btn) return;
      const tab = btn.dataset.tab;
      $$("#labTabs .tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
      $$(".lab-pane").forEach((p) => {
        p.hidden = p.id !== `pane-${tab}`;
      });
    });
  }

  // Tab 1: 360 Inscriptions (every sign is an actual vector glyph)
  const inscSearch = $("#inscSearch");
  const inscFilter = $("#inscFilter");
  const inscCount = $("#inscCount");
  const inscTableWrap = $("#inscTableWrap");
  const signInspector = $("#signInspector");

  function renderInscriptions() {
    if (!inscTableWrap) return;
    const q = (inscSearch?.value || "").trim().toLowerCase();
    const f = inscFilter?.value || "all";

    const rows = (D.inscriptions || []).filter((r) => {
      if (f === "photo" && !r.photo) return false;
      if (f === "unseen" && r.src !== "N") return false;
      if (f === "long" && (r.len || 0) < 6) return false;
      if (f === "overseas" && !(r.tags || []).includes("overseas")) return false;
      if (!q) return true;
      const hay = `${r.id} ${r.ref} ${r.site} ${r.obj} ${(r.signs || []).join(" ")} ${r.proto} ${r.eng}`.toLowerCase();
      return hay.includes(q);
    });

    if (inscCount) inscCount.textContent = `${rows.length} shown`;
    const slice = rows.slice(0, 120);

    inscTableWrap.innerHTML = `
      <table>
        <thead>
          <tr><th>Artifact</th><th>Site · Object</th><th>Indus script (click any glyph)</th><th>Proto-Dravidian</th><th>English gloss</th></tr>
        </thead>
        <tbody>
          ${slice
            .map(
              (r, ri) => `
            <tr>
              <td class="mono" style="white-space:nowrap">
                <strong>${esc(r.ref)}</strong><br/>
                <span class="pill ${r.src === "N" ? "ok" : ""}" style="margin-top:4px">${r.src === "N" ? "Unseen" : "Lipi"}</span>
                ${r.photo ? `<br/><button type="button" class="btn btn-sm" data-open-photo="${esc(r.photo)}" data-row-idx="${ri}" style="margin-top:4px;height:26px;padding:0 8px;font-size:12px">${uiIcon("camera")}Photo</button>` : ""}
              </td>
              <td><strong>${esc(r.site)}</strong><br/><span style="color:var(--muted);font-size:13px">${esc(r.obj)}${r.area ? ` · ${r.area} mm²` : ""}</span></td>
              <td style="min-width:190px">${(r.signs || [])
                .map((s) => {
                  const g = SIGN_MAP.get(String(s)) || SIGN_MAP.get(normSignCode(s));
                  return `<button type="button" class="sign-chip" data-sign="${esc(s)}" title="${esc(g ? `${g.sound} (${g.gloss})` : s)}">${glyphSvg(s, "sm")}<span class="chip-sub">${esc(g ? g.sound.split("/")[0] : s)}</span></button>`;
                })
                .join("")}</td>
              <td style="font-style:italic;color:var(--gold)">${esc(r.proto)}</td>
              <td>${esc(String(r.eng || "").replace(/\s*—\s*/g, ": "))}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>
      ${rows.length > 120 ? `<div class="mono" style="padding:12px;font-size:12px;color:var(--muted)">Showing first 120 of ${rows.length} matching inscriptions: type to narrow results.</div>` : ""}
    `;
    inscTableWrap._rows = slice;
  }

  if (inscTableWrap) {
    inscTableWrap.addEventListener("click", (e) => {
      const pbtn = e.target.closest("[data-open-photo]");
      if (pbtn) {
        const rec = inscTableWrap._rows?.[Number(pbtn.dataset.rowIdx)];
        if (rec) {
          openLightbox({
            title: `${rec.ref} · ${rec.site} (${rec.obj})`,
            photoKeys: [rec.photo],
            signs: rec.signs,
            caption: `${rec.proto}: ${rec.eng}`,
          });
        }
        return;
      }
      const chip = e.target.closest(".sign-chip");
      if (!chip || !signInspector) return;
      const code = chip.dataset.sign;
      const g = SIGN_MAP.get(code) || SIGN_MAP.get(normSignCode(code));
      signInspector.style.display = "flex";
      signInspector.style.alignItems = "center";
      signInspector.style.gap = "12px";
      if (g) {
        signInspector.innerHTML = `
          <div style="color:var(--patina)">${glyphSvg(code, "lg")}</div>
          <div>
            <strong style="color:var(--gold);font-size:15px">${esc(g.sound)}</strong> · Meaning: <strong>${esc(g.gloss)}</strong><br/>
            <span style="color:var(--muted)">Domain: ${esc(g.dom)} · Wave: ${esc(g.wave)} · Corpus freq: ${g.n} · Catalogue: ICIT ${esc(g.id)} / ${esc(g.m77)}</span>
          </div>`;
      } else {
        signInspector.textContent = `Sign ${code}: not in 272-sign glossary.`;
      }
    });
    inscSearch?.addEventListener("input", renderInscriptions);
    inscFilter?.addEventListener("change", renderInscriptions);
    renderInscriptions();
  }

  // Tab 2: 272-Sign Visual Glossary (actual glyph front and center)
  const glossSearch = $("#glossSearch");
  const glossTierFilter = $("#glossTierFilter");
  const glossCount = $("#glossCount");
  const glossTableWrap = $("#glossTableWrap");

  function renderGlossary() {
    if (!glossTableWrap) return;
    const q = (glossSearch?.value || "").trim().toLowerCase();
    const tf = glossTierFilter?.value || "all";
    const rows = (D.glossary || []).filter((g) => {
      if (tf !== "all" && g.tier !== tf) return false;
      if (!q) return true;
      return `${g.id} ${g.m77} ${g.sound} ${g.gloss} ${g.dom} ${g.wave} ${g.tier || ""}`.toLowerCase().includes(q);
    });
    if (glossCount) glossCount.textContent = `${rows.length} shown`;
    glossTableWrap.innerHTML = `
      <table>
        <thead>
          <tr><th>Glyph</th><th>Proto-Dravidian</th><th>Meaning</th><th>Tier · Domain</th><th>Catalogue</th><th>Freq</th></tr>
        </thead>
        <tbody>
          ${rows
            .map((g) => {
              const tCls = g.tier === "Tier 1" ? "ok" : g.tier === "Tier 3" ? "warn" : "";
              return `
            <tr>
              <td style="text-align:center;color:var(--patina)">${glyphSvg(g.id, "md")}</td>
              <td style="font-style:italic;color:var(--gold);font-weight:500">${esc(g.sound)}</td>
              <td>${esc(g.gloss)}</td>
              <td style="white-space:nowrap"><span class="pill ${tCls}" style="margin-right:4px">${esc(g.tier || "Tier 3")}</span><span class="pill">${esc(g.dom)}</span></td>
              <td class="mono" style="font-size:11px;color:var(--muted)">ICIT ${esc(g.id)} · ${esc(g.m77)}<br/>${esc(g.wave)}</td>
              <td class="mono">${g.n}</td>
            </tr>`;
            })
            .join("")}
        </tbody>
      </table>
    `;
  }
  if (glossTableWrap) {
    glossSearch?.addEventListener("input", renderGlossary);
    glossTierFilter?.addEventListener("change", renderGlossary);
    renderGlossary();
  }

  // Tab 3: Sangam Compounds (actual paired Indus glyphs!) + 16/29 Arch Locks (inline glyphs!)
  const sangamTableWrap = $("#sangamTableWrap");
  if (sangamTableWrap && D.sangam_compounds) {
    sangamTableWrap.innerHTML = `
      <table>
        <thead>
          <tr><th>Sangam / Chola Word</th><th>Indus Glyph Pairs</th><th>Lipi / New</th><th>Meaning</th></tr>
        </thead>
        <tbody>
          ${D.sangam_compounds
            .map((c) => {
              const pairHtml = (c.pairs || [])
                .map((pair) => {
                  const parts = String(pair).split("-");
                  return `<span class="g-inline" style="margin:2px">${parts.map((s) => glyphSvg(s, "sm")).join("")}</span>`;
                })
                .join("");
              return `
            <tr>
              <td><strong style="color:var(--patina)">${esc(c.word)}</strong><br/><span class="mono" style="font-size:0.68rem;color:var(--muted)">${esc(c.roots)} · DEDR ${esc(c.dedr)}</span></td>
              <td>${pairHtml}</td>
              <td class="mono">${c.lipi} / +${c.new}</td>
              <td>${esc(c.gloss)}</td>
            </tr>`;
            })
            .join("")}
        </tbody>
      </table>
    `;
  }

  const archTableWrap = $("#archTableWrap");
  if (archTableWrap && D.arch_locks) {
    archTableWrap.innerHTML = `
      <table>
        <thead>
          <tr><th>Prediction (with Actual Glyph)</th><th>Domain</th><th>OR</th><th>P</th><th>Hits</th></tr>
        </thead>
        <tbody>
          ${D.arch_locks
            .map(
              (a) => `
            <tr>
              <td>${enhanceInlineSignCodes(a.name)}</td>
              <td class="mono" style="font-size:0.73rem">${esc(a.domain)}</td>
              <td class="mono">${a.or_val != null ? Number(a.or_val).toFixed(2) : "-"}</td>
              <td class="mono">${fmtP(a.p)}</td>
              <td class="mono">${esc(a.hits)}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>
    `;
  }

  // Tab 4: 95 Honest Nulls (with inline Indus glyphs!)
  const nullSearch = $("#nullSearch");
  const nullCount = $("#nullCount");
  const nullTableWrap = $("#nullTableWrap");

  function renderNulls() {
    if (!nullTableWrap) return;
    const q = (nullSearch?.value || "").trim().toLowerCase();
    const rows = (D.honest_nulls || []).filter((n) => {
      if (!q) return true;
      return `${n.key} ${n.id} ${n.hyp} ${n.obs} ${n.note}`.toLowerCase().includes(q);
    });
    if (nullCount) nullCount.textContent = `${rows.length} logged`;
    nullTableWrap.innerHTML = `
      <table>
        <thead>
          <tr><th>Key</th><th>Hypothesis Tested</th><th>Observed</th><th>P</th><th>Why It Failed / Takeaway</th></tr>
        </thead>
        <tbody>
          ${rows
            .map(
              (n) => `
            <tr>
              <td class="mono" style="white-space:nowrap">${esc(n.key)}</td>
              <td><strong>${enhanceInlineSignCodes(n.hyp)}</strong><br/><span class="mono" style="font-size:0.68rem;color:var(--muted)">${esc(n.id)}</span></td>
              <td class="mono" style="font-size:0.74rem">${esc(n.obs)}</td>
              <td class="mono" style="font-size:0.74rem">${esc(n.p)}</td>
              <td style="font-size:0.84rem;color:var(--ink-soft)">${enhanceInlineSignCodes(n.note)}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>
    `;
  }
  if (nullTableWrap) {
    nullSearch?.addEventListener("input", renderNulls);
    renderNulls();
  }

  /* =========================================================================
     ACT 6B: PHOTO-VERIFIED GOLD-83 ANTHOLOGY & PROSPECTIVE PRE-REGISTRATION
     ========================================================================= */
  const anthologyPreregGrid = $("#anthologyPreregGrid");
  if (anthologyPreregGrid && D.gold_anthology && D.prereg_vault) {
    const ga = D.gold_anthology;
    const pv = D.prereg_vault;
    anthologyPreregGrid.innerHTML = `
      <div class="card">
        <span class="pill ok">Primary plate audit · ${ga.n_sites} sites</span>
        <h3 style="margin-top:12px">Gold-standard anthology of ${ga.n_inscriptions} complete inscriptions</h3>
        <p style="font-size:14px;color:var(--muted);margin-top:8px">
          Directly inspected sign by sign against CISI Vols. 1–2 and Mackay (1938) photographic plates under conservative Krishnamurti Proto-Dravidian phonology, documenting real catalogue catches invisible in digital sign tables.
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Strictly 100% Tier-1 Ironclad inscriptions</span>
            <span class="mv">${ga.n_100pct_tier1}/${ga.n_inscriptions} (${ga.pct_100pct_tier1}% · ${ga.pct_tokens_tier1}% tokens)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Directly plate-verified (CISI 1–2 &amp; Mackay)</span>
            <span class="mv">${ga.n_plate_verified}/${ga.n_inscriptions} (${ga.pct_plate_verified}% · ${ga.n_catches} plate catches)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Minimal pair: M-595 vs. M-231 (*cikka)</span>
            <span class="mv gold">2,841 vs. 240 mm² (11.8×)</span>
          </div>
          <div class="metric-row">
            <span class="mk">Minimal pair: C-2 vs. H-75 (*cikka)</span>
            <span class="mv gold">1,228 vs. 196 mm² (6.3×)</span>
          </div>
        </div>
      </div>

      <div class="card">
        <span class="pill ok">Cryptographic freeze · Zero-leakage prospective test</span>
        <h3 style="margin-top:12px">SHA-256 pre-registration vault for post-1977 corpora</h3>
        <p style="font-size:14px;color:var(--muted);margin-top:8px">
          The complete 272-sign key, pre-1977 quarantine table, and ${pv.n_predictions} deterministic pass/fail thresholds (P1–P8) are hash-locked ahead of post-1977 excavations (Fuls 2023 ICIT, CISI 3.2/3.3, Bahrain Dilmun tokens).
        </p>
        <div class="metric-list">
          <div class="metric-row">
            <span class="mk">Frozen pre-1977 quarantine scope</span>
            <span class="mv">${pv.quarantine_ids.toLocaleString()} IDs · ${pv.quarantine_seqs.toLocaleString()} seqs</span>
          </div>
          <div class="metric-row">
            <span class="mk">Locked prospective predictions</span>
            <span class="mv">P1–P8 (seed 20261203 · 5,000 perms)</span>
          </div>
          <div class="metric-row" style="flex-direction:column;align-items:flex-start;gap:4px">
            <span class="mk">prereg_frozen_key_v1.json SHA-256</span>
            <span class="mono" style="font-size:11px;color:var(--patina);word-break:break-all">${esc(pv.sha256)}</span>
          </div>
        </div>
      </div>`;
  }

  // Tap-to-toggle hover glossary definitions on touch screens
  document.addEventListener("click", (e) => {
    const tip = e.target.closest(".term-tip");
    $$(".term-tip.open").forEach((el) => {
      if (el !== tip) el.classList.remove("open");
    });
    if (tip) tip.classList.toggle("open");
  });
})();
