# Reviewer Audit Guide: One-Page Verification Map

This guide lets an independent reviewer verify **every central claim, statistical control, and physical-hardware benchmark** in [`paper/manuscript.pdf`](paper/manuscript.pdf) without wading through historical logs or memorizing catalogue sign numbers (every sign below shows its actual Indus glyph). All legacy exploratory runs live separately in [`archive/`](archive/README.md).

---

## 1. Three-Command Verification (Offline, ~2 Minutes)

```bash
python3 -m pip install -r requirements.txt
make check        # AST-checks all active Python scripts + Node syntax-checks docs/*.js
make verify       # Runs verify_key8_e2e.py Tiers 1–3 (60/60 contract, numerical & cross-doc checks)
sha256sum -c work_data/knives/prereg_manifest_sha256.txt   # Verifies 6/6 frozen prospective pre-reg digests
```

To rerun the full live 5,000-shuffle 7-language pooled + 6-wave benchmark from raw dictionaries (~30–60s):
```bash
python3 work_scripts/reproduce_all_keys.py --verify-deliverables
```

---

## 2. Claim → Script → Exact Artifact & JSON Key Map

| Paper Claim | Canonical Value | Producing Script | Exact Artifact & Key |
|---|---|---|---|
| **Tiered Locked Lexicon & Corpus Coverage** | **89 Tier-1 Ironclad** (`76.14%` comb / `81.95%` unseen; **87/89 = 97.8%** multi-branch Proto-Dravidian, 0/89 palatalization) + **101 Tier-2 Strong** (`90.59%` / `94.23%`) + **82 Tier-3 Tail** (`+2.70%`) = **272** signs (**266** strict); **93.29%** combined (`3,301/4,163` faces) & **96.44%** unseen (`504/563` faces) | `work_scripts/key8a_wave6_95pct.py`<br/>`work_scripts/gap3_internal_phonetics.py`<br/>`work_scripts/knife1_krishnamurti_phonology.py` | `work_data/gap3/gap3a_tiered_lexicon_272.csv`<br/>`work_data/knives/knife1_tier1_89_audit.csv`<br/>`work_data/key8c/master_audit_table_v3.json` → `headline_metrics` |
| **6-Wave Disjoint Race & Strict Krishnamurti Phonology** | PhonSt **72/115** (Fisher **2.13×10⁻¹⁰**), PhonEx **45/115** (Fisher **2.74×10⁻⁸**); **zero-folding Krishnamurti identity** (`V≠V̄`, `l≠ḷ≠ḻ`, `r≠ṟ`, `n≠ṇ≠ṉ`, `t≠ṭ≠ṟ`, `k≠c`, `p≠v`): **31/115** Orig (**Fisher B7=9.60×10⁻⁵**, 6/6 jackknife) & **41/115** Blind SVG (**Fisher B7=0.00010**); de-palatalized `*k-` rises to **Z=+4.05/+4.01** vs late Tamil **+1.57** (`P=0.069`); 0/6 rivals pass | `work_scripts/reproduce_all_keys.py`<br/>`work_scripts/knife1_krishnamurti_phonology.py` | `work_data/key8c/combined_6wave_meta_stats.json`<br/>`work_data/knives/knife1_results.json` |
| **Blinded Raw-SVG, Anti-Leakage & Human Blind Kit** | Blinded SVGs (`G001–G115`): **79/115** PhonSt / **54/115** PhonEx (**Fisher 3.85×10⁻⁸**, 0/6 rivals); **Drop-24-Famous** (`K=91`): `Z=+4.75/+4.73` (**B7=0.0014**); **Drop-Waves-1+2** (`K=79` obscure, med freq 18): `Z=+4.17/+3.98` (**P=0.0002**); **115/115** LOO pass B7; **Drop-Top-10-Leverage** `Z=+3.53/+3.23`; **63 verified-only** & **1-word primary noun** pass B7; offline human blind kit verified (`0/24` term leaks) | `work_scripts/gap1_blind_showdown.py`<br/>`work_scripts/knife2_famous_ablation.py`<br/>`work_scripts/knife2_score_human_labels.py` | `work_data/gap1/gap1_blind_showdown_results.json`<br/>`work_data/knives/knife2_results.json`<br/>`work_data/knives/human_blind_kit/blind_labeler.html` |
| **Anti-Gloss-Elasticity & Morphosyntax** | Within-slot shuffle preserving 100% of frequencies & syntax collapses all benchmarks **−84.0% to −111.2%** (**P=0.001**); cross-sign unrelated homophone convergence **3/10** exact Sangam compound (**P=0.0002**); 5-language WALS Dravidian #1 on unseen (**0.821, P=0.0002**) | `work_scripts/gap3_internal_phonetics.py` | `work_data/gap3/gap3a_phonetics_results.json` |
| **Physical Hardware Metrology (Blades & Jars)** | **Copper/bronze blades (`n=9`):** mass **`r=+0.986, P=0.0004`**, tens-arch **100%** copper-exclusive (**P=1.25×10⁻¹⁵**), OLS `25.33` vs `27.30 g/u`, Hansi axes `1,363.75 g` (`99.91%` of `na₄ Tilmun{ki}` mina), Yule control null (`P=0.111`); **OOS storage jars (`n=6`):** **`r=+0.987, 9.61 L/cup, P=0.0078`**, `M-2060` `−0.65%` | `work_scripts/build_gap2a_datasets.py`<br/>`work_scripts/gap2_hardware_metrology.py` | `work_data/gap2/inscribed_copper_blades_weights.csv`<br/>`work_data/gap2/inscribed_vessels_volumes.csv`<br/>`work_data/gap2/gap2a_hardware_results.json` |
| **Clay-Sealing Reverses & Overseas Cloth Bridge** | **Dedup `N=45` stamps:** cloth backs predicted by `CARGO_EXPORT` **5/6 vs 8/39 (OR=19.38, P=0.00527)**, `Granary` inverted (`16.7% vs 69.2%`); Lothal `*kalam *pāy` `11/12` (dedup `P=0.0183`); **Abroad `*tai`** **7/10 vs 11% (OR=18.96, P=1.74×10⁻⁵)**, Tell Umma `4/4` Tier-1; **Gulf `*āḷ`** **OR=62.29, P=7.57×10⁻¹⁹** | `work_scripts/build_lothal_reverse_catalogue.py`<br/>`work_scripts/gap2_lothal_reverse_test.py`<br/>`work_scripts/gap3_cuneiform_bridge.py` | `work_data/gap2/lothal_sealings_reverse.csv`<br/>`work_data/gap2/gap2b_lothal_results.json`<br/>`work_data/gap3/gap3b_cuneiform_results.json` |
| **Photo-Verified Gold-83 Anthology & Prospective Vault** | **83 complete inscriptions** (11 sites): **70/83 (84.3%)** 100% Tier-1, **468/488 (95.9%)** Tier-1 tokens, **68/83 (81.9%)** directly plate-verified on CISI 1–2 / Mackay 1938 (10 catches incl. `M-501`, `H-372 A(2)`); minimal pairs `M-595`/`M-231` (**11.8×**) & `C-2`/`H-75` (**6.3×**); **Prospective Pre-Registration Vault** (`SHA-256 65200e6c…30f807`) locking `P1–P8` for Fuls (2023) / CISI 3.2–3.3 | `work_scripts/knife4_freeze_prereg.py`<br/>`work_scripts/knife4_prospective_eval.py` | `work_data/knives/knife3_gold_anthology.csv`<br/>`work_data/knives/prereg_frozen_key_v1.json`<br/>`work_data/knives/prereg_manifest_sha256.txt` |
| **Sangam, Seal Area, Multi-Face & Dholavira** | **50** pure-Dravidian Sangam compounds (**32** non-numeral, P=0.00020, 0 Prakrit); Elite vs. Subordinate **778.4 vs. 531.2 mm²** (P=0.00020); **16/29** non-circular Wave-5/6 locks; **423/592 (71.45%)** intact multi-face 100%-decoded (**82.34%** `WHO \|\| MEAS`, P=0.00020); **Dholavira** **8/10** strict (**9/10** w/ <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle"/>, 10/10 glossed w/ <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/>) | `work_scripts/key8b_sangam_227plus.py`<br/>`work_scripts/key8b_blind_arch_and_multiface.py`<br/>`work_scripts/key8a_dholavira_and_824.py` | `work_data/key8b/test8b1_sangam_227plus.json`<br/>`work_data/key8b/test8b2_wave56_archaeology.json`<br/>`work_data/key8b/test8b3_multiface_key8.json`<br/>`work_data/key8a/dholavira_signboard_audit_v2.json` |
| **Copper Tablets, W-Stand & Negative Controls** | Picture-face exclusivity **P=1.02×10⁻³⁰**; Stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> **P=0.0040**; Plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> **P=0.0120**; Weaving <img src="docs/assets/glyphs/405.svg" width="20" height="20" align="absmiddle"/> on W-stand unicorns **22/329 vs 0/496** (**P=1.06×10⁻⁹**); **95** logged honest nulls | `work_scripts/key8d_external_bridges.py`<br/>`work_scripts/reproduce_all_keys.py` | `work_data/key8d/key8d_summary.json`<br/>`work_data/key8c/honest_null_registry_v3.csv` |

---

## 3. Methodological Controls, Zero-Circularity Boundaries & Prospective Pre-Registration

1. **Rival Clustering Parity (`typo_00_lexicons.py`, `reproduce_all_keys.py`):** Uniform **form + meaning derivational clustering** guarantees strictly `> 0` post-exclusion eligible cross-cluster homophone pairs across all 14 lexicons (Akkadian 22/32, Burushaski 123/226, Santali 1,444/3,111, Sumerian 2,487/3,295, Elamite 76/110, OIA 403/747, Munda 36/134), and **0/6 rival families pass Bonf-7**.
2. **Strict Historical Phonology (`knife1_krishnamurti_phonology.py`):** Zero consonant folding (`l≠ḷ≠ḻ`, `r≠ṟ`, `n≠ṇ≠ṉ`, `t≠ṭ≠ṟ`, `k≠c`, `p≠v`, `H/ḵ≠k`) AND zero vowel-length folding (`V≠V̄`) still clears Bonferroni-7 on Original 115 (`31/115, Fisher B7=9.60×10⁻⁵`) and Blinded SVG (`41/115, Fisher B7=0.00010`); de-palatalizing late Tamil `*k->c-` strengthens `Z` (`+4.05/+4.01`) while late Tamil drops to `+1.57` (`P=0.069`). Only 2/89 Tier-1 roots (`575 *kōṭṭai`, `850 *kaṉ`, `0.74%` tokens) are SDr I-only, and requiring *both* halves of every rebus pair to survive in CDr/NDr hits its power floor (`240` eligible pairs, `P=0.152–0.276`).
3. **Zero-Circularity Split-Sign & Copper Boundaries (`key8b_blind_arch_and_multiface.py`, `key8d_external_bridges.py`):** Artifact-class checks on split sign <img src="docs/assets/glyphs/824.svg" width="20" height="20" align="absmiddle"/> (`824a/b`) are excluded from blind archaeology (**16/29** strictly non-circular Wave-5/6 confirmations), and tusk/ivory sign <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (`*mar-Vppu`, `11/11` Lipi elephants) is classified strictly as a discovery-stage bilingual separate from independent copper validation (`P = 1.02×10⁻³⁰`, stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> `P = 0.0040`, plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> `P = 0.0120`, out-of-copper <img src="docs/assets/glyphs/176.svg" width="20" height="20" align="absmiddle"/>↔<img src="docs/assets/glyphs/384.svg" width="20" height="20" align="absmiddle"/> `P = 0.0070`).
4. **Etymological Purity, Assyriology & Wholly-Intact Multi-Face Filtering:** Naturalized IA loan DEDR 201 (`*aracu`) is excluded from pure-Dravidian Sangam targets (**50** Lipi / **52** combined, **32** non-numeral, `P = 0.00020`); multi-face accounting requires every known face intact (**423/592 = 71.45%**); cuneiform `na₄ Tilmun{ki}` (`UET 5 796`) is distinguished from gemstone `na₄ šuba me-luh-ha` (`UET 5 549`) and `e₂-duru₅ me-luh-ha` from `Gu₂-ab-ba{ki}` (`MVN 7 420`).
5. **Cryptographically Hash-Frozen Prospective Pre-Registration & Human Blind Kit:** Before ingesting post-1977 corpora (Fuls 2023 ICIT, CISI 3.2/3.3, Laursen 2026 Bahrain tokens), the complete frozen key (`work_data/knives/prereg_frozen_key_v1.json`, **SHA-256 `65200e6c9a2d61a32b69ddd33b06a944c3ef5f3b23b560abe5d15b15c730f807`**), `15,206`-ID / `6,254`-sequence pre-1977 quarantine, and 8 pass/fail thresholds (`P1–P8`) are locked in `work_data/knives/prereg_manifest_sha256.txt` for turnkey scoring via `work_scripts/knife4_prospective_eval.py`. Independent human blind iconography replication runs offline via `work_data/knives/human_blind_kit/blind_labeler.html` and scores via `work_scripts/knife2_score_human_labels.py`.

---

## 4. Rebuilding the Visual Assets, Figures, or PDF

```bash
make figures   # Rebuilds paper/figures/fig1..5.{png,pdf,svg}
make site      # Rebuilds map_page/index.html + docs/{glyphs.js,data.js,assets/glyphs/*.svg,assets/photos/*.jpg,explorer.html,manuscript.pdf}
make pdf       # Compiles paper/manuscript.pdf via XeLaTeX + BibTeX
```

