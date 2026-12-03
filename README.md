# The Indus Valley Script: Decipherment Pipeline & Open Audit

> **Interactive Visual Guide (Real Artifacts & Actual Indus Glyphs):** **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**
> **27-Page Manuscript:** [`paper/manuscript.pdf`](paper/manuscript.pdf) · **129-Node Proof DAG:** [`docs/explorer.html`](https://cuuper22.github.io/ivc/explorer.html) · **1-Page Referee Audit Map:** [`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md)

For a century, the 4,000-year-old seals of the Indus Valley Civilization (Mohenjo-daro, Harappa, Dholavira, Lothal; c. 2600–1900 BCE) remained undeciphered: texts average ~4–5 signs and no bilingual monument survives. This repository implements an end-to-end, fully reproducible computational decipherment locking **272 signs** (**89 Tier-1 Ironclad core** covering **76.14%** combined / **81.95%** unseen; **+101 Tier-2 Strong** reaching **90.59%** / **94.23%** unseen; **+82 Tier-3 Provisional tail** contributing **2.70%**) in **Proto-Dravidian**, achieving **93.29%** combined intact token coverage (**3,301/4,163 = 79.29%** intact faces 100%-decoded) and **96.44%** on strictly unseen holdout seals (**504/563 = 89.52%** unseen intact faces 100%-decoded), with **6-wave pairwise-disjoint PhonSt Fisher P = 2.13 × 10⁻¹⁰** and **PhonEx Fisher P = 2.74 × 10⁻⁸** across **115** disjoint signs.

---

## 1. Read a Real 4,200-Year-Old Harappan Seal Right Now

No catalogue numbers to memorize: look directly at **Harappa Bar Seal `H-134`** (CISI Vol. 1¹) and read its seven carved signs **right-to-left** straight off the stone:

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
| **6** | <img src="docs/assets/glyphs/405.svg" width="32" height="32" alt="weaving comb glyph"/> | Weaving Comb | `*tay (*tai)` | Weaving / Cloth |
| **7** | <img src="docs/assets/glyphs/740.svg" width="32" height="32" alt="handled jar house glyph"/> | Handled Jar | `*kuṭi` *(jar `*kuṭam` = house `*kuṭi`)* | House / Lineage |

> **Reading:** *“2 kāṇam-shares: Of the Three-Star (Orion / `*mummīṉ`) Bale-Weaving House.”*
> Want to flip real carved stone seals into wet clay, flip 2-sided Harappan ration tablets, and click every sign on the 3-meter Dholavira monument? Open **[cuuper22.github.io/ivc](https://cuuper22.github.io/ivc/)**.

---

## 2. Headline Results at a Glance

Every metric below is generated deterministically from [`work_scripts/`](work_scripts/) and checked by `verify_key8_e2e.py` (**60/60 Tiers 1–3 PASS**):

| Pillar | Headline Result | Exact Statistical Test |
|---|---|---|
| **Tiered Locked Lexicon** | **89 Tier-1 Ironclad core** (**76.14%** combined / **81.95%** unseen; **87/89 = 97.8%** multi-branch Proto-Dravidian, **0/89** palatalization) + **101 Tier-2 Strong** (**90.59%** / **94.23%**) + **82 Tier-3 Tail** (`+2.70%`) = **272** signs (**266** strict) | [`work_data/gap3/gap3a_tiered_lexicon_272.csv`](work_data/gap3/gap3a_tiered_lexicon_272.csv) · [`knife1_tier1_89_audit.csv`](work_data/knives/knife1_tier1_89_audit.csv) |
| **Intact & Unseen Coverage** | **93.29%** combined (**14,183/15,203** tokens; **3,301/4,163 = 79.29%** faces 100%-decoded); **96.44%** unseen Mahadevan holdout (**504/563 = 89.52%** unseen faces 100%-decoded) | Unseen holdout beats Lipi training (**92.82%**) on **22/22** clean tiers (`+0.22` to `+5.06 pp`) |
| **7-Language Rebus Race & Strict Krishnamurti Phonology** | **Proto-Dravidian wins 6/6 disjoint waves:** PhonSt **72/115** (Fisher **P = 2.13 × 10⁻¹⁰**), PhonEx **45/115** (Fisher **P = 2.74 × 10⁻⁸**); **zero-folding Krishnamurti identity** (`V≠V̄`, `l≠ḷ≠ḻ`, `r≠ṟ`, `n≠ṇ≠ṉ`, `t≠ṭ≠ṟ`, `k≠c`, `p≠v`): **31/115** Orig (**Fisher B7 = 9.60 × 10⁻⁵**) & **41/115** Blind SVG (**Fisher B7 = 0.00010**); reversing late `*k->c-` strengthens `Z` to **+4.05/+4.01** while late Tamil drops to **+1.57** (`P = 0.069`) | All 6 rival families (**OIA, Munda, Sumerian, Elamite, Akkadian, Burushaski**) + 7 daughter controls have `> 0` eligible pairs and **0/6 pass Bonf-7** |
| **Blinded Raw-SVG & Anti-Leakage Ablations** | **Blinded SVGs (`G001–G115`):** **79/115** PhonSt / **54/115** PhonEx (**Fisher P = 3.85 × 10⁻⁸**, 0/6 rivals); **drop all 24 famous signs** (`K = 91`): `Z = +4.75/+4.73` (**B7 = 0.0014**); **drop Waves 1–2** (`K = 79` obscure signs, med freq 18): `Z = +4.17/+3.98` (**P = 0.0002**); **115/115** LOO pass B7; **drop Top-10 leverage** keeps `Z = +3.53/+3.23`; **63 verified-only** & **1-word primary noun** both clear B7 | **Within-slot shuffle collapse** preserving 100% of frequencies & syntax drops every benchmark **−84.0% to −111.2%** (**P = 0.001**); offline zero-leakage human blind kit ready ([`blind_labeler.html`](work_data/knives/human_blind_kit/blind_labeler.html)) |
| **Morpho-Logographic Syntax & Typology** | **3/10** visually unrelated homophone pairs converge on the **exact same Sangam compound** (**P = 0.0002**; phonetic-complement null confirms morpho-logographic rebus); **5-language WALS morphosyntax:** Proto-Dravidian #1 on unseen holdout (**0.821, P = 0.0002**) | Bare `740` (`*kuṭi`) final **69.8% / 64.4%** vs oblique `741/742/745` **1.9% / 12.2%** (**P = 5.16 × 10⁻⁸⁷ / 7.20 × 10⁻¹¹**) |
| **Physical Hardware Metrology (3 Locks)** | **Copper/bronze blades:** mass **`r = +0.986, P = 0.0004`**, tens-arch **100%** copper-exclusive (**P = 1.25 × 10⁻¹⁵**), Hansi axes **`1,363.75 g = 99.91%`** of `na₄ Tilmun{ki}` mina (Yule Copper Hoard control null `P = 0.111`); **OOS storage jars:** **`r = +0.987, 9.61 L/cup, P = 0.0078`** (`M-2060` `−0.65%`); **Clay-sealing reverses (`N = 45`):** cloth backs **`OR = 19.38, P = 0.0053`** (`Granary` inverted), Lothal `*kalam *pāy` `11/12` (dedup `P = 0.0183`) | Strictly out-of-sample on Mackay 1938/1943, Vats 1940, Rao 1985, CISI 1–2, and Yule 1985 |
| **Photo-Verified Anthology & Prospective Vault** | **Gold-Standard Anthology (`83` complete inscriptions, 11 sites):** **70/83 (84.3%)** 100% Tier-1, **68/83 (81.9%)** directly plate-verified on CISI 1–2 / Mackay 1938 (10 epigraphic catches; minimal pairs `M-595` `2,841 mm²` vs `M-231` `240 mm²` **11.8×**; `C-2` `1,228 mm²` vs `H-75` `196 mm²` **6.3×**); **SHA-256 Pre-Registration Vault** (`65200e6c…30f807`) locking `P1–P8` ahead of post-1977 corpora | [`knife3_gold_anthology.csv`](work_data/knives/knife3_gold_anthology.csv) · [`prereg_manifest_sha256.txt`](work_data/knives/prereg_manifest_sha256.txt) |
| **Sangam, Multi-Face & Physical Archaeology** | **50** attested pure-Dravidian Sangam/Chola compounds (**32** non-numeral, **P = 0.00020**, **0** Prakrit); **423/592 (71.45%)** wholly intact multi-face objects 100%-decoded (**82.34%** `WHO \|\| MEAS`, **P = 0.00020**); Elite seals **778.4 vs. 531.2 mm²** (**P = 0.00020**); **Dholavira** **8/10** strict (**9/10** w/ <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle" alt="passage-tax glyph"/>, 10/10 w/ <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle" alt="gate-portal glyph"/>) | Abroad `*tai` **7/10 vs 11%** (**OR = 18.96, P = 1.74 × 10⁻⁵**, Tell Umma **4/4** Tier-1); Gulf `*āḷ` **OR = 62.29, P = 7.57 × 10⁻¹⁹**; independent copper locks (`P = 1.02 × 10⁻³⁰`, <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle" alt="stag glyph"/> `0.0040`, <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle" alt="plant-vessel glyph"/> `0.0120`); **95** logged honest nulls |

---

## 3. Real Excavated Artifacts Behind the Physical Locks

| Carved Stone ↔ Clay Impression (`M-651`, CISI 2¹) | Two-Sided Ration Token (`H-248`, CISI 1¹) | Engraved Copper Bilingual (`M-527`, CISI 1¹) |
|:---:|:---:|:---:|
| <img src="docs/assets/photos/M-651_stone.jpg" width="130" alt="M-651 stone"/> <img src="docs/assets/photos/M-651_clay.jpg" width="130" alt="M-651 clay"/> | <img src="docs/assets/photos/H-248_A.jpg" width="130" alt="H-248 front"/> <img src="docs/assets/photos/H-248_B.jpg" width="130" alt="H-248 back 3 cups"/> | <img src="docs/assets/photos/M-527_A.jpg" width="130" alt="M-527 text"/> <img src="docs/assets/photos/M-527_B.jpg" width="130" alt="M-527 elephant"/> |
| Mirror stone flips into right-to-left clay reading: <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/002.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/240.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/220.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/717.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/740.svg" width="20" height="20" align="absmiddle"/> (*2 quarter-shares · Rayed-Star Foundational House*) | Front names the Bound-Guild Star-Clan House; back reads <img src="docs/assets/glyphs/033.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/700.svg" width="20" height="20" align="absmiddle"/> (**3 aḷa-cups = 27.6 L**) | Text carries <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (*`*mar-Vppu`* tusk/ivory) opposite an engraved elephant (Key #3A discovery bilingual) |

<p align="center">
  <img src="docs/assets/photos/dholavira_drawing.jpg" width="700" alt="Dholavira North Gate 10-sign signboard survey drawing (Bisht 2015 ASI)" /><br/>
  <img src="docs/assets/photos/dholavira_insitu.jpg" width="420" alt="Dholavira North Gate 3-meter gypsum signboard in situ (Bisht 2015 ASI)" /><br/>
  <sub><em>The 3-meter Dholavira North Gate signboard (Bisht 2015 ASI²):</em> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/388.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/850.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/031.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/> <img src="docs/assets/glyphs/798.svg" width="20" height="20" align="absmiddle"/></sub>
</p>

---

## 4. How the Proof Works (5 Independent Locks)

```mermaid
flowchart LR
    A["1. Sound-Free Grammar<br/>Head-final SOV 93.5%/98.4%<br/>WALS Unseen P = 0.0002<br/>Base-12 Vessel Math (0/438 fives)"] --> B["2. 7-Language Blinded Rebus<br/>115 Disjoint · P = 2.13e-10<br/>Zero-Fold Krishnamurti 41/115<br/>Drop-24-Famous & Drop-W1/2 Pass"]
    B --> C["3. Strict Unseen & Pre-Reg<br/>89 Tier-1 = 81.95% Unseen<br/>272 Total = 96.44% Unseen<br/>SHA-256 Vault Locked for Post-1977"]
    C --> D["4. Physical Hardware & Plates<br/>Blades r=+0.986 · Jars r=+0.987<br/>Cloth Sealings OR=19.38<br/>83 Gold Anthology · Dholavira 8/10"]
    D --> E["5. Sangam & Overseas Trade<br/>50 Pure-Dravidian Compounds<br/>Abroad Cloth OR=18.96<br/>Gulf *āḷ Calque OR=62.29"]
```

![7-Language Rebus Benchmark across 115 pairwise-disjoint signs](paper/figures/fig2.png)

![Unseen Holdout Parity and Exogenous Physical Validation](paper/figures/fig3.png)

---

## 5. Verify Everything in 3 Commands (No Network Needed)

```bash
# 1. Install lightweight scientific Python dependencies (Python 3.10+ & Node 20+)
python3 -m pip install -r requirements.txt

# 2. Syntax-check all live scripts & site bundles, run 60-check E2E audit, and verify pre-reg SHA-256 manifest
make check && make verify && sha256sum -c work_data/knives/prereg_manifest_sha256.txt

# 3. Verify all Key #1–#8 deliverables & regenerate the interactive website + figures
make reproduce
```

For a 1-page table mapping every claim in the paper to its exact Python script, JSON output key, and rerun command (plus the methodological zero-circularity controls), see **[`REVIEWER_GUIDE.md`](REVIEWER_GUIDE.md)**.

---

## 6. Clean Repository Layout

Everything at root belongs strictly to the active decipherment pipeline. Prior exploratory runs, dead ends, legacy drafts, and the earlier September 2026 site are preserved cleanly inside [`archive/`](archive/README.md).

```text
ivc/
├── README.md               # You are here: visual front door with real artifacts & glyphs
├── REVIEWER_GUIDE.md       # 1-page claim → script → JSON → command audit map
├── paper/                  # 27-page LaTeX manuscript, bibliography, PDF & Figures 1–5
├── docs/                   # Animated Visual Guide, 273 vector SVGs, 38 CISI/ASI photos & Audit Lab (GitHub Pages)
├── map_page/               # Interactive 129-node Proof DAG Explorer
├── work_scripts/           # Portable production scripts (Keys #1–#8 + phonology/ablation/hardware/pre-reg + site)
├── work_data/              # Deterministic JSON/CSV outputs, Gold-83 anthology, blind kit & SHA-256 vault
├── jobs/out/               # Milestone audit reports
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
- **Citation:** See [`CITATION.cff`](CITATION.cff): Cúper (Yousef) Anas (2026), *A Computational Decipherment of the Indus Valley Script*.
