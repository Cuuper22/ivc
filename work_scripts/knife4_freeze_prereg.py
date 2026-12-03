#!/usr/bin/env python3
"""
Knife 4 — Cryptographically Hash-Frozen Prospective Pre-Registration Vault Builder.

Packages the complete, frozen 272-sign Key #8 decipherment model, exact 8 pre-registered
quantitative predictions (P1-P8), 50 pure-Dravidian Sangam compounds + 212 expanded
Sangam lexicon + 30 Prakrit negative controls, physical object-class anchors, grammar
slot partitions, M77->Wells crosswalk, and pre-1977 seen-corpus deduplication
fingerprints into a single canonical, deterministic JSON artifact:

  - work_data/knives/prereg_frozen_key_v1.json
  - work_data/knives/prereg_manifest_sha256.txt
  - work_data/knives/knife4_prereg_protocol.md

Zero hardcoded paths; bit-for-bit deterministic output on re-execution.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "work_scripts"))

import key8b_sangam_227plus as k8b
import key8c_readings_key7_explorer as k8c

# Input paths (relative to repository root)
TIERED_LEX_PATH = ROOT / "work_data" / "gap3" / "gap3a_tiered_lexicon_272.csv"
DECODED_K8_PATH = ROOT / "work_data" / "key8c" / "decoded_key8_corpus.csv"
CORPUS_R3_PATH = ROOT / "work_data" / "reader_v3" / "corpus_soundfree_readings.csv"
FACES_LIPI_PATH = ROOT / "work_data" / "endings" / "faces.csv"
MAH_PARSED_PATH = ROOT / "work_data" / "mahadevan_parsed.csv"
SANGAM_MATCHES_PATH = ROOT / "work_data" / "key8b" / "test8b1_compound_matches_key8.csv"
FROZEN_170_PATH = ROOT / "work_data" / "key7b" / "test7b1_sangam_expanded_lexicon.csv"
CROSSWALK_PATH = ROOT / "work_data" / "lipi_mahadevan_crosswalk.csv"
EVAL_SCRIPT_PATH = ROOT / "work_scripts" / "knife4_prospective_eval.py"
FREEZE_SCRIPT_PATH = ROOT / "work_scripts" / "knife4_freeze_prereg.py"

# Output paths
OUT_DIR = ROOT / "work_data" / "knives"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_JSON = OUT_DIR / "prereg_frozen_key_v1.json"
OUT_MANIFEST = OUT_DIR / "prereg_manifest_sha256.txt"
OUT_PROTOCOL = OUT_DIR / "knife4_prereg_protocol.md"

PROTOCOL_VERSION = "1.0.0"
FREEZE_DATE_UTC = "2026-12-03"
RNG_SEED = 20261203
N_PERM = 5000

EMPTY_TOKENS = {"", "-", "--", "- -", "nan", "none", "null", "n/a", "?"}


def z3(s: str) -> str:
    s = str(s).strip()
    return s.zfill(3) if s.isdigit() else s


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def norm_id(s: str) -> str:
    """Canonical uppercase alphanumeric normalization for CISI/excavation IDs."""
    t = str(s or "").strip()
    if t.lower() in EMPTY_TOKENS:
        return ""
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = re.sub(r"[^A-Za-z0-9]+", "", t).upper()
    return t


def norm_site(s: str) -> str:
    """Canonical lowercase site normalization."""
    t = str(s or "").strip().lower()
    if t in EMPTY_TOKENS:
        return ""
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = re.sub(r"[^a-z0-9]+", "", t)
    aliases = {
        "md": "mohenjodaro",
        "mohenjodaro": "mohenjodaro",
        "mjd": "mohenjodaro",
        "h": "harappa",
        "har": "harappa",
        "harappa": "harappa",
        "c": "chanhudaro",
        "chd": "chanhudaro",
        "chanhudaro": "chanhudaro",
        "l": "lothal",
        "lothal": "lothal",
        "k": "kalibangan",
        "klb": "kalibangan",
        "kalibangan": "kalibangan",
        "bnw": "banawali",
        "banawali": "banawali",
        "dhl": "dholavira",
        "dholavira": "dholavira",
        "rgr": "rakhigarhi",
        "rakhigarhi": "rakhigarhi",
        "frm": "farmana",
        "farmana": "farmana",
        "bgs": "bagasra",
        "bagasra": "bagasra",
        "skp": "shikarpur",
        "shikarpur": "shikarpur",
        "kmr": "kanmer",
        "kanmer": "kanmer",
        "blk": "balakot",
        "balakot": "balakot",
        "ald": "allahdino",
        "allahdino": "allahdino",
        "agr": "alamgirpur",
        "alamgirpur": "alamgirpur",
        "amri": "amri",
        "kdi": "kotdiji",
        "kotdiji": "kotdiji",
        "nsh": "nausharo",
        "nausharo": "nausharo",
        "mrg": "mehrgarh",
        "mehrgarh": "mehrgarh",
        "rpr": "ropar",
        "ropar": "ropar",
        "rupnagar": "ropar",
        "skt": "surkotada",
        "surkotada": "surkotada",
        "dmk": "desalpur",
        "desalpur": "desalpur",
        "bh": "bahrain",
        "bahrain": "bahrain",
        "flk": "failaka",
        "failaka": "failaka",
        "ur": "ur",
        "raj": "rasaljinz",
        "rasaljinz": "rasaljinz",
        "oman": "oman",
        "gulf": "gulf",
    }
    return aliases.get(t, t)


def norm_sign_seq_for_dedup(signs_str: str) -> str:
    """Normalize a sign string into hyphen-joined canonical Wells tokens (824a/824b -> 824)."""
    if not signs_str:
        return ""
    raw = re.split(r"[\s,\-+|/]+", str(signs_str).strip())
    out = []
    for tok in raw:
        t = tok.strip()
        if not t or t in {"000", "0", "?", "X", "x"}:
            continue
        if t in {"824a", "824b"}:
            out.append("824")
        elif t.isdigit():
            out.append(t.zfill(3))
        else:
            out.append(t.upper())
    return "-".join(out)


def compute_empirical_slots(lex_meta: dict[str, dict]) -> tuple[dict[str, str], dict[str, str]]:
    """Compute frozen Coarse 3-Slot and Fine 8-Role partitions from the pre-1977 corpus."""
    pos_init, pos_fin, pos_med = Counter(), Counter(), Counter()
    split_824 = k8c.load_split_824_map()
    with CORPUS_R3_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            is_lipi = r["catalogue"] == "Lipi"
            is_unseen = (not is_lipi) and (r["partnered"] == "False")
            if not (is_lipi or is_unseen) or r["intact"] != "True":
                continue
            toks = [z3(x) for x in r["signs"].split("-") if x.strip().isdigit()]
            if not toks:
                continue
            if is_lipi:
                sl = split_824.get(r["id"].strip())
                if sl:
                    toks = [sl if t == "824" else t for t in toks]
            n = len(toks)
            if n >= 2:
                for i, s in enumerate(toks):
                    if i == 0:
                        pos_init[s] += 1
                    elif i == n - 1:
                        pos_fin[s] += 1
                    else:
                        pos_med[s] += 1

    slot_coarse = {}
    slot_fine = {}
    for s, info in lex_meta.items():
        tot = pos_init[s] + pos_fin[s] + pos_med[s]
        if tot == 0:
            slot_coarse[s] = "MEDIAL_NAME"
        elif pos_init[s] / tot >= 0.40:
            slot_coarse[s] = "INITIAL_OPENER"
        elif pos_fin[s] / tot >= 0.40:
            slot_coarse[s] = "FINAL_CLOSER"
        else:
            slot_coarse[s] = "MEDIAL_NAME"

        role = info["role"]
        if role == "NUM":
            slot_fine[s] = "R1_NUM"
        elif role in ("VESSEL", "ACCT"):
            slot_fine[s] = "R2_MEAS_ACCT"
        elif role == "TITLE":
            slot_fine[s] = "R3_TITLE"
        elif role in ("HOUSE", "CIVIC"):
            slot_fine[s] = "R4_HOUSE_CIVIC"
        elif role == "STAR":
            slot_fine[s] = "R5_STAR"
        elif role in ("TRADE", "CRAFT", "MARITIME"):
            slot_fine[s] = "R6_TRADE_CRAFT"
        elif role in ("TAX", "GUILD", "KIN"):
            slot_fine[s] = "R7_TAX_GUILD_KIN"
        else:
            slot_fine[s] = "R8_MOD_GRAM"

    return slot_coarse, slot_fine


def extract_phonetic_roots(root_str: str, is_phonetic_locked: bool) -> list[str]:
    if not is_phonetic_locked:
        return []
    r_set = set()
    for part in re.split(r"[/,~]", str(root_str)):
        p = re.sub(r"\[.*?\]", "", part).strip().lstrip("*").strip()
        if p and "-" not in p and len(k8b.strip_diacritics(p)) >= 2:
            r_set.add(p)
    return sorted(r_set)


def build_seen_fingerprints() -> dict:
    """Harvest ALL pre-1977 Lipi + Mahadevan IDs and (site, signs) pairs for leak-proof quarantine."""
    seen_ids = set()
    seen_site_signs = set()
    seen_signs_only = set()

    # 1. decoded_key8_corpus.csv
    with DECODED_K8_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for col in ("ref_id", "stone_id"):
                nid = norm_id(r.get(col, ""))
                if nid and not nid.startswith(("L", "M")) or (nid and len(nid) >= 2):
                    if nid and not nid.isdigit():
                        seen_ids.add(nid)
            site_n = norm_site(r.get("site", ""))
            seq_n = norm_sign_seq_for_dedup(r.get("raw_signs") or r.get("signs", ""))
            if seq_n:
                seen_signs_only.add(seq_n)
                if site_n:
                    seen_site_signs.add(f"{site_n}|{seq_n}")

    # 2. corpus_soundfree_readings.csv (all Lipi + Mahadevan faces, intact and damaged)
    with CORPUS_R3_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ref = r.get("ref_id", "")
            # ref_id in Lipi is CISI ID; in Mahadevan it's sometimes M77 sign list
            if r["catalogue"] == "Lipi":
                nid = norm_id(ref)
                if nid and not nid.isdigit():
                    seen_ids.add(nid)
            site_n = norm_site(r.get("site", ""))
            seq_n = norm_sign_seq_for_dedup(r.get("signs", ""))
            if seq_n:
                seen_signs_only.add(seq_n)
                if site_n:
                    seen_site_signs.add(f"{site_n}|{seq_n}")

    # 3. work_data/endings/faces.csv (full Lipi CISI + excavation IDs)
    if FACES_LIPI_PATH.exists():
        with FACES_LIPI_PATH.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                for col in ("cisi", "excavation-idno"):
                    nid = norm_id(r.get(col, ""))
                    if nid and len(nid) >= 2 and not nid.isdigit():
                        seen_ids.add(nid)
                site_n = norm_site(r.get("site", ""))
                seq_n = norm_sign_seq_for_dedup(r.get("reading_order_text", ""))
                if seq_n:
                    seen_signs_only.add(seq_n)
                    if site_n:
                        seen_site_signs.add(f"{site_n}|{seq_n}")

    # 4. work_data/mahadevan_parsed.csv (all 3,573 Mahadevan 1977 texts)
    if MAH_PARSED_PATH.exists():
        with MAH_PARSED_PATH.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                tnum = str(r.get("textnum", "")).strip()
                if tnum.isdigit():
                    seen_ids.add(f"M{tnum}")
                    seen_ids.add(f"M77{tnum}")
                site_n = norm_site(r.get("site", ""))
                seq_n = norm_sign_seq_for_dedup(r.get("reading_lipi", ""))
                if seq_n:
                    seen_signs_only.add(seq_n)
                    if site_n:
                        seen_site_signs.add(f"{site_n}|{seq_n}")

    return {
        "n_seen_cisi_and_excavation_ids": len(seen_ids),
        "n_seen_site_sign_pairs": len(seen_site_signs),
        "n_seen_unique_sign_sequences": len(seen_signs_only),
        "seen_ids_sorted": sorted(seen_ids),
        "seen_site_signs_sorted": sorted(seen_site_signs),
    }


def build_m77_to_wells_crosswalk() -> dict[str, str]:
    """Best-rank Mahadevan-number -> canonical 3-digit Wells/Lipi sign mapping."""
    best = {}
    if CROSSWALK_PATH.exists():
        with CROSSWALK_PATH.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                m = str(r.get("mahadevan", "")).strip()
                w = z3(r.get("lipi", ""))
                try:
                    share = float(r.get("share_of_lipi_sign", 0) or 0)
                    pos = int(r.get("text_positions", 0) or 0)
                except ValueError:
                    share, pos = 0.0, 0
                if not m.isdigit() or not w.isdigit():
                    continue
                prev = best.get(m)
                if prev is None or (pos, share) > (prev[1], prev[2]):
                    best[m] = (w, pos, share)
    return {f"M{m}": v[0] for m, v in sorted(best.items(), key=lambda kv: int(kv[0]))}


def build_sangam_and_prakrit_controls() -> dict:
    """Freeze exact 50 Lipi-attested pure-Dravidian Sangam compounds + full 212 Dravidian + 30 Prakrit controls."""
    by_compound = {}
    with SANGAM_MATCHES_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            w = r["matched_compound"].strip()
            if w not in by_compound:
                by_compound[w] = {
                    "compound": w,
                    "phon_form": k8b.norm_phon(w),
                    "roots": r["roots"].strip(),
                    "pairs": [],
                    "category": r["category"].strip(),
                    "origin_lexicon": r["origin_lexicon"].strip(),
                    "dedr_id": r["dedr_id"].strip(),
                    "gloss": r["gloss"].strip(),
                    "attestation_source": r["attestation_source"].strip(),
                    "pre1977_lipi_texts": 0,
                    "pre1977_m77_unseen_texts": 0,
                }
            by_compound[w]["pairs"].append(r["pair"].strip())
            by_compound[w]["pre1977_lipi_texts"] += int(r["lipi_texts"])
            by_compound[w]["pre1977_m77_unseen_texts"] += int(r["unseen_new_texts"])

    for d in by_compound.values():
        d["pairs"] = sorted(set(d["pairs"]))

    # The exact 50 Lipi-recurring (lipi_texts >= 2) pure-Dravidian Sangam compounds
    frozen_50 = sorted(
        [d for d in by_compound.values() if d["pre1977_lipi_texts"] >= 2],
        key=lambda x: (-x["pre1977_lipi_texts"], x["compound"]),
    )
    assert len(frozen_50) == 50, f"Expected 50 Lipi-attested Sangam compounds, got {len(frozen_50)}"

    # Complete frozen 212 Pure-Dravidian + 30 Prakrit/Sanskrit loan negative controls
    pure_212 = []
    prakrit_30 = []
    seen_pure_phon = set()
    with FROZEN_170_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            etym = r.get("etymology_layer", "").strip()
            form = r["form"].strip()
            rec = {
                "id": r["id"].strip(),
                "compound": form,
                "phon_form": k8b.norm_phon(form),
                "category": r.get("category", "").strip(),
                "dedr_id": r.get("dedr_id", "").strip(),
                "gloss": r.get("gloss", "").strip(),
                "attestation_source": r.get("attestation_source", "").strip(),
            }
            if etym == "pure_dravidian":
                pure_212.append(rec)
                seen_pure_phon.add(rec["phon_form"])
            elif etym == "prakrit_sanskrit_loan":
                prakrit_30.append(rec)

    for rec_t in k8b.WAVE56_PURE_DRAVIDIAN_ADDITIONS:
        if rec_t[3] != "pure_dravidian":
            continue
        form = rec_t[1].strip()
        pf = k8b.norm_phon(form)
        if pf not in seen_pure_phon:
            pure_212.append({
                "id": rec_t[0],
                "compound": form,
                "phon_form": pf,
                "category": rec_t[2],
                "dedr_id": rec_t[4],
                "gloss": rec_t[6],
                "attestation_source": rec_t[7],
            })
            seen_pure_phon.add(pf)

    return {
        "n_frozen_50_pure_dravidian": len(frozen_50),
        "n_frozen_212_pure_dravidian": len(pure_212),
        "n_frozen_30_prakrit_controls": len(prakrit_30),
        "frozen_50_pure_dravidian": frozen_50,
        "frozen_212_pure_dravidian": sorted(pure_212, key=lambda x: x["id"]),
        "frozen_30_prakrit_controls": sorted(prakrit_30, key=lambda x: x["id"]),
    }


def main() -> None:
    print("=" * 78)
    print("KNIFE 4 — FREEZING PROSPECTIVE PRE-REGISTRATION VAULT (v1.0.0)")
    print("=" * 78)

    # 1. Load complete 272-sign lexicon + Gap 3A tier assignments
    lex_k8 = k8c.load_lexicon_272()
    slot_coarse, slot_fine = compute_empirical_slots(lex_k8)

    lexicon_272 = {}
    tier_counts = Counter()
    with TIERED_LEX_PATH.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            s = z3(r["sign"])
            assert s in lex_k8, f"Sign {s} from tiered CSV missing in Key #8 lexicon!"
            info = lex_k8[s]
            tier_raw = r["tier"].strip()
            tier_norm = "Tier3_Provisional" if tier_raw.startswith("Tier3") else tier_raw
            tier_counts[tier_norm] += 1
            cross_locks = [x.strip() for x in r.get("cross_locks", "").split("|") if x.strip() and x.strip() != "None"]
            lexicon_272[s] = {
                "sign": s,
                "m77": r["m77"].strip(),
                "tier": tier_norm,
                "tier_raw": tier_raw,
                "root": r["root"].strip(),
                "roots_phonetic": extract_phonetic_roots(r["root"].strip(), info["is_phonetic_locked"]),
                "gloss": r["gloss"].strip(),
                "role": r["role"].strip(),
                "domain": info["domain"],
                "family": r["family"].strip(),
                "slot_coarse_3": slot_coarse[s],
                "slot_fine_8": slot_fine[s],
                "is_phonetic_locked": bool(info["is_phonetic_locked"]),
                "is_strict_266": bool(info["is_strict_266"]),
                "source_lever": r["source_lever"].strip(),
                "cross_locks": cross_locks,
                "tier_reason": r["tier_reason"].strip(),
            }

    assert len(lexicon_272) == 272, f"Expected 272 signs, got {len(lexicon_272)}"
    assert tier_counts["Tier1_Ironclad"] == 89, f"Expected 89 Tier1, got {tier_counts}"
    assert tier_counts["Tier2_Strong"] == 101, f"Expected 101 Tier2, got {tier_counts}"
    assert tier_counts["Tier3_Provisional"] == 82, f"Expected 82 Tier3, got {tier_counts}"
    print(f"  Lexicon verified: 272 signs (Tier1={tier_counts['Tier1_Ironclad']}, Tier2={tier_counts['Tier2_Strong']}, Tier3={tier_counts['Tier3_Provisional']})")

    tier1_signs = sorted(s for s, d in lexicon_272.items() if d["tier"] == "Tier1_Ironclad")
    tier2_signs = sorted(s for s, d in lexicon_272.items() if d["tier"] == "Tier2_Strong")
    tier3_signs = sorted(s for s, d in lexicon_272.items() if d["tier"] == "Tier3_Provisional")

    # 2. Freeze Sangam & Prakrit controls
    sangam_controls = build_sangam_and_prakrit_controls()
    print(
        f"  Sangam controls frozen: {sangam_controls['n_frozen_50_pure_dravidian']} Lipi-attested pure-Dravidian, "
        f"{sangam_controls['n_frozen_212_pure_dravidian']} expanded pure-Dravidian, "
        f"{sangam_controls['n_frozen_30_prakrit_controls']} Prakrit/Sanskrit loan negative controls"
    )

    # 3. Freeze pre-1977 seen-corpus deduplication fingerprints & M77->Wells crosswalk
    seen_fp = build_seen_fingerprints()
    m77_crosswalk = build_m77_to_wells_crosswalk()
    print(
        f"  Seen-corpus quarantine fingerprints: {seen_fp['n_seen_cisi_and_excavation_ids']} IDs, "
        f"{seen_fp['n_seen_site_sign_pairs']} (site, signs) pairs, "
        f"{len(m77_crosswalk)} M77->Wells crosswalk entries"
    )

    # 4. Freeze exact sign sets & anchor specifications for all 8 predictions (P1-P8)
    sign_sets = {
        "tier1_signs": tier1_signs,
        "tier2_signs": tier2_signs,
        "tier3_signs": tier3_signs,
        "all_272_signs": sorted(lexicon_272.keys()),
        "p2_syntax": {
            "place_time_headers": sorted(["920", "900", "899", "904", "905", "927", "550", "555", "552", "554", "820", "821", "692", "705", "706"]),
            "postposition_060": ["060"],
            "closing_role_signs": sorted(["740", "090", "520", "400", "151", "154", "156", "158", "136", "527", "526", "525", "621"]),
            "modifier_head_pairs": [
                {"name": "MOD+220_star", "mod": sorted(["415", "032", "002", "003", "033", "016", "004", "065"]), "head": ["220"]},
                {"name": "550_natu+527_gate", "mod": sorted(["550", "555", "554", "552"]), "head": sorted(["527", "526", "525"])},
                {"name": "255_mutal+435_totti", "mod": ["255"], "head": sorted(["435", "436"])},
                {"name": "590_mutai+390_cloth", "mod": ["590"], "head": sorted(["390", "405", "407", "406", "408"])},
                {"name": "503_malai+460_kanni", "mod": sorted(["503", "495", "491"]), "head": sorted(["460", "463"])},
                {"name": "415_kavar+100_talai", "mod": ["415"], "head": sorted(["100", "101", "103"])},
                {"name": "585_palli+095_al", "mod": ["585"], "head": sorted(["095", "090"])},
                {"name": "468_parai+806_kampu", "mod": sorted(["468", "467", "465", "472", "470", "475"]), "head": sorted(["806", "803"])},
                {"name": "HOUSE_MOD+740_kuti", "mod": sorted(["176", "175", "690", "585", "590", "630", "632", "636", "482", "255", "717", "550", "554", "336", "337", "760", "752", "220", "235", "240", "233", "231", "798", "390", "405", "407", "388", "384"]), "head": ["740"]},
            ],
        },
        "p3_kalam_metrology": {
            "cup_sign": "700",
            "short_strokes_1_to_6": {"001": 1, "002": 2, "003": 3, "004": 4, "005": 5, "006": 6},
            "all_strokes_1_to_6": {
                "001": 1, "031": 1,
                "002": 2, "032": 2,
                "003": 3, "013": 3, "033": 3,
                "004": 4, "014": 4, "034": 4,
                "005": 5, "015": 5, "035": 5,
                "006": 6, "016": 6, "036": 6,
            },
            "allowed_base12_divisors": [1, 2, 3, 4, 6],
            "forbidden_value": 5,
            "null_prob_allowed": 5.0 / 6.0,
            "null_prob_five": 1.0 / 6.0,
        },
        "p4_seal_area_rank": {
            "elite_families": sorted(["090_al", "520_vel", "621_arai", "692_precinct", "482_ko", "388_aracu", "255_mutal", "100_talai", "140_amma", "125_vilal", "220_min", "347_ma"]),
            "elite_closers": sorted(["090_al", "520_vel", "621_arai"]),
            "elite_markers": sorted(["692_precinct", "482_ko", "388_aracu", "255_mutal"]),
            "subordinate_closers": sorted(["400_cikka", "154_ka", "717_ati", "527_gate"]),
            "min_n_per_group": 10,
        },
        "p5_double_entry_multiface": {
            "num_val": {
                "001": 1, "031": 1, "002": 2, "032": 2, "003": 3, "013": 3, "033": 3,
                "004": 4, "014": 4, "034": 4, "005": 5, "015": 5, "035": 5,
                "006": 6, "016": 6, "036": 6, "007": 7, "017": 7, "048": 7, "049": 7,
                "008": 8, "018": 8, "025": 9, "027": 9, "028": 10, "055": 12, "056": 24,
            },
            "set_meas_all": sorted([
                "700", "702", "703", "711", "705", "704", "706", "707", "167", "868",
                "575", "320", "322", "323", "324", "325", "335", "540", "480", "171",
                "422", "423", "426", "421", "427", "429", "430",
            ]),
            "set_house": sorted([
                "740", "741", "742", "743", "744", "745", "746", "747", "748",
                "630", "632", "634", "635", "637", "636", "639", "267", "269", "221",
                "585", "621", "679",
            ]),
            "set_office_title": sorted([
                "520", "100", "101", "103", "090", "097", "219", "091", "093", "095", "137", "139",
                "125", "400", "402", "154", "151", "153", "155", "156", "157", "158", "159", "160", "161", "136",
                "435", "436", "350", "354", "353", "140", "798", "193", "797", "195",
                "550", "555", "554", "552", "527", "526", "525", "388", "382",
                "347", "345", "341", "342", "343", "482", "060", "692", "792", "611", "070", "072", "515",
            ]),
            "set_star": sorted([
                "220", "222", "226", "235", "236", "231", "232", "233", "234",
                "240", "241", "242", "243", "065", "773", "772", "770",
            ]),
            "set_house_or_major_title": sorted([
                "740", "741", "742", "743", "744", "745", "746", "747", "748",
                "630", "632", "634", "635", "637", "636", "639", "267", "269", "221",
                "585", "621", "679", "400", "402", "520",
                "090", "097", "219", "091", "093", "095", "137", "139",
            ]),
            "min_n_objects": 5,
        },
        "p7_hardware_anchors": {
            "coastal_port_sites": sorted([
                "lothal", "dholavira", "bagasra", "shikarpur", "kanmer", "chanhudaro",
                "balakot", "allahdino", "sutkagendor", "bahrain", "failaka", "ur",
                "tellumma", "rasaljinz", "oman", "gulf", "abroad", "salut", "tellabraq", "dilmun",
            ]),
            "anchors": [
                {
                    "id": "A1_copper_impl_tablets",
                    "label": "Copper hardware & citadel-shrine (909/911/913/480/585 -> copper implements/tablets)",
                    "trigger_signs": ["909", "911", "913", "480", "585"],
                    "trigger_bigrams": [],
                    "trigger_families": ["480_tutai", "585_palli"],
                    "target_kind": "copper_any",
                },
                {
                    "id": "A2_copper_tablet_ledger",
                    "label": "Copper tablet tax/plot ledger (845/615/585/384 -> copper tablets)",
                    "trigger_signs": ["845", "615", "585", "384"],
                    "trigger_bigrams": [],
                    "trigger_families": ["845_vari", "615_accu", "585_palli", "384_aku"],
                    "target_kind": "copper_tablet",
                },
                {
                    "id": "A3_cloth_bale_tags",
                    "label": "Cloth/bale/voyage tags (390/405/590 or 705-500 -> clay tags/sealings)",
                    "trigger_signs": ["390", "405", "590"],
                    "trigger_bigrams": ["705-500"],
                    "trigger_families": ["390_tai", "590_mutai", "500_pay"],
                    "target_kind": "tags_sealings",
                },
                {
                    "id": "A4_sale_voyage_tags",
                    "label": "Sale & sea-voyage sealings (892/500 or 705-500 -> clay tags/sealings)",
                    "trigger_signs": ["892", "500"],
                    "trigger_bigrams": ["705-500"],
                    "trigger_families": ["892_vil", "500_pay"],
                    "target_kind": "tags_sealings",
                },
                {
                    "id": "A5_w_stand_405",
                    "label": "Unicorn W-stand cloth seal (405 -> W-stand unicorn seals)",
                    "trigger_signs": ["405"],
                    "trigger_bigrams": [],
                    "trigger_families": ["390_tai"],
                    "target_kind": "w_stand_unicorn",
                },
                {
                    "id": "A6_cup_vallam_tablets",
                    "label": "Cup & Vallam ration units (700/711 -> ration tablets)",
                    "trigger_signs": ["700", "711"],
                    "trigger_bigrams": [],
                    "trigger_families": ["700_ala", "711_vallam"],
                    "target_kind": "tablets",
                },
                {
                    "id": "A7_vessel_pots",
                    "label": "Pottery vessel signs (440/540/480 -> pottery vessels)",
                    "trigger_signs": ["440", "540", "480"],
                    "trigger_bigrams": [],
                    "trigger_families": ["440_mukku", "540_parai", "480_tutai"],
                    "target_kind": "pots",
                },
                {
                    "id": "A8_vessel_measure_tablets_pots",
                    "label": "Vessel/kalam measure series (700/705/711 -> tablets & pottery)",
                    "trigger_signs": ["700", "705", "711"],
                    "trigger_bigrams": [],
                    "trigger_families": ["700_ala", "705_kalam", "711_vallam"],
                    "target_kind": "tablets_or_pots",
                },
                {
                    "id": "A9_coastal_maritime",
                    "label": "Maritime sail & port signs (500/501/416 or 705-500 -> coastal/Gulf sites)",
                    "trigger_signs": ["500", "501", "416"],
                    "trigger_bigrams": ["705-500"],
                    "trigger_families": ["500_pay", "416_turai"],
                    "target_kind": "coastal_site",
                },
            ],
        },
    }

    # 5. Exact frozen 8 Pre-Registered Quantitative Predictions (P1-P8)
    predictions_p1_to_p8 = {
        "P1_coverage": {
            "name": "Token & Whole-Face Coverage on Post-1977 Unseen Intact Faces",
            "thresholds": {
                "tier1_89_token_pct_min": 70.0,
                "tier1_plus_2_190_token_pct_min": 85.0,
                "full_272_token_pct_min": 90.0,
                "full_272_whole_face_100pct_min": 75.0,
            },
            "rule": "PASS iff all four coverage metrics meet or exceed their locked thresholds on strictly-new intact Wells-mapped faces.",
        },
        "P2_sov_syntax": {
            "name": "SOV Head-Final Syntax & Postposition 060",
            "thresholds": {
                "mod_before_head_pct_min": 88.0,
                "mod_before_head_p_max": 0.01,
                "head_before_060_pct_min": 85.0,
                "head_before_060_p_max": 0.01,
                "closing_role_finality_pct_min": 85.0,
                "closing_role_finality_p_max": 0.01,
            },
            "rule": "PASS iff Modifier-before-Head >= 88% (binom P < 0.01), HEAD+060 >= 85% (binom P < 0.01), and Closing-role edge finality >= 85% (binom P < 0.01).",
        },
        "P3_kalam_metrology": {
            "name": "Base-12 Kalam Cup Metrology (Stroke + 700)",
            "thresholds": {
                "base12_divisor_pct_min": 95.0,
                "five_cup_rate_pct_max": 2.0,
                "exact_binomial_p_max": 0.01,
                "min_power_n_for_p001": 26,
            },
            "rule": "PASS iff cup-measure strokes ({001-006, 031-036, 013-016} + 700) fall in {1,2,3,4,6} >= 95%, 5-cup rate <= 2%, and exact one-sided binomial P < 0.01 vs uniform 1..6 null (p0=5/6). If 0 < n < 26 and rates pass, flag UNDERPOWERED_DIRECTIONAL_PASS.",
        },
        "P4_seal_area_rank": {
            "name": "Physical Carved Seal Area by Rank (Elite > Subordinate)",
            "thresholds": {
                "mwu_one_sided_p_max": 0.05,
                "min_n_elite": 10,
                "min_n_subordinate": 10,
            },
            "rule": "PASS iff Elite square seals > Subordinate square seals at MWU one-sided P < 0.05 when n_elite >= 10 and n_sub >= 10; otherwise UNDERPOWERED_INSUFFICIENT_N.",
        },
        "P5_multiface_double_entry": {
            "name": "Multi-Face Double-Entry Accounting ([WHO/OFFICE] || [MEASURE/RATION])",
            "thresholds": {
                "complementary_split_pct_min": 70.0,
                "perm_p_max": 0.01,
                "min_n_objects": 5,
            },
            "rule": "PASS iff intact non-identical 2-face tablets in {WHO/OFFICE, MEASURE/RATION} split complementary >= 70% with 5,000-perm P < 0.01 (UNDERPOWERED if n < 5).",
        },
        "P6_sangam_generalization": {
            "name": "Pure-Dravidian Sangam Compound Generalization vs Prakrit Controls",
            "thresholds": {
                "perm_p_max": 0.01,
                "prakrit_control_hits_max": 0,
                "n_permutations": N_PERM,
            },
            "rule": "PASS iff post-1977 bigrams hit frozen 50 pure-Dravidian Sangam compounds above 5,000-shuffle null (P < 0.01 on distinct words OR token mass) AND hit 0 of 30 frozen Prakrit/Sanskrit controls.",
        },
        "P7_hardware_alignment": {
            "name": "Physical Hardware / Site & Object-Class Alignment",
            "thresholds": {
                "sum_log_or_min": 0.0,
                "perm_p_max": 0.01,
                "min_directional_share": 0.5,
                "n_permutations": N_PERM,
            },
            "rule": "PASS iff active frozen object-class anchors achieve majority directional replication (OR > 1), positive aggregate sum(log-OR) > 0, and 5,000-perm P < 0.01.",
        },
        "P8_anti_gloss_elasticity": {
            "name": "Anti-Gloss-Elasticity on Unseen Post-1977 Faces (Within-Slot Shuffle)",
            "thresholds": {
                "sangam_collapse_p_max": 0.01,
                "object_collapse_p_max": 0.01,
                "combined_collapse_p_max": 0.01,
                "n_permutations": N_PERM,
            },
            "rule": "PASS iff 5,000 within-slot family shuffles collapse Sangam hits (P < 0.01) AND object-alignment sum(log-OR) (P < 0.01) on unseen faces.",
        },
    }

    payload = {
        "metadata": {
            "vault_name": "Indus_Script_Key8_Knife4_Prospective_PreRegistration_v1",
            "protocol_version": PROTOCOL_VERSION,
            "freeze_date_utc": FREEZE_DATE_UTC,
            "rng_seed": RNG_SEED,
            "n_permutations": N_PERM,
            "lexicon_total_signs": len(lexicon_272),
            "tier_counts": {
                "Tier1_Ironclad": tier_counts["Tier1_Ironclad"],
                "Tier2_Strong": tier_counts["Tier2_Strong"],
                "Tier3_Provisional": tier_counts["Tier3_Provisional"],
            },
            "target_prospective_corpora": [
                "Andreas Fuls (2022/2023), Corpus of Indus Inscriptions (ICIT; ~1,500+ post-1977 excavations: HARP Harappa, Dholavira, Rakhigarhi, Farmana, Bagasra, Shikarpur, Kanmer, Oman/Gulf)",
                "CISI Vol. 3.2 / 3.3 (Parpola, Pande & Koskikallio)",
                "Steffen Terp Laursen (April 2026) Bahrain / Dilmun Indus-script tokens",
            ],
        },
        "predictions_p1_to_p8": predictions_p1_to_p8,
        "lexicon_272": dict(sorted(lexicon_272.items())),
        "sign_sets": sign_sets,
        "sangam_controls": sangam_controls,
        "m77_to_wells_crosswalk": m77_crosswalk,
        "seen_corpus_fingerprints": seen_fp,
    }

    # Write canonical deterministic JSON
    canonical_json = json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    OUT_JSON.write_text(canonical_json, encoding="utf-8")
    print(f"  Wrote canonical frozen key: {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size:,} bytes)")

    # 6. Compute deterministic SHA-256 manifest
    manifest_targets = [
        OUT_JSON,
        TIERED_LEX_PATH,
        DECODED_K8_PATH,
        EVAL_SCRIPT_PATH,
        FREEZE_SCRIPT_PATH,
        CORPUS_R3_PATH,
    ]
    manifest_lines = []
    hashes = {}
    for p in manifest_targets:
        rel = p.relative_to(ROOT).as_posix()
        if p.exists():
            digest = sha256_file(p)
            hashes[rel] = digest
            manifest_lines.append(f"{digest}  {rel}")
        else:
            hashes[rel] = "MISSING"
            manifest_lines.append(f"MISSING  {rel}")

    OUT_MANIFEST.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")
    print(f"  Wrote SHA-256 manifest:     {OUT_MANIFEST.relative_to(ROOT)}")
    for line in manifest_lines:
        print(f"    {line}")

    # 7. Write publication-ready Pre-Registration Protocol Markdown
    write_protocol_md(hashes, payload)
    print(f"  Wrote protocol guide:       {OUT_PROTOCOL.relative_to(ROOT)}")
    print("=" * 78)
    print("FREEZE COMPLETE. Verify anytime with: sha256sum -c work_data/knives/prereg_manifest_sha256.txt")


def write_protocol_md(hashes: dict[str, str], payload: dict) -> None:
    meta = payload["metadata"]
    sfp = payload["seen_corpus_fingerprints"]
    sc = payload["sangam_controls"]
    key_rel = "work_data/knives/prereg_frozen_key_v1.json"
    lex_rel = "work_data/gap3/gap3a_tiered_lexicon_272.csv"
    cor_rel = "work_data/key8c/decoded_key8_corpus.csv"
    ev_rel = "work_scripts/knife4_prospective_eval.py"
    fr_rel = "work_scripts/knife4_freeze_prereg.py"
    r3_rel = "work_data/reader_v3/corpus_soundfree_readings.csv"

    md = f"""# Knife 4 — Cryptographically Hash-Frozen Prospective Pre-Registration Protocol (v{meta['protocol_version']})

**Freeze Date (UTC):** `{meta['freeze_date_utc']}`
**Model Frozen:** Key #8 Proto-Dravidian Indus Script Decipherment (`272` locked signs: `89` Tier-1 Ironclad, `101` Tier-2 Strong, `82` Tier-3 Provisional)
**Deterministic RNG Seed:** `{meta['rng_seed']}` | **Permutations:** `{meta['n_permutations']:,}`
**Prospective Target Corpora (NEVER seen prior to freeze):**
1. Andreas Fuls (2022/2023), *Corpus of Indus Inscriptions* (ICIT — 5,509 inscriptions including ~1,500+ strictly post-1977 excavations: HARP Harappa, Dholavira, Rakhigarhi, Farmana, Bagasra, Shikarpur, Kanmer, Oman/Gulf)
2. *Corpus of Indus Seals and Inscriptions* (CISI) Vol. 3.2 & 3.3
3. Steffen Terp Laursen (April 2026) Bahrain / Dilmun Indus-script tokens

---

## 1. Cryptographic Integrity Manifest (`SHA-256`)

Every core artifact—the complete 272-sign decipherment key, the tiered lexicon, the exact pre-1977 "already-seen" deduplication corpus, and the blind evaluator script—is locked by the following SHA-256 digests (stored in `work_data/knives/prereg_manifest_sha256.txt`):

| Artifact | SHA-256 Digest | Role |
| :--- | :--- | :--- |
| `{key_rel}` | `{hashes.get(key_rel, '')}` | Complete canonical frozen decipherment key, thresholds, 50/212 Sangam & 30 Prakrit controls, and seen-corpus quarantine table |
| `{lex_rel}` | `{hashes.get(lex_rel, '')}` | Frozen 272-sign Tier-1 (`89`) / Tier-2 (`101`) / Tier-3 (`82`) lexicon CSV |
| `{cor_rel}` | `{hashes.get(cor_rel, '')}` | Exact pre-1977 seen-corpus deduplication fingerprint (Lipi + Mahadevan 1977) |
| `{ev_rel}` | `{hashes.get(ev_rel, '')}` | Turnkey blind prospective evaluator (auto-verifies SHA-256 before scoring) |
| `{fr_rel}` | `{hashes.get(fr_rel, '')}` | Deterministic vault builder script |
| `{r3_rel}` | `{hashes.get(r3_rel, '')}` | Full pre-1977 Lipi + Mahadevan 1977 intact/damaged reading inventory |

**Quarantine Fingerprint Scope Embedded in Vault:**
- `{sfp['n_seen_cisi_and_excavation_ids']:,}` normalized pre-1977 CISI & excavation IDs
- `{sfp['n_seen_site_sign_pairs']:,}` normalized pre-1977 `(site, sign_sequence)` pairs (checked in both forward and reversed reading orders)

Any incoming post-1977 record matching ANY pre-1977 CISI/excavation ID OR `(site, signs)` pair is strictly quarantined and excluded before scoring `P1`–`P8`.

---

## 2. The 8 Frozen Pre-Registered Quantitative Predictions (`P1`–`P8`)

All thresholds below are mathematically locked inside `prereg_frozen_key_v1.json` **before** a single post-1977 inscription touches the evaluation machine:

| ID | Prediction | Exact Pass Criteria | Null / Test |
| :--- | :--- | :--- | :--- |
| **P1** | **Token & Whole-Face Coverage** | Tier-1 (89 signs) ≥ **70.0%** tokens; Tier-1+2 (190 signs) ≥ **85.0%** tokens; Full 272 ≥ **90.0%** intact tokens; Full 272 100%-decoded whole faces ≥ **75.0%** | Strictly-new intact Wells-mapped faces |
| **P2** | **SOV Head-Final Syntax & Postposition `060`** | Modifier-before-Head ≥ **88.0%** (`P < 0.01`); `HEAD + 060` postposition ≥ **85.0%** (`P < 0.01`); Closing-role edge finality ≥ **85.0%** (`P < 0.01`) | Exact one-sided binomial vs 50/50 order |
| **P3** | **Base-12 *Kalam* Cup Metrology** | Cup-measure strokes (`001–006`/`031–036`/`013–016` + `700`) strictly in `{{1, 2, 3, 4, 6}}` ≥ **95.0%**; `5`-cup rate ≤ **2.0%**; exact binomial `P < 0.01` | Exact binomial vs uniform `1..6` (`p₀ = 5/6`; power floor `n ≥ 26`) |
| **P4** | **Physical Carved Seal Area by Rank** | Elite-titled square seals physically larger (`mm²`) than Subordinate-titled square seals (`MWU one-sided P < 0.05`) | Mann-Whitney U + 5,000-perm median diff (active if `n_elite ≥ 10` & `n_sub ≥ 10`) |
| **P5** | **Multi-Face Double-Entry Accounting** | Intact non-identical 2-face tablets in `{{WHO/OFFICE, MEASURE/RATION}}` split `[WHO/OFFICE] \\|\\| [MEASURE/RATION]` ≥ **70.0%** (`P < 0.01`) | 5,000-perm pooled-pair & re-pair shuffle (active if `n ≥ 5`) |
| **P6** | **Pure-Dravidian Sangam Generalization** | Post-1977 bigrams hit frozen **{sc['n_frozen_50_pure_dravidian']}** pure-Dravidian Sangam compounds above 5,000-shuffle null (`P < 0.01`) AND hit **0** of **{sc['n_frozen_30_prakrit_controls']}** Prakrit/Sanskrit controls | 5,000 family-to-root shuffles preserving corpus bigram frequencies |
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
git add work_data/knives/prereg_frozen_key_v1.json \
        work_data/knives/prereg_manifest_sha256.txt \
        work_data/knives/knife4_prereg_protocol.md \
        work_scripts/knife4_freeze_prereg.py \
        work_scripts/knife4_prospective_eval.py
git commit -m "Knife 4: Cryptographically freeze prospective pre-registration vault v1.0.0"
git tag -a prereg-knife4-v1.0.0 -m "Pre-Fuls 2022/2023 prospective pre-registration freeze (SHA-256 locked)"
git push origin HEAD --tags
```
Optionally publish a GitHub Release attached to `prereg-knife4-v1.0.0` with `prereg_manifest_sha256.txt` and `prereg_frozen_key_v1.json` uploaded as release assets (GitHub timestamps the release immutably via public transparency logs).

### Step C — Zenodo DOI & OSF Pre-Registration (40 seconds)
1. **Zenodo (Permanent Mintable DOI):** Go to [zenodo.org/uploads/new](https://zenodo.org/uploads/new) -> upload `prereg_frozen_key_v1.json`, `prereg_manifest_sha256.txt`, `knife4_prereg_protocol.md`, and `knife4_prospective_eval.py` -> select Resource Type *Other / Pre-registration* -> paste the SHA-256 of `prereg_frozen_key_v1.json` (`{hashes.get(key_rel, '')}`) into the Description -> click **Publish**. You receive a permanent, time-stamped DOI in 30 seconds.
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
python3 work_scripts/knife4_prospective_eval.py \\
  --input path/to/fuls_2023_icit.csv \\
  --corpus-name "Fuls_2023_ICIT_Post1977" \\
  --out-json work_data/knives/knife4_prospective_fuls2023.json \\
  --out-md   work_data/knives/knife4_prospective_fuls2023.md
```

**What happens automatically:**
1. Recomputes SHA-256 of `prereg_frozen_key_v1.json` and verifies it matches `prereg_manifest_sha256.txt` byte-for-byte (aborts on any mismatch).
2. Ingests ICIT / CISI / CSV / TSV / JSON records, parses `dimensions_mm` and sign sequences (Wells 3-digit or `M`-prefixed Mahadevan), and separates intact vs damaged faces.
3. Quarantines every record whose CISI/excavation ID OR normalized `(site, signs)` (forward or reversed) appeared in pre-1977 Lipi or Mahadevan 1977.
4. Scores all 8 pre-registered tests (`P1`–`P8`) with 5,000 deterministic seeded permutations (`seed={meta['rng_seed']}`) and writes a tamper-evident JSON + Markdown scorecard stamped with the input file's SHA-256 and the verified key's SHA-256.

**Validation Dry-Run Command (Existing M77 Holdout — explicitly flagged NOT prospective):**
```bash
python3 work_scripts/knife4_prospective_eval.py --dry-run-m77
```
"""
    OUT_PROTOCOL.write_text(md, encoding="utf-8")


if __name__ == "__main__":
    main()
