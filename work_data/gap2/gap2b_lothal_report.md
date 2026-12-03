# Gap 2B Physical-Hardware Validation: Excavated Lothal Warehouse & Cross-Site Clay Sealing Reverse Impressions vs Frozen Key #8 Readings

**Date:** 2026-12-03  
**Dataset:** [`work_data/gap2/lothal_sealings_reverse.csv`](lothal_sealings_reverse.csv) (85 catalogued clay sealings; 60 inscribed objects with documented physical reverse impressions across 45 ultra-strict unique seal stamps)  
**Script:** [`work_scripts/gap2_lothal_reverse_test.py`](../../work_scripts/gap2_lothal_reverse_test.py)  
**Machine-readable results:** [`work_data/gap2/gap2b_lothal_results.json`](gap2b_lothal_results.json)  
**Zero-leakage guarantee:** All Key #8 sign values are loaded programmatically from the frozen lexicon (`work_data/key8c/explorer_data_v3.json`). Reverse impressions were never used in Key #1–#8. Sign `055` (used in Key #2B Lothal–Bahrain corridor) is excluded from all target sign sets.

---

## Headline Findings

1. **Woven-cloth / textile-imprinted clay sealings are strongly predicted out-of-sample by frozen Key #8 Textile-Bale and Maritime-Cargo readings (ultra-strict stamp-deduplicated):**
   - Across all 45 unique excavated Indus clay seal stamps with documented physical reverse impressions, **woven-cloth-backed sealings** (`n = 6`: Tell Umma `M-9811`, Mohenjo-daro `M-426` & `M-1384`, Lothal `L-146` & `L-218`, Kalibangan `K-81`) carry:
     - **`CARGO_EXPORT`** (`*tai`/`*kōṭi` cloth + `*mūṭai`/`*mūṭai-vari` bale + `*kalam`/`*pāy` ship/sail): **5/6 (83.3%)** vs **8/39 (20.5%)** on non-cloth reverse sealings — **OR = 19.38, Fisher exact P = 0.00527, 5,000-shuffle Perm P = 0.00520**.
     - **`TEXTILE_BALE`** (`*tai`/`*kōṭi` weave/cloth + `*mūṭai`/`*mūṭai-vari` bale/sack-load): **4/6 (66.7%)** vs **6/39 (15.4%)** — **OR = 11.00, Fisher P = 0.01645, Perm5k P = 0.01420** (raw object-level: **4/6 vs 6/54 = 11.1%, OR = 16.00, Fisher P = 0.00539**).
     - **`MARITIME`** (`*kalam` ship/cargo + `*pāy` sail/voyage): **3/6 (50.0%)** vs **2/39 (5.1%)** — **OR = 18.50, Fisher P = 0.01261, Perm5k P = 0.01240**.
   - **Benchmark against all 1,173 unique stone seals** in `decoded_key8_corpus.csv`: cloth-backed clay sealings (`n = 6`) are enriched on **`CARGO_EXPORT`** (**83.3% vs 29.1%, OR = 12.20, Fisher P = 0.00970**), **`BALE_SACK`** (**50.0% vs 9.0%, OR = 10.07, Fisher P = 0.01250**), **`MARITIME`** (**50.0% vs 10.4%, OR = 8.62, Fisher P = 0.01832**), and **`TEXTILE_BALE`** (**66.7% vs 20.4%, OR = 7.82, Fisher P = 0.01863**).
   - **Strict sensitivity & rival controls:** Dropping `M-1384` (leaving only the 5 unassailable text/cast-documented cloth backs: Tell Umma `M-9811`, Mohenjo-daro `M-426`, Lothal `L-146`, Lothal `L-218`, Kalibangan `K-81`) preserves significance on **`MARITIME`** (**3/5 = 60.0% vs 2/40 = 5.0%, OR = 28.50, Fisher P = 0.00655**; vs 1,173 stone seals **P = 0.00995**) and **`CARGO_EXPORT`** (**4/5 = 80.0% vs 9/40 = 22.5%, OR = 13.78, Fisher P = 0.01978**; vs 1,173 stone seals **P = 0.02789**). Inscription length is NOT a confounder (cloth mean **4.33** unique signs vs non-cloth **4.41**). Negative-control domains show zero enrichment — and **`Granary/Measure` is strongly inverted** (**1/6 = 16.7%** on cloth vs **27/39 = 69.2%** on non-cloth, **OR = 0.089**): cloth-wrapped export bales avoid granary/share terminology and switch specifically to cloth, bale, and ship-cargo signs.

2. **All physical packaging-backed clay sealings (`n = 34` unique stamps, all materials combined) carry 2.6× more `*mūṭai` Bale/Sack signs than the 1,173 unique stone seals:**
   - **`BALE_SACK`** (`590` `*mūṭai`, `595`/`605` `*mūṭai-vari`, `906` `*kaṇṭāḷam`): **7/34 (20.6%)** vs **106/1,173 (9.0%)** — **OR = 2.61, Fisher P = 0.03332, Perm5k P = 0.02819**.

3. **The #1 bulk-repeated export seal stamp in the Lothal Port Dockyard Warehouse (`SRG 3, GX 10`) reads `*kalam *pāy` ("Ship-Sail / Sea-Voyage"):**
   - Across the entire 3,301-inscription `decoded_key8_corpus.csv`, the bigram **`705-500` (`*kalam *pāy`)** occurs **12 times total**: **11/12** are Lothal dockyard warehouse clay cargo sealings (`L-124..129`, `L-190`, `L-191`, `L-193`, `L-197`, `L-206`, plus fragment `L-192`), physically pressed onto **reed mats, bamboo mats, and knotted cords** (Rao 1985:321–328; CISI 1:268, 282). Raw corpus enrichment **Fisher P = 2.20 × 10⁻²¹**; strictly deduplicated (1/19 unique Lothal sealing texts vs 1/2,051 rest of corpus) **Fisher P = 0.01828**.

4. **Jar-stoppers vs Reed-mat / Cloth bales segregate `VESSEL_JAR_BUNDLE` signs (`048`, `575`, `480`, `111`, etc.):**
   - Raw object-level: **10/12 (83.3%)** on jar-stoppers vs **3/30 (10.0%)** on reed/cloth bales (**Fisher two-sided P = 1.0 × 10⁻⁵**).
   - Ultra-strict stamp-deduplicated: **3/5 (60.0%)** (`L_S2` elephant cord-tied jar-stopper with `048` *ēḻ[br]* 7-bundle; `L-204` jar-stopper with `575` *kōṭṭai* 665 L; `M-1383` Mohenjo-daro stoneware bangle firing saggar jar sealing with `575` *kōṭṭai* 665 L) vs **3/23 (13.0%)** on reed/cloth bales (**Fisher two-sided P = 0.05043**).

5. **Multi-seal export cargo lumps confirm Rao's physical-administrative split:**
   - Multi-seal clay lumps (`n_impressions >= 2`) bear physical reed/cord matting **13/18 (72.2%)** vs **15/42 (35.7%)** on single-seal lumps (**Fisher P = 0.00993**), and carry Key #8 **`TRADE_SHARE`** signs (`*kāṇam`, `*kāl`, `*vil`, tax/levy) **13/18 (72.2%)** vs **15/42 (35.7%)** (**Fisher P = 0.00993**).

---

## Primary-Source Inventory & Concordance

All 85 clay sealing records in [`lothal_sealings_reverse.csv`](lothal_sealings_reverse.csv) were extracted directly from primary excavation publications and plates, cross-checked three ways across:
1. **Rao, S. R. 1985**, *Lothal: A Harappan Port Town (1955–62)*, Vol. II, MASI 78, Chapter XVI ("Seals and Sealings", pp. 319–333, Fig. 38B, Pls. CLXI–CLXIV, Table XI) and Chapter XXV ("Impressions on Clay Lumps", pp. 676–678, confirming rice *Oryza* sp. husks in the warehouse mud plaster).
2. **Joshi, J. P. & A. Parpola 1987**, *CISI Vol. 1: Collections in India* — Lothal sealings `L-124` to `L-220` (pp. 268–290; Basic Data concordance p. 373), Kalibangan sealings `K-80` to `K-89` (pp. 314–318; Basic Data p. 374), Mohenjo-daro `M-426` to `M-429` (pp. 105–106), Harappa `H-240` (p. 216), Hulas `Hls-1` (p. 356), Rakhigarhi `Rgr-3` (p. 360), Banawali `B-23` (p. 347).
3. **Shah, S. G. M. & A. Parpola 1991**, *CISI Vol. 2: Collections in Pakistan* — Mohenjo-daro clay sealings `M-1383` to `M-1392` (pp. 182–185), Harappa `H-693` (p. 315).
4. **Mahadevan, I. 1977**, *The Indus Script*, Appendix V (pp. 826–827, 829) — exact concordance linking `M-7201` through `M-7283` to Rao's Lothal excavation numbers (and resolving two Rao text typos: Pl. CLXII B is Exc. `1809` = `L-142` = `M-7204`, not `1831`; Pl. CLXII C 1 is Exc. `14366` = `L-207` = `M-7281`, not `1984`; Pl. CLXIII F `1895` = `1845` = `L-189` = `M-7217`).
5. **Laursen, S. & P. Steinkeller 2017**, *Babylonia, the Gulf Region, and the Indus*, p. 93 n. 18 (citing Scheil 1925:55–56 on the Tell Umma cloth-imprinted clay bulla `M-9811` / Louvre AO 26630).

### Summary of Documented Inscribed Reverse Impressions (`N = 60` raw objects; `N = 45` ultra-strict unique stamps)

| Physical Reverse Category | All-Sites Raw (`N=60`) | All-Sites Dedup (`N=45`) | Lothal Raw (`N=42`) | Lothal Dedup (`N=27`) |
|---|---:|---:|---:|---:|
| `reed_matting` (reeds, bamboo mat, + cords) | 24 | 18 | 21 | 15 |
| `flat_plain` (trial pieces, sling-ball/plain bullae) | 12 | 11 | 6 | 5 |
| `jar_stopper` (flat cord-tied jar stopper / vessel rim) | 12 | 5 | 10 | 3 |
| `cloth_textile` (plain-weave cloth / fabric imprint) | 6 | 6 | 2 | 2 |
| `cord_knot` (knotted twisted cords without mat/cloth) | 4 | 3 | 2 | 2 |
| `wood_stick_box` (stick/wooden edge impression) | 1 | 1 | 1 | 1 |
| `perforated_tag` (string-hole hanging bulla) | 1 | 1 | 0 | 0 |

*(Three additional Lothal sealings with documented reverses carry geometric stamp designs with zero Indus script signs — `L-174` [1292], `L-175` [1833], `Rao-14586` — and are preserved in the CSV as `geometric_control` and excluded from Key #8 sign tests. Twenty-two additional inscribed Lothal warehouse sealings with unpublished reverses are also catalogued for site-level benchmark tests.)*

---

## The Six Woven-Cloth / Textile-Imprinted Indus Clay Sealings (Sign-by-Sign Frozen Key #8 Readings)

| Site & ID | Primary Source & Physical Reverse Evidence | Signs (Key #8 Order) | Frozen Key #8 Reading | Hit Domains |
|---|---|---|---|---|
| **Tell Umma `M-9811`** (Louvre AO 26630) | Laursen & Steinkeller 2017:93 n.18 (Scheil 1925:55–56): *"shows the imprints of a textile, suggesting that the merchandise associated with it was some type of cloth"* | `127-705-002-004-390` | `705:*kalam`(ship/cargo) · `002:*iru`(2) · `004:*nāl`(4) · **`390:*tai`(weave/cloth)** | `CLOTH_STRICT`, `TEXTILE_BALE`, `MARITIME`, `CARGO_EXPORT` |
| **Mohenjo-daro `M-426`** (`DK 12145`) | CISI 1:105 `M-426 B`, `M-426 b (290%)`: 290% magnified reverse cast shows twisted cord over woven cloth mesh | `000-705-595` (×2) | **`705:*kalam`(ship/cargo)** · **`595:*mūṭai-vari`(bale-tax)** | `BALE_SACK`, `TEXTILE_BALE`, `MARITIME`, `CARGO_EXPORT` |
| **Lothal `L-218`** (Exc. `800`, `M-7202`) | Rao 1985:328 Pl. CLXIV C: *"textile impression suggesting use of cloth over wet clay"*; caption: *"(Impression of cloth on the back)"* | `111-590-317` | `111:*kuṭam`(jar-servant) · **`590:*mūṭai`(bale/sack-load)** · `317` | `BALE_SACK`, `TEXTILE_BALE`, `CARGO_EXPORT` |
| **Lothal `L-146`** (Exc. `13191`, `M-7279`) | Rao 1985:319,322,325 Pl. CLXI E; CISI 1:273 `L-146 B`: *"fabric of plain weave as also of reeds or hay and of cords"* | `705-033-520` | **`705:*kalam`(ship/kalam-measure)** · `033:*mū`(3) · `520:*vēḷ`(lord) | `MARITIME`, `CARGO_EXPORT` |
| **Mohenjo-daro `M-1384`** | CISI 2:183 `M-1384 A`: curved jar-rim clay sealing with fine fabric/textile weave impression along upper rim *(sensitivity-tested by dropping)* | `391-595-850-480-001-821-004-904` | **`391:*tai[rf]`(roofed-weave)** · **`595:*mūṭai-vari`(bale-tax)** · `850:*kaṉ`(copper) · `480:*tūtai`(vessel-unit) | `CLOTH_STRICT`, `BALE_SACK`, `TEXTILE_BALE`, `CARGO_EXPORT` |
| **Kalibangan `K-81`** (`KLB1 5105`) | CISI 1:314 `K-81 B`: fine plain-weave textile grid across clay back with diagonal cord edge | `000-032-717-000-100-740` | `032:*iru`(2) · `717:*aṭi`(base) · `100:*talai`(chief) · `740:*kuṭi`(house) | *(miss — 0 textile/cargo signs)* |

---

## Complete Statistical Test Matrix (Raw vs Ultra-Strict Stamp-Deduplicated)

### Test 1: Woven-Cloth Reverse vs Non-Cloth Reverse (Within Excavated Clay Sealings)

| Sample & Deduplication | Sign Family | Cloth Hits | Non-Cloth Hits | Odds Ratio | Fisher Exact P (`>`) | 5,000-Shuffle Perm P |
|---|---|---:|---:|---:|---:|---:|
| **All-Sites Strict Dedup (`N=45`)** | **`CARGO_EXPORT`** | **5/6 (83.3%)** | **8/39 (20.5%)** | **19.38** | **0.00527** | **0.00520** |
| **All-Sites Strict Dedup (`N=45`)** | **`MARITIME`** | **3/6 (50.0%)** | **2/39 (5.1%)** | **18.50** | **0.01261** | **0.01240** |
| **All-Sites Strict Dedup (`N=45`)** | **`TEXTILE_BALE`** | **4/6 (66.7%)** | **6/39 (15.4%)** | **11.00** | **0.01645** | **0.01420** |
| All-Sites Strict Dedup (`N=45`) | `CLOTH_STRICT` | 2/6 (33.3%) | 3/39 (7.7%) | 6.00 | 0.12482 | 0.12597 |
| **Packaging-Only Dedup (`N=34`)** | **`CARGO_EXPORT`** | **5/6 (83.3%)** | **6/28 (21.4%)** | **18.33** | **0.00824** | **0.00700** |
| **Packaging-Only Dedup (`N=34`)** | **`MARITIME`** | **3/6 (50.0%)** | **1/28 (3.6%)** | **27.00** | **0.01240** | **0.01280** |
| **Packaging-Only Dedup (`N=34`)** | **`TEXTILE_BALE`** | **4/6 (66.7%)** | **5/28 (17.9%)** | **9.20** | **0.03051** | **0.02799** |
| **All-Sites Raw (`N=60`)** | **`TEXTILE_BALE`** | **4/6 (66.7%)** | **6/54 (11.1%)** | **16.00** | **0.00539** | **0.00660** |
| **All-Sites Raw (`N=60`)** | **`CARGO_EXPORT`** | **5/6 (83.3%)** | **16/54 (29.6%)** | **11.88** | **0.01694** | **0.02080** |
| **Sensitivity: Drop `M-1384` (`n=5` vs 40)** | **`MARITIME`** | **3/5 (60.0%)** | **2/40 (5.0%)** | **28.50** | **0.00655** | **0.00820** |
| **Sensitivity: Drop `M-1384` (`n=5` vs 40)** | **`CARGO_EXPORT`** | **4/5 (80.0%)** | **9/40 (22.5%)** | **13.78** | **0.01978** | **0.01780** |
| Sensitivity: Drop `M-1384` (`n=5` vs 40) | `TEXTILE_BALE` | 3/5 (60.0%) | 7/40 (17.5%) | 7.07 | 0.06466 | 0.06299 |
| Lothal-only Dedup (`N=27`, `n_cloth=2`) | `CARGO_EXPORT` | 2/2 (100.0%) | 7/25 (28.0%) | inf | 0.10256 | 0.10678 |
| Lothal-only Dedup (`N=27`, `n_cloth=2`) | `CLOTH_STRICT` | 0/2 (0.0%) | 2/25 (8.0%) | 0.00 | 1.00000 | 1.00000 |

### Test 7: Negative-Control Domains & Sign-Length Check on Cloth-Backed Sealings (`N=45` Dedup)

| Control Check | Cloth (`n=6`) | Non-Cloth (`n=39`) | Odds Ratio | Fisher Exact P (`>`) |
|---|---:|---:|---:|---:|
| Unique readable signs (mean / median) | 4.33 / 3.5 | 4.41 / 4.0 | — | *(shorter on cloth)* |
| Negative control: `Star-Clan` | 0/6 (0.0%) | 10/39 (25.6%) | 0.000 | 1.00000 |
| Negative control: `Title/Rank` | 3/6 (50.0%) | 18/39 (46.2%) | 1.167 | 0.59992 |
| Negative control: `Civic/House` | 1/6 (16.7%) | 21/39 (53.8%) | 0.171 | 0.98761 |
| Negative control: `Granary/Measure` | 1/6 (16.7%) | 27/39 (69.2%) | 0.089 | 0.99848 *(inverted)* |

### Test 6: Out-of-Sample Corpus Benchmark (Unique Clay Sealings vs 1,173 Unique Stone Seals)

| Comparison | Sign Family | Sealing Hits | Stone Seal Hits | Odds Ratio | Fisher Exact P (`>`) | Perm5k P |
|---|---|---:|---:|---:|---:|---:|
| **Cloth-backed Dedup (`n=6`) vs All Stone Seals** | **`CARGO_EXPORT`** | **5/6 (83.3%)** | **341/1,173 (29.1%)** | **12.20** | **0.00970** | **0.01040** |
| **Cloth-backed Dedup (`n=6`) vs All Stone Seals** | **`BALE_SACK`** | **3/6 (50.0%)** | **106/1,173 (9.0%)** | **10.07** | **0.01250** | **0.01140** |
| **Cloth-backed Dedup (`n=6`) vs All Stone Seals** | **`MARITIME`** | **3/6 (50.0%)** | **122/1,173 (10.4%)** | **8.62** | **0.01832** | **0.01940** |
| **Cloth-backed Dedup (`n=6`) vs All Stone Seals** | **`TEXTILE_BALE`** | **4/6 (66.7%)** | **239/1,173 (20.4%)** | **7.82** | **0.01863** | **0.01980** |
| **Drop `M-1384` (`n=5`) vs All Stone Seals** | **`MARITIME`** | **3/5 (60.0%)** | **122/1,173 (10.4%)** | **12.92** | **0.00995** | **0.01020** |
| **Drop `M-1384` (`n=5`) vs All Stone Seals** | **`CARGO_EXPORT`** | **4/5 (80.0%)** | **341/1,173 (29.1%)** | **9.76** | **0.02789** | **0.02559** |
| **All Packaging Dedup (`n=34`) vs All Stone Seals** | **`BALE_SACK`** | **7/34 (20.6%)** | **106/1,173 (9.0%)** | **2.61** | **0.03332** | **0.02819** |
| **Lothal Warehouse `705-500` vs Full Corpus (raw)** | **`705-500` (`*kalam *pāy`)** | **11/40 (27.5%)** | **1/3,261 (0.03%)** | **1,236** | **2.20 × 10⁻²¹** | — |
| **Lothal Warehouse `705-500` vs Full Corpus (dedup)** | **`705-500` (`*kalam *pāy`)** | **1/19 (5.3%)** | **1/2,051 (0.05%)** | **113.9** | **0.01828** | — |
| Lothal All Sealings Dedup (`n=40`) vs Mainland Seals | `BALE_SACK` | 6/40 (15.0%) | 101/1,124 (9.0%) | 1.79 | 0.15376 | 0.15477 |
| Lothal All Sealings Dedup (`n=40`) vs Mainland Seals | `TEXTILE_BALE` | 8/40 (20.0%) | 227/1,124 (20.2%) | 0.99 | 0.57696 | 0.58548 |
| Lothal All Sealings Dedup (`n=40`) vs Lothal Seals | `BALE_SACK` | 6/40 (15.0%) | 5/57 (8.8%) | 1.84 | 0.26313 | 0.26395 |

---

## Honest Nulls & Structural Takeaways

1. **Fingernail Marks on Obverse Margins (Test 5 — Clean Null for Numeral Tally):**
   - Nine catalogued Lothal sealings carry fingernail marks (`L-161..164`, `L-166..167`, `Rao-1867`, `L-204`, and uninscribed geometric `Rao-14586`), representing only **2 unique inscribed stamps** (`L_S2` elephant jar-stopper batch and `L_U204`).
   - Across the identical `L_S2` elephant stamp (`817-002-048-740`: *"2 kāṇam-shares — Of the 7-bundle House"*, numerals 2 and 7), `L-161`, `L-162`, `L-163`, and `L-166` all show **4 parallel curved nail crescents** along the top margin, `L-164` shows **3+** on a broken edge, and `L-167` shows **2** finger-pinches on the right edge. Because identical stamp impressions show 4 parallel finger/nail impressions matching the four fingers of a hand (and uninscribed `14586` has them too), this confirms Rao's (1985:321) mechanical explanation — pressing surplus wet clay back around the jar-stopper rim after stamping — rather than an independent numeral tally.

2. **Functional Packaging vs Flat/Plain Tokens (Test 2 — Directional Only, Non-Significant):**
   - Across all sites (dedup `N = 45`), packaging-backed sealings carry higher `TEXTILE_BALE` (**9/34 = 26.5% vs 1/11 = 9.1%, OR = 3.60, Fisher P = 0.222**) and `CARGO_EXPORT` (**11/34 = 32.4% vs 2/11 = 18.2%, OR = 2.15, P = 0.311**), but do not reach significance because flat/plain Lothal sealings include `L-141` (`590` bale) and `L-144` (`705` ship/kalam-measure) — the same commercial seals were impressed both onto cargo packages and onto flat/plain clay tags or trial pieces.

3. **Lothal-Only Cloth Subsample (`n = 2`) & Overall Lothal Deduplicated Rate vs Mainland Stone Seals:**
   - Within Lothal alone, only 2 sealings (`L-146` and `L-218`) preserve documented cloth impressions (`CARGO_EXPORT` = **2/2 = 100% vs 7/25 = 28.0%, P = 0.103**; `CLOTH_STRICT` = **0/2 vs 2/25, P = 1.00** because the two Lothal cloth backs carry `590` bale and `705` ship-cargo, while Lothal's `390`/`405` cloth signs appear on reed-matted `L-196` and `L-210`).
   - Overall, when all 40 unique Lothal sealing stamps are pooled without stratifying by physical reverse material, their sign frequencies mirror regular stone seals (`TEXTILE_BALE` 20.0% vs 20.2%). That contrast sharpens the result: **it is the specific physical packaging material (woven cloth bales vs jar-stoppers vs reed mats) and bulk port-warehouse stamp repetition (`705-500` × 12) that tracks frozen Key #8 semantics**, not a generic site-level shift.

---

## Companion Check Shared with Agent 2A (Rao 1985 Vol. II)

- **Lothal Stone Weights** (Rao 1985 Vol. II, Ch. XX.4, pp. 560–565, Tables XVI–XX): 27 cubical/spheroid weights weighed to 0.0001 g (+ 22 conical & 12 heavier weights) — **0 inscribed with Indus signs**.
- **Lothal Copper & Bronze Tools** (Ch. XIX.4, pp. 529–533): flat axes, spearheads, daggers, arrowheads, razors, chisels — **0 inscribed with Indus signs**.
- **Lothal Pottery Graffiti** (Ch. XVII.9, pp. 458–460, Fig. 97, Pls. CXCI–CXCIV = CISI `L-221` to `L-290`): 75 fragmentary potsherds (45 with Indus/linear signs), no intact measured vessel capacities.
- **Cross-site note:** CISI Vol. 1 p. 319 (`K-90`, Kalibangan) documents an intact globular jar with rim (`K-90 A 1`) and shoulder (`K-90 A 2`) inscriptions; CISI Vol. 2 p. 315 (`H-690`, `H-691`, Harappa) shows intact pointed-base goblets with shoulder seal impressions.
