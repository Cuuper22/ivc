# Gap 1 — Coder-Independent Blind Iconography & Unsupervised-Slot 7-Language Showdown

**Engine:** Exact Single-Headword cluster-preserving phonetic showdown from `reproduce_all_keys.py` (`N = 5,000` shuffles, `excl_same_etymon = True`, strict zero word/4-char-stem overlap between Domain-A and Domain-B, bit-for-bit verified against `key2a_rebus_lock.eval_edges_vectorized`).
**Corpus:** All 115 strictly pairwise-disjoint signs (`W1=12, W2=24, W3=8, W4=19, W5=27, W6=25`). Unsupervised distributional slots derived algorithmically from all 5,466 raw inscriptions (`events_lipi.json` + `events_new.json`).

## Executive Findings (N = 5,000 Shuffles)

1. **Purely Blinded Raw-SVG Iconography (`RegimeC1_BlindSVG_115`) Locks Dravidian at P = 0.0002 (Bonf-7 = 0.0014) in ALL 4 Phonological Modes:**
   - Labeling all 115 anonymized raw vector glyphs (`G001`–`G115`, shuffled before inspection and frozen in `blind_svg_labels_115.json` prior to unblinding) yields Dravidian **`PhonSt` = 79/115** (null 50.04, **Z = +4.93, P = 0.0002**, Bonf-7 = **0.0014**; 6-wave Fisher `chi2_12 = 58.7`, **P = 3.85e-08**, Bonf-7 = **2.70e-07**) and **`PhonEx` = 54/115** (null 27.21, **Z = +4.90, P = 0.0002**, Bonf-7 = **0.0014**; 6-wave Fisher `chi2_12 = 56.4`, **P = 1.03e-07**, Bonf-7 = **7.23e-07**).
   - Survives strict vowel-length preservation (**`PhonSt_VL` Z = +4.18, P = 0.0002**; **`PhonEx_VL` Z = +3.90, P = 0.0002**), unedited raw `pdrav_2branch` (**`PhonSt` Z = +4.48, `PhonEx` Z = +4.61**, both P = 0.0002), and wider Dravidian daughters (`Dravidian_2Lang` `PhonSt` Z = +4.50 / `PhonEx` Z = +3.98, P = 0.0002; `Dravidian_Tamil_DEDR` `PhonSt` Z = +3.45, P = 0.0004).
   - **All 6 rival language families are null** in `RegimeC1_BlindSVG_115` (best rival `PhonSt`: Munda Z = +1.58, P = 0.1034; best rival `PhonEx`: Burushaski Z = +1.73, P = 0.0860; 9,254-word `Indo-Aryan_Turner` Z = +0.58 / -0.38; 12,001-word `Munda_Santali_Campbell` Z = +1.49 / +1.92).

2. **Synonym-Stuffing & Departure-Bias Objections Are Directly Refuted by Strict Ablations:**
   - **Single Primary Noun Only (1 word per sign!):** `Ablation_1Word_Original` actually **strengthens** `PhonEx` to **27/115 vs null 7.00 (Z = +7.22, P = 0.0002)** and strict **`PhonEx_VL` to 24/115 vs null 5.16 (Z = +7.78, P = 0.0002; `RawPDrav` Z = +8.44)** while every rival collapses to null (`max rival Z = +1.27 / +0.00`). Even with **ONLY 1 frozen primary noun per sign from Blinded Raw SVGs (`Ablation_1Word_BlindSVG`)**, Dravidian passes Bonferroni-7 in both `PhonSt` (32/115 vs 19.96, **Z = +2.79, P = 0.0052**, Bonf-7 = 0.0364) and **`PhonEx` (22/115 vs 9.51, Z = +3.63, P = 0.0018, Bonf-7 = 0.0126; 6-wave Fisher P = 0.0005, Bonf-7 = 0.0034)**, and holds in strict `PhonEx_VL` (**Z = +2.87, P = 0.0094**; best rival Z = -0.08).
   - **Stripping ALL 45 Pipeline-Interpreted Departures (`Ablation_Provenance_Verified63`, K = 63 externally verified signs only):** Dravidian remains locked at **`PhonSt` = 42/63** (null 23.18, **Z = +4.89, P = 0.0002**, Bonf-7 = 0.0014; `PhonSt_VL` Z = +4.75, P = 0.0002) and **`PhonEx` = 24/63** (null 12.06, **Z = +3.55, P = 0.0002**, Bonf-7 = 0.0014; `PhonEx_VL` Z = +2.56, P = 0.0110), with zero significant rivals (`max rival Z = +1.87, P = 0.1238`).
   - **Replacing ALL 52 Unverified Signs (45 departures + 7 W6 photo-coded) Strictly with Blind SVG (`Ablation_Hybrid_Ver63_BlindSVG52`, K = 115):** Dravidian hits **`PhonSt` = 79/115 (Z = +5.87, P = 0.0002, 6-wave Fisher P = 2.92e-10)** and **`PhonEx` = 48/115 (Z = +4.81, P = 0.0002, 6-wave Fisher P = 7.53e-08)** — virtually indistinguishable from `Original_115`.

3. **Double-Blind Unsupervised Distributional Slots (`RegimeC2` & `RegimeC3`, ZERO per-sign functional glosses):**
   - Replacing all 115 sign-specific functional glosses with **only 8 fixed Bronze Age slot templates** assigned strictly from raw frequencies, positions, numeral adjacency, and object-type lifts across 5,466 inscriptions (`events_lipi.json` + `events_new.json`):
   - `RegimeC3_OrigPic_UnsupTight_115` passes Bonferroni-7 for Dravidian in `PhonSt` (**63/115 vs 43.84, Z = +2.92, P = 0.0028, Bonf-7 = 0.0196**) and **`PhonEx` (41/115 vs 22.37, Z = +3.39, P = 0.0022, Bonf-7 = 0.0154; 6-wave Fisher P = 0.0009, Bonf-7 = 0.0064)** (note: Burushaski shows a small-count spike 5/0.57, P = 0.0102, failing Bonf-7 at 0.0714).
   - **Full Double-Blind (`RegimeC2_DoubleBlind_Broad_115`, blinded raw SVG + unsupervised 8-slot templates):** Dravidian is nominally significant in **all 4 modes** (`PhonSt` Z = +1.91, P = 0.0282; **`PhonEx` = 75/115 vs 57.00, Z = +2.38, P = 0.0102, 6-wave Fisher P = 0.0080**; **`PhonSt_VL` Z = +2.28, P = 0.0108**; **`PhonEx_VL` Z = +2.31, P = 0.0122, 6-wave Fisher P = 0.0060**), with `RegimeC2_DoubleBlind_Tight_115` giving `PhonSt` Z = +2.04 (P = 0.0202) and `PhonEx` Z = +2.07 (P = 0.0232), though attenuating below the Bonferroni-7 bar and into null in tight `PhonEx_VL` (Z = +0.44).

4. **Honest Weakenings Under Purely Geometric / Ultra-Coarse External Catalogues (Regime A & Regime B):**
   - **Regime A (`RegimeA_Wells_1A_115`, Agent 1A's verbatim Wells/Mayig nouns, 94/115 non-empty):** Dravidian remains #1 of 7 families and nominally significant across `PhonSt` (**36/115 vs 26.18, Z = +2.18, P = 0.0220**; `RawPDrav` **Z = +2.67, P = 0.0062, Bonf-7 = 0.0434**), `PhonEx` (**23/115 vs 13.55, Z = +2.35, P = 0.0166**), and **strict `PhonEx_VL` (20/115 vs 10.31, Z = +2.64, P = 0.0114; `RawPDrav` Z = +2.88, P = 0.0092; 6-wave Fisher P = 0.0129)** — but falls below the primary Bonferroni-7 bar (0.0071), and the narrower 87-sign `sign_shapes.csv`-only `RegimeA_Wells_115` weakens to null (`PhonSt` Z = +1.16, P = 0.1478; `PhonEx` Z = +1.18, P = 0.1516). Root cause: Mayig's `sign_shapes.csv` is an ASCII/geometric typographic list (`"Simple U"`, `"An X"`, `"Upside-down heart"`, `"Rectangle"`, `"Right parenthesis"`) rather than an iconographic picture dictionary.
   - **Regime B (`RegimeB_M77_Blind3Rater_115`, pre-existing 2026-11-17 3-rater blind M77 consensus, 94/115 non-empty; & `RegimeB_M77_Combined_115`, 114/115):** Dravidian is nominally significant in `PhonSt` (**41/115 vs 28.87, Z = +2.22, P = 0.0180; 6-wave Fisher P = 0.0115; `PhonSt_VL` Z = +1.85, P = 0.0486; `Tamil_DEDR` Z = +2.38, P = 0.0120**; best rival Indo-Aryan Z = +0.80, P = 0.2455), **but weakens to null in `PhonEx`** (20/115 vs 14.55, Z = +1.16, P = 0.1478; `PhonEx_VL` Z = +0.24) and fails Bonferroni-7; stacking ultra-coarse M77 blind with unsupervised 4-word slots (`RegimeC4_M77Blind_UnsupTight_115`) is an **honest null** in primary PDrav (`PhonSt` Z = +1.10, P = 0.1532; `PhonEx` Z = +0.72, P = 0.2702). Root cause: Mahadevan 1977 intentionally omits verbal descriptions, and the 2026-11-17 3-rater panel averaged ~1.3 ultra-generic labels per sign with 21/115 signs marked `abstract`/`NONE`.

## 1. Headline Regime Comparison — Dravidian vs Best of 6 Rival Families

| Regime | K (NonEmpty A) | `PhonSt` Drav (Obs/Null, Z, P) | Best Rival `PhonSt` | `PhonEx` Drav (Obs/Null, Z, P) | Best Rival `PhonEx` | `PhonSt_VL` Drav (Z, P) | `PhonEx_VL` Drav (Z, P) |
|---|---:|---|---|---|---|---|---|
| `Original_115` | 115 (115) | **72** / 38.89 (Z=+6.08, P=0.0002) | Indo-Aryan: 6/1.6 (Z=+3.06, P=0.0154) | **45** / 19.73 (Z=+5.53, P=0.0002) | Indo-Aryan: 3/0.8 (Z=+2.07, P=0.0724) | 58/28.80 (Z=+5.71, P=0.0002) | 31/14.91 (Z=+3.90, P=0.0006) |
| `RegimeA_Wells_115` | 115 (87) | **29** / 24.15 (Z=+1.16, P=0.1478) | Indo-Aryan: 2/0.9 (Z=+0.96, P=0.2557) | **17** / 12.57 (Z=+1.18, P=0.1516) | Indo-Aryan: 2/0.5 (Z=+1.80, P=0.1266) | 21/18.10 (Z=+0.71, P=0.2763) | 14/9.56 (Z=+1.29, P=0.1320) |
| `RegimeA_Wells_1A_115` | 115 (94) | **36** / 26.18 (Z=+2.18, P=0.0220) | Sumerian: 18/12.3 (Z=+1.48, P=0.0958) | **23** / 13.55 (Z=+2.35, P=0.0166) | Indo-Aryan: 2/0.5 (Z=+1.69, P=0.1366) | 27/19.58 (Z=+1.69, P=0.0608) | 20/10.31 (Z=+2.64, P=0.0114) |
| `RegimeB_M77_Blind3Rater_115` | 115 (94) | **41** / 28.87 (Z=+2.22, P=0.0180) | Indo-Aryan: 2/1.0 (Z=+0.80, P=0.2455) | **20** / 14.55 (Z=+1.16, P=0.1478) | Indo-Aryan: 1/0.5 (Z=+0.52, P=0.3425) | 31/21.25 (Z=+1.85, P=0.0486) | 12/10.97 (Z=+0.24, P=0.4157) |
| `RegimeB_M77_Combined_115` | 115 (114) | **53** / 38.40 (Z=+2.24, P=0.0174) | Indo-Aryan: 6/1.5 (Z=+2.72, P=0.0324) | **29** / 20.32 (Z=+1.48, P=0.0900) | Indo-Aryan: 3/0.8 (Z=+1.83, P=0.0842) | 40/28.93 (Z=+1.73, P=0.0562) | 22/15.56 (Z=+1.18, P=0.1440) |
| `RegimeB_M77_Sec11_5_Only_115` | 115 (113) | **39** / 25.57 (Z=+2.13, P=0.0298) | Indo-Aryan: 4/0.9 (Z=+2.18, P=0.0552) | **23** / 12.96 (Z=+1.96, P=0.0404) | Indo-Aryan: 2/0.5 (Z=+1.51, P=0.1134) | 29/18.81 (Z=+1.73, P=0.0610) | 18/9.84 (Z=+1.75, P=0.0654) |
| `RegimeC1_BlindSVG_115` | 115 (115) | **79** / 50.04 (Z=+4.93, P=0.0002) | Munda: 4/1.5 (Z=+1.58, P=0.1034) | **54** / 27.21 (Z=+4.90, P=0.0002) | Burushaski: 2/0.4 (Z=+1.73, P=0.0860) | 63/38.33 (Z=+4.18, P=0.0002) | 41/20.97 (Z=+3.90, P=0.0002) |
| `RegimeC2_DoubleBlind_Tight_115` | 115 (115) | **72** / 57.29 (Z=+2.04, P=0.0202) | Munda: 5/1.8 (Z=+1.65, P=0.0946) | **47** / 32.28 (Z=+2.07, P=0.0232) | Indo-Aryan: 6/1.7 (Z=+2.34, P=0.0448) | 56/44.63 (Z=+1.55, P=0.0700) | 28/25.11 (Z=+0.44, P=0.3485) |
| `RegimeC2_DoubleBlind_Broad_115` | 115 (115) | **95** / 83.83 (Z=+1.91, P=0.0282) | Munda: 12/4.3 (Z=+2.30, P=0.0378) | **75** / 57.00 (Z=+2.38, P=0.0102) | Indo-Aryan: 7/3.8 (Z=+1.10, P=0.1666) | 87/71.45 (Z=+2.28, P=0.0108) | 65/47.18 (Z=+2.31, P=0.0122) |
| `RegimeC3_OrigPic_UnsupTight_115` | 115 (115) | **63** / 43.84 (Z=+2.92, P=0.0028) | Burushaski: 5/0.6 (Z=+4.27, P=0.0102) | **41** / 22.37 (Z=+3.39, P=0.0022) | Burushaski: 3/0.3 (Z=+3.37, P=0.0312) | 45/32.41 (Z=+2.01, P=0.0322) | 20/16.86 (Z=+0.62, P=0.2885) |
| `RegimeC4_M77Blind_UnsupTight_115` | 115 (94) | **40** / 32.65 (Z=+1.10, P=0.1532) | Indo-Aryan: 5/1.8 (Z=+1.50, P=0.1188) | **22** / 17.72 (Z=+0.72, P=0.2702) | Indo-Aryan: 4/1.0 (Z=+1.86, P=0.0812) | 29/24.84 (Z=+0.64, P=0.2913) | 15/13.67 (Z=+0.24, P=0.4087) |
| `Ablation_1Word_Original` | 115 (115) | **36** / 15.41 (Z=+5.58, P=0.0002) | Indo-Aryan: 1/0.5 (Z=+0.60, P=0.3649) | **27** / 7.00 (Z=+7.22, P=0.0002) | Indo-Aryan: 1/0.3 (Z=+1.27, P=0.2076) | 30/10.75 (Z=+5.95, P=0.0002) | 24/5.16 (Z=+7.78, P=0.0002) |
| `Ablation_1Word_BlindSVG` | 115 (115) | **32** / 19.96 (Z=+2.79, P=0.0052) | Munda: 1/0.4 (Z=+0.77, P=0.3031) | **22** / 9.51 (Z=+3.63, P=0.0018) | Indo-Aryan: 1/0.3 (Z=+1.18, P=0.2311) | 25/14.30 (Z=+2.70, P=0.0076) | 16/7.11 (Z=+2.87, P=0.0094) |
| `Ablation_1Word_Wells` | 87 (87) | **21** / 17.61 (Z=+0.87, P=0.2244) | Munda: 1/0.4 (Z=+0.82, P=0.2590) | **13** / 8.62 (Z=+1.33, P=0.1234) | Indo-Aryan: 1/0.2 (Z=+1.36, P=0.1672) | 17/12.82 (Z=+1.14, P=0.1594) | 10/6.48 (Z=+1.20, P=0.1508) |
| `Ablation_1Word_M77Blind` | 94 (94) | **29** / 21.74 (Z=+1.53, P=0.0810) | Indo-Aryan: 2/0.7 (Z=+1.25, P=0.1638) | **14** / 10.58 (Z=+0.88, P=0.2204) | Indo-Aryan: 1/0.4 (Z=+0.84, P=0.2651) | 21/15.67 (Z=+1.19, P=0.1456) | 8/7.90 (Z=+0.03, P=0.5043) |
| `Ablation_Provenance_Verified63` | 63 (63) | **42** / 23.18 (Z=+4.89, P=0.0002) | Munda: 2/0.5 (Z=+1.64, P=0.1286) | **24** / 12.06 (Z=+3.55, P=0.0002) | Akkadian: 1/0.2 (Z=+1.87, P=0.1238) | 35/17.42 (Z=+4.75, P=0.0002) | 17/9.16 (Z=+2.56, P=0.0110) |
| `Ablation_Departures45_Original` | 45 (45) | **29** / 14.28 (Z=+4.92, P=0.0002) | Indo-Aryan: 4/0.5 (Z=+4.63, P=0.0026) | **20** / 7.05 (Z=+5.31, P=0.0002) | Indo-Aryan: 2/0.3 (Z=+3.12, P=0.0376) | 23/10.38 (Z=+4.54, P=0.0002) | 14/5.27 (Z=+3.97, P=0.0008) |
| `Ablation_Departures45_BlindSVG` | 45 (45) | **34** / 18.49 (Z=+4.88, P=0.0002) | Burushaski: 2/0.3 (Z=+3.14, P=0.0438) | **21** / 9.78 (Z=+4.01, P=0.0008) | Burushaski: 2/0.1 (Z=+4.52, P=0.0188) | 26/13.98 (Z=+3.90, P=0.0004) | 16/7.49 (Z=+3.28, P=0.0020) |
| `Ablation_Departures45_M77Blind` | 45 (29) | **13** / 8.69 (Z=+1.79, P=0.0560) | Munda: 1/0.2 (Z=+1.57, P=0.1804) | **6** / 4.36 (Z=+0.81, P=0.2765) | Elamite: 0/0.0 (Z=-0.13, P=1.0000) | 9/6.36 (Z=+1.15, P=0.1736) | 2/3.28 (Z=-0.69, P=0.8310) |
| `Ablation_Hybrid_Ver63_BlindSVG52` | 115 (115) | **79** / 45.21 (Z=+5.87, P=0.0002) | Burushaski: 2/0.5 (Z=+1.58, P=0.1214) | **48** / 23.67 (Z=+4.81, P=0.0002) | Burushaski: 2/0.3 (Z=+2.50, P=0.0582) | 64/34.07 (Z=+5.33, P=0.0002) | 36/18.05 (Z=+3.88, P=0.0004) |

## 2. Full 7-Language (+ Raw PDrav) Breakdown

### `Original_115` — Baseline: Original 6-Wave 115-sign specs (reproduce_all_keys.py) (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 72 / 38.89 | +6.08 | 0.0002 (0.0014) | 45 / 19.73 | +5.53 | 0.0002 (0.0014) | +5.71 / 0.0002 | +3.90 / 0.0006 |
| **Indo-Aryan** | 6 / 1.56 | +3.06 | 0.0154 (0.1078) | 3 / 0.82 | +2.07 | 0.0724 (0.5067) | +3.92 / 0.0062 | -0.60 / 1.0000 |
| **Munda** | 3 / 0.89 | +1.90 | 0.0858 (0.6005) | 1 / 0.25 | +1.32 | 0.1966 (1.0000) | +1.93 / 0.0834 | +1.32 / 0.1966 |
| **Sumerian** | 24 / 20.98 | +0.66 | 0.2889 (1.0000) | 17 / 16.53 | +0.11 | 0.4871 (1.0000) | +0.66 / 0.2889 | +0.11 / 0.4871 |
| **Elamite** | 0 / 0.09 | -0.26 | 1.0000 (1.0000) | 0 / 0.06 | -0.21 | 1.0000 (1.0000) | -0.26 / 1.0000 | -0.21 / 1.0000 |
| **Akkadian** | 1 / 0.37 | +0.90 | 0.2726 (1.0000) | 1 / 0.26 | +1.25 | 0.2008 (1.0000) | -0.33 / 1.0000 | -0.17 / 1.0000 |
| **Burushaski** | 1 / 0.41 | +0.77 | 0.2805 (1.0000) | 1 / 0.22 | +1.43 | 0.1646 (1.0000) | +0.77 / 0.2805 | +1.43 / 0.1646 |
| **Dravidian_RawPDrav** | 68 / 33.60 | +6.59 | 0.0002 (0.0014) | 41 / 16.32 | +5.75 | 0.0002 (0.0014) | +6.00 / 0.0002 | +4.15 / 0.0002 |

### `RegimeA_Wells_115` — Regime A: Verbatim sign_shapes.csv algorithmic nouns (all 115) (K=115, NonEmpty A=87)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 29 / 24.15 | +1.16 | 0.1478 (1.0000) | 17 / 12.57 | +1.18 | 0.1516 (1.0000) | +0.71 / 0.2763 | +1.29 / 0.1320 |
| **Indo-Aryan** | 2 / 0.91 | +0.96 | 0.2557 (1.0000) | 2 / 0.49 | +1.80 | 0.1266 (0.8860) | +1.38 / 0.1772 | +1.08 / 0.1962 |
| **Munda** | 1 / 0.68 | +0.31 | 0.4027 (1.0000) | 0 / 0.18 | -0.35 | 1.0000 (1.0000) | +0.32 / 0.3995 | -0.35 / 1.0000 |
| **Sumerian** | 14 / 11.15 | +0.80 | 0.2517 (1.0000) | 7 / 8.72 | -0.51 | 0.7290 (1.0000) | +0.80 / 0.2517 | -0.51 / 0.7290 |
| **Elamite** | 0 / 0.06 | -0.17 | 1.0000 (1.0000) | 0 / 0.05 | -0.15 | 1.0000 (1.0000) | -0.17 / 1.0000 | -0.15 / 1.0000 |
| **Akkadian** | 0 / 0.28 | -0.39 | 1.0000 (1.0000) | 0 / 0.21 | -0.33 | 1.0000 (1.0000) | -0.24 / 1.0000 | -0.12 / 1.0000 |
| **Burushaski** | 0 / 0.27 | -0.39 | 1.0000 (1.0000) | 0 / 0.16 | -0.30 | 1.0000 (1.0000) | -0.39 / 1.0000 | -0.30 / 1.0000 |
| **Dravidian_RawPDrav** | 27 / 21.14 | +1.40 | 0.1000 (0.6999) | 15 / 10.41 | +1.31 | 0.1236 (0.8651) | +1.23 / 0.1350 | +1.36 / 0.1182 |

### `RegimeA_Wells_1A_115` — Regime A (1A): Verbatim Wells+Mayig nouns from external_iconography_115.csv (94 non-empty) (K=115, NonEmpty A=94)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 36 / 26.18 | +2.18 | 0.0220 (0.1540) | 23 / 13.55 | +2.35 | 0.0166 (0.1162) | +1.69 / 0.0608 | +2.64 / 0.0114 |
| **Indo-Aryan** | 2 / 0.98 | +0.86 | 0.2747 (1.0000) | 2 / 0.53 | +1.69 | 0.1366 (0.9560) | +1.28 / 0.1920 | +1.00 / 0.2120 |
| **Munda** | 1 / 0.72 | +0.26 | 0.4251 (1.0000) | 0 / 0.19 | -0.36 | 1.0000 (1.0000) | +0.27 / 0.4201 | -0.36 / 1.0000 |
| **Sumerian** | 18 / 12.28 | +1.48 | 0.0958 (0.6705) | 9 / 9.64 | -0.17 | 0.5939 (1.0000) | +1.48 / 0.0958 | -0.17 / 0.5939 |
| **Elamite** | 0 / 0.07 | -0.20 | 1.0000 (1.0000) | 0 / 0.05 | -0.16 | 1.0000 (1.0000) | -0.20 / 1.0000 | -0.16 / 1.0000 |
| **Akkadian** | 0 / 0.32 | -0.39 | 1.0000 (1.0000) | 0 / 0.23 | -0.33 | 1.0000 (1.0000) | -0.23 / 1.0000 | -0.12 / 1.0000 |
| **Burushaski** | 0 / 0.31 | -0.41 | 1.0000 (1.0000) | 0 / 0.18 | -0.32 | 1.0000 (1.0000) | -0.41 / 1.0000 | -0.32 / 1.0000 |
| **Dravidian_RawPDrav** | 35 / 22.92 | +2.67 | 0.0062 (0.0434) | 21 / 11.27 | +2.60 | 0.0130 (0.0910) | +2.26 / 0.0204 | +2.88 / 0.0092 |

### `RegimeB_M77_Blind3Rater_115` — Regime B (Pure 2026-11-17 3-Rater Blind M77 consensus, NO §11.5 geometric fallback; 94 non-empty) (K=115, NonEmpty A=94)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 41 / 28.87 | +2.22 | 0.0180 (0.1260) | 20 / 14.55 | +1.16 | 0.1478 (1.0000) | +1.85 / 0.0486 | +0.24 / 0.4157 |
| **Indo-Aryan** | 2 / 0.98 | +0.80 | 0.2455 (1.0000) | 1 / 0.53 | +0.52 | 0.3425 (1.0000) | +0.28 / 0.4243 | +0.97 / 0.2136 |
| **Munda** | 1 / 0.69 | +0.28 | 0.3973 (1.0000) | 0 / 0.19 | -0.32 | 1.0000 (1.0000) | +0.29 / 0.3919 | -0.32 / 1.0000 |
| **Sumerian** | 10 / 14.26 | -0.86 | 0.8294 (1.0000) | 7 / 11.12 | -0.89 | 0.8378 (1.0000) | -0.86 / 0.8294 | -0.89 / 0.8378 |
| **Elamite** | 0 / 0.10 | -0.21 | 1.0000 (1.0000) | 0 / 0.08 | -0.18 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.18 / 1.0000 |
| **Akkadian** | 0 / 0.24 | -0.38 | 1.0000 (1.0000) | 0 / 0.17 | -0.33 | 1.0000 (1.0000) | -0.24 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 0 / 0.25 | -0.33 | 1.0000 (1.0000) | 0 / 0.15 | -0.25 | 1.0000 (1.0000) | -0.33 / 1.0000 | -0.25 / 1.0000 |
| **Dravidian_RawPDrav** | 32 / 25.12 | +1.26 | 0.1216 (0.8511) | 17 / 12.12 | +1.11 | 0.1584 (1.0000) | +1.25 / 0.1254 | +0.27 / 0.4111 |

### `RegimeB_M77_Combined_115` — Regime B (Combined): M77 3-Rater Blind + verbatim M77 §11.5 class nouns (114 non-empty) (K=115, NonEmpty A=114)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 53 / 38.40 | +2.24 | 0.0174 (0.1218) | 29 / 20.32 | +1.48 | 0.0900 (0.6299) | +1.73 / 0.0562 | +1.18 / 0.1440 |
| **Indo-Aryan** | 6 / 1.46 | +2.72 | 0.0324 (0.2267) | 3 / 0.79 | +1.83 | 0.0842 (0.5893) | +2.77 / 0.0326 | +0.57 / 0.2867 |
| **Munda** | 1 / 1.07 | -0.04 | 0.4951 (1.0000) | 0 / 0.29 | -0.33 | 1.0000 (1.0000) | -0.03 / 0.4893 | -0.33 / 1.0000 |
| **Sumerian** | 27 / 21.28 | +0.94 | 0.1956 (1.0000) | 16 / 17.12 | -0.19 | 0.5941 (1.0000) | +0.94 / 0.1956 | -0.19 / 0.5941 |
| **Elamite** | 0 / 0.13 | -0.24 | 1.0000 (1.0000) | 0 / 0.10 | -0.20 | 1.0000 (1.0000) | -0.24 / 1.0000 | -0.20 / 1.0000 |
| **Akkadian** | 0 / 0.46 | -0.47 | 1.0000 (1.0000) | 0 / 0.32 | -0.40 | 1.0000 (1.0000) | -0.29 / 1.0000 | -0.14 / 1.0000 |
| **Burushaski** | 0 / 0.42 | -0.39 | 1.0000 (1.0000) | 0 / 0.25 | -0.31 | 1.0000 (1.0000) | -0.39 / 1.0000 | -0.31 / 1.0000 |
| **Dravidian_RawPDrav** | 42 / 33.97 | +1.21 | 0.1364 (0.9546) | 26 / 17.18 | +1.55 | 0.0742 (0.5193) | +1.18 / 0.1364 | +1.40 / 0.1066 |

### `RegimeB_M77_Sec11_5_Only_115` — Regime B (Control): Mahadevan 1977 §11.5 9 coarse classes ONLY (114 non-empty) (K=115, NonEmpty A=113)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 39 / 25.57 | +2.13 | 0.0298 (0.2085) | 23 / 12.96 | +1.96 | 0.0404 (0.2827) | +1.73 / 0.0610 | +1.75 / 0.0654 |
| **Indo-Aryan** | 4 / 0.90 | +2.18 | 0.0552 (0.3863) | 2 / 0.48 | +1.51 | 0.1134 (0.7937) | +2.75 / 0.0344 | -0.36 / 1.0000 |
| **Munda** | 0 / 0.60 | -0.46 | 1.0000 (1.0000) | 0 / 0.17 | -0.26 | 1.0000 (1.0000) | -0.45 / 1.0000 | -0.26 / 1.0000 |
| **Sumerian** | 19 / 17.08 | +0.33 | 0.3783 (1.0000) | 11 / 13.72 | -0.50 | 0.7067 (1.0000) | +0.33 / 0.3783 | -0.50 / 0.7067 |
| **Elamite** | 0 / 0.09 | -0.18 | 1.0000 (1.0000) | 0 / 0.07 | -0.15 | 1.0000 (1.0000) | -0.18 / 1.0000 | -0.15 / 1.0000 |
| **Akkadian** | 0 / 0.32 | -0.36 | 1.0000 (1.0000) | 0 / 0.23 | -0.30 | 1.0000 (1.0000) | -0.22 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 0 / 0.29 | -0.32 | 1.0000 (1.0000) | 0 / 0.18 | -0.25 | 1.0000 (1.0000) | -0.32 / 1.0000 | -0.25 / 1.0000 |
| **Dravidian_RawPDrav** | 30 / 21.77 | +1.31 | 0.1160 (0.8119) | 19 / 10.47 | +1.77 | 0.0616 (0.4311) | +1.38 / 0.1040 | +2.18 / 0.0382 |

### `RegimeC1_BlindSVG_115` — Regime C1: Purely blinded raw-SVG visual labels (G001-G115 frozen pre-unblinding) + existing slots (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 79 / 50.04 | +4.93 | 0.0002 (0.0014) | 54 / 27.21 | +4.90 | 0.0002 (0.0014) | +4.18 / 0.0002 | +3.90 / 0.0002 |
| **Indo-Aryan** | 4 / 2.26 | +0.97 | 0.2112 (1.0000) | 2 / 1.21 | +0.60 | 0.3267 (1.0000) | +0.88 / 0.2406 | -0.69 / 1.0000 |
| **Munda** | 4 / 1.53 | +1.58 | 0.1034 (0.7237) | 0 / 0.42 | -0.53 | 1.0000 (1.0000) | +1.61 / 0.1016 | -0.53 / 1.0000 |
| **Sumerian** | 26 / 29.46 | -0.60 | 0.7510 (1.0000) | 18 / 23.68 | -1.03 | 0.8644 (1.0000) | -0.60 / 0.7510 | -1.03 / 0.8644 |
| **Elamite** | 0 / 0.14 | -0.30 | 1.0000 (1.0000) | 0 / 0.09 | -0.24 | 1.0000 (1.0000) | -0.30 / 1.0000 | -0.24 / 1.0000 |
| **Akkadian** | 0 / 0.60 | -0.53 | 1.0000 (1.0000) | 0 / 0.43 | -0.45 | 1.0000 (1.0000) | -0.32 / 1.0000 | -0.16 / 1.0000 |
| **Burushaski** | 2 / 0.77 | +1.01 | 0.1718 (1.0000) | 2 / 0.42 | +1.73 | 0.0860 (0.6019) | +1.01 / 0.1718 | +1.73 / 0.0860 |
| **Dravidian_RawPDrav** | 71 / 44.20 | +4.48 | 0.0002 (0.0014) | 47 / 22.86 | +4.61 | 0.0002 (0.0014) | +3.91 / 0.0002 | +3.68 / 0.0008 |

### `RegimeC2_DoubleBlind_Tight_115` — Regime C2 (Tight): DOUBLE-BLIND (Blinded raw-SVG + Unsupervised 8-archetype 4-word corpus slots) (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 72 / 57.29 | +2.04 | 0.0202 (0.1414) | 47 / 32.28 | +2.07 | 0.0232 (0.1624) | +1.55 / 0.0700 | +0.44 / 0.3485 |
| **Indo-Aryan** | 7 / 3.10 | +1.60 | 0.0976 (0.6831) | 6 / 1.69 | +2.34 | 0.0448 (0.3135) | +1.32 / 0.1378 | +2.85 / 0.0316 |
| **Munda** | 5 / 1.81 | +1.65 | 0.0946 (0.6621) | 0 / 0.46 | -0.48 | 1.0000 (1.0000) | +1.67 / 0.0930 | -0.48 / 1.0000 |
| **Sumerian** | 33 / 33.36 | -0.05 | 0.5401 (1.0000) | 20 / 26.53 | -0.92 | 0.8402 (1.0000) | -0.05 / 0.5401 | -0.92 / 0.8402 |
| **Elamite** | 0 / 0.12 | -0.21 | 1.0000 (1.0000) | 0 / 0.07 | -0.18 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.18 / 1.0000 |
| **Akkadian** | 0 / 0.75 | -0.52 | 1.0000 (1.0000) | 0 / 0.52 | -0.42 | 1.0000 (1.0000) | -0.32 / 1.0000 | -0.16 / 1.0000 |
| **Burushaski** | 2 / 0.95 | +0.65 | 0.2367 (1.0000) | 2 / 0.54 | +1.22 | 0.1356 (0.9490) | +0.65 / 0.2367 | +1.22 / 0.1356 |
| **Dravidian_RawPDrav** | 68 / 50.91 | +2.26 | 0.0126 (0.0882) | 42 / 27.34 | +2.15 | 0.0250 (0.1750) | +1.04 / 0.1686 | +0.19 / 0.4351 |

### `RegimeC2_DoubleBlind_Broad_115` — Regime C2 (Broad): DOUBLE-BLIND (Blinded raw-SVG + Unsupervised 8-archetype 9-word corpus slots) (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 95 / 83.83 | +1.91 | 0.0282 (0.1973) | 75 / 57.00 | +2.38 | 0.0102 (0.0714) | +2.28 / 0.0108 | +2.31 / 0.0122 |
| **Indo-Aryan** | 8 / 6.91 | +0.29 | 0.3891 (1.0000) | 7 / 3.81 | +1.10 | 0.1666 (1.0000) | +0.30 / 0.3815 | +1.67 / 0.0906 |
| **Munda** | 12 / 4.27 | +2.30 | 0.0378 (0.2645) | 0 / 1.14 | -0.65 | 1.0000 (1.0000) | +2.34 / 0.0358 | -0.65 / 1.0000 |
| **Sumerian** | 56 / 58.54 | -0.32 | 0.6435 (1.0000) | 43 / 48.70 | -0.69 | 0.7766 (1.0000) | -0.32 / 0.6435 | -0.69 / 0.7766 |
| **Elamite** | 0 / 0.23 | -0.32 | 1.0000 (1.0000) | 0 / 0.14 | -0.26 | 1.0000 (1.0000) | -0.32 / 1.0000 | -0.26 / 1.0000 |
| **Akkadian** | 0 / 1.64 | -0.77 | 1.0000 (1.0000) | 0 / 1.16 | -0.64 | 1.0000 (1.0000) | -0.47 / 1.0000 | -0.23 / 1.0000 |
| **Burushaski** | 2 / 2.03 | -0.01 | 0.4481 (1.0000) | 2 / 1.13 | +0.48 | 0.2667 (1.0000) | -0.01 / 0.4481 | +0.48 / 0.2667 |
| **Dravidian_RawPDrav** | 90 / 77.06 | +1.99 | 0.0238 (0.1666) | 68 / 49.24 | +2.42 | 0.0090 (0.0630) | +1.83 / 0.0380 | +1.45 / 0.0882 |

### `RegimeC3_OrigPic_UnsupTight_115` — Regime C3: Original pictures + Unsupervised 8-archetype 4-word corpus slots (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 63 / 43.84 | +2.92 | 0.0028 (0.0196) | 41 / 22.37 | +3.39 | 0.0022 (0.0154) | +2.01 / 0.0322 | +0.62 / 0.2885 |
| **Indo-Aryan** | 4 / 2.06 | +1.03 | 0.2004 (1.0000) | 4 / 1.11 | +2.06 | 0.0736 (0.5151) | +1.56 / 0.1174 | +3.17 / 0.0286 |
| **Munda** | 2 / 1.04 | +0.73 | 0.2673 (1.0000) | 0 / 0.25 | -0.40 | 1.0000 (1.0000) | +0.75 / 0.2610 | -0.40 / 1.0000 |
| **Sumerian** | 22 / 22.26 | -0.05 | 0.5345 (1.0000) | 18 / 17.28 | +0.13 | 0.4601 (1.0000) | -0.05 / 0.5345 | +0.13 / 0.4601 |
| **Elamite** | 1 / 0.07 | +2.03 | 0.0416 (0.2911) | 0 / 0.04 | -0.13 | 1.0000 (1.0000) | +2.03 / 0.0416 | -0.13 / 1.0000 |
| **Akkadian** | 0 / 0.46 | -0.49 | 1.0000 (1.0000) | 0 / 0.33 | -0.41 | 1.0000 (1.0000) | -0.30 / 1.0000 | -0.15 / 1.0000 |
| **Burushaski** | 5 / 0.57 | +4.27 | 0.0102 (0.0714) | 3 / 0.33 | +3.37 | 0.0312 (0.2183) | +4.27 / 0.0102 | +3.37 / 0.0312 |
| **Dravidian_RawPDrav** | 57 / 38.02 | +2.89 | 0.0024 (0.0168) | 33 / 18.74 | +2.72 | 0.0098 (0.0686) | +1.30 / 0.1160 | -0.41 / 0.6779 |

### `RegimeC4_M77Blind_UnsupTight_115` — Regime C4 (DOUBLE-EXTERNAL): 2026-11-17 3-Rater Blind M77 + Unsupervised 8-archetype 4-word slots (K=115, NonEmpty A=94)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 40 / 32.65 | +1.10 | 0.1532 (1.0000) | 22 / 17.72 | +0.72 | 0.2702 (1.0000) | +0.64 / 0.2913 | +0.24 / 0.4087 |
| **Indo-Aryan** | 5 / 1.80 | +1.50 | 0.1188 (0.8315) | 4 / 1.00 | +1.86 | 0.0812 (0.5683) | +1.44 / 0.1180 | +2.73 / 0.0382 |
| **Munda** | 0 / 1.02 | -0.59 | 1.0000 (1.0000) | 0 / 0.26 | -0.30 | 1.0000 (1.0000) | -0.59 / 1.0000 | -0.30 / 1.0000 |
| **Sumerian** | 6 / 15.81 | -1.59 | 0.9652 (1.0000) | 5 / 12.37 | -1.28 | 0.9298 (1.0000) | -1.59 / 0.9652 | -1.28 / 0.9298 |
| **Elamite** | 0 / 0.07 | -0.14 | 1.0000 (1.0000) | 0 / 0.05 | -0.11 | 1.0000 (1.0000) | -0.14 / 1.0000 | -0.11 / 1.0000 |
| **Akkadian** | 0 / 0.32 | -0.34 | 1.0000 (1.0000) | 0 / 0.22 | -0.28 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 0 / 0.35 | -0.33 | 1.0000 (1.0000) | 0 / 0.20 | -0.25 | 1.0000 (1.0000) | -0.33 / 1.0000 | -0.25 / 1.0000 |
| **Dravidian_RawPDrav** | 31 / 28.71 | +0.34 | 0.3981 (1.0000) | 12 / 14.92 | -0.52 | 0.7083 (1.0000) | -0.18 / 0.5875 | -0.85 / 0.8194 |

### `Ablation_1Word_Original` — Ablation (1-word): Single literal primary noun per sign from Original (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 36 / 15.41 | +5.58 | 0.0002 (0.0014) | 27 / 7.00 | +7.22 | 0.0002 (0.0014) | +5.95 / 0.0002 | +7.78 / 0.0002 |
| **Indo-Aryan** | 1 / 0.52 | +0.60 | 0.3649 (1.0000) | 1 / 0.27 | +1.27 | 0.2076 (1.0000) | +0.90 / 0.2787 | -0.35 / 1.0000 |
| **Munda** | 0 / 0.27 | -0.45 | 1.0000 (1.0000) | 0 / 0.07 | -0.22 | 1.0000 (1.0000) | -0.45 / 1.0000 | -0.22 / 1.0000 |
| **Sumerian** | 6 / 6.57 | -0.21 | 0.6277 (1.0000) | 5 / 5.00 | +0.00 | 0.5451 (1.0000) | -0.21 / 0.6277 | +0.00 / 0.5451 |
| **Elamite** | 0 / 0.03 | -0.14 | 1.0000 (1.0000) | 0 / 0.02 | -0.12 | 1.0000 (1.0000) | -0.14 / 1.0000 | -0.12 / 1.0000 |
| **Akkadian** | 0 / 0.13 | -0.34 | 1.0000 (1.0000) | 0 / 0.09 | -0.29 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 0 / 0.10 | -0.28 | 1.0000 (1.0000) | 0 / 0.06 | -0.21 | 1.0000 (1.0000) | -0.28 / 1.0000 | -0.21 / 1.0000 |
| **Dravidian_RawPDrav** | 36 / 13.18 | +6.55 | 0.0002 (0.0014) | 27 / 5.81 | +8.37 | 0.0002 (0.0014) | +6.29 / 0.0002 | +8.44 / 0.0002 |

### `Ablation_1Word_BlindSVG` — Ablation (1-word): Single frozen primary noun per sign from Blinded raw-SVG (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 32 / 19.96 | +2.79 | 0.0052 (0.0364) | 22 / 9.51 | +3.63 | 0.0018 (0.0126) | +2.70 / 0.0076 | +2.87 / 0.0094 |
| **Indo-Aryan** | 1 / 0.54 | +0.56 | 0.3875 (1.0000) | 1 / 0.29 | +1.18 | 0.2311 (1.0000) | +0.88 / 0.2983 | -0.37 / 1.0000 |
| **Munda** | 1 / 0.42 | +0.77 | 0.3031 (1.0000) | 0 / 0.10 | -0.27 | 1.0000 (1.0000) | +0.78 / 0.2989 | -0.27 / 1.0000 |
| **Sumerian** | 5 / 9.82 | -1.36 | 0.9532 (1.0000) | 4 / 7.61 | -1.12 | 0.9156 (1.0000) | -1.36 / 0.9532 | -1.12 / 0.9156 |
| **Elamite** | 0 / 0.07 | -0.18 | 1.0000 (1.0000) | 0 / 0.05 | -0.15 | 1.0000 (1.0000) | -0.18 / 1.0000 | -0.15 / 1.0000 |
| **Akkadian** | 0 / 0.20 | -0.26 | 1.0000 (1.0000) | 0 / 0.15 | -0.21 | 1.0000 (1.0000) | -0.15 / 1.0000 | -0.08 / 1.0000 |
| **Burushaski** | 0 / 0.20 | -0.34 | 1.0000 (1.0000) | 0 / 0.11 | -0.24 | 1.0000 (1.0000) | -0.34 / 1.0000 | -0.24 / 1.0000 |
| **Dravidian_RawPDrav** | 31 / 17.11 | +3.38 | 0.0014 (0.0098) | 20 / 7.80 | +3.85 | 0.0010 (0.0070) | +3.30 / 0.0026 | +3.34 / 0.0046 |

### `Ablation_1Word_M77Blind` — Ablation (1-word): Single first agreed noun per sign from 2026-11-17 Blind M77 (K=94, NonEmpty A=94)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 29 / 21.74 | +1.53 | 0.0810 (0.5669) | 14 / 10.58 | +0.88 | 0.2204 (1.0000) | +1.19 / 0.1456 | +0.03 / 0.5043 |
| **Indo-Aryan** | 2 / 0.69 | +1.25 | 0.1638 (1.0000) | 1 / 0.37 | +0.84 | 0.2651 (1.0000) | +0.56 / 0.3293 | +1.33 / 0.1630 |
| **Munda** | 1 / 0.47 | +0.59 | 0.3037 (1.0000) | 0 / 0.14 | -0.29 | 1.0000 (1.0000) | +0.60 / 0.2995 | -0.29 / 1.0000 |
| **Sumerian** | 2 / 9.67 | -1.94 | 0.9966 (1.0000) | 2 / 7.51 | -1.50 | 0.9738 (1.0000) | -1.94 / 0.9966 | -1.50 / 0.9738 |
| **Elamite** | 0 / 0.07 | -0.17 | 1.0000 (1.0000) | 0 / 0.05 | -0.14 | 1.0000 (1.0000) | -0.17 / 1.0000 | -0.14 / 1.0000 |
| **Akkadian** | 0 / 0.16 | -0.29 | 1.0000 (1.0000) | 0 / 0.11 | -0.25 | 1.0000 (1.0000) | -0.18 / 1.0000 | -0.08 / 1.0000 |
| **Burushaski** | 0 / 0.19 | -0.30 | 1.0000 (1.0000) | 0 / 0.12 | -0.23 | 1.0000 (1.0000) | -0.30 / 1.0000 | -0.23 / 1.0000 |
| **Dravidian_RawPDrav** | 23 / 18.66 | +0.92 | 0.2074 (1.0000) | 11 / 8.74 | +0.62 | 0.2893 (1.0000) | +0.96 / 0.1982 | -0.12 / 0.5669 |

### `Ablation_Provenance_Verified63` — Ablation (Verified-63): Original restricted strictly to 63 externally verified signs (0 departures) (K=63, NonEmpty A=63)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 42 / 23.18 | +4.89 | 0.0002 (0.0014) | 24 / 12.06 | +3.55 | 0.0002 (0.0014) | +4.75 / 0.0002 | +2.56 / 0.0110 |
| **Indo-Aryan** | 2 / 0.97 | +0.89 | 0.2641 (1.0000) | 1 / 0.51 | +0.59 | 0.3403 (1.0000) | +1.31 / 0.1842 | -0.47 / 1.0000 |
| **Munda** | 2 / 0.54 | +1.64 | 0.1286 (0.9000) | 1 / 0.15 | +1.86 | 0.1154 (0.8077) | +1.67 / 0.1248 | +1.86 / 0.1154 |
| **Sumerian** | 13 / 12.18 | +0.25 | 0.4457 (1.0000) | 9 / 9.67 | -0.22 | 0.6313 (1.0000) | +0.25 / 0.4457 | -0.22 / 0.6313 |
| **Elamite** | 0 / 0.05 | -0.20 | 1.0000 (1.0000) | 0 / 0.04 | -0.17 | 1.0000 (1.0000) | -0.20 / 1.0000 | -0.17 / 1.0000 |
| **Akkadian** | 1 / 0.22 | +1.44 | 0.1678 (1.0000) | 1 / 0.16 | +1.87 | 0.1238 (0.8665) | -0.25 / 1.0000 | -0.13 / 1.0000 |
| **Burushaski** | 0 / 0.23 | -0.42 | 1.0000 (1.0000) | 0 / 0.12 | -0.30 | 1.0000 (1.0000) | -0.42 / 1.0000 | -0.30 / 1.0000 |
| **Dravidian_RawPDrav** | 40 / 20.35 | +5.23 | 0.0002 (0.0014) | 21 / 10.17 | +3.35 | 0.0022 (0.0154) | +4.82 / 0.0002 | +2.55 / 0.0154 |

### `Ablation_Departures45_Original` — Ablation (Departures-45 Orig): ONLY the 45 pipeline-departure signs with Original glosses (K=45, NonEmpty A=45)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 29 / 14.28 | +4.92 | 0.0002 (0.0014) | 20 / 7.05 | +5.31 | 0.0002 (0.0014) | +4.54 / 0.0002 | +3.97 / 0.0008 |
| **Indo-Aryan** | 4 / 0.54 | +4.63 | 0.0026 (0.0182) | 2 / 0.29 | +3.12 | 0.0376 (0.2631) | +5.61 / 0.0010 | -0.41 / 1.0000 |
| **Munda** | 0 / 0.30 | -0.54 | 1.0000 (1.0000) | 0 / 0.08 | -0.28 | 1.0000 (1.0000) | -0.53 / 1.0000 | -0.28 / 1.0000 |
| **Sumerian** | 11 / 8.12 | +1.14 | 0.1714 (1.0000) | 8 / 6.36 | +0.70 | 0.3045 (1.0000) | +1.14 / 0.1714 | +0.70 / 0.3045 |
| **Elamite** | 0 / 0.03 | -0.17 | 1.0000 (1.0000) | 0 / 0.02 | -0.13 | 1.0000 (1.0000) | -0.17 / 1.0000 | -0.13 / 1.0000 |
| **Akkadian** | 0 / 0.15 | -0.36 | 1.0000 (1.0000) | 0 / 0.10 | -0.29 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 1 / 0.16 | +1.93 | 0.1316 (0.9210) | 1 / 0.08 | +3.05 | 0.0706 (0.4941) | +1.93 / 0.1316 | +3.05 / 0.0706 |
| **Dravidian_RawPDrav** | 27 / 12.11 | +5.29 | 0.0002 (0.0014) | 19 / 5.65 | +5.99 | 0.0002 (0.0014) | +4.93 / 0.0002 | +4.47 / 0.0004 |

### `Ablation_Departures45_BlindSVG` — Ablation (Departures-45 BlindSVG): ONLY the 45 pipeline-departure signs re-labeled by Blind SVG (K=45, NonEmpty A=45)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 34 / 18.49 | +4.88 | 0.0002 (0.0014) | 21 / 9.78 | +4.01 | 0.0008 (0.0056) | +3.90 / 0.0004 | +3.28 / 0.0020 |
| **Indo-Aryan** | 1 / 0.68 | +0.37 | 0.4705 (1.0000) | 0 / 0.37 | -0.57 | 1.0000 (1.0000) | +0.69 / 0.3663 | -0.43 / 1.0000 |
| **Munda** | 1 / 0.45 | +0.76 | 0.3429 (1.0000) | 0 / 0.12 | -0.33 | 1.0000 (1.0000) | +0.77 / 0.3369 | -0.33 / 1.0000 |
| **Sumerian** | 9 / 11.05 | -0.68 | 0.7990 (1.0000) | 8 / 8.75 | -0.26 | 0.6597 (1.0000) | -0.68 / 0.7990 | -0.26 / 0.6597 |
| **Elamite** | 0 / 0.06 | -0.22 | 1.0000 (1.0000) | 0 / 0.04 | -0.18 | 1.0000 (1.0000) | -0.22 / 1.0000 | -0.18 / 1.0000 |
| **Akkadian** | 0 / 0.17 | -0.37 | 1.0000 (1.0000) | 0 / 0.12 | -0.31 | 1.0000 (1.0000) | -0.21 / 1.0000 | -0.11 / 1.0000 |
| **Burushaski** | 2 / 0.26 | +3.14 | 0.0438 (0.3065) | 2 / 0.14 | +4.52 | 0.0188 (0.1316) | +3.14 / 0.0438 | +4.52 / 0.0188 |
| **Dravidian_RawPDrav** | 28 / 16.33 | +3.67 | 0.0008 (0.0056) | 18 / 8.19 | +3.65 | 0.0008 (0.0056) | +3.04 / 0.0030 | +2.79 / 0.0104 |

### `Ablation_Departures45_M77Blind` — Ablation (Departures-45 M77Blind): ONLY the 45 pipeline-departure signs re-labeled by M77 Blind (K=45, NonEmpty A=29)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 13 / 8.69 | +1.79 | 0.0560 (0.3919) | 6 / 4.36 | +0.81 | 0.2765 (1.0000) | +1.15 / 0.1736 | -0.69 / 0.8310 |
| **Indo-Aryan** | 1 / 0.33 | +1.06 | 0.2504 (1.0000) | 0 / 0.18 | -0.38 | 1.0000 (1.0000) | -0.44 / 1.0000 | -0.29 / 1.0000 |
| **Munda** | 1 / 0.21 | +1.57 | 0.1804 (1.0000) | 0 / 0.06 | -0.22 | 1.0000 (1.0000) | +1.59 / 0.1772 | -0.22 / 1.0000 |
| **Sumerian** | 3 / 4.30 | -0.64 | 0.8080 (1.0000) | 3 / 3.34 | -0.18 | 0.6529 (1.0000) | -0.64 / 0.8080 | -0.18 / 0.6529 |
| **Elamite** | 0 / 0.03 | -0.16 | 1.0000 (1.0000) | 0 / 0.02 | -0.13 | 1.0000 (1.0000) | -0.16 / 1.0000 | -0.13 / 1.0000 |
| **Akkadian** | 0 / 0.07 | -0.24 | 1.0000 (1.0000) | 0 / 0.05 | -0.20 | 1.0000 (1.0000) | -0.15 / 1.0000 | -0.08 / 1.0000 |
| **Burushaski** | 0 / 0.09 | -0.27 | 1.0000 (1.0000) | 0 / 0.05 | -0.21 | 1.0000 (1.0000) | -0.27 / 1.0000 | -0.21 / 1.0000 |
| **Dravidian_RawPDrav** | 9 / 7.54 | +0.61 | 0.3373 (1.0000) | 5 / 3.60 | +0.73 | 0.2983 (1.0000) | +0.30 / 0.4531 | -0.98 / 0.9134 |

### `Ablation_Hybrid_Ver63_BlindSVG52` — Ablation (Hybrid-115): Verified 63 + ALL 52 unverified signs replaced strictly by Blind SVG (K=115, NonEmpty A=115)

| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **Dravidian** | 79 / 45.21 | +5.87 | 0.0002 (0.0014) | 48 / 23.67 | +4.81 | 0.0002 (0.0014) | +5.33 / 0.0002 | +3.88 / 0.0004 |
| **Indo-Aryan** | 3 / 1.81 | +0.75 | 0.2817 (1.0000) | 1 / 0.96 | +0.03 | 0.5611 (1.0000) | +1.24 / 0.1724 | -0.63 / 1.0000 |
| **Munda** | 3 / 1.09 | +1.46 | 0.1232 (0.8623) | 1 / 0.31 | +1.04 | 0.2256 (1.0000) | +1.49 / 0.1196 | +1.04 / 0.2256 |
| **Sumerian** | 22 / 25.05 | -0.59 | 0.7510 (1.0000) | 17 / 19.85 | -0.58 | 0.7407 (1.0000) | -0.59 / 0.7510 | -0.58 / 0.7407 |
| **Elamite** | 0 / 0.12 | -0.29 | 1.0000 (1.0000) | 0 / 0.08 | -0.24 | 1.0000 (1.0000) | -0.29 / 1.0000 | -0.24 / 1.0000 |
| **Akkadian** | 1 / 0.44 | +0.65 | 0.2907 (1.0000) | 1 / 0.32 | +0.96 | 0.2188 (1.0000) | -0.31 / 1.0000 | -0.16 / 1.0000 |
| **Burushaski** | 2 / 0.54 | +1.58 | 0.1214 (0.8497) | 2 / 0.30 | +2.50 | 0.0582 (0.4073) | +1.58 / 0.1214 | +2.50 / 0.0582 |
| **Dravidian_RawPDrav** | 70 / 39.71 | +5.34 | 0.0002 (0.0014) | 40 / 19.84 | +4.19 | 0.0002 (0.0014) | +4.89 / 0.0002 | +3.25 / 0.0020 |

## 3. 6-Wave Strictly Disjoint Fisher `chi2_12` Meta-P (Dravidian vs Best Rival)

| Regime (K=115) | `PhonSt` Drav Fisher chi2 (P, Bonf7) | `PhonSt` Best Rival Fisher P | `PhonEx` Drav Fisher chi2 (P, Bonf7) | `PhonEx` Best Rival Fisher P | `PhonSt_VL` Drav Fisher P | `PhonEx_VL` Drav Fisher P |
|---|---|---|---|---|---|---|
| `Original_115` | 72.5 (1.07e-10, Bonf7=7.48e-10) | Indo-Aryan: 0.0569 | 58.1 (4.98e-08, Bonf7=3.48e-07) | Indo-Aryan: 0.5217 | 2.85e-09 | 1.45e-05 |
| `RegimeA_Wells_115` | 13.3 (0.3490, Bonf7=1.0000) | Sumerian: 0.4075 | 16.1 (0.1859, Bonf7=1.0000) | Indo-Aryan: 0.8350 | 0.4941 | 0.2623 |
| `RegimeA_Wells_1A_115` | 22.9 (0.0287, Bonf7=0.2010) | Sumerian: 0.0957 | 25.3 (0.0133, Bonf7=0.0934) | Sumerian: 0.8458 | 0.0841 | 0.0129 |
| `RegimeB_M77_Blind3Rater_115` | 25.8 (0.0115, Bonf7=0.0808) | Indo-Aryan: 0.8863 | 12.4 (0.4115, Bonf7=1.0000) | Indo-Aryan: 0.9797 | 0.0150 | 0.7121 |
| `RegimeB_M77_Combined_115` | 24.5 (0.0174, Bonf7=0.1218) | Indo-Aryan: 0.1136 | 16.8 (0.1577, Bonf7=1.0000) | Indo-Aryan: 0.5383 | 0.0837 | 0.3328 |
| `RegimeB_M77_Sec11_5_Only_115` | 23.7 (0.0223, Bonf7=0.1564) | Indo-Aryan: 0.2453 | 17.8 (0.1220, Bonf7=0.8542) | Indo-Aryan: 0.7496 | 0.0842 | 0.1445 |
| `RegimeC1_BlindSVG_115` | 58.7 (3.85e-08, Bonf7=2.70e-07) | Munda: 0.3594 | 56.4 (1.03e-07, Bonf7=7.23e-07) | Burushaski: 0.6137 | 1.62e-06 | 1.53e-05 |
| `RegimeC2_DoubleBlind_Tight_115` | 24.2 (0.0189, Bonf7=0.1324) | Indo-Aryan: 0.2878 | 22.7 (0.0306, Bonf7=0.2141) | Indo-Aryan: 0.1414 | 0.0360 | 0.5168 |
| `RegimeC2_DoubleBlind_Broad_115` | 18.6 (0.0977, Bonf7=0.6836) | Munda: 0.0635 | 26.9 (0.0080, Bonf7=0.0561) | Indo-Aryan: 0.3765 | 0.0253 | 0.0060 |
| `RegimeC3_OrigPic_UnsupTight_115` | 30.0 (0.0028, Bonf7=0.0197) | Burushaski: 0.0137 | 33.1 (0.0009, Bonf7=0.0064) | Burushaski: 0.1324 | 0.0081 | 0.3173 |
| `RegimeC4_M77Blind_UnsupTight_115` | 14.2 (0.2909, Bonf7=1.0000) | Indo-Aryan: 0.4877 | 10.4 (0.5795, Bonf7=1.0000) | Indo-Aryan: 0.4719 | 0.4548 | 0.8547 |
| `Ablation_1Word_Original` | 55.0 (1.78e-07, Bonf7=1.25e-06) | Sumerian: 0.9432 | 61.4 (1.27e-08, Bonf7=8.90e-08) | Sumerian: 0.9331 | 1.41e-07 | 1.42e-08 |
| `Ablation_1Word_BlindSVG` | 29.0 (0.0040, Bonf7=0.0279) | Munda: 0.9408 | 34.9 (0.0005, Bonf7=0.0034) | Indo-Aryan: 0.9480 | 0.0072 | 0.0169 |
| `Ablation_Hybrid_Ver63_BlindSVG52` | 70.2 (2.92e-10, Bonf7=2.04e-09) | Munda: 0.7016 | 57.1 (7.53e-08, Bonf7=5.27e-07) | Burushaski: 0.5207 | 1.03e-08 | 4.55e-05 |

## 4. Wider / Daughter Lexicon Sensitivity (6 Extra Dictionaries)

| Daughter Lexicon | `Original_115` | `RegimeA_Wells_1A_115` | `RegimeB_M77_Blind3Rater_115` | `RegimeB_M77_Combined_115` | `RegimeC1_BlindSVG_115` | `RegimeC2_DoubleBlind_Tight_115` | `RegimeC4_M77Blind_UnsupTight_115` |
|---|---|---|---|---|---|---|---|
| **Dravidian_2Lang** | St:80/51.2 (Z=+5.55, P=0.0002); Ex:52/27.1 (Z=+5.25, P=0.0002) | St:45/34.7 (Z=+2.32, P=0.0158); Ex:28/19.0 (Z=+2.13, P=0.0288) | St:51/39.3 (Z=+2.17, P=0.0194); Ex:23/20.7 (Z=+0.44, P=0.3545) | St:64/49.2 (Z=+2.31, P=0.0148); Ex:33/27.3 (Z=+0.94, P=0.1934) | St:89/64.3 (Z=+4.50, P=0.0002); Ex:60/37.1 (Z=+3.98, P=0.0002) | St:89/72.4 (Z=+2.51, P=0.0048); Ex:51/43.3 (Z=+1.06, P=0.1624) | St:55/43.8 (Z=+1.81, P=0.0380); Ex:30/25.0 (Z=+0.79, P=0.2369) |
| **Dravidian_Tamil_DEDR** | St:81/51.9 (Z=+5.44, P=0.0002); Ex:47/28.2 (Z=+3.79, P=0.0006) | St:48/36.5 (Z=+2.60, P=0.0078); Ex:25/21.1 (Z=+0.90, P=0.2144) | St:52/39.5 (Z=+2.38, P=0.0120); Ex:22/21.4 (Z=+0.12, P=0.4837) | St:64/50.2 (Z=+2.14, P=0.0220); Ex:27/28.7 (Z=-0.28, P=0.6263) | St:85/66.2 (Z=+3.45, P=0.0004); Ex:51/39.3 (Z=+1.98, P=0.0314) | St:88/73.3 (Z=+2.23, P=0.0130); Ex:62/45.9 (Z=+2.20, P=0.0160) | St:56/43.0 (Z=+2.10, P=0.0182); Ex:30/25.1 (Z=+0.77, P=0.2482) |
| **Indo-Aryan_Turner** | St:7/3.2 (Z=+1.84, P=0.0730); Ex:3/1.9 (Z=+0.66, P=0.3125) | St:4/2.0 (Z=+1.23, P=0.1724); Ex:2/1.2 (Z=+0.62, P=0.3281) | St:2/2.0 (Z=+0.00, P=0.5395); Ex:1/1.2 (Z=-0.14, P=0.6143) | St:8/3.0 (Z=+2.14, P=0.0492); Ex:3/1.8 (Z=+0.65, P=0.2561) | St:6/4.6 (Z=+0.58, P=0.3167); Ex:2/2.7 (Z=-0.38, P=0.7091) | St:10/5.8 (Z=+1.27, P=0.1360); Ex:9/3.5 (Z=+2.11, P=0.0486) | St:9/3.4 (Z=+2.08, P=0.0474); Ex:8/2.0 (Z=+2.73, P=0.0240) |
| **Munda_Santali_Campbell** | St:13/6.0 (Z=+2.51, P=0.0204); Ex:7/3.0 (Z=+1.99, P=0.0552) | St:8/4.7 (Z=+1.25, P=0.1420); Ex:4/2.4 (Z=+0.87, P=0.2399) | St:6/4.1 (Z=+0.70, P=0.2587); Ex:3/2.0 (Z=+0.50, P=0.3107) | St:16/6.2 (Z=+2.71, P=0.0190); Ex:6/3.1 (Z=+1.13, P=0.1566) | St:15/9.6 (Z=+1.49, P=0.0952); Ex:10/4.9 (Z=+1.92, P=0.0568) | St:18/12.0 (Z=+1.32, P=0.1170); Ex:11/6.2 (Z=+1.46, P=0.1042) | St:3/6.6 (Z=-0.99, P=0.8970); Ex:2/3.5 (Z=-0.55, P=0.7300) |
| **Sumerian_Halloran** | St:17/11.5 (Z=+1.45, P=0.1032); Ex:13/8.3 (Z=+1.41, P=0.1116) | St:10/6.8 (Z=+1.00, P=0.1896); Ex:6/5.0 (Z=+0.36, P=0.3795) | St:6/7.6 (Z=-0.40, P=0.6653); Ex:5/5.4 (Z=-0.13, P=0.5483) | St:18/10.7 (Z=+1.48, P=0.0908); Ex:13/7.8 (Z=+1.20, P=0.1394) | St:14/16.1 (Z=-0.43, P=0.6879); Ex:12/11.8 (Z=+0.04, P=0.4969) | St:23/19.2 (Z=+0.63, P=0.2839); Ex:15/14.1 (Z=+0.16, P=0.4327) | St:5/9.0 (Z=-0.79, P=0.7982); Ex:4/6.5 (Z=-0.56, P=0.7041) |
| **Elamite_HinzKoch** | St:0/0.1 (Z=-0.29, P=1.0000); Ex:0/0.1 (Z=-0.23, P=1.0000) | St:0/0.1 (Z=-0.22, P=1.0000); Ex:0/0.1 (Z=-0.18, P=1.0000) | St:0/0.1 (Z=-0.23, P=1.0000); Ex:0/0.1 (Z=-0.18, P=1.0000) | St:0/0.1 (Z=-0.25, P=1.0000); Ex:0/0.1 (Z=-0.21, P=1.0000) | St:0/0.2 (Z=-0.30, P=1.0000); Ex:0/0.1 (Z=-0.25, P=1.0000) | St:0/0.1 (Z=-0.25, P=1.0000); Ex:0/0.1 (Z=-0.19, P=1.0000) | St:0/0.1 (Z=-0.16, P=1.0000); Ex:0/0.1 (Z=-0.12, P=1.0000) |

## 5. Unsupervised Distributional Slot Archetype Counts (5,466 Raw Inscriptions)

- `OPENER_HEADER_SHARE`: **31** signs
- `INTERIOR_NAME_COMPOUND`: **23** signs
- `CLOSER_OFFICE_HOUSE`: **21** signs
- `NUMERAL_RATION_MEASURE`: **12** signs
- `PENULT_TITLE_MODIFIER`: **9** signs
- `COPPER_TABLET_METAL_VOTIVE`: **8** signs
- `TAG_CARGO_STORE`: **7** signs
- `POT_VESSEL_COMMODITY`: **4** signs
