# Reviewer Audit Guide — One-Page Verification Map

This guide lets an independent reviewer verify **every central claim, statistical control, and audit remediation** in [`paper/manuscript.pdf`](paper/manuscript.pdf) without wading through historical logs or memorizing catalogue sign numbers (every sign below shows its actual Indus glyph). All legacy attempts and dead ends live separately in [`archive/`](archive/README.md).

---

## 1. Three-Command Verification (Offline, ~2 Minutes)

```bash
python3 -m pip install -r requirements.txt
make check        # AST-checks all 36 live Python scripts + Node syntax-checks docs/*.js
make verify       # Runs verify_key8_e2e.py Tiers 1–3 (60/60 contract, numerical & cross-doc checks)
```

To rerun the full live 5,000-shuffle 7-language pooled + 6-wave benchmark from raw dictionaries (~30–60s):
```bash
python3 work_scripts/reproduce_all_keys.py --verify-deliverables
```

---

## 2. Claim → Script → Exact Artifact & JSON Key Map

| Paper Claim | Canonical Value | Producing Script | Exact Artifact & Key |
|---|---|---|---|
| **Locked Lexicon & Corpus Coverage** | 272 signs (266 strict); 93.29% combined (14,183/15,203); 92.82% Lipi; **96.44% unseen**; 3,301/4,163 (79.29%) intact faces & 504/563 (89.52%) unseen faces 100%-decoded | `work_scripts/key8a_wave6_95pct.py`<br/>`work_scripts/key8c_master_audit.py` | `work_data/key8c/master_audit_table_v3.json` → `headline_metrics`, `invariant3_unseen_holdout_parity` |
| **6-Wave Disjoint 7-Language Race (115 Signs)** | PhonSt **72/115** (z=+6.08, pooled P=0.00020, Fisher **2.13×10⁻¹⁰**, Bonf-7 **1.49×10⁻⁹**); PhonEx **45/115** (z=+5.53, pooled P=0.00020, Fisher **2.74×10⁻⁸**, Bonf-7 **1.92×10⁻⁷**); 0/6 rivals pass Bonf-7 | `work_scripts/reproduce_all_keys.py`<br/>`work_scripts/typo_00_lexicons.py` | `work_data/key8c/combined_6wave_meta_stats.json` → `pooled_115_mega_shuffle`, `meta_7family`, `lexicon_eligible_homophone_pairs`, `daughter_lexicon_sensitivity` |
| **Strict Vowel-Length Sensitivity** | **PhonEx_VL 31/115** (pooled P=0.00060, Fisher **1.86×10⁻⁵**, Bonf-7 **1.30×10⁻⁴**); **PhonSt_VL 58/115** (Fisher **4.84×10⁻⁹**); 6/6 jackknife drops pass Bonf-7 (max P=0.0195) | `work_scripts/reproduce_all_keys.py` | `work_data/key8c/combined_6wave_meta_stats.json` → `vowel_length_preserved_sensitivity` |
| **Sangam / Old Tamil Compound Bridge** | **50** pure-Dravidian Lipi compounds (**52** combined; **32** non-numeral; **14** novel Wave-5/6; P=0.00020); 0 Prakrit loans; OIA & Ur III rivals null | `work_scripts/key8b_sangam_227plus.py` | `work_data/key8b/test8b1_sangam_227plus.json` → `headline_attested_compounds`, `tier2_expanded_attested_w56`, `tier3_non_numeral_lexical_only` |
| **Seal Area & Non-Circular Blind Archaeology** | Elite vs. Subordinate **778.4 vs. 531.2 mm²** (len+site P=0.00020); **16/29** non-circular Wave-5/6 predictions; **24/24** 600-year flat stratigraphy | `work_scripts/key8b_blind_arch_and_multiface.py` | `work_data/key8b/test8b2_wave56_archaeology.json` → `object_site_rows`, `elite_vs_sub_272` |
| **Multi-Face Double-Entry Tablets** | **423/592 (71.45%)** intact multi-face objects 100%-decoded; **82.34% (303/368, P=0.00020)** WHO/OFFICE vs. MEASURE/RATION complementarity | `work_scripts/key8b_blind_arch_and_multiface.py` | `work_data/key8b/test8b3_multiface_key8.json` → `intact_multiface_summary`, `who_meas_comp_2face` |
| **Dholavira North Gate Signboard** | **8/10** strict phonetic locked (**9/10** w/ corpus <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle"/> `*kaṭam`, 10/10 glossed w/ portal <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/>; Lothal `L-116` <img src="docs/assets/glyphs/820.svg" width="20" height="20" align="absmiddle"/><img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/> OR=23.24, P=0.0013) | `work_scripts/key8a_dholavira_and_824.py` | `work_data/key8a/dholavira_signboard_audit_v2.json` |
| **Copper Tablets & W-Stand Unicorn Seals** | Picture-face exclusivity **P=1.02×10⁻³⁰**; Stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> **P=0.0040**; Plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> **P=0.0120**; out-of-copper <img src="docs/assets/glyphs/176.svg" width="20" height="20" align="absmiddle"/>↔<img src="docs/assets/glyphs/384.svg" width="20" height="20" align="absmiddle"/> swap **P=0.0070**; Weaving sign <img src="docs/assets/glyphs/405.svg" width="20" height="20" align="absmiddle"/> on W-stand unicorns **22/329 vs 0/496** (**P=1.06×10⁻⁹**) | `work_scripts/key8d_external_bridges.py` | `work_data/key8d/key8d_summary.json` |
| **95 Negative Controls & Honest Nulls** | All 95 falsified hypotheses, rival failures, and failed candidates logged | `work_scripts/reproduce_all_keys.py` | `work_data/key8c/honest_null_registry_v3.csv` |

---

## 3. Summary of External-Audit Remediations (Verified Dec 2026)

An independent line-by-line code audit flagged 5 specific methodological/reporting defects on commit `f8a96948`. All 5 were fixed in code, rerun end-to-end, and verified across all 60 E2E checks:

1. **Rival Clustering Parity (`typo_00_lexicons.py`, `reproduce_all_keys.py`):** Replaced sound-shape-only cluster IDs (which had collapsed Akkadian, Burushaski, and Santali exact pairs to `0`) with uniform **form + meaning derivational clustering** across all 14 lexicons. Every rival now has strictly >0 post-exclusion eligible cross-cluster pairs (Akkadian 22/32, Burushaski 123/226, Santali 1,444/3,111, Sumerian 2,487/3,295, Elamite 76/110, OIA 403/747, Munda 36/134) — and **0/6 rival families pass Bonf-7**.
2. **Explicit Vowel-Length Control (`reproduce_all_keys.py`):** Distinguished primary consonant-frame exact (`PhonEx`: 45/115, Fisher `P = 2.74×10⁻⁸`) from newly added strict vowel-length-preserving modes (`PhonEx_VL`: 31/115, pooled `P = 0.00060`, Fisher `P = 1.86×10⁻⁵`, Bonf-7 `P = 1.30×10⁻⁴`; `PhonSt_VL`: 58/115, Fisher `P = 4.84×10⁻⁹`). All 6/6 jackknife wave-drops still pass Bonf-7.
3. **Removal of Tautological Split-Sign Archaeology Checks (`key8b_blind_arch_and_multiface.py`):** Removed the 3 artifact-class tests that recycled the <img src="docs/assets/glyphs/824.svg" width="20" height="20" align="absmiddle"/> (`824a/b`) split rule, updating blind Wave-5/6 archaeology from 19/32 to **16/29** strictly non-circular confirmations (retaining photographic/positional evidence separately).
4. **De-Recycling of Tusk/Ivory Sign <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (`923 *maruppu`) (`key8d_external_bridges.py`):** Reclassified <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (11/11 Lipi elephants) explicitly as a Key #3A discovery bilingual rather than independent validation, disclosing that all 6 positive M77 elephants are partnered concordant records and the sole unpartnered M77 elephant (`3349`) is damaged (`P = 1.0`). Independent copper validation rests cleanly on picture-face exclusivity (`P = 1.02×10⁻³⁰`), stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> (`P = 0.0040`), plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> (`P = 0.0120`), and <img src="docs/assets/glyphs/176.svg" width="20" height="20" align="absmiddle"/>↔<img src="docs/assets/glyphs/384.svg" width="20" height="20" align="absmiddle"/> swap (`P = 0.0070`).
5. **DEDR 201 Purity Correction (`key8b_sangam_227plus.py`):** Reclassified DEDR 201 (`*aracu`, naturalized Sanskrit borrowing) out of `pure_dravidian`, updating Sangam counts from 52 → **50** Lipi (**52** combined), non-numeral 34 → **32**, and novel Wave-5/6 16 → **14** — all remaining at `P = 0.00020`.

---

## 4. Rebuilding the Visual Assets, Figures, or PDF

```bash
make figures   # Rebuilds paper/figures/fig1..5.{png,pdf,svg}
make site      # Rebuilds map_page/index.html + docs/{glyphs.js,data.js,assets/glyphs/*.svg,assets/photos/*.jpg,explorer.html,manuscript.pdf}
make pdf       # Compiles paper/manuscript.pdf via XeLaTeX + BibTeX
```
