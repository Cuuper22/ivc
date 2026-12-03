# Knife 4 — Cryptographically Hash-Frozen Prospective Pre-Registration Protocol (v1.0.0)

**Freeze Date (UTC):** `2026-12-03`
**Model Frozen:** Key #8 Proto-Dravidian Indus Script Decipherment (`272` locked signs: `89` Tier-1 Ironclad, `101` Tier-2 Strong, `82` Tier-3 Provisional)
**Deterministic RNG Seed:** `20261203` | **Permutations:** `5,000`
**Prospective Target Corpora (NEVER seen prior to freeze):**
1. Andreas Fuls (2022/2023), *Corpus of Indus Inscriptions* (ICIT — 5,509 inscriptions including ~1,500+ strictly post-1977 excavations: HARP Harappa, Dholavira, Rakhigarhi, Farmana, Bagasra, Shikarpur, Kanmer, Oman/Gulf)
2. *Corpus of Indus Seals and Inscriptions* (CISI) Vol. 3.2 & 3.3
3. Steffen Terp Laursen (April 2026) Bahrain / Dilmun Indus-script tokens

---

## 1. Cryptographic Integrity Manifest (`SHA-256`)

Every core artifact—the complete 272-sign decipherment key, the tiered lexicon, the exact pre-1977 "already-seen" deduplication corpus, and the blind evaluator script—is locked by the following SHA-256 digests (stored in `work_data/knives/prereg_manifest_sha256.txt`):

| Artifact | SHA-256 Digest | Role |
| :--- | :--- | :--- |
| `work_data/knives/prereg_frozen_key_v1.json` | `65200e6c9a2d61a32b69ddd33b06a944c3ef5f3b23b560abe5d15b15c730f807` | Complete canonical frozen decipherment key, thresholds, 50/212 Sangam & 30 Prakrit controls, and seen-corpus quarantine table |
| `work_data/gap3/gap3a_tiered_lexicon_272.csv` | `8492dada47ea891b272ab2480de9a047d6f4e5b728878582ce154adda28f8bbd` | Frozen 272-sign Tier-1 (`89`) / Tier-2 (`101`) / Tier-3 (`82`) lexicon CSV |
| `work_data/key8c/decoded_key8_corpus.csv` | `2d56c6f58dd6b482419876c062401722b0e54b165cb9e924af76223dce8dd3bc` | Exact pre-1977 seen-corpus deduplication fingerprint (Lipi + Mahadevan 1977) |
| `work_scripts/knife4_prospective_eval.py` | `42455acbc79de8b04c6f8f382ca67b4ce0f49f4ccfaa0c719461c844bcc2766b` | Turnkey blind prospective evaluator (auto-verifies SHA-256 before scoring) |
| `work_scripts/knife4_freeze_prereg.py` | `480e4fd4218a9ff64b2b3559178b9ffe75bc3457b1593d42a457adc32eb34681` | Deterministic vault builder script |
| `work_data/reader_v3/corpus_soundfree_readings.csv` | `666ca8bdd9184f9967d3e4bb9d627d67bd0fcbc90fe2229b6c38a3e3409ddb9f` | Full pre-1977 Lipi + Mahadevan 1977 intact/damaged reading inventory |

**Quarantine Fingerprint Scope Embedded in Vault:**
- `15,206` normalized pre-1977 CISI & excavation IDs
- `6,254` normalized pre-1977 `(site, sign_sequence)` pairs (checked in both forward and reversed reading orders)

Any incoming post-1977 record matching ANY pre-1977 CISI/excavation ID OR `(site, signs)` pair is strictly quarantined and excluded before scoring `P1`–`P8`.

---

## 2. The 8 Frozen Pre-Registered Quantitative Predictions (`P1`–`P8`)

All thresholds below are mathematically locked inside `prereg_frozen_key_v1.json` **before** a single post-1977 inscription touches the evaluation machine:

| ID | Prediction | Exact Pass Criteria | Null / Test |
| :--- | :--- | :--- | :--- |
| **P1** | **Token & Whole-Face Coverage** | Tier-1 (89 signs) ≥ **70.0%** tokens; Tier-1+2 (190 signs) ≥ **85.0%** tokens; Full 272 ≥ **90.0%** intact tokens; Full 272 100%-decoded whole faces ≥ **75.0%** | Strictly-new intact Wells-mapped faces |
| **P2** | **SOV Head-Final Syntax & Postposition `060`** | Modifier-before-Head ≥ **88.0%** (`P < 0.01`); `HEAD + 060` postposition ≥ **85.0%** (`P < 0.01`); Closing-role edge finality ≥ **85.0%** (`P < 0.01`) | Exact one-sided binomial vs 50/50 order |
| **P3** | **Base-12 *Kalam* Cup Metrology** | Cup-measure strokes (`001–006`/`031–036`/`013–016` + `700`) strictly in `{1, 2, 3, 4, 6}` ≥ **95.0%**; `5`-cup rate ≤ **2.0%**; exact binomial `P < 0.01` | Exact binomial vs uniform `1..6` (`p₀ = 5/6`; power floor `n ≥ 26`) |
| **P4** | **Physical Carved Seal Area by Rank** | Elite-titled square seals physically larger (`mm²`) than Subordinate-titled square seals (`MWU one-sided P < 0.05`) | Mann-Whitney U + 5,000-perm median diff (active if `n_elite ≥ 10` & `n_sub ≥ 10`) |
| **P5** | **Multi-Face Double-Entry Accounting** | Intact non-identical 2-face tablets in `{WHO/OFFICE, MEASURE/RATION}` split `[WHO/OFFICE] \|\| [MEASURE/RATION]` ≥ **70.0%** (`P < 0.01`) | 5,000-perm pooled-pair & re-pair shuffle (active if `n ≥ 5`) |
| **P6** | **Pure-Dravidian Sangam Generalization** | Post-1977 bigrams hit frozen **50** pure-Dravidian Sangam compounds above 5,000-shuffle null (`P < 0.01`) AND hit **0** of **30** Prakrit/Sanskrit controls | 5,000 family-to-root shuffles preserving corpus bigram frequencies |
| **P7** | **Physical Hardware / Site & Object Alignment** | Frozen object-class anchors (copper `909/911/913/480/585`, copper tablets `845/615/585/384`, cloth/bale tags `390/405/590/705-500`, sale/voyage tags `892/500/705-500`, W-stand `405`, cup/vallam tablets `700/711`, pots `440/540/480`, vessel series `700/705/711`, coastal `500/501/416`) replicate directionally (majority `OR > 1`) with `Σ log-OR > 0` (`P < 0.01`) | 5,000 object-metadata permutations |
| **P8** | **Anti-Gloss-Elasticity on Unseen Faces** | Within-slot random shuffling (Coarse 3-Slot & Fine 8-Role) collapses Sangam (`P < 0.01`) AND object-alignment `Σ log-OR` (`P < 0.01`) on unseen post-1977 faces | 5,000 within-slot family shuffles |

---

## 3. 60-Second Public Timestamping Playbook (Do BEFORE Touching Fuls 2022/2023!)

To make this pre-registration cryptographically unfakable for peer reviewers and skeptics, timestamp `work_data/knives/prereg_manifest_sha256.txt` publicly **before** ingesting Fuls (2022/2023), CISI Vol. 3.2/3.3, or Laursen (2026):

### Step A — Verify Local Checksums (5 seconds)
```bash
sha256sum -c work_data/knives/prereg_manifest_sha256.txt
```
Every file must report `OK`.

### Step B — Immutable GitHub Tag + Public Release (15 seconds)
```bash
git add work_data/knives/prereg_frozen_key_v1.json         work_data/knives/prereg_manifest_sha256.txt         work_data/knives/knife4_prereg_protocol.md         work_scripts/knife4_freeze_prereg.py         work_scripts/knife4_prospective_eval.py
git commit -m "Knife 4: Cryptographically freeze prospective pre-registration vault v1.0.0"
git tag -a prereg-knife4-v1.0.0 -m "Pre-Fuls 2022/2023 prospective pre-registration freeze (SHA-256 locked)"
git push origin HEAD --tags
```
Optionally publish a GitHub Release attached to `prereg-knife4-v1.0.0` with `prereg_manifest_sha256.txt` and `prereg_frozen_key_v1.json` uploaded as release assets (GitHub timestamps the release immutably via public transparency logs).

### Step C — Zenodo DOI & OSF Pre-Registration (40 seconds)
1. **Zenodo (Permanent Mintable DOI):** Go to [zenodo.org/uploads/new](https://zenodo.org/uploads/new) -> upload `prereg_frozen_key_v1.json`, `prereg_manifest_sha256.txt`, `knife4_prereg_protocol.md`, and `knife4_prospective_eval.py` -> select Resource Type *Other / Pre-registration* -> paste the SHA-256 of `prereg_frozen_key_v1.json` (`65200e6c9a2d61a32b69ddd33b06a944c3ef5f3b23b560abe5d15b15c730f807`) into the Description -> click **Publish**. You receive a permanent, time-stamped DOI in 30 seconds.
2. **OSF Registries (Open Science Framework):** Create a timestamped Open-Ended Registration at [osf.io/registries](https://osf.io/registries) uploading `knife4_prereg_protocol.md` + `prereg_manifest_sha256.txt` (locks read-only with an OSF timestamp).
3. **Optional Zero-Trust Bitcoin Anchor (OpenTimestamps):**
   ```bash
   ots stamp work_data/knives/prereg_manifest_sha256.txt
   ```
   Produces `prereg_manifest_sha256.txt.ots` proving existence prior to a specific Bitcoin block height without trusting any third-party registry.

---

## 4. Running the Blind Prospective Evaluator on Fuls 2022/2023

Once Fuls (2022/2023) ICIT, CISI Vol. 3.2/3.3, or Laursen (2026) is exported to CSV, TSV, or JSON:

```bash
python3 work_scripts/knife4_prospective_eval.py \
  --input path/to/fuls_2023_icit.csv \
  --corpus-name "Fuls_2023_ICIT_Post1977" \
  --out-json work_data/knives/knife4_prospective_fuls2023.json \
  --out-md   work_data/knives/knife4_prospective_fuls2023.md
```

**What happens automatically:**
1. Recomputes SHA-256 of `prereg_frozen_key_v1.json` and verifies it matches `prereg_manifest_sha256.txt` byte-for-byte (aborts on any mismatch).
2. Ingests ICIT / CISI / CSV / TSV / JSON records, parses `dimensions_mm` and sign sequences (Wells 3-digit or `M`-prefixed Mahadevan), and separates intact vs damaged faces.
3. Quarantines every record whose CISI/excavation ID OR normalized `(site, signs)` (forward or reversed) appeared in pre-1977 Lipi or Mahadevan 1977.
4. Scores all 8 pre-registered tests (`P1`–`P8`) with 5,000 deterministic seeded permutations (`seed=20261203`) and writes a tamper-evident JSON + Markdown scorecard stamped with the input file's SHA-256 and the verified key's SHA-256.

**Validation Dry-Run Command (Existing M77 Holdout — explicitly flagged NOT prospective):**
```bash
python3 work_scripts/knife4_prospective_eval.py --dry-run-m77
```
