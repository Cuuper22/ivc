# The Indus Valley Script — Decipherment Pipeline & Open Audit

> **Interactive Visual Guide (Real Artifacts & Actual Indus Glyphs):** **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**
> **20-Page Manuscript:** [`paper/manuscript.pdf`](paper/manuscript.pdf) · **129-Node Proof DAG:** [`docs/explorer.html`](https://cuuper22.github.io/ivc/explorer.html) · **1-Page Referee Audit Map:** [`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md)

For a century, the 4,000-year-old seals of the Indus Valley Civilization (Mohenjo-daro, Harappa, Dholavira, Lothal; c. 2600–1900 BCE) remained undeciphered: texts average ~4–5 signs and no bilingual monument survives. This repository implements an end-to-end, fully reproducible computational decipherment locking **272 signs** (**266** strict phonetic/metrology/allograph + 6 structural-only) in **Proto-Dravidian**, achieving **93.29%** combined intact token coverage (**3,301/4,163 = 79.29%** intact faces 100%-decoded) and **96.44%** on strictly unseen holdout seals (**504/563 = 89.52%** unseen intact faces 100%-decoded), with **6-wave pairwise-disjoint PhonSt Fisher P = 2.13 × 10⁻¹⁰** and **PhonEx Fisher P = 2.74 × 10⁻⁸** across **115** disjoint signs.

---

## 1. Read a Real 4,200-Year-Old Harappan Seal Right Now

No catalogue numbers to memorize — look directly at **Harappa Bar Seal `H-134`** (CISI Vol. 1¹) and read its seven carved signs **right-to-left** straight off the stone:

<p align="center">
  <img src="docs/assets/photos/H-134_clay.jpg" width="460" alt="Excavated Harappa bar seal H-134 (CISI Vol. 1)" />
  <br/>
  <sub><em>Actual excavated Harappa seal H-134 (CISI Vol. 1: Joshi &amp; Parpola 1987). Read the seven carved glyphs from <strong>right to left</strong> below.</em></sub>
</p>

| Order (R→L) | Actual Indus Glyph | Drawn Object | Spoken Sound (Proto-Dravidian) | Meaning in Docket |
|:---:|:---:|---|---|---|
| **1** | <img src="docs/assets/glyphs/861.svg" width="32" height="32" alt="diamond-share glyph"/> | Lozenge / Diamond | `*kāṇam` | Tax-Share / Levy |
| **2** | <img src="docs/assets/glyphs/002.svg" width="32" height="32" alt="two strokes glyph"/> | Two Strokes | `*iru` | Two (`2`) |
| **3** | <img src="docs/assets/glyphs/003.svg" width="32" height="32" alt="three strokes glyph"/> | Three Strokes | `*mū` | Three (`3`) |
| **4** | <img src="docs/assets/glyphs/220.svg" width="32" height="32" alt="fish star glyph"/> | Fish | `*mīṉ` *(fish = star)* | Star (`*mummīṉ` = Three-Star / Orion) |
| **5** | <img src="docs/assets/glyphs/590.svg" width="32" height="32" alt="tied sack bale glyph"/> | Tied Sack | `*mūṭai` | Cargo Bale |
| **6** | <img src="docs/assets/glyphs/405.svg" width="32" height="32" alt="weaving comb glyph"/> | Weaving Comb | `*tai` | Weaving / Cloth |
| **7** | <img src="docs/assets/glyphs/740.svg" width="32" height="32" alt="handled jar house glyph"/> | Handled Jar | `*kuṭi` *(jar `*kuṭam` = house `*kuṭi`)* | House / Lineage |

> **Reading:** *“2 kāṇam-shares — Of the Three-Star (Orion / `*mummīṉ`) Bale-Weaving House.”*
> Want to flip real carved stone seals into wet clay, flip 2-sided Harappan ration tablets, and click every sign on the 3-meter Dholavira monument? Open **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**.

---

## 2. Headline Results at a Glance (Audit-Verified)

Every metric below is generated deterministically from [`work_scripts/`](work_scripts/) and checked by `verify_key8_e2e.py` (**60/60 Tiers 1–3 PASS**):

| Pillar | Headline Result | Exact Statistical Test |
|---|---|---|
| **Locked Lexicon** | **272** signs (**266** strict + 6 structural-only) | [`work_data/key8c/master_audit_table_v3.json`](work_data/key8c/master_audit_table_v3.json) |
| **Intact Corpus Coverage** | **93.29%** combined (**14,183/15,203** tokens; **3,301/4,163 = 79.29%** faces 100%-decoded) | Training Lipi: **92.82%** (**3,600** intact faces) |
| **Unseen Holdout Parity** | **96.44%** unseen Mahadevan holdout (**504/563 = 89.52%** faces 100%-decoded) | Beats training on **22/22** clean tiers (+0.22 to +5.06 pp) |
| **7-Language Rebus Race (115 Disjoint Signs)** | **Proto-Dravidian wins 6/6 disjoint waves:** PhonSt **72/115** (z = +6.08, Fisher **P = 2.13 × 10⁻¹⁰**, Bonf-7 **P = 1.49 × 10⁻⁹**); PhonEx **45/115** (z = +5.53, Fisher **P = 2.74 × 10⁻⁸**, Bonf-7 **P = 1.92 × 10⁻⁷**) | All 6 rival families (**OIA, Munda, Sumerian, Elamite, Akkadian, Burushaski**) + 7 daughter controls have strictly >0 eligible pairs under uniform clustering and **0/6 pass Bonf-7** |
| **Strict Vowel-Length Control** | Retaining short vs. long vowels (`a≠ā`, `i≠ī`, etc.): **PhonEx_VL 31/115** (Fisher **P = 1.86 × 10⁻⁵**, Bonf-7 **P = 1.30 × 10⁻⁴**); **PhonSt_VL 58/115** (Fisher **P = 4.84 × 10⁻⁹**) | **6/6** leave-one-wave-out jackknife drops still pass Bonf-7 (max P = 0.0195) |
| **Old Tamil / Sangam Continuity** | **50** attested pure-Dravidian Sangam/Chola compounds on Lipi (**52** combined; **32** non-numeral; IA loan DEDR 201 excluded) | **P = 0.00020** (5,000 shuffles); **0** Prakrit loans; OIA & Ur III rivals null |
| **Multi-Face Double-Entry Tablets** | **423/592 (71.45%)** wholly intact multi-face objects 100%-decoded | **82.34%** (**303/368**, **P = 0.00020**) pair WHO/OFFICE front ↔ MEASURE/RATION back |
| **Physical Archaeology & Monument** | Elite seals **46.5% larger** than Subordinate (**778.4 vs. 531.2 mm²**, **P = 0.00020**); **16/29** non-circular Wave-5/6 locks; **Dholavira North Gate** (`144.1`) **8/10** strict phonetic (**9/10** w/ corpus <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle" alt="passage-tax glyph"/>, 10/10 glossed w/ portal <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle" alt="gate-portal glyph"/>) | Zero-circularity audit removes tautological <img src="docs/assets/glyphs/824.svg" width="20" height="20" align="absmiddle" alt="split sign 824"/> labels & separates Key #3A <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle" alt="tusk glyph"/> discovery bilingual from independent copper locks (`P = 1.02 × 10⁻³⁰`, stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle" alt="stag glyph"/> `P = 0.0040`, plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle" alt="plant-vessel glyph"/> `P = 0.0120`) |
| **Negative Controls** | **95** transparently logged honest nulls (Meluhha acrophony, Prakrit loans, OIA/Sumerian rivals, failed Wave-6 candidates) | [`work_data/key8c/honest_null_registry_v3.csv`](work_data/key8c/honest_null_registry_v3.csv) |

---

## 3. Real Excavated Artifacts Behind the Physical Locks

| Carved Stone ↔ Clay Impression (`M-651`, CISI 2¹) | Two-Sided Ration Token (`H-248`, CISI 1¹) | Engraved Copper Bilingual (`M-527`, CISI 1¹) |
|:---:|:---:|:---:|
| <img src="docs/assets/photos/M-651_stone.jpg" width="130" alt="M-651 stone"/> <img src="docs/assets/photos/M-651_clay.jpg" width="130" alt="M-651 clay"/> | <img src="docs/assets/photos/H-248_A.jpg" width="130" alt="H-248 front"/> <img src="docs/assets/photos/H-248_B.jpg" width="130" alt="H-248 back 3 cups"/> | <img src="docs/assets/photos/M-527_A.jpg" width="130" alt="M-527 text"/> <img src="docs/assets/photos/M-527_B.jpg" width="130" alt="M-527 elephant"/> |
| Mirror stone flips into right-to-left clay reading: <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/002.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/240.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/220.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/717.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/740.svg" width="20" height="20" align="absmiddle"/> (*2 quarter-shares · Rayed-Star Foundational House*) | Front names the Bound-Guild Star-Clan House; back reads <img src="docs/assets/glyphs/033.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/700.svg" width="20" height="20" align="absmiddle"/> (**3 aḷa-cups = 27.6 L**) | Text carries <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (*`*maruppu`* tusk/ivory) opposite an engraved elephant (Key #3A discovery bilingual) |

<p align="center">
  <img src="docs/assets/photos/dholavira_drawing.jpg" width="700" alt="Dholavira North Gate 10-sign signboard survey drawing (Bisht 2015 ASI)" /><br/>
  <img src="docs/assets/photos/dholavira_insitu.jpg" width="420" alt="Dholavira North Gate 3-meter gypsum signboard in situ (Bisht 2015 ASI)" /><br/>
  <sub><em>The 3-meter Dholavira North Gate signboard (Bisht 2015 ASI²):</em> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/388.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/850.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/031.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/798.svg" width="20" height="20" align="absmiddle"/></sub>
</p>

---

## 4. How the Proof Works (5 Independent Locks)

```mermaid
flowchart LR
    A["1. Sound-Free Grammar<br/>Head-final SOV 93.5%/98.4%<br/>Base-12 Vessel Math (0/438 fives)"] --> B["2. 7-Language Rebus Race<br/>115 Disjoint Signs × 5,000 Shuffles<br/>Dravidian P = 2.13e-10; 0/6 Rivals Pass"]
    B --> C["3. Strict Unseen Holdout<br/>563 Unpartnered Mahadevan Seals<br/>96.44% Unseen > 92.82% Training"]
    C --> D["4. Physical Archaeology<br/>Seal Area 778 vs 531 mm²<br/>82.3% 2-Face Ledger · Dholavira 8/10"]
    D --> E["5. 1,500-Year Sangam Bridge<br/>50 Pure-Dravidian Compounds<br/>P = 0.00020 · 0 Prakrit Loans"]
```

![7-Language Rebus Benchmark across 115 pairwise-disjoint signs](paper/figures/fig2.png)

![Unseen Holdout Parity and Exogenous Physical Validation](paper/figures/fig3.png)

---

## 5. Verify Everything in 3 Commands (No Network Needed)

```bash
# 1. Install lightweight scientific Python dependencies (Python 3.10+ & Node 20+)
python3 -m pip install -r requirements.txt

# 2. Syntax-check all live scripts & site bundles, then run the 60-check E2E audit (Tiers 1–3)
make check && make verify

# 3. Verify all Key #1–#8 deliverables & regenerate the interactive website + figures
make reproduce
```

For a 1-page table mapping every claim in the paper to its exact Python script, JSON output key, and rerun command (plus the complete log of all 5 external-audit remediations), see **[`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md)**.

---

## 6. Clean Repository Layout

Everything at root belongs strictly to the active Key #1–#8 decipherment pipeline. Prior exploratory runs, dead ends, legacy drafts, and the earlier September 2026 site are preserved cleanly inside [`archive/`](archive/README.md).

```text
ivc/
├── README.md               # You are here — visual front door with real artifacts & glyphs
├── REVIEWER_GUIDE.md       # 1-page claim → script → JSON → command audit map
├── paper/                  # 20-page LaTeX manuscript, bibliography, PDF & Figures 1–5
├── docs/                   # Animated Visual Guide, 273 vector SVGs, 38 CISI/ASI photos & Audit Lab (GitHub Pages)
├── map_page/               # Interactive 129-node Proof DAG Explorer
├── work_scripts/           # 36 portable production scripts (Key #1–#8 + audit + site build)
├── work_data/              # Deterministic JSON/CSV outputs backing every number in the paper
├── jobs/out/               # 27 Key #1–#8 & Gulf3 milestone audit reports
├── PAPER_DRAFT.md          # Complete prose draft synchronized with paper/manuscript.tex
├── READINGS_KEY7.md        # 360+ complete sign-by-sign decoded inscriptions & glossary
├── AGENTS.md / MAP.md / DIARY.md  # Project rules, live belief map, and chronological research log
└── archive/                # Historical record: early attempts, dead ends, 571 legacy scripts & old site
```

---

## Credits & Citation

- **¹ Seal & Tablet Photographs:** *Corpus of Indus Seals and Inscriptions* (CISI) Vol. 1 (J. P. Joshi & A. Parpola 1987, ASI / Suomalainen Tiedeakatemia), Vol. 2 (S. G. M. Shah & A. Parpola 1991), and Vol. 3 (A. Parpola, B. M. Pande & P. Koskikallio 2010).
- **² Dholavira North Gate Signboard:** R. S. Bisht (2015), *Excavations at Dholavira (1989–90 to 2004–2005)*, Archaeological Survey of India.
- **Indus Vector Glyphs:** Standardized outlines extracted from the open ICIT/Wells sign-list font (`indus-font.woff2`), cross-referenced against B. K. Wells (2015) and I. Mahadevan (1977).
- **Citation:** See [`CITATION.cff`](CITATION.cff) — Cúper (Yousef) Anas (2026), *A Computational Decipherment of the Indus Valley Script*.
