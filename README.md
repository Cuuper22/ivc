# The Indus Valley Script — Decipherment Pipeline & Open Audit

> **Interactive Visual Guide (Zero Prior Knowledge Needed):** **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**
> **20-Page Manuscript:** [`paper/manuscript.pdf`](paper/manuscript.pdf) · **129-Node Proof DAG:** [`docs/explorer.html`](https://cuuper22.github.io/ivc/explorer.html) · **1-Page Referee Cheat Sheet:** [`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md)

For a century, the 4,000-year-old seals of the Indus Valley Civilization (Mohenjo-daro, Harappa, Dholavira, Lothal; c. 2600–1900 BCE) remained undeciphered: texts average ~4–5 signs and no bilingual monument survives. This repository implements an end-to-end, fully reproducible computational decipherment locking **272 signs** (**266** strict phonetic/metrology/allograph + 6 structural-only) in **Proto-Dravidian**, achieving **93.29%** combined intact token coverage (**3,301/4,163 = 79.29%** intact faces 100%-decoded) and **96.44%** on strictly unseen holdout seals (**504/563 = 89.52%** unseen intact faces 100%-decoded), with **6-wave pairwise-disjoint PhonSt Fisher P = 2.13 × 10⁻¹⁰** and **PhonEx Fisher P = 2.74 × 10⁻⁸** across **115** disjoint signs.

---

## 1. One Real Seal Decoded Sign-by-Sign (30-Second Intuition)

Most Indus seals were carved in mirror image on tiny 2–3 cm soapstone stamps. Pressed into wet clay on cargo bales, they read **right-to-left** in rigid head-final grammar (`Modifier → House → Role`). Here is an 8-sign seal excavated 1,000 km northwest of the Indus at **Gonur Depe** (Turkmenistan, `Lipi-4155.1`):

| # | Sign | Drawn Object | Spoken Rebus (Proto-Dravidian) | Meaning in Docket |
|---:|:---:|---|---|---|
| 1 | `285` | Crown / Crest | `*cūṭu` | Crest-Bundle (Elite Title) |
| 2 | `002` | Two Strokes | `*iru` | Two / Double |
| 3 | `235` | Roofed Fish | `*oḷi-mīṉ` | Bright-Star |
| 4 | `220` | Fish | `*mīṉ` (fish = star) | Star-Clan |
| 5 | `125` | Bow-Bearer | `*vil-āḷ` | Merchant / Agent |
| 6 | `590` | Tied Sack | `*mūṭai` | Cargo Bale |
| 7 | `390` | Comb / Loom | `*tai` | Weaving / Textile |
| 8 | `740` | Handled Jar | `*kuṭi` (jar `*kuṭam` = house `*kuṭi`) | House / Lineage |

> **Reading:** *“Of the Crest-Bundle Two-Bright-Star Star-Clan Merchant Bale-Weaving House.”*
> Want to stamp 3D seals yourself, play with Harappan 12-cup math, and watch the 5,000-shuffle 7-language race live? Open **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**.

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
| **Physical Archaeology & Monument** | Elite seals **46.5% larger** than Subordinate (**778.4 vs. 531.2 mm²**, **P = 0.00020**); **16/29** non-circular Wave-5/6 locks; **Dholavira North Gate** (`144.1`) **8/10** strict phonetic (**9/10** w/ corpus `645?`, 10/10 glossed w/ portal `611`) | Zero-circularity audit removes tautological `824a/b` labels & distinguishes Key #3A `923` discovery bilingual from independent copper locks (`P = 1.02 × 10⁻³⁰`, `341` stag `P = 0.0040`, `407` plant `P = 0.0120`) |
| **Negative Controls** | **95** transparently logged honest nulls (Meluhha acrophony, Prakrit loans, OIA/Sumerian rivals, failed Wave-6 candidates) | [`work_data/key8c/honest_null_registry_v3.csv`](work_data/key8c/honest_null_registry_v3.csv) |

---

## 3. How the Proof Works (5 Independent Locks)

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

## 4. Verify Everything in 3 Commands (No Network Needed)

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

## 5. Clean Repository Layout

Everything in the top-level directory is strictly part of the active Key #1–#8 decipherment pipeline. All prior exploratory runs, dead ends, legacy drafts, and the earlier September 2026 site are preserved intact inside [`archive/`](archive/README.md).

```text
ivc/
├── README.md               # You are here — visual overview & quickstart
├── REVIEWER_GUIDE.md       # 1-page claim → script → JSON → command audit map
├── paper/                  # 20-page LaTeX manuscript, bibliography, PDF & Figures 1–5
├── docs/                   # Animated Visual Guide & Audit Lab (GitHub Pages root)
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

## Citation

If you use the corpus, lexicon, or verification pipeline, please cite [`CITATION.cff`](CITATION.cff) or:

> Cúper (Yousef) Anas (2026). *A Computational Decipherment of the Indus Valley Script: 272 Proto-Dravidian Sign Readings Verified by Disjoint Multi-Language Rebus Benchmarks, Unseen Holdout Parity, and Exogenous Archaeological Locks.* Open Repository: `https://github.com/Cuuper22/ivc`.
