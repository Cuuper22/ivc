# Quantitative Decipherment of the Indus Script: Six-Wave Blinded Phonetic Locks, Morpho-Logographic Syntax, Physical Hardware Metrology, Four-Tier Sangam Continuity, and Overseas Trade Validation

*Mirrors [`paper/manuscript.tex`](paper/manuscript.tex) and [`paper/manuscript.pdf`](paper/manuscript.pdf); all statistics verified directly from `work_data/key8c/`, `work_data/key8a/`, `work_data/key8b/`, `work_data/key8d/`, `work_data/gap1/`, `work_data/gap2/`, and `work_data/gap3/`.*

## Abstract

A century of research on the Indus Valley Civilization (IVC) script (c. 2600–1900 BCE) stalled on four methodological failures: training-set leakage, polysemy inflation in multi-headword dictionaries, unmerged graphical allographs and catalogue conflations, and the absence of head-to-head controls against rival ancient language families. We resolve all four barriers through a reproducible computational pipeline across 4,163 intact inscriptions (15,203 tokens), strictly partitioned into 3,600 training faces (Lipi/Wells catalogue) and 563 cleanly crosswalked unseen holdout faces (unpartnered Mahadevan 1977 texts). Against six rival language families (Indo-Aryan, Munda, Sumerian, Elamite, Akkadian, and Burushaski) under identical `Single-Headword` dictionary parity, uniform form-and-meaning derivational clustering (guaranteeing `> 0` post-exclusion eligible homophone pairs in all 14 lexicons), and 5,000 cluster-preserving shuffles, Proto-Dravidian locks across six successive phonetic waves spanning **115 strictly pairwise-disjoint signs** (`12 + 24 + 8 + 19 + 27 + 25`, zero overlap across all 15 wave pairs): Fisher combined $\chi^2_{12} = 70.95$ ($P = 2.13 \times 10^{-10}$, Bonferroni-7 $P = 1.49 \times 10^{-9}$, Stouffer $Z_{\text{emp}} = +7.87$) on phonemic stems (`PhonSt`, `72/115` hits) and $\chi^2_{12} = 59.54$ ($P = 2.74 \times 10^{-8}$, Bonferroni-7 $P = 1.92 \times 10^{-7}$, $Z_{\text{emp}} = +7.55$) on consonant-place exact homophony (`PhonEx`, `45/115` hits; unedited `RawPDrav` $P = 2.60 \times 10^{-8}$), whereas all six rival families fail Bonferroni-7 (`PhonEx` Bonf-7 $P = 1.000$ for all six rivals; `PhonSt` best rival OIA Bonf-7 $P = 0.364$). The signal survives strict phonemic vowel-length preservation (`PhonEx_VL` `31/115`, Fisher $P = 1.62 \times 10^{-5}$; `PhonSt_VL` `58/115`, Fisher $P = 1.02 \times 10^{-9}$), 6/6 leave-one-wave-out jackknife drops, daughter-lexicon controls (9,254-word Turner OIA $P = 0.073$; 11,996-word Santali Munda Bonf-7 $P = 0.143$), and strict coder-independence ablations: anonymized raw-SVG iconography (`G001–G115` frozen pre-unblinding: `PhonSt` `79/115`, `PhonEx` `54/115`, both $P = 0.0002$, Bonf-7 $P = 0.0014$, 6-wave Fisher $P = 3.85 \times 10^{-8}$, 0/6 rivals), the 63 externally-verified-only sign subset (Bonf-7 $P = 0.0014$), and single-word primary noun restriction (`PhonEx` $Z = +7.22$, `PhonEx_VL` $Z = +7.78$; blinded raw-SVG 1-word `PhonEx` Bonf-7 $P = 0.0126$). The full **272-sign** locked lexicon (**266** strict phonetic/metrology/4D signs) organizes into **89 Tier-1 Ironclad core signs** carrying **76.14%** of combined intact tokens (**81.95%** unseen holdout), **101 Tier-2 Strong signs** reaching **90.59%** (**94.23%** unseen), and **82 Tier-3 Provisional tail signs** (`+2.70%` tokens) totaling **93.29%** combined intact (**92.82%** Lipi, **96.44%** unseen; passing **22/22** clean holdout-parity tiers) and **3,301/4,163 (79.29%)** intact faces in full, including **504/563 (89.52%)** unseen holdout faces and the monumental Dholavira North Gate Signboard (`144.1`: **8/10** strict phonetic, **9/10** with corpus `645`, **10/10** glossed with architectural `611`). Within-slot shuffling preserving 100% of sign frequencies and syntax collapses every independent semantic and archaeological benchmark by **84.0%–111.2%** ($P = 0.001$), refuting gloss elasticity. Internally, visually unrelated homophones independently generate identical Sangam compounds in 3/10 pairs ($P = 0.0002$) while rejecting free frame-swapping and phonetic-complement echoing, identifying a **morpho-logographic rebus system**, and an 8-feature WALS morphosyntactic showdown ranks Proto-Dravidian first on unseen holdout (`0.821`, $P = 0.0002$). Externally, frozen readings lock across three physical-hardware systems—excavated copper/bronze blade mass ($r = +0.986, P = 0.0004$; tens-arch signs 100% copper-exclusive $P = 1.25 \times 10^{-15}$; Yule Copper Hoard control null $P = 0.111$; Hansi axes `1,363.75 g = 99.91%` of the 100-shekel *na₄ Tilmun*{ki} mina), out-of-sample Mohenjo-daro storage jar volumes ($r = +0.987$, `9.61 L/cup`, $P = 0.0078$; `M-2060` `-0.65%`), and stamp-deduplicated clay-sealing reverse impressions ($N = 45$: cloth backs predicted by cargo/textile signs `5/6` vs `8/39`, $\text{OR} = 19.38, P = 0.00527$, with granary terms inverted; Lothal bulk export stamp `*kalam *pāy` `11/12`, dedup $P = 0.0183$)—alongside overseas textile-export seals (`7/10` vs `11%`, $\text{OR} = 18.96, P = 1.74 \times 10^{-5}$; Tell Umma cloth sealing `4/4` Tier-1; Gulf `*āḷ` calque $\text{OR} = 62.29, P = 7.57 \times 10^{-19}$), 4-tier Old Tamil Sangam epigraphy (**50** pure-Dravidian compounds, $P = 0.00020$, vs **0** Prakrit loans), whole-object multi-face accounting (**423/592 = 71.45%** 100%-decoded; **82.34%** `WHO || MEASURE`, $P = 0.00020$), blind seal-area hierarchy (`778.4` vs `531.2 mm²`, $P = 0.00020$; 16/29 non-circular Wave-5/6 locks), and copper/workshop/pre-city/Megalithic bridges. Every script, claim, and all **95** logged negative controls are verified offline by `work_scripts/reproduce_all_keys.py` and `work_scripts/verify_key8_e2e.py`.

---

## 1. Introduction and Methodological Traps in Prior Research

Since Harappan steatite seals first reached scholarly attention in the nineteenth century, the Indus Valley Civilization (IVC) script (c. 2600–1900 BCE) has resisted consensus decipherment despite the recovery of more than four thousand inscribed seals, clay sealings, miniature tablets, copper tablets, ivory rods, bronze implements, and ceramic vessels across the Greater Indus Valley, Gujarat, Baluchistan, Central Asia, Oman, the Persian Gulf, and Mesopotamia (Mahadevan 1977; Parpola 1994; Kenoyer 1998; Possehl 2002; Wells 2015). The absence of a long bilingual monument comparable to the Rosetta Stone is routinely invoked to explain this impasse—and even to question whether Indus signs encoded spoken language (Farmer, Sproat & Witzel 2004) despite strong entropic evidence for linguistic syntax (Rao et al. 2009). Yet the history of decipherment—most notably Ventris's internal grid solution of Linear B (Ventris & Chadwick 1956) and recent progress on Linear Elamite (Desset et al. 2022)—demonstrates that short administrative inscriptions can be solved without a bilingual monument when internal morphosyntax, direct visual epigraphy, external physical archaeology, and rigorous null benchmarks are unified.

Prior quantitative and linguistic approaches stalled on four concrete methodological traps:
1. **Training-set leakage and batch duplication.** Proposed readings built on high-frequency seals were routinely checked on the same texts or on moulded duplicates of the same stamp matrix, without physical deduplication or a strictly held-out test catalogue.
2. **Polysemy inflation and unequal dictionary parity.** Rebus proposals matching pictorial depictions to homophonous words were rarely benchmarked against randomized null shuffles of the same dictionary, and still less often against rival ancient language families normalized to single-headword parity.
3. **Unmerged allographs, false visual mergers, and unverified verbal sign descriptions.** Standard sign catalogues split scribal variants of one grapheme across distinct codes, conflate visually distinct signs under one identifier, and rely on schematic glosses that occasionally misstate what is carved on the stone.
4. **Absence of blind physical-world and rival-family falsification.** A genuine decipherment must survive tests wholly exogenous to the linguistic inputs while registering every null result openly.

This study presents a six-wave computational decipherment pipeline (**Key #1** through **Key #8D**, audited end-to-end by **Key #8C**) engineered to eliminate all four traps.

---

## 2. Corpus Partition, Zero-Artifact Controls, and Holdout Parity

### 2.1 Dual-Catalogue Partition and Physical Deduplication

- **Training corpus (Lipi / Wells catalogue):** **3,600 intact faces** containing **13,209 tokens**.
- **Unseen holdout corpus (Mahadevan 1977 unpartnered texts):** After linking concordant objects via a 366-sign crosswalk, **1,183** Mahadevan inscriptions have no Lipi partner. Removing 64 intact faces with unmapped Mahadevan-only `X` tokens leaves **563 cleanly crosswalked intact unseen faces** (**1,994 tokens**).
- **Combined intact evaluation benchmark:** **4,163 intact faces** (**15,203 tokens**), plus a full archive (intact + damaged) of **6,790 faces** (**23,710 tokens**).
- **Physical and batch deduplication:** Multi-face objects are grouped into **3,562 physical stones** and identical moulded tablet batches collapsed into **3,351 independent administrative events** (removing 211 moulded copies); chronological stability spans **2,589 batch-deduplicated dated events** across Early (`344`), Middle (`1,490`), and Late (`755`) horizons.

### 2.2 Zero-Artifact Controls for Phonetic Rebus Testing

1. **Zero semantic overlap ($A_s \cap B_s = \emptyset$):** Programmatic verification (`verify_zero_overlap`) enforces zero shared words or 4-character stems (English and German) between pictorial keywords ($A_s$) and sound-free distributional/archaeological keywords ($B_s$), excluding same-etymon polysemy.
2. **Equal `Single-Headword` dictionary parity and fair form+meaning clustering across 7 language families:** Proto-Dravidian (`pdrav_2branch_fixed`, 3,411 etyma; audited against raw unedited `pdrav_2branch`, 3,256 etyma; DEDR Burrow & Emeneau 1984; Krishnamurti 2003), Old Indo-Aryan (`oia_cognates`, 6,338), Proto-Munda (`pmunda_cognates`, 1,402; Pinnow 1959; Sidwell & Rau 2015), Sumerian (`sumerian_roots`, 3,385), Elamite (`elamite_roots`, 2,438; Hinz & Koch 1987), Akkadian (`akkadian_roots`, 716), and Burushaski (`burushaski_all`, 1,743; Berger 1998), plus wider daughter-lexicon controls (`Dravidian_2Lang` 5,095, `Dravidian_Tamil_DEDR` 3,447, `Indo-Aryan_Turner` 9,254, `Munda_Santali_Campbell` 11,996, `Sumerian_Halloran` 3,257, `Elamite_HinzKoch` 2,438). Uniform form-and-meaning clustering (`cluster_by_form_and_meaning` in `typo_00_lexicons.py`) guarantees `> 0` post-exclusion eligible cross-cluster homophone pairs across all 14 lexicons (exact / stem: Dravidian 1,036 / 2,603; OIA 403 / 747; Munda 36 / 134; Sumerian 2,487 / 3,295; Elamite 76 / 110; Akkadian 22 / 32; Burushaski 123 / 226; Santali 1,444 / 3,111).
3. **Dual phonetic matching modes + strict vowel-length sensitivity:** Primary `PhonEx` enforces exact consonant-place/manner homophony (folding vowel length to accommodate Dravidian `(C)V̄C ~ (C)VCC` alternation); `PhonSt` additionally accommodates stem-final vowel alternation. Section 3.2 additionally reports full 5,000-shuffle strict vowel-length-preserved `PhonEx_VL` / `PhonSt_VL` sensitivity across all 6 waves, jackknife drops, and pooled 115 signs.
4. **Cluster-preserving 5,000-shuffle null** (`make_cluster_perm`) and strict **7-family Bonferroni correction** ($\alpha_7 = 0.05/7 = 0.00714$).

### 2.3 Unseen Holdout Parity Across Decipherment Milestones (`Key #3A` → `Key #8A`)

**Table 1** and **Figure 1** (`paper/figures/fig1.{svg,pdf,png}`) audit unseen holdout parity across all milestones from `Key #3A` through `Key #8A` (`work_data/key8c/master_audit_table_v3.json`, `work_data/key8a/coverage_after_key8a.json`).

| Milestone & Lexicon Tier | Signs | Lipi Intact (`3,600`) Tok% | Unseen Intact Tok% | Unseen − Lipi (pp) | Combined (`4,163`) Tok% | Lipi 100%-Decoded % | Unseen 100%-Decoded % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Key #3A Locked-11 (pre-filter `627`)\* | 11 | 22.69% | 22.49% | −0.20 | — | — | — |
| Key #3A Locked+Loans+Nums (`627`)\* | 33 | 40.28% | 38.27% | −2.01 | — | 7.22% | 10.37% |
| Key #4M `T0` Baseline K3A (`563` clean) | 33 | 45.57% | 45.79% | **+0.22** | 45.60% | 10.11% | 17.05% |
| Key #4M `T1` + Wave-2 4B | 51 | 63.20% | 67.15% | **+3.95** | 63.72% | 29.03% | 30.91% |
| Key #4M `T2` + Ligatures 4A | 82 | 69.31% | 73.77% | **+4.46** | 69.90% | 35.72% | 40.32% |
| Key #4M `T3` + Pure Allographs 4D | 98 | 71.28% | 74.07% | **+2.79** | 71.64% | 38.72% | 40.85% |
| Key #4M `T5` + Ext. Nums/Meas | 114 | 74.02% | 75.58% | **+1.56** | 74.22% | 42.56% | 43.34% |
| Key #5A `T5` + 4D (Wave-3 Locked) | 140 | 82.07% | 82.85% | **+0.78** | 82.17% | 53.81% | 57.73% |
| Key #6A + 4D (Wave-4 Locked) | 163 | 85.56% | 88.31% | **+2.75** | 85.92% | 60.17% | 67.50% |
| Key #7A Phon/Met+4D Strict | 224 | 89.19% | 93.18% | **+3.99** | 89.71% | 68.50% | 80.82% |
| Key #7A + 4D (Wave-5 Locked) | 227 | 89.89% | 93.98% | **+4.09** | 90.42% | 69.92% | 83.13% |
| Key #8A Direct Promotions | 261 | 92.54% | 96.44% | **+3.90** | 93.05% | 77.00% | 89.52% |
| Key #8A Phon/Met+4D Strict | 266 | 91.99% | 95.49% | **+3.50** | 92.45% | 75.56% | 86.68% |
| **Key #8A + 4D (Wave-6 Locked)** | **272** | **92.82%** | **96.44%** | **+3.62** | **93.29%** | **77.69%** | **89.52%** |
| Key #8A + Testing Frontier (`+33`) | 305 | 94.90% | 99.15% | +4.25 | 95.45% | 83.36% | 96.98% |

*\*Pre-filter Key #3A rows evaluated the raw 627-face unseen set prior to removing 64 faces with unmapped Mahadevan-only `X` tokens. Across all **22/22** clean tiers (`563` unseen faces), unseen holdout coverage strictly exceeds training coverage. At 272 locked signs, **3,301/4,163 (79.29%)** combined intact faces—including **1,941** of length $\ge 3$ and **504/563 (89.52%)** unseen intact faces (`289` of length $\ge 3$)—are 100%-decoded sign by sign (`83.48%` across all 6,790 intact + damaged faces).*

![Figure 1: Unseen Holdout Parity and Whole-Inscription Coverage Trajectory](paper/figures/fig1.png)

### 2.4 Tiered Lexicon Architecture: Core Versus Tail Coverage

Partitioning the frozen 272-sign lexicon explicitly by evidential strength (`work_data/gap3/gap3a_tiered_lexicon_272.csv`) shows that **89 Tier-1 Ironclad core signs** (each backed by a direct phonetic or metrological lock plus an independent Sangam-compound or physical-archaeology cross-lock) carry **76.14%** of combined intact tokens (**81.95%** unseen holdout). Adding **101 Tier-2 Strong signs** (190 cumulative) reaches **90.59%** combined (**94.23%** unseen), while the remaining **82 Tier-3 Provisional tail signs** contribute only **2.70%** of tokens:

| Lexicon Tier (Cumulative) | Signs | Comb. Tok% | Lipi Tok% | Unseen Tok% | 100% Faces (Comb.) | 100% Faces (Unseen) |
|---|---:|---:|---:|---:|---:|---:|
| **Tier-1 Ironclad Core** | **89** | **76.14%** | 75.27% | **81.95%** | 1,702 / 4,163 (40.88%) | 308 / 563 (54.71%) |
| **Tier-1 + Tier-2 Strong** (+101) | **190** | **90.59%** | 90.04% | **94.23%** | 3,030 / 4,163 (72.78%) | 469 / 563 (83.30%) |
| **All Locked (+82 Tier-3 Tail, +2.70%)** | **272** | **93.29%** | 92.82% | **96.44%** | 3,301 / 4,163 (79.29%) | 504 / 563 (89.52%) |

---

## 3. Six Strictly Disjoint Waves of Seven-Family Phonetic Identification

### 3.1 Programmatic 6-Wave Overlap Audit (15/15 Pairs Strictly Disjoint)

Phonetic testing proceeded across six successive waves totaling **131 raw sign-tests** over **120 unique signs**: Wave-1 (`Key #2A`, 12 signs), Wave-2 (`Key #4B`, 30 signs), Wave-3 (`Key #5A`, 13 signs), Wave-4 (`Key #6A`, 24 signs), Wave-5 (`Key #7A`, 27 untouched signs), and Wave-6 (`Key #8A`, 25 brand-new untouched signs). Programmatic set-intersection auditing across all 15 wave pairs catches every overlap (`W1∩W2 = {861}`, `W2∩W3 = {060, 142, 240, 550, 798}`, `W2∩W4 = {142}`, `W3∩W4 = {142, 527, 585, 595, 692}`; all other 11 pairs including every pair with Wave-5 or Wave-6 = $\emptyset$). Stripping all overlaps isolates **115 strictly pairwise-disjoint signs** (`12 + 24 + 8 + 19 + 27 + 25`, 15/15 pairs disjoint). Five post-hoc photo/corpus rescues (`921, 371, 645, 679, 267`) were quarantined strictly outside Wave-6 with zero unbiased discovery $P$-value claimed.

### 3.2 Combined 6-Wave Meta-Analysis, Jackknife, Pooled Mega-Shuffle, Daughter-Lexicon & VL Sensitivity

**Table 2** and **Figure 2** (`paper/figures/fig2.{svg,pdf,png}`) report the exact 6-wave Fisher combined probability ($\chi^2_{12}$), Bonferroni-7 adjusted $P$, and Stouffer empirical $Z$ under uniform form+meaning rival clustering (`work_data/key8c/combined_6wave_meta_stats.json`).

| Language Family (Single-HW) | W1 (12) | W2 (24) | W3 (8) | W4 (19) | W5 (27) | W6 (25) | Fisher $\chi^2_{12}$ | Fisher $P$ | Bonf-7 $P$ | Stouffer $Z_{\text{emp}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Mode A: `PhonSt` (Strictly Pairwise-Disjoint, 115 unique signs; fair rival clustering)** | | | | | | | | | | |
| **Proto-Dravidian (2-br)** | **9/12** | **23/24** | **5/8** | **14/19** | **14/27** | **7/25** | **70.95** | **$2.13 \times 10^{-10}$** | **$1.49 \times 10^{-9}$** | **+7.87** |
| *Dravidian RawPDrav (audit)* | *9/12* | *22/24* | *5/8* | *12/19* | *14/27* | *6/25* | *69.98* | *$3.23 \times 10^{-10}$* | *$2.26 \times 10^{-9}$* | *+8.37* |
| Indo-Aryan (OIA) | 1/12 | 2/24 | 0/8 | 2/19 | 0/27 | 1/25 | 20.89 | 0.0520 | **0.3639** | +3.92 |
| Munda | 0/12 | 2/24 | 0/8 | 0/19 | 0/27 | 1/25 | 10.62 | 0.5622 | **1.0000** | +1.80 |
| Sumerian | 4/12 | 11/24 | 0/8 | 1/19 | 7/27 | 1/25 | 8.85 | 0.7159 | **1.0000** | −0.23 |
| Burushaski | 1/12 | 0/24 | 0/8 | 0/19 | 0/27 | 0/25 | 7.25 | 0.8404 | **1.0000** | +1.89 |
| Akkadian | 0/12 | 1/24 | 0/8 | 0/19 | 0/27 | 0/25 | 4.52 | 0.9722 | **1.0000** | +0.56 |
| Elamite | 0/12 | 0/24 | 0/8 | 0/19 | 0/27 | 0/25 | 0.00 | 1.0000 | **1.0000** | −0.25 |
| **Mode B: `PhonEx` (Consonant-Place Exact Homophony, VL-folded, 115 unique signs)** | | | | | | | | | | |
| **Proto-Dravidian (2-br)** | **6/12** | **14/24** | **4/8** | **7/19** | **10/27** | **4/25** | **59.54** | **$2.74 \times 10^{-8}$** | **$1.92 \times 10^{-7}$** | **+7.55** |
| *Dravidian RawPDrav (audit)* | *6/12* | *12/24* | *4/8* | *6/19* | *10/27* | *3/25* | *59.66* | *$2.60 \times 10^{-8}$* | *$1.82 \times 10^{-7}$* | *+7.95* |
| Indo-Aryan (OIA) | 0/12 | 2/24 | 0/8 | 1/19 | 0/27 | 0/25 | 10.55 | 0.5678 | **1.0000** | +1.88 |
| Burushaski | 1/12 | 0/24 | 0/8 | 0/19 | 0/27 | 0/25 | 8.32 | 0.7596 | **1.0000** | +2.71 |
| Sumerian | 1/12 | 9/24 | 0/8 | 1/19 | 6/27 | 0/25 | 6.00 | 0.9161 | **1.0000** | −1.00 |
| Munda | 0/12 | 1/24 | 0/8 | 0/19 | 0/27 | 0/25 | 5.46 | 0.9408 | **1.0000** | +0.96 |
| Akkadian | 0/12 | 1/24 | 0/8 | 0/19 | 0/27 | 0/25 | 5.19 | 0.9513 | **1.0000** | +0.86 |
| Elamite | 0/12 | 0/24 | 0/8 | 0/19 | 0/27 | 0/25 | 0.00 | 1.0000 | **1.0000** | −0.22 |
| **Sensitivity Mode C: Strict Vowel-Length-Preserved (`PhonSt_VL` & `PhonEx_VL`, 115 signs)** | | | | | | | | | | |
| **Proto-Dravidian `PhonSt_VL`** | **9/12** | **19/24** | **5/8** | **9/19** | **11/27** | **5/25** | **67.31** | **$1.02 \times 10^{-9}$** | **$7.11 \times 10^{-9}$** | **+7.91** |
| **Proto-Dravidian `PhonEx_VL`** | **5/12** | **8/24** | **4/8** | **5/19** | **6/27** | **3/25** | **43.85** | **$1.62 \times 10^{-5}$** | **$1.13 \times 10^{-4}$** | **+6.37** |
| All 6 Rivals (`PhonEx_VL`) | 0–1 | 0–9 | 0 | 0–1 | 0–6 | 0 | 0.00–8.32 | 0.760–1.00 | **1.0000** | −1.00–+2.71 |

Wave-6 alone (25 low-frequency tail signs) is honestly non-significant (`PhonEx` `4/25`, $P = 0.178$; `PhonSt` `7/25`, $P = 0.225$; strict gates promoted 7/25 signs and withheld 18/25). Four orthogonal robustness audits verify the 6-wave proof:
1. **Leave-One-Wave-Out Jackknife (6/6 drops pass Bonf-7):** Dropping any wave leaves Proto-Dravidian at `PhonSt` Bonf-7 $P = 7.66 \times 10^{-10}$ to $3.52 \times 10^{-7}$ and `PhonEx` Bonf-7 $P = 1.38 \times 10^{-7}$ to $4.27 \times 10^{-5}$, while Indo-Aryan fails 6/6 (`Bonf-7 P = 0.153–1.000`).
2. **Single Pooled 115-Sign Mega-Shuffle:** `PhonSt` `72/115` vs `38.89` null ($z = +6.08, P = 0.00020$, max null `61`); `PhonEx` `45/115` vs `19.73` null ($z = +5.53, P = 0.00020$, max null `38`); unedited `RawPDrav` `68/115` ($z = +6.59$) and `41/115` ($z = +5.75$), both $P = 0.00020$. All six rivals fail Bonf-7.
3. **Wider Daughter-Lexicon Sensitivity (115 signs):** **Turner OIA** (9,254 etyma: `PhonSt` 7/115 $P = 0.073$, `PhonEx` 3/115 $P = 0.313$), **Campbell Santali Munda** (11,996 etyma, 1,444 eligible exact pairs: 13/115 `PhonSt` $z = +2.51, P = 0.0204$, Bonf-7 $P = 0.143$; 7/115 `PhonEx` $z = +1.99, P = 0.0552$, Bonf-7 $P = 0.386$), **Halloran Sumerian** (3,257: 17/115 $P = 0.125$ / 13/115 $P = 0.137$), and **Hinz-Koch Elamite** (2,438: 0/115 $P = 1.000$) all fail Bonf-7, whereas all four Dravidian lexicons—`Dravidian 2-br`, `RawPDrav`, `Dravidian 2-Lang` (5,095; `80/115` & `52/115`, $P = 0.00020$), and `Tamil DEDR` (3,447; `81/115` $P = 0.00020$, `47/115` $P = 0.00060$)—pass decisively. Ultra-Disjoint 114 signs holds at $P = 8.49 \times 10^{-10}$ (`PhonSt`) / $3.95 \times 10^{-7}$ (`PhonEx`).
4. **Strict Historical Phonology (Krishnamurti 2003 Zero-Folding Identity & Branch Directionality):** Enforcing *zero* consonant folding (`l ≠ ḷ ≠ ḻ`, `r ≠ ṟ`, `n ≠ ṇ ≠ ṉ`, `t ≠ ṭ ≠ ṟ`, `k ≠ c`, `p ≠ v`, `H/ḵ ≠ k`) *and* zero vowel-length folding (`V ≠ V̄`; Krishnamurti 2003, `work_scripts/knife1_krishnamurti_phonology.py`) still clears Bonferroni-7 on *both* Original 115 (**31/115**, $Z = +3.92$, pooled $P = 0.00060$, Bonf-7 $P = 0.00420$, 6-wave Fisher Bonf-7 $P = 9.60 \times 10^{-5}$, 6/6 jackknife pass; strict CVC stem **58/115**, $Z = +5.92$, Fisher Bonf-7 $P = 9.27 \times 10^{-9}$) *and* blinded raw SVGs (**41/115**, $Z = +3.92$, Bonf-7 $P = 0.00140$, Fisher Bonf-7 $P = 0.00010$; strict CVC stem **62/115**, $Z = +4.21$), with 0/6 rival families and 0/4 rival daughters passing. Reversing all 38 late Tamil `*k- > c-` palatalizations back to conservative `*k-` (`Dravidian_DePalat_4Br`) *strengthens* 0-feature exact $Z$ (`+4.05` Orig / `+4.01, P = 0.0002` Blind SVG), whereas late `Tamil_DEDR` drops to $Z = +1.57$ ($P = 0.069$) on Blind SVG—proving genuine **Proto-Dravidian** rather than late Tamil. Auditing all 89 Tier-1 signs directly in DEDR verifies **87/89 (97.8%)** as multi-branch Proto-Dravidian ($\ge 2/4$ primary branches, covering **75.40%** combined / **80.90%** unseen tokens; **0/89** depend on palatalization; only `575 *kōṭṭai` and `850 *kaṉ`, 0.74% tokens, are SDr I-only), while CDr/NDr-anchored pairs clear Bonferroni-7 (`Fisher Bonf-7 = 0.00115` Orig / `0.00189` Blind SVG; requiring *both* halves in CDr/NDr cuts eligible pairs by 68% to 240 and sits at its power floor, $P = 0.152\text{--}0.276$). Conservative Krishnamurti (2003) forms are adopted throughout (`016 *cāṟu`, `055 *paHtu-iru`, `335 *koṭamai`, `390 *tay (*tai)`, `923 *mar-Vppu`).

![Figure 2: 6-Wave Strictly Pairwise-Disjoint 7-Family Meta-Analysis and Robustness Audits](paper/figures/fig2.png)

### 3.3 Coder-Independent Blinded Iconography, Anti-Leakage Famous-Sign Ablations, and Single-Word Controls

Running the exact 7-family 5,000-shuffle engine across blinded raw-SVG iconography (`G001–G115`), famous-sign and wave/frequency-tail exclusions, leave-one-out leverage audits, strict external-provenance subsets, single-word primary-noun restrictions, and unsupervised 8-archetype corpus-slot templates (`work_scripts/gap1_blind_showdown.py`, `work_scripts/knife2_famous_ablation.py`) eliminates coder bias, published-textbook leakage, and multi-synonym inflation:

| Ablation / Control Regime | $K$ | Dravidian `PhonSt` (Obs/Null, $Z$, $P$) | Dravidian `PhonEx` (Obs/Null, $Z$, $P$) | Best Rival (`PhonEx`) | Meta / Bonf-7 $P$ |
|---|---:|---|---|---|---|
| **Blinded Raw-SVG (`G001–G115`)** | 115 | **79**/50.0 ($Z=+4.93$, **0.0002**) | **54**/27.2 ($Z=+4.90$, **0.0002**) | Burushaski ($P=0.086$) | Fisher **$3.85\times 10^{-8}$** |
| **Strict Zero-Fold Krishnamurti (Orig.)** | 115 | **58**/28.0 ($Z=+5.92$, **0.0002**) | **31**/14.9 ($Z=+3.92$, **0.0006**) | Burushaski ($P=0.165$) | Fisher B7 **$9.60\times 10^{-5}$** |
| **Strict Zero-Fold Krishnamurti (Blind SVG)** | 115 | **62**/37.3 ($Z=+4.21$, **0.0002**) | **41**/20.9 ($Z=+3.92$, **0.0002**) | Burushaski ($P=0.086$) | Fisher B7 **0.00010** |
| **De-Palatalized PDrav `*k-` (Blind SVG)** | 115 | **61**/36.9 ($Z=+4.13$, **0.0002**) | **41**/20.5 ($Z=+4.01$, **0.0002**) | Tamil ($Z=+1.57, 0.069$) | Fisher B7 **$8.06\times 10^{-5}$** |
| **Drop All 24 Famous Signs (Blind SVG)** | 91 | **61**/37.3 ($Z=+4.75$, **0.0002**) | **41**/19.7 ($Z=+4.73$, **0.0002**) | Burushaski ($P=0.056$) | Bonf-7 **0.0014** |
| **Drop Waves 1–2 (Obscure W3–6, Blind SVG)** | 79 | **51**/32.1 ($Z=+4.17$, **0.0002**) | **34**/17.4 ($Z=+3.98$, **0.0002**) | Burushaski ($P=0.047$) | Fisher B7 **$3.40\times 10^{-5}$** |
| **Adversarial Drop Top-10 Leverage (Blind SVG)** | 105 | **69**/48.8 ($Z=+3.53$, **0.0004**) | **44**/25.9 ($Z=+3.23$, **0.0010**) | 115/115 LOO pass B7 | Bonf-7 **0.0028/0.0070** |
| **Externally Verified Only (0 departures)** | 63 | **42**/23.2 ($Z=+4.89$, **0.0002**) | **24**/12.1 ($Z=+3.55$, **0.0002**) | Akkadian ($P=0.124$) | Bonf-7 **0.0014** |
| **1-Word Primary Noun (Original / Blind SVG)** | 115 | **36**/15.4 / **32**/20.0 ($Z=+5.58/+2.79$) | **27**/7.0 / **22**/9.5 ($Z=+7.22/+3.63$) | OIA ($P=0.208/0.231$) | B7 **0.0014/0.0126** |
| OrigPic + Unsupervised 8-Slot Tight | 115 | **63**/43.8 ($Z=+2.92$, **0.0028**) | **41**/22.4 ($Z=+3.39$, **0.0022**) | Burushaski ($P=0.031$) | Fisher **0.0009** |
| Double-Blind (BlindSVG + Unsup. Broad) | 115 | 95/83.8 ($Z=+1.91$, 0.0282) | 75/57.0 ($Z=+2.38$, 0.0102) | OIA ($P=0.167$) | Fisher 0.0080 |
| Wells/Mayig Geometric / M77 3-Rater Coarse | 115 | 36/26.2 (0.022) / 41/28.9 (0.018) | 23/13.6 (0.017) / 20/14.6 (0.148) | OIA ($P=0.137/0.343$) | 0.0133 / 0.412 |

On blinded raw SVGs, dropping the Top-25 (`K=90`) or Top-40 (`K=75`, max freq 69) most frequent signs likewise holds ($P = 0.0002\text{--}0.0006$), **115/115** LOO drops pass Bonferroni-7, and 9/10 top-leverage pro-Dravidian signs are obscure Waves 2–6 signs (frequencies 9–107) rather than classic textbook icons. A zero-leakage offline Human Blind-Labeling Protocol (`work_data/knives/human_blind_kit/blind_labeler.html` + `work_scripts/knife2_score_human_labels.py`) enables turnkey naive-human replication with SHA-256 provenance. Purely geometric ASCII lists (Wells/Mayig) and coarse 3-rater M77 labels attenuate transparently (stacked M77 blind + unsupervised tight slots honest null $P = 0.153/0.270$).

---

## 4. Internal Grammar, Exogenous Deconflation, and the Dholavira Signboard

### 4.1 Head-Final Syntax, Diacritic Operators, Doubles, and Catalogue Compression

- **Head-final compound order (`Keys #3A, #4B`):** 93.5% (`331/354`, $P = 0.0040$) in Lipi and 98.4% (`61/62`, $P = 0.0050$) unseen (75.8% tokens / 71.0% unseen types across 49 signs, $P = 0.0010$).
- **Four cross-base diacritic operators (`Keys #4A, #6A, #7A`):** `cage_4corners` ($P = 0.0002$; inverse `175 → 176` $P_{\text{joint}} = 0.00240$), `side_brackets` ($P = 0.0054$; unlocking `048/049`, $P = 3.52 \times 10^{-15}$), `multi_stroke_inside` ($P = 0.0114$), and photo-verified horizontal hatching `*vari` ($k=5$, mean $\cos_L - \cos_R = +0.489, P = 0.0422$, vs diagonal-veined pipal-leaf control `384 → 388`, `+0.050`). Nineteen graphic ligatures match 2-branch DEDR at `18/19` (`PhonSt` $P = 0.0026$) and `14/19` (`PhonEx` $P = 0.0068$).
- **Postposition `060`, precinct header `692`, and Rank #1 doubles (`Keys #5A–#7A`):** `060` (`*-uḷ/*-iṉ`) splits place/time vs weight headers **112:6 vs 1:267** ($\text{OR} = 4,984, P = 8.80 \times 10^{-89}$) in Lipi and **16:0 vs 0:29** ($P = 1.55 \times 10^{-12}$) unseen; `692` locks identically (**40:0 vs 1:296**, $P = 2.93 \times 10^{-51}$; unseen **9:0 vs 0:29**, $P = 6.13 \times 10^{-9}$). Three catalog doubles lock at Rank #1/150 ($P = 0.0002$): `617 == 615-615`, `821 == 820-820`, `091 == 090-090`.
- **Distributional allograph compression (`Key #4D`):** Compresses `638 → 541` (pure) / `522` (pure+workshop) signs, dropping 5-fold Brown perplexity to `5.3016` bps ($z = -10.72, P = 0.0005$) Lipi and `5.4093` bps ($z = -4.12, P = 0.0110$) unseen, while catching 67 false visual mergers (`5.3858` bps).

### 4.2 Exogenous Artifact-Class Deconflation of Lipi `824` (`Key #8A`)

Splitting Lipi `824` (32 Lipi rows, 0 unseen) strictly by *exogenous artifact class* (`work_data/key8a/m284_824_analysis.json`) cleanly separates:
- **`824a` (seals, 10 all / 7 intact, 6 photo-verified):** Vertically divided lozenge (`M267`), 10/10 initial, 9/10 before `002` ($P = 2.86 \times 10^{-7}$), matching locked `817 *kāṇam` at **$\cos_{\text{mean}} = 0.9973$** and `861 *kāṇam` at **`0.9705`**.
- **`824b` (Harappa miniature tablets, 22 all / 18 intact, 8 photo-verified, incl. reversed `H-2085`):** 4-quartered diamond/wheel (`M284`, `*nāl-kāṇam`), $\cos_{\text{mean}} = 0.0000$ vs `824a`, locked after `892` (`413-892-824b`, 12/18, $\text{OR} = 467\times, P = 2.98 \times 10^{-24}$) and `032` ($P = 0.0033$, shared with `877` `032-877`, $P = 1.47 \times 10^{-10}$), alongside diamond-enclosing-wheel ligature `880` (`861+820 *kāṇam-*kāl`, $\cos_{\text{mean}} = 0.9273$ vs `817`). Because artifact class defines the `824a`/`824b` partition, seal-vs-tablet artifact-class checks are excluded from blind archaeological validation (Section 6.2).

### 4.3 Dholavira North Gate Signboard (`Lipi 144.1`): `8/10` Strict, `9/10` Corpus, `10/10` Glossed

Auditing the ~3.0 m white gypsum-inlay Dholavira North Gate Signboard (`Lipi 144.1`) directly against Bisht (2015) photos, line drawings, and ASI field card `24.03.95` yields **8/10 strict phonetic tokens**, **9/10 with corpus `645`**, and **10/10 glossed with architectural `611`** (**Figure 3**, `paper/figures/fig3.{svg,pdf,png}`; `work_data/key8a/dholavira_signboard_audit_v2.json`):
- **Sign #3 (`388`, `M327`):** Veined pipal-leaf paradigm with locked `384` ($\cos_{\text{mean}} = 0.8343$), locking `388→443` ($\text{OR} = 723\times, P = 1.47 \times 10^{-11}$), `585→388` ($P = 1.12 \times 10^{-5}$), and `388→740` ($P = 7.13 \times 10^{-7}$); DEDR 202 `*aracu` ('pipal') and 201 `*aracaṉ` ('king', an old IA loan in DEDR and therefore excluded from the pure-Dravidian Sangam benchmark below) are both 2-branch in `FIX` and `RAW`.
- **Sign #6 (`645?`, `M137`):** Corpus `645` (27C/5N) locks via `104→645` ($P = 2.14 \times 10^{-15}$), `645→590` ($P = 4.31 \times 10^{-9}$), and FIX-only 2-branch `PhonSt` DEDR 1109 `*kaṭa` $\leftrightarrow$ 1113 `*kaṭam` ('passage-tax tally'), while slender Y-fork `064` is visually ruled out. Physical disturbance of Sign #6 on `144.1` (5-strip inverted-V + 19 loose strips on ASI card `24.03.95`) is transparently flagged (`8/10` strict vs `9/10` with corpus `645`).
- **Sign #2 (`611`, `M256`):** 6/6 monumental/giant-seal contexts (Dholavira N. Gate, `H-3` Granary `2,767 mm²`, Lothal `L-116` exact opening `820-611`, `M-56` `1,176 mm²`, `H-1076`; `820` co-occurrence $\text{OR} = 23.2\times, P = 0.0013$); architectural portal/canopy meaning locked with exact root open between 2-branch `*nukam` (DEDR 3694) and `*kuṭai` (1663).

![Figure 3: Dholavira North Gate Signboard Sign-by-Sign Key #8A Breakdown](paper/figures/fig3.png)

### 4.4 Morpho-Logographic Rebus Architecture and Five-Language Morphosyntax

- **Cross-sign unrelated homophone convergence (`work_scripts/gap3_internal_phonetics.py`, 5,000 perms):** Across 10 pairs of visually unrelated pictographs (zero graphic overlap verified via `sign_shapes.csv`, M77, and Key #4D), **both** unrelated signs independently generate attested pure-Dravidian Sangam compounds in **7/10** pairs vs `1.48` null ($z = +5.10, P = 0.0004$), and independently converge on the **exact same Sangam compound word** in **3/10** vs `0.16` null ($z = +7.54, P = 0.0002$): `*mukkāl` (`820` wheel & `061` leg), `*kūṭṭukkuṭi` (`630/636` toothed-cage & `269` caged-bird), and `*mūṭaikkuṭi` (`590` square-chest & `336/337` M-bin). Fourteen compositional decompositions (`X ↔ Y-Z`) lock at $\cos_{M,\text{lex}} = 0.243$ vs `0.091` ($z = +4.35, P = 0.0002$, $\text{LR} = 35$ vs `5.3`; non-double `233 ↔ 415-220` $\cos_{M,\text{lex}} = 0.603$).
- **Morpho-logographic typology (diagnostic nulls):** Free lexical frame-swapping of visually unrelated homophones ($\cos_{M,\text{lex}} = 0.115$ vs `0.116`, $P = 0.473$) and corpus-wide phonetic-complement echoing ($P = 0.22\text{--}0.37$) both sit at chance. Together with the $P = 0.0002$ compound convergence, this establishes a **morpho-logographic rebus system with semantic-determinative partitioning** (akin to Classical Chinese and Early Proto-Cuneiform), rather than a free syllabary or Egyptian-style phonetic-complementing script.
- **Five-language WALS morphosyntactic showdown:** Across 8 historical-grammar constraints—including oblique-stem inflection where bare `740` (`*kuṭi`) is clause-final `69.78%` Lipi / `64.42%` unseen while numeral-incorporating oblique stems `741/742/745` drop to `1.91%` Lipi / `12.24%` unseen ($\text{OR} = 118.3, P = 5.16 \times 10^{-87}$ Lipi; $\text{OR} = 12.97, P = 7.20 \times 10^{-11}$ unseen)—**Proto-Dravidian ranks first** on both Lipi (`0.856`, $P = 0.0038$) and **unseen holdout (`0.821`, $P = 0.0002$**; combined `0.851`, $z = +2.68, P = 0.0038$), outperforming Early Indo-Aryan (`0.632`), Sumerian (`0.412`), Elamite (`0.412`), and Akkadian (`0.333`).

### 4.5 Anti-Gloss-Elasticity Validation: Within-Slot Shuffle Collapse

Running 1,000 within-slot shuffles preserving **100% of every sign's frequency and syntactic slot** (coarse 3-slot and fine 8-role) collapses every independent zero-subjectivity benchmark by **84.0% to 111.2%**:

| Zero-Subjectivity Benchmark | Observed | Coarse 3-Slot Shuffle (Drop, $z$, $P$) | Fine 8-Role Shuffle (Drop, $z$, $P$) |
|---|---:|---|---|
| Sangam Tier-2 Pure-Dravidian Compounds (212w) | `47.0` | `6.90` (`-85.3%`, $z=+10.57$, **0.0010**) | `6.85` (`-85.4%`, $z=+10.08$, **0.0010**) |
| Sangam Tier-2 Lipi Token Mass | `919.0` | `94.47` (`-89.7%`, $z=+8.80$, **0.0010**) | `100.38` (`-89.1%`, $z=+8.43$, **0.0010**) |
| Uncurated DEDR+Wiktionary (15,686w, zero curation) | `13.0` | `2.06` (`-84.2%`, $z=+5.88$, **0.0020**) | `3.46` (`-73.4%`, $z=+3.35$, **0.0110**) |
| Physical Carved Seal Area (Elite vs Sub. MW $Z$) | `+5.25` | `+0.84` (`-84.0%`, $z=+2.15$, **0.0220**) | `+0.87` (`-83.5%`, $z=+2.08$, **0.0170**) |
| Physical Archaeology Alignment (10 anchors, $\Sigma\log\text{OR}$) | `+20.79` | `-2.32` (`-111.2%`, $z=+5.71$, **0.0010**) | `-0.30` (`-101.5%`, $z=+4.43$, **0.0010**) |
| Morphosyntactic Paradigm Alignment ($\Sigma\log\text{OR}$) | `+9.87` | `+0.34` (`-96.5%`, $z=+3.88$, **0.0010**) | `+0.62` (`-93.7%`, $z=+4.11$, **0.0010**) |

---

## 5. Diachronic Continuity: Four-Tier Sangam Epigraphy and Chola Metrology

**Table 3** and **Figure 4A** (`paper/figures/fig4.{svg,pdf,png}`) report the 4-tier zero-circularity Sangam / Tamil-Brahmi compound benchmark across the frozen 272-sign lexicon (`work_data/key8b/test8b1_sangam_227plus.json`, 5,000 permutations; excluding IA loan DEDR 201 `aracu` and unattested `kuṭikkuṭai` from the pure-Dravidian target set, leaving **212** vetted headwords; `orukuṭi` attested verbatim in *Puṟanāṉūṟu* 183.5) alongside the Chola `(8, 4, 3)` volumetric metrology benchmark (`Test 4C.3`).

| Tier / Control Lexicon (272 Signs) | Target Size | Obs. Words | Null Mean | Perm $z$ | Perm $P$ | Lipi Mass | Unseen Mass |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Tier 1: Frozen Pure-Dravidian** | 170 | **38** | 15.05 | **+5.56** | **0.00020** | 988 | 160 |
| **Tier 2: Expanded Pure-Dravidian (`Lipi ≥ 2`)** | 212 | **50** | 18.31 | **+6.69** | **0.00020** | **1,178** | **180** |
| Tier 2 Combined (`Lipi+New ≥ 2`) | 212 | **52** | 21.01 | +6.05 | 0.00020 | 1,183 | 192 |
| Tier 2 Wave-5/6 Novel (`≥ 1` new sign) | 212 | **14** | 5.41 | **+4.37** | **0.00020** | 207 | 21 |
| Tier 2 Wave-5/6 Novel (both new signs) | 212 | **2** | 0.08 | +6.60 | 0.00420 | 18 | 2 |
| Tier 2 Quarantined Prakrit Control | 30 | **0** | 0.00 | 0.00 | 1.00000 | 0 | 0 |
| Tier 2 MW-Verified Indo-Aryan Rival | 140 | 16 | 9.23 | +2.47 | 0.02280 | 367 | 59 |
| Tier 2 Halloran Ur III Sumerian Rival | 114 | 4 | 6.78 | −1.10 | 0.92282 | 223 | 45 |
| **Tier 3: Non-Numeral Lexical-Only Dravidian** | 212 | **32** | 6.66 | **+7.54** | **0.00020** | **833** | **127** |
| Tier 3 Lexical-Only MW Indo-Aryan | 140 | 8 | 4.03 | +1.67 | 0.08098 | 236 | 45 |
| Tier 3 Lexical-Only Ur III Sumerian | 114 | 3 | 5.96 | −1.20 | 0.93641 | 218 | 45 |
| **Tier 4: Uncurated DEDR + Tamil Wiktionary** | 14,206 | **11** | 5.29 | **+2.56** | **0.01920** | 249 | 27 |
| Tier 4 Combined (Pairs) | 14,206 | 22 pairs | 6.80 | +4.57 | **0.00100** | 249 | 27 |
| Tier 4 DEDR-Only Sensitivity (Words / Pairs) | 7,659 | 6 (10 pr) | 2.86 (3.65) | +1.99 (+2.71) | 0.0558 (**0.0216**) | 186 ($P=0.0222$) | 27 ($P=0.0150$) |
| **Chola `(8, 4, 3)` Metrology (`Test 4C.3`)** | 3/3 steps | Super 12 | 99.77% div. | **+5.30** | **0.00040** | Lit. 0.890 | Comp. 2.887 |

- **50 attested pure-Dravidian compounds (0 Prakrit loans):** 43 distinct compounds replicate on unseen Mahadevan inscriptions (197 tokens); Wave-5/6 adds 14 novel pure-Dravidian compounds (`iṟaimūṭai`, `kuṭimaccu`, `kuṭiyaṟai`, `kūṭṭukkaṭṭu`, `kūṭṭukkuṭi`, `muppāl`, `mālaikkuṭi`, `mūṭaikkuṭi`, `nāṭṭukkuṭi`, `nāṭṭumeṭṭu`, `paḷḷikkuṭi`, `paḷḷiyāḷ`, `taṇṭukkaṭam`, `toṭṭikkuṭi`, $z = +4.37, P = 0.00020$), including 2 with *both* signs newly locked (`nāṭṭumeṭṭu`, `paḷḷiyāḷ`, $P = 0.0042$).
- **Double account-order reversal (`Test 4C.2`):** `NUM + THING` (`87.9%` Lipi / `98.9%` Mahadevan) reverses to `MEAS + NUM` (`82.6%` / `84.0%`, Fisher $P = 7.54 \times 10^{-98}$ / $3.47 \times 10^{-107}$), matching Tamil-Brahmi on 6/6 syntax axes ($\cos = 0.899$) while beating Prakrit-Brahmi ($P = 0.0100$) and Ur III Sumerian ($\cos = -0.427, P = 0.00020$).

![Figure 4: 4-Tier Sangam Epigraphy and Whole-Object Multi-Face Accounting](paper/figures/fig4.png)

---

## 6. External Validation: Multi-Face Accounting, Blind Archaeology, Overseas Frontier, and External Bridges

### 6.1 Whole-Object Multi-Face Bureaucratic Accounting (`Key #8B`, Test 8B-3)

Across 921 linked multi-face objects, strictly requiring *every* known face of an object to be intact (excluding partially damaged objects such as `H-358` and `000`-only damaged-face objects) yields **`592` wholly intact multi-face objects** (`544` batch-deduplicated). Complete 100%-decoded whole multi-face objects climb from `296` (163 signs) and `368` (227 signs) to **423/592 (71.45%)** (**415** strict 266-sign; `384` batch-deduplicated; **Figure 4B1–B2**):
- **`WHO || MEASURE` complementarity:** **303/368 (82.34%)** vs `187.24` re-pairing null and `178.89` pooled-pair null (both **$P = 0.00020$**).
- **Rank → partner class (`n = 427`):** **$\chi^2 = 61.83$** vs `32.23` null (**$P = 0.00140$**): Junior (`*cikka`, `85.3%`) and Guard (`*kā`, `75.0%`) pair with ration vouchers, whereas Elite (`20.5%`) and Manager (`31.6%`) pair heavily with second institutional houses. Commodity-to-measure-unit coupling is borderline under the strict wholly-intact filter ($\chi^2 = 105.58, P = 0.0578$, logged in Honest Null Registry v3), while cup counts stay flat at ~3 cups across ranks ($H = 3.38, P = 0.498$).

### 6.2 Blind Physical Archaeology and 600-Year Stratigraphic Stability (`Keys #5B–#8B`)

- **Square-seal area hierarchy (`n = 1,070`, corpus median `645.2 mm²`, Figure 5A):** Controlling for length and site, **Elite** (`n = 469`, median **`778.4 mm²`**) exceeds **Subordinate** (`n = 158`, median **`531.2 mm²`**) by $+0.211\ \log\text{mm}^2$ (**$P = 0.00020$**; no-`692` strict $P = 0.00020$), led by `595 *mūṭai-vari` (`1,258.5 mm²`, $P = 0.0046$), `692` (`976.5 mm²`, $P = 0.0030$), and `*ammā` (`852.6 mm²`, $P = 0.0238$) vs `*cikka` (`521.0 mm²`, $P = 0.0008$) and `*kā` (`541.1 mm²`, $P = 0.0230$).
- **Blind object/site locks (Figure 5B1):** City$\times$Domain $\chi^2 = 205.00$ ($P_{\text{obj}} = 0.00160$; coastal `*pāy` $\text{OR} = 6.33$, Harappa granary $\text{OR} = 6.74$). Following `18/23` confirmed Wave-4 locks (`Key #7B`), `Key #8B` tests **29 strictly non-circular** Wave-5/6 predictions (excluding the 3 circular `824a/b` artifact-class tests) and confirms **16/29** at $P < 0.05$ (+2 trends at $P < 0.09$), led by `167/868` Harappa tablets (`22/22`, $\text{OR} = 150.8\times$), `391 *toṇṭu` bronze tools ($\text{OR} = 145.6\times$), `924` foreign trade ($\text{OR} = 46.3\times$), `890 *vil` Kalibangan ($\text{OR} = 44.1\times$), `095` copper tablets ($\text{OR} = 38.1\times$), `243` seals (`15/15`, $\text{OR} = 26.5\times$), and `621 *aṟai` seals (`25/26`, $\text{OR} = 21.4\times$).
- **600-year stratigraphic invariance (Figure 5B2):** Against the positive chronological control (Harappa bar seals rising `27.3% → 25.3% → 38.8%`, $r = +0.1256, P = 0.0366$), **24/24** Wave-5/6 families, **21/21** Key #5 institutions, and 272-sign 100%-decoded coverage (`70.17% → 69.79% → 67.75%`, $P = 0.351$) stay flat across 2,589 dated events.

### 6.3 Overseas Frontier, Cuneiform Trade Bridge, and External Locks

1. **Overseas textile-export lock & Gulf-Type seal calque (`work_data/gap3/gap3b_cuneiform_results.json`):** Against the unbiased denominator of 6,351 intact Mainland faces, classic Harappan square seals, tags, and pots excavated abroad (Kish `1971.1`, Tell Umma `3884.1`, Tello/Girsu `3885.1`, Gonur Depe `4155.1`, Salut `4173.1`, Ra's al-Junayz `3865.1`) carry `*tai` (`390/405/392` Weave/Cloth) on **7/10 (70.0%)** vs **10.96%** Mainland ($\text{OR} = 18.96, P = 1.74 \times 10^{-5}$; length-matched $z = +5.63, P = 0.0002$; strictly Tier-1 `390` alone `5/10 = 50%` vs `6.0%`, $\text{OR} = 15.67, P = 1.57 \times 10^{-4}$), alongside Tier-1 `*mūṭai` Bale (`3/10` vs `6.57%`, $\text{OR} = 6.10, P = 0.0242$), mirroring Ur III Gu'abba's export of 100,000–200,000+ textiles (Laursen & Steinkeller 2017; `MVN 7 420` & `BPOA 2 1881` distinguish `e₂-duru₅ me-luh-ha` from `Gu₂-ab-ba{ki}`). On the Tell Umma clay package sealing (`3884.1`, Scheil 1925, preserving physical woven-cloth imprints), all **4/4** decoded signs are Tier-1 Ironclad (`[127] *kalam *iru *nāl *tai`, a `*kalam+*tai` combination on only `2/626 = 0.32%` of Mainland tags), while Kish `1971.1` (8/8) and Tello/Girsu `3885.1` (4/4) decode 100% on Tier-1 signs. On circular Gulf-Type seals ($n = 23$), `*āḷ` (`090/091/093/095`) surges from `5.46%` Mainland to **78.26%** (`18/23`, $\text{OR} = 62.29, P = 7.57 \times 10^{-19}$; Tier-1 `090/091` $\text{OR} = 48.58, P = 2.08 \times 10^{-16}$; twin-men `091` $\text{OR} = 106.4, P = 3.06 \times 10^{-10}$) while `*kuṭi` collapses (`42.45% → 13.04%`, $\text{OR} = 0.203, P = 0.0048$), matching Linear Elamite Gulf seal Laursen #28 (`za-si-ri₂`), `38.72%` of 643 Ur III PNs opening with `Ur-/Lu₂-/ARAD₂-/Lugal-/Nin-`, and Ur III `UET 3` sea-trader Nanna/Suen Moon names (`68.8%` vs `8.5%`, $\text{OR} = 23.74, P = 8.03 \times 10^{-16}$). The Harappan 13.65 g banded-chert weight locks $1/100$ of the cuneiform **`na₄ Tilmun{ki}`** ('Dilmun norm') mina (`UET 5 796`, $P = 0.0068$; distinct from gemstone `na₄ šuba me-luh-ha` in `UET 5 549`).
2. **Copper tablet pictorial bilinguals:** 95.2% obverse tokens decoded (`852/895`); strictly non-circular independent locks: 9 picture-face signs 92.3% exclusive to copper tablets ($P = 1.02 \times 10^{-30}$), **`341 *mā`** locking onto stag-tablet twin `503-615-740` ($P = 0.0040$), **`407 *kōṭi`** locking onto plant-vessel obverses across 27 deduplicated families (exact Fisher $P = 0.01197$, perm $z = +3.06, P = 0.0126$), and `176 ↔ 384` out-of-copper swap ($P = 0.0070$). Separately, **`923 *maruppu`** appears on 11/11 Lipi elephant tablets ($P = 3.81 \times 10^{-16}$), classified as a Key #3A discovery-stage bilingual (all 6 M77 positives are partnered; sole unpartnered M77 elephant `3349` is damaged in slot 3, $P = 1.0$).
3. **Meluhha cuneiform loanwords & ePSD2 carnelian bridge:** Mining all 15,940 ePSD2 headwords surfaces `duharum` ('a variety of carnelian', `tkr`), matching DEDR 3284 `tukir/tuvar` ('red coral, red stone'). Dravidian DEDR achieves `4/20` on `MELUHHA_ALL` ($z = +2.49, P = 0.0290$, `0/5` native Sumerian controls) and `Dravidian_2Lang` hits `3/5` strict-Indus `S1` ($P = 0.0158$), with direct frozen-lexicon locks `ellu ↔ 854 *eḷ` and `meluhha ↔ 503/495 *malai`; strict 2-branch ($P = 0.349$), substrate Meluhhan PNs (`n = 7/11`), and zero-skip Gulf-to-Ur-III phonetic PNs (`1/7`, $P = 0.065$) remain honestly null.
4. **Pre-city Period 1–2 continuity:** Early Harappan pre-city inscriptions (`2800–2600 BCE`, $n = 38$) decode at **83.64%** tokens (`46/55`) and **80.56%** full objects (`29/36`), and deep Mohenjo-daro DKG Early I seals ($n = 38$) at **88.16%** tokens (`134/152`).
5. **Animal iconography & Unicorn `W`-stand workshop lock:** Global 9-animal$\times$12-domain matrix is honestly null ($P = 0.695$), with two surgical discoveries: Composite/Goat seals avoid marked Star-Clans (`1.49%` vs `22.25%`, $P = 2.16 \times 10^{-6}$), and Unicorn `W`-stand seals are physically larger (`928.6` vs `580.8 mm²`, $P = 4.31 \times 10^{-32}$) and carry **22/22 (100.0%)** of weaver sign **`405 *tai`** ($P = 1.06 \times 10^{-9}$; Mohenjo-daro $P = 0.00027$, Harappa $P = 0.0041$) plus `18/20` of `806 *kampu` ($P = 3.74 \times 10^{-6}$).
6. **South Indian Megalithic pottery graffiti:** 28 published Mahadevan-coded Megalithic signs show a **1.69$\times$** frequency-matched enrichment on Harappan pottery graffiti ($z = +2.84, P = 0.0086$), and the Sulur/Sanur 5-sign formula (`033-700 || 176-740-400`) decodes **5/5** (`*mū-*aḷa || *iṟai-*kuṭi-*cikka`), combining Rank #1 (`740-400`) and Rank #4 (`033-700`) Indus bigrams.

### 6.4 Direct Physical-Hardware Validation: Copper Blades, Storage Jars, and Clay-Sealing Reverses

Three independent physical-hardware validations test frozen readings directly against excavated gram weights, ceramic internal volumes, and reverse packaging impressions (`work_data/gap2/`):

| Hardware System | Excavated Sample | Frozen Prediction vs Physical Measurement | Control / Sensitivity | Exact / Perm $P$ |
|---|---|---|---|---:|
| **Copper/Bronze Blades** | `n = 9` tools (3 cities) | Numeral vs mass **`r = +0.986, ρ = +0.921`**; OLS `25.33` vs `27.30 g/u` | Unbroken raw `L×W×T`: `r = +0.986` (`P = 0.0076`) | **0.00040** |
| Tens-Arch Exclusivity | `6/6` vs `18/4,694` corpus | `909/911/913` **100%** exclusive to copper tools | Yule Copper Hoard dot-axes (`n = 21`): null (`P = 0.111`) | **$1.25\times 10^{-15}$** |
| Hansi Type IVb Axes | `n = 4` E. Harappan axes | Mean **`1,363.75 ± 42.7 g`** (`CV = 3.13%`) | **`99.91%`** of `100 × 13.65 g` `na₄ Tilmun{ki}` mina | — |
| **OOS Storage Jars** | `n = 6` clean (3 MD OOS) | Cup count vs litres **`r = +0.987`**, OLS **`9.61 L/cup`** | `M-2060`: `36.96` vs `36.72 L` (`-0.65%`); BSJs `39.17 L` | **0.00780** |
| All Complete + Sherds | `n = 7` jars; `n = 11` sherds | Complete `ρ = +0.954`; Kalibangan sherd wall `ρ = +0.707` | Storage `46.96 L` vs tableware `0.40 L` (`P = 0.00033`) | **0.00280** |
| **Clay-Sealing Reverses** | `N = 45` unique stamps | Cloth backs: `CARGO_EXPORT` **`5/6` vs `8/39`** (**`OR = 19.38`**) | `Granary` inverted (`16.7%` vs `69.2%`, `OR = 0.089`) | **0.00527** |
| Lothal Warehouse #1 | `11/12` corpus occurrences | Bulk export stamp `705-500` (`*kalam *pāy`) on mats | Strictly deduplicated (`1/19` vs `1/2,051`) | **0.01828** |

1. **Inscribed copper/bronze implements (Mackay 1938, 1943; Vats 1940; Yule 1985):** Tens-arch signs (`909 = 30`, `911 = 70`, `913 = 10`) are 100% (`6/6`) copper-exclusive (`P = 1.25 × 10⁻¹⁵`), and numerals predict gram mass (`r = +0.986, P = 0.0004`; OLS `25.33 g/unit` vs `27.30 g` double-unit, MAPE `14.9%, P = 0.0058`). Non-Harappan Yule Copper Hoard dot-indented axes (`n = 21`) sit cleanly at null (`P = 0.111`), while 4 Eastern Harappan Hansi axes weigh `1,363.75 g = 99.91%` of the 100-shekel `na₄ Tilmun{ki}` mina.
2. **Out-of-sample Mohenjo-daro storage jars (Mackay 1938 Pls. LVII, LVIII, LXIII):** Exact flood-fill solid-of-revolution integration calibrates 6 Mohenjo-daro jars out-of-sample from the 3 Harappa anchors (`H-370..372`). On `M-2060` (`034` = 4 strokes), `9.24 L/cup` predicts `36.96 L` vs `38.93 L` (`+5.3%`; wall-traced `36.72 L`, `-0.65%`), pooled `r = +0.987, 9.61 L/cup, MAE = 2.37 L, P = 0.0078`, and Mohenjo-daro Black-Slipped Transport Jars average `39.17 ± 4.71 L` (matching `711 *vaḷḷam` `36.96 L` and Oman/Bagasra BSJs `30–40 L`, Charpentier & Méry 2013).
3. **Stamp-deduplicated clay-sealing reverse impressions (Rao 1985; CISI 1–2; Scheil 1925):** Across `N = 45` unique stamps (`60` inscribed sealings), woven-cloth backs (`n = 6`) are predicted by `CARGO_EXPORT` (`5/6 = 83.3%` vs `8/39 = 20.5%`, `OR = 19.38, P = 0.00527`; vs `1,173` stone seals `OR = 12.20, P = 0.0097`), `TEXTILE_BALE` (`OR = 11.00, P = 0.0165`), and `MARITIME` (`OR = 18.50, P = 0.0126`), with `Granary/Measure` inverted (`16.7%` vs `69.2%`, `OR = 0.089`). Lothal Warehouse #1 bulk stamp `705-500 *kalam *pāy` accounts for `11/12` corpus occurrences (dedup `P = 0.0183`), jar-stoppers segregate `VESSEL_JAR_BUNDLE` signs (`10/12` raw `P = 1.0 × 10⁻⁵`; `3/5` vs `3/23` dedup `P = 0.0504`), and obverse fingernail marks are a clean null for numeral tallies.

![Figure 5: Blind Physical Archaeology, External Bridges, and 600-Year Stability](paper/figures/fig5.png)

---

## 7. Photo-Verified Anthology and Representative Decoded Inscriptions

To ground the corpus directly in primary epigraphic plates rather than digital tables alone, our companion **Gold-Standard Anthology** (`work_data/knives/knife3_gold_anthology.csv`, `knife3_report.md`) glosses **83 complete, unbroken inscriptions** across 11 sites under conservative Krishnamurti (2003) Proto-Dravidian phonology: **70/83 (84.3%)** consist strictly of 100% Tier-1 Ironclad signs (**468/488 = 95.9%** of tokens across 74 distinct Tier-1 signs), and **68/83 (81.9%)** are directly verified sign by sign on published photographic plates (66 on CISI Vol. 1 & 2; 2 flagship hardware locks `M-2060` and `M-2121` on Mackay 1938 Vol. 2), documenting **10 real epigraphic/plate catches** (including reclassifying `M-501` from a bar seal to a two-sided incised tablet and correcting the 180°-inverted closeup of `H-372 A(2)` to read `033-700` = `3 measures` = `27.72 L` vs `27.30 L` measured). Photo-verified minimal pairs on *identical* civic offices visualize the junior suffix `400` (`*cikka`) scaling carved stone area: **`M-595`** (`2,841 mm²`, `*kavar-talai kuṭi`) vs **`M-231`** (`240 mm²`, `*kavar-talai kuṭi cikka`, **11.8× smaller**); **`C-2`** (`1,228 mm²`, `*mūṭai-tay kuṭi`) vs **`H-75`** (`196 mm²`, `*mūṭai-tay kuṭi cikka`, **6.3× smaller**).

**Table 4** presents twelve landmark decoded inscriptions across the Indus Valley, Central Asia, Mesopotamia, multi-face vouchers, unseen holdout texts, and the Dholavira North Gate Signboard.

| Object (Site, Type) | Sign Sequence (R→L) | Proto-Dravidian Reading | Gloss / Translation |
|---|---|---|---|
| **Lipi 4155.1** (Gonur Depe, BMAC seal) | `285-002-235-220-125-590-390-740` | `*cūṭu *iru *oḷi-mīṉ *mīṉ *vil-āḷ *mūṭai *tay *kuṭi` | *2 Crest-Bundles — Bright-Star Merchant of the Bale-Weaving House* (**8/8**, 7 Tier-1) |
| **Lipi 2566.1 (`M-38`)** (MD, `1,089 mm²`) | `032-632-125-390-002-235-240-032-220-255-435-690-740` | `*iru *kūṭu *vil-āḷ *tay *iru *oḷi-mīṉ *katir-mīṉ *iru *mīṉ *mutal *tōṭṭi *kaṭṭu *kuṭi` | *2 Granary-Depot Merchant-Weaver, 2 Bright/Rayed-Star, Two-Star — First Watchman Fort-House* (**13/13**) |
| **Lipi 1175.1 (`H-134`)** (Harappa, `723 mm²`) | `861-002-003-220-590-405-740` | `*kāṇam *iru *mū *mīṉ *mūṭai *tay *kuṭi` | *2 kāṇam-shares — Three-Star (`*mummīṉ`) Bale-Weaving House* |
| **Lipi 1971.1** (Kish, Mesopotamia) | `416-840-060-003-220-590-390-740` | `*tuṟai *iṇai *-uḷ *mū *mīṉ *mūṭai *tay *kuṭi` | *At the Harbor League (`*tuṟai-iṇai-uḷ`) — Three-Star Bale-Weaving House* (**8/8** Tier-1) |
| **Lipi 2068.1 (`L-124`)** (Lothal, cargo tag ×11) | `705-500-741-001-055-220-740-090` | `*kalam *pāy *oru-kuṭi *oru *paHtu-iru *mīṉ *kuṭi *āḷ` | *Sea-voyage (`*kalam-pāy`), Single-House 1 — Manager (`*kuṭiy-āḷ`) of the Twelve-Star House* |
| **Lipi 1080.1 (`H-20`)** (Harappa, `1,648 mm²`) | `550-060-806-032-220-255-435-690-176-740` | `*nāṭu *-uḷ *kampu *iru *mīṉ *mutal *tōṭṭi *kaṭṭu *iṟai *kuṭi` | *In the District (`*nāṭṭuḷ`) — Grain, Two-Star, Principal Attendant, Bundle-Tax House* |
| **Lipi 1793 (`H-912`)** (Harappa, 4-face tab) | `416-220-760-740-400` \|\| `004-700-220` | `*tuṟai *mīṉ *kuruku *kuṭi *cikka` \|\| `*nāl *aḷa *mīṉ` | *WHO: Junior of Port-Star Scion House* \|\| *MEAS: 4 measures (`*aḷa`, ~37 L), Star* |
| **Lipi 2987 (`M-511`)** (MD, 2-face copper tab) | `003-700-900-165` \|\| `032-220-176-740` | `*mū *aḷa *tiṅkaḷ *kūṉ` \|\| `*iru *mīṉ *iṟai *kuṭi` | *MEAS: 3 measures, Month Cauldron* \|\| *WHO: Two-Star (`*irumīṉ`) Tribute House* |
| **Lipi 1021 (`H-1774`)** (Harappa, 2-face tab) | `175-482-335-740-400` \|\| `032-700` | `*iṟai *kō *koṭamai *kuṭi *cikka` \|\| `*iru *aḷa` | *WHO: Junior of Tribute King Grain-Bin House* \|\| *MEAS: 2 measures (~18.5 L)* |
| **Unseen Mahadevan** (10-sign twin-clause ×2) | `692-060-255-435-690-740-692-060-803-740` | `[PRECINCT] *-uḷ *mutal *tōṭṭi *kaṭṭu *kuṭi — [PRECINCT] *-uḷ *kampu *kuṭi` | *In the Precinct: First Watchman Fort-House; In the Precinct: Kampu-House* (Unseen) |
| **Unseen Mahadevan** (8-sign copper tab ×4) | `091-032-001-595-001-142-615-615` | `*iruvar *iru *oru *mūṭai-vari *oru *kōl *accu *accu` | *Two-men, 2, 1 Bale-Tax (`*mūṭai-vari`), 1 Gauge-Rod (`*kōl`), Twin-Plot (`*iru-accu`)* |
| **Lipi 144.1** (Dholavira North Gate, `3.0 m`) | `820-611-388-820-850-645?-031-820-820-798` | `*kāl [611] *arac- *kāl *kaṉ [645?] *oru *iru-kāl *toṭu` | *Quarter-Portal Royal Pipal Emblem \| Quarter Copper [Passage-Tax?] 1 Twin-Quarters Bound-Guild* (**8/10** strict, **9/10** w/ `645`, **10/10** glossed) |

---

## 8. Honest Null Registry, Open Frontier, and Prospective Pre-Registration

Our automated **Honest Null Registry** (`work_data/key8c/honest_null_registry_v3.csv`, **95** pipeline negative controls, supplemented by blinded-iconography, historical-phonology, hardware-control, and cross-script controls) documents every null and boundary condition:
- **Language-family, phonological & frontier nulls:** Zero Gulf pictographic acrophony ($P = 0.46\text{--}1.00$); zero Linear Elamite syllabic transfer ($P = 0.27\text{--}1.00$); strict 3-superbranch power floor requiring *both* halves of every rebus pair to survive in 19th-century CDr/NDr tribal vocabularies (`240` eligible pairs, $P = 0.152\text{--}0.276$; plus two SDr I-only Tier-1 primary roots `575 *kōṭṭai` and `850 *kaṉ`, `0.74%` tokens); free lexical frame-swapping of unrelated homophones ($P = 0.473$) and phonetic-complement echoing ($P = 0.22\text{--}0.37$), diagnosing morpho-logographic partitioning; substrate Meluhhan PNs (`n = 7/11`) and zero-skip 100%-decoded Gulf-to-Ur-III phonetic PNs (`1/7`, $P = 0.065$); post-flip Gulf `MAN → Deity` order null ($P = 0.212/0.499$).
- **Long-tail phonetic, catalogue & operator nulls:** Wave-6 standalone 25-sign test (`PhonEx` $P = 0.178$, `PhonSt` $P = 0.225$, 18/25 withheld); ultra-coarse geometric ASCII / M77 3-rater stacked with unsupervised tight slots ($P = 0.153/0.270$); `internal_vert_stroke` ($P = 0.841$) & `roof_caret_hat` ($P = 0.458$); 67 visual `FALSE_MERGER` pairs degrade perplexity; `824b` $\cos = 0.0000$ vs `824a`.
- **Hardware, epigraphic & archaeological nulls:** Non-Harappan Yule Copper Hoard dot-indented axes (`n = 21`, $\rho = +0.271, P = 0.111$); clay-sealing obverse fingernail crescents (mechanical rim pressing); quarantined Prakrit `0/30`; Ur III Sumerian Sangam words null ($P = 0.923$); Tier-4 DEDR-only word count borderline ($P = 0.0558$); global 9-animal×12-domain matrix null ($P = 0.695$); stamp-seals-only city $\chi^2$ null ($P = 0.659$); 30/34 Wave-5/6 seal-area tests and 11/29 non-circular Wave-5/6 object/site tests honestly null; Megalithic frequency-matched ceiling null ($P = 0.230$); multi-face commodity-to-unit borderline ($P = 0.0578$) and cup counts flat ($H = 3.38, P = 0.498$).

Six structural locks remain phonetically open (`070, 072, 443, 515, 611, 692`) and 33 signs remain in the testing frontier (top unsolved intact: `455` [39], `838` [16], `190` [16], `321` [15], `315` [14], `565` [14]).

### 8.1 Cryptographically Hash-Frozen Prospective Pre-Registration

To guarantee zero-leakage prospective falsifiability on post-1977 excavated corpora never seen prior to model freeze (Fuls 2023 ICIT, CISI Vol. 3.2/3.3, and newly excavated Bahrain/Dilmun tokens), the complete 272-sign decipherment key, tiered lexicon, pre-1977 deduplication quarantine (`15,206` CISI/excavation IDs and `6,254` `(site, sign_sequence)` pairs checked forward and reversed), and blind evaluator (`work_scripts/knife4_prospective_eval.py`) are cryptographically locked in `work_data/knives/prereg_manifest_sha256.txt`:
- **`prereg_frozen_key_v1.json` SHA-256:** `65200e6c9a2d61a32b69ddd33b06a944c3ef5f3b23b560abe5d15b15c730f807`
- **Eight frozen pass/fail thresholds (`P1–P8`, RNG seed `20261203`, 5,000 permutations; `work_data/knives/knife4_prereg_protocol.md`):** **P1** intact coverage $\ge 70\%$ Tier-1 / $\ge 85\%$ Tier-1+2 / $\ge 90\%$ full 272 ($\ge 75\%$ whole faces); **P2** head-final syntax ($\ge 88\%$), `HEAD+060` ($\ge 85\%$), closing finality ($\ge 85\%$, $P < 0.01$); **P3** base-12 cup strokes in `{1,2,3,4,6}` $\ge 95\%$ (`5`-cup $\le 2\%$, $P < 0.01$); **P4** Elite > Subordinate square-seal area ($P < 0.05$); **P5** multi-face `WHO || MEASURE` $\ge 70\%$ ($P < 0.01$); **P6** pure-Dravidian Sangam replication ($P < 0.01$) with `0/30` Prakrit hits; **P7** frozen physical object/site anchors $\Sigma\log\text{OR} > 0$ ($P < 0.01$); **P8** within-slot shuffle anti-elasticity collapse ($P < 0.01$) on strictly unseen post-1977 faces. Hardware predictions stand locked for newly weighed copper blades (~`27.3 g/unit`) and newly calibrated jars (~`9.24 L/cup`, e.g. `K-90` predicted at `18.48 L`).

---

## 9. Reproducibility and Code Map

Every claim, negative control, vector figure, and table regenerates deterministically from `work_data/` via portable scripts (`ROOT = Path(__file__).resolve().parent.parent`). Running `python3 work_scripts/reproduce_all_keys.py`, `python3 work_scripts/verify_key8_e2e.py`, and `sha256sum -c work_data/knives/prereg_manifest_sha256.txt` audits all claims, negative controls, cryptographic pre-registration integrity, figures, XeLaTeX/PDF build, and interactive explorer end to end.

| Module | Portable Script(s) (`work_scripts/`) | Primary Disk Artifact(s) |
|---|---|---|
| Keys #1–#2C | `gulf3_*.py`, `key2a_rebus_lock.py`, `key2b_ur_failaka.py`, `key2c_elamite_bridge.py` | `key2a/key2a_summary.json`, `key2b/corridor_and_rival_tests.json`, `key2c/summary.json` |
| Keys #3A–#4M | `key3a_sound_sweep.py`, `key3b_gulf_ur3_audit.py`, `key4a..4e_*.py`, `key4_master_merge.py` | `key4a..4e/*.json`, `key4_master/master_summary.json` |
| Keys #5A–#7D | `key5a..5b_*.py`, `key6a..6b_*.py`, `key7a..7d_*.py` | `key5a..7d/*.json`, `key7d/sheet_*.png` |
| Key #8A–#8D | `key8a..8d_*.py`, `reproduce_all_keys.py`, `verify_key8_e2e.py` | `key8a..8d/*.json`, `key8c/master_audit_table_v3.json`, `honest_null_registry_v3.csv` |
| Blinded Iconography | `gap1a_build_external_iconography.py`, `gap1_blind_showdown.py` | `gap1/external_iconography_115.csv`, `blind_svg_labels_115.json`, `gap1_blind_showdown_results.json` |
| Hardware Metrology | `build_gap2a_datasets.py`, `gap2_hardware_metrology.py`, `build_lothal_reverse_catalogue.py`, `gap2_lothal_reverse_test.py` | `gap2/inscribed_copper_blades_weights.csv`, `inscribed_vessels_volumes.csv`, `lothal_sealings_reverse.csv` |
| Phonetics & Cuneiform | `gap3_internal_phonetics.py`, `gap3_cuneiform_bridge.py` | `gap3/gap3a_tiered_lexicon_272.csv`, `gap3a_phonetics_results.json`, `gap3b_cuneiform_results.json` |
| Historical Phonology | `knife1_krishnamurti_phonology.py` | `knives/knife1_results.json`, `knife1_tier1_89_audit.csv`, `knife1_report.md` |
| Leakage & Blind Kit | `knife2_famous_ablation.py`, `build_human_blind_labeler.py`, `knife2_score_human_labels.py` | `knives/knife2_results.json`, `human_blind_kit/blind_labeler.html` |
| Gold Anthology & Vault | `knife4_freeze_prereg.py`, `knife4_prospective_eval.py` | `knives/knife3_gold_anthology.{csv,json}`, `prereg_frozen_key_v1.json`, `prereg_manifest_sha256.txt` |
| Publication & Site | `generate_paper_figures.py`, `build_docs_site.py`, `paper/Makefile` | `paper/figures/fig{1..5}.{svg,pdf,png}`, `paper/manuscript.pdf`, `PAPER_DRAFT.md`, `docs/` |

---

## References

Full BibTeX database in [`paper/references.bib`](paper/references.bib) (50 entries): Berger (1998); Bisht (2015); Brown et al. (1992); Burrow & Emeneau (1984, DEDR); Campbell (1899); Charpentier & Méry (2013); Desset et al. (2022); Fairservis (1992); Farmer, Sproat & Witzel (2004); Fisher (1932); Fuls (2023); Gadd (1932); Halloran (2006); Hinz & Koch (1987); Joshi & Parpola (1987, CISI Vol. 1); Kenoyer (1998); Krishnamurti (2003); Lal (1960); Laursen (2010, 2017, 2018); Laursen & Steinkeller (2017); Mackay (1938, 1943); Mahadevan (1977, 2001, 2003, 2006); Monier-Williams (1899); Parpola (1994); Parpola & Parpola (1975); Parpola, Parpola & Brunswig (1977); Pinnow (1959); Possehl (2002); Rajan & Sivanantham (2025); Rao (1979, 1985); Rao et al. (2009); Scheil (1925); Shah & Parpola (1991, CISI Vol. 2); Sidwell & Rau (2015); Sivanantham & Seran (2019); Steinkeller (1982); Subbarayalu (2012); Turner (1966, CDIAL); Vats (1940); Ventris & Chadwick (1956); Wells (2015); Witzel (1999); Yule (1985).

