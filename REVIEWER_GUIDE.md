# Reviewer Audit Guide: One-Page Verification Map

This guide lets an independent reviewer verify **every central claim, statistical control, and physical-hardware benchmark** in [`paper/manuscript.pdf`](paper/manuscript.pdf) without wading through historical logs or memorizing catalogue sign numbers (every sign below shows its actual Indus glyph). All legacy exploratory runs live separately in [`archive/`](archive/README.md).

---

## 1. Three-Command Verification (Offline, ~2 Minutes)

```bash
python3 -m pip install -r requirements.txt
make check        # AST-checks all active Python scripts + Node syntax-checks docs/*.js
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
| **Tiered Locked Lexicon & Corpus Coverage** | **89 Tier-1 Ironclad** (`76.14%` comb / `81.95%` unseen) + **101 Tier-2 Strong** (`90.59%` / `94.23%` unseen) + **82 Tier-3 Tail** (`+2.70%`) = **272** signs (**266** strict); **93.29%** combined (`3,301/4,163` faces) & **96.44%** unseen (`504/563` faces) | `work_scripts/key8a_wave6_95pct.py`<br/>`work_scripts/gap3_internal_phonetics.py` | `work_data/gap3/gap3a_tiered_lexicon_272.csv`<br/>`work_data/key8c/master_audit_table_v3.json` → `headline_metrics` |
| **6-Wave Disjoint 7-Language Race (115 Signs)** | PhonSt **72/115** (z=+6.08, Fisher **2.13×10⁻¹⁰**, Bonf-7 **1.49×10⁻⁹**); PhonEx **45/115** (z=+5.53, Fisher **2.74×10⁻⁸**, Bonf-7 **1.92×10⁻⁷**); strict VL **PhonEx_VL 31/115** (**1.62×10⁻⁵**); 0/6 rivals pass Bonf-7 | `work_scripts/reproduce_all_keys.py`<br/>`work_scripts/typo_00_lexicons.py` | `work_data/key8c/combined_6wave_meta_stats.json` → `meta_7family`, `vowel_length_preserved_sensitivity` |
| **Blinded Raw-SVG & Single-Word Ablations** | Blinded SVGs (`G001–G115`): PhonSt **79/115**, PhonEx **54/115** (**P=0.0002**, Bonf-7 **0.0014**, Fisher **3.85×10⁻⁸**, 0/6 rivals); **63 externally verified only** (**Bonf-7=0.0014**); **1-word primary noun** (**Z=+7.22 / +7.78** orig; **Bonf-7=0.0126** blind SVG) | `work_scripts/gap1a_build_external_iconography.py`<br/>`work_scripts/gap1_blind_showdown.py` | `work_data/gap1/external_iconography_115.csv`<br/>`work_data/gap1/gap1_blind_showdown_results.json` |
| **Anti-Gloss-Elasticity & Morphosyntax** | Within-slot shuffle preserving 100% of frequencies & syntax collapses all benchmarks **−84.0% to −111.2%** (**P=0.001**); cross-sign unrelated homophone convergence **3/10** exact Sangam compound (**P=0.0002**); 5-language WALS Dravidian #1 on unseen (**0.821, P=0.0002**) | `work_scripts/gap3_internal_phonetics.py` | `work_data/gap3/gap3a_phonetics_results.json` |
| **Physical Hardware Metrology (Blades & Jars)** | **Copper/bronze blades (`n=9`):** mass **`r=+0.986, P=0.0004`**, tens-arch **100%** copper-exclusive (**P=1.25×10⁻¹⁵**), OLS `25.33` vs `27.30 g/u`, Hansi axes `1,363.75 g` (`99.91%` of `na₄ Tilmun{ki}` mina), Yule control null (`P=0.111`); **OOS storage jars (`n=6`):** **`r=+0.987, 9.61 L/cup, P=0.0078`**, `M-2060` `−0.65%` | `work_scripts/build_gap2a_datasets.py`<br/>`work_scripts/gap2_hardware_metrology.py` | `work_data/gap2/inscribed_copper_blades_weights.csv`<br/>`work_data/gap2/inscribed_vessels_volumes.csv`<br/>`work_data/gap2/gap2a_hardware_results.json` |
| **Clay-Sealing Reverses & Overseas Cloth Bridge** | **Dedup `N=45` stamps:** cloth backs predicted by `CARGO_EXPORT` **5/6 vs 8/39 (OR=19.38, P=0.00527)**, `Granary` inverted (`16.7% vs 69.2%`); Lothal `*kalam *pāy` `11/12` (dedup `P=0.0183`); **Abroad `*tai`** **7/10 vs 11% (OR=18.96, P=1.74×10⁻⁵)**, Tell Umma `4/4` Tier-1; **Gulf `*āḷ`** **OR=62.29, P=7.57×10⁻¹⁹** | `work_scripts/build_lothal_reverse_catalogue.py`<br/>`work_scripts/gap2_lothal_reverse_test.py`<br/>`work_scripts/gap3_cuneiform_bridge.py` | `work_data/gap2/lothal_sealings_reverse.csv`<br/>`work_data/gap2/gap2b_lothal_results.json`<br/>`work_data/gap3/gap3b_cuneiform_results.json` |
| **Sangam / Old Tamil Compound Bridge** | **50** pure-Dravidian Lipi compounds (**52** combined; **32** non-numeral; **14** novel Wave-5/6; P=0.00020); 0 Prakrit loans; OIA & Ur III rivals null | `work_scripts/key8b_sangam_227plus.py` | `work_data/key8b/test8b1_sangam_227plus.json` → `headline_attested_compounds`, `tier3_non_numeral_lexical_only` |
| **Seal Area, Multi-Face & Dholavira Monument** | Elite vs. Subordinate **778.4 vs. 531.2 mm²** (P=0.00020); **16/29** non-circular Wave-5/6 locks; **423/592 (71.45%)** intact multi-face 100%-decoded (**82.34%** `WHO \|\| MEAS`, P=0.00020); **Dholavira** **8/10** strict (**9/10** w/ <img src="docs/assets/glyphs/645.svg" width="20" height="20" align="absmiddle"/>, 10/10 glossed w/ <img src="docs/assets/glyphs/611.svg" width="20" height="20" align="absmiddle"/>) | `work_scripts/key8b_blind_arch_and_multiface.py`<br/>`work_scripts/key8a_dholavira_and_824.py` | `work_data/key8b/test8b2_wave56_archaeology.json`<br/>`work_data/key8b/test8b3_multiface_key8.json`<br/>`work_data/key8a/dholavira_signboard_audit_v2.json` |
| **Copper Tablets, W-Stand & Negative Controls** | Picture-face exclusivity **P=1.02×10⁻³⁰**; Stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> **P=0.0040**; Plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> **P=0.0120**; Weaving <img src="docs/assets/glyphs/405.svg" width="20" height="20" align="absmiddle"/> on W-stand unicorns **22/329 vs 0/496** (**P=1.06×10⁻⁹**); **95** logged honest nulls | `work_scripts/key8d_external_bridges.py`<br/>`work_scripts/reproduce_all_keys.py` | `work_data/key8d/key8d_summary.json`<br/>`work_data/key8c/honest_null_registry_v3.csv` |

---

## 3. Methodological Controls & Zero-Circularity Boundaries

1. **Rival Clustering Parity (`typo_00_lexicons.py`, `reproduce_all_keys.py`):** Uniform **form + meaning derivational clustering** guarantees strictly `> 0` post-exclusion eligible cross-cluster homophone pairs across all 14 lexicons (Akkadian 22/32, Burushaski 123/226, Santali 1,444/3,111, Sumerian 2,487/3,295, Elamite 76/110, OIA 403/747, Munda 36/134), and **0/6 rival families pass Bonf-7**.
2. **Strict Vowel-Length Control (`reproduce_all_keys.py`):** Primary consonant-place exact (`PhonEx`: 45/115, Fisher `P = 2.74×10⁻⁸`) is paired with strict vowel-length-preserving modes (`PhonEx_VL`: 31/115, Fisher `P = 1.62×10⁻⁵`, pooled Bonf-7 `P = 0.00420`; `PhonSt_VL`: 58/115, Fisher `P = 1.02×10⁻⁹`). All 6/6 jackknife wave-drops pass Bonf-7.
3. **Zero-Circularity Split-Sign & Copper Boundaries (`key8b_blind_arch_and_multiface.py`, `key8d_external_bridges.py`):** Artifact-class checks on split sign <img src="docs/assets/glyphs/824.svg" width="20" height="20" align="absmiddle"/> (`824a/b`) are excluded from blind archaeology (**16/29** strictly non-circular Wave-5/6 confirmations), and tusk/ivory sign <img src="docs/assets/glyphs/923.svg" width="20" height="20" align="absmiddle"/> (`11/11` Lipi elephants) is classified strictly as a discovery-stage bilingual separate from independent copper validation (`P = 1.02×10⁻³⁰`, stag <img src="docs/assets/glyphs/341.svg" width="20" height="20" align="absmiddle"/> `P = 0.0040`, plant-vessel <img src="docs/assets/glyphs/407.svg" width="20" height="20" align="absmiddle"/> `P = 0.0120`, out-of-copper <img src="docs/assets/glyphs/176.svg" width="20" height="20" align="absmiddle"/>↔<img src="docs/assets/glyphs/384.svg" width="20" height="20" align="absmiddle"/> `P = 0.0070`).
4. **Etymological Purity & Wholly-Intact Multi-Face Filtering (`key8b_sangam_227plus.py`):** Naturalized IA loan DEDR 201 (`*aracu`) is excluded from pure-Dravidian Sangam targets (**50** Lipi / **52** combined, **32** non-numeral, all `P = 0.00020`), and multi-face accounting strictly requires every known face intact (**423/592 = 71.45%**).
5. **Primary-Text Assyriological Precision (`gap3_cuneiform_bridge.py`):** The 13.65 g Harappan weight norm corresponds to cuneiform `na₄ Tilmun{ki}` (`UET 5 796`), distinct from gemstone `na₄ šuba me-luh-ha` (`UET 5 549`), and `e₂-duru₅ me-luh-ha` is distinct from `Gu₂-ab-ba{ki}` (`MVN 7 420`).

---

## 4. Rebuilding the Visual Assets, Figures, or PDF

```bash
make figures   # Rebuilds paper/figures/fig1..5.{png,pdf,svg}
make site      # Rebuilds map_page/index.html + docs/{glyphs.js,data.js,assets/glyphs/*.svg,assets/photos/*.jpg,explorer.html,manuscript.pdf}
make pdf       # Compiles paper/manuscript.pdf via XeLaTeX + BibTeX
```

