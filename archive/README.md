# Historical Archive — Prior Attempts, Exploratory Scripts & Legacy Docs

This directory preserves the complete chronological history of the IVC decipherment project — including early exploratory pipelines, dead ends, interim drafts, and the earlier September 2026 static site — so the repository root stays focused on the active, verified Key #1–#8 decipherment pipeline.

Nothing from earlier stages was deleted; everything was organized cleanly here for provenance and recordkeeping.

## Contents

| Subdirectory | What Is Stored Here |
|---|---|
| [`early_attempts/`](early_attempts/) | Pre-Key #1 exploratory pipelines and raw source caches: `research/` (Sept 2026 campaign & Mahadevan constraint audit), `db/` (legacy SQLite builder), `embeddings/` (sign-embedding experiments), `slm/` (small language model trials), `sweep/` (early sweeps), `tools/` & `workspace/` (utility scratch), and `evidence/` (raw reference dictionaries such as Monier-Williams `mw.xml`, crosswalks, and excavation photo archives). |
| [`legacy_docs/`](legacy_docs/) | Superseded interim markdown ledgers and wave-by-wave reading drafts (`CORPUS.md`, `FRAME.md`, `FRAMEBOOK.md`, `GLOSSES.md`, `MEANINGS.md`, `MERGED_BRANCH_STATE.md`, `READINGS.md`, `READINGS_KEY4.md`, `READINGS_KEY5.md`, `READINGS_KEY6.md`, `SPLIT_FILES.md`, `WHOSWHO.md`). Superseded by `READINGS_KEY7.md`, `PAPER_DRAFT.md`, and `paper/manuscript.pdf`. |
| [`legacy_scripts/`](legacy_scripts/) | 571 exploratory, one-off, and superseded Python/scratch scripts previously mixed into `work_scripts/`. The 36 live production scripts forming the complete Key #1–#8 transitive closure remain in `/work_scripts/`. |
| [`legacy_reports/`](legacy_reports/) | 72 pre-Key #1 scratch diagnostic reports previously mixed into `jobs/out/`. The 27 Key #1–#8 & Gulf3 milestone reports remain in `/jobs/out/`. |
| [`legacy_site/`](legacy_site/) | Full snapshot of the September 2026 static site (`docs/` prior to the Dec 2026 animated visual guide & audit lab overhaul). |

## Note on Active Raw Data Dependencies

Five active scripts in `work_scripts/` read external dictionary/crosswalk/photograph assets stored in `archive/early_attempts/evidence/` and `archive/early_attempts/research/` (with backward-compatible path resolution):
- `typo_00_lexicons.py` → Monier-Williams Sanskrit dictionary (`mw.xml`)
- `key4d_allographs.py` → Mahadevan–Wells crosswalk (`crosswalk_edges.csv`)
- `key7d_find_photos.py`, `key8a_photo_audit.py`, `key8a_dholavira_and_824.py` → excavation photograph metadata & plates
