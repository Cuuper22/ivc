# Human Blind Visual-Recognition Kit (Zero-Leakage)

Ready-to-run offline protocol to collect naive-human visual consensus labels on all 115 anonymized glyphs (`G001`–`G115`) and score them with the exact 5,000-shuffle 7-language engine.

## Step 1 — Collect Labels (8–12 min per volunteer)
1. Send `blind_labeler.html` (166 KB, 100% self-contained, zero network calls, zero mention of India/Indus/Harappa/Dravidian/archaeology) to 5–10 naive volunteers (friends, family, or Prolific participants).
2. Each volunteer opens `blind_labeler.html` in any desktop or mobile browser, enters a Participant ID (e.g., `R01`), labels the 115 black-and-white shapes with 1–3 plain English concrete objects (or marks **Purely abstract**), and clicks **Download JSON File** (`blind_human_<id>.json`).
3. Collect the exported JSON files into a folder (e.g., `work_data/knives/human_blind_kit/responses/`).

## Step 2 — Score in One Command
```bash
python3 work_scripts/knife2_score_human_labels.py \
  --input-dir work_data/knives/human_blind_kit/responses \
  --out-dir work_data/knives/human_blind_kit/scored \
  --nshuf 5000 \
  --include-daughters
```

This automatically verifies every file's cryptographic SHA-256 payload checksum, computes inter-rater agreement (Fleiss's kappa + pairwise Jaccard), builds `>=2`-rater consensus nouns, unblinds via `work_data/gap1/blind_svg_key.json` ONLY at scoring time, enforces strict zero word/4-char-stem overlap against functional slots, and runs the exact 5,000-shuffle 7-language (+ 6 daughter lexicons) showdown across Standard (`PhonSt`, `PhonEx`) and Strict Vowel-Length (`PhonSt_VL`, `PhonEx_VL`) modes — including `DropClassic24`, `DropWaves1_2`, and Double-Blind Unsupervised Slots.
