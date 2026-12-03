#!/usr/bin/env python3
"""
Knife 4 — Turnkey Cryptographically Verified Prospective Blind Evaluator.

Verifies the SHA-256 integrity of work_data/knives/prereg_frozen_key_v1.json against
work_data/knives/prereg_manifest_sha256.txt BEFORE scoring any inscription, ingests
ANY post-1977 inscription table (CSV / TSV / JSON / JSONL + Fuls 2022/2023 ICIT
helper parser), strictly quarantines every inscription seen in pre-1977 Lipi or
Mahadevan 1977 (by CISI/excavation ID OR normalized site+signs forward/reversed),
runs all 8 frozen pre-registered quantitative tests (P1-P8) with 5,000 seeded
permutations, and outputs a tamper-evident JSON + Markdown verdict scorecard.

Validation self-test mode:
  python3 work_scripts/knife4_prospective_eval.py --dry-run-m77
  (Explicitly stamped as validation-only on the existing 563 unseen Mahadevan holdout
  faces — NOT a prospective post-1977 test!)

Prospective post-1977 mode (e.g., Fuls 2022/2023 ICIT):
  python3 work_scripts/knife4_prospective_eval.py --input fuls2023.csv --corpus-name Fuls_2023_ICIT
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import binomtest, fisher_exact, mannwhitneyu

ROOT = Path(__file__).resolve().parent.parent
KNIVES_DIR = ROOT / "work_data" / "knives"
DEFAULT_KEY_PATH = KNIVES_DIR / "prereg_frozen_key_v1.json"
DEFAULT_MANIFEST_PATH = KNIVES_DIR / "prereg_manifest_sha256.txt"
CORPUS_R3_PATH = ROOT / "work_data" / "reader_v3" / "corpus_soundfree_readings.csv"
MAH_PARSED_PATH = ROOT / "work_data" / "mahadevan_parsed.csv"

EMPTY_TOKENS = {"", "-", "--", "- -", "nan", "none", "null", "n/a", "?"}


# =============================================================================
# 1. CRYPTOGRAPHIC VERIFICATION & NORMALIZATION HELPERS
# =============================================================================
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_prereg_integrity(key_path: Path, manifest_path: Path, allow_unverified: bool = False) -> dict[str, Any]:
    """Verify SHA-256 of the frozen pre-registration vault against the manifest before scoring."""
    actual_key_sha = sha256_file(key_path)
    self_path = Path(__file__).resolve()
    actual_eval_sha = sha256_file(self_path)

    manifest_entries: dict[str, str] = {}
    if manifest_path.exists():
        for line in manifest_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) == 2:
                manifest_entries[parts[1].strip()] = parts[0].strip()

    try:
        key_rel = key_path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        key_rel = key_path.name
    try:
        eval_rel = self_path.relative_to(ROOT).as_posix()
    except ValueError:
        eval_rel = self_path.name

    expected_key_sha = manifest_entries.get(key_rel)
    expected_eval_sha = manifest_entries.get(eval_rel)

    key_verified = (expected_key_sha is not None) and (actual_key_sha == expected_key_sha)
    eval_verified = (expected_eval_sha is not None) and (actual_eval_sha == expected_eval_sha)

    info = {
        "manifest_path": manifest_path.relative_to(ROOT).as_posix() if manifest_path.is_relative_to(ROOT) else str(manifest_path),
        "key_path": key_rel,
        "key_sha256_actual": actual_key_sha,
        "key_sha256_expected": expected_key_sha,
        "key_hash_verified": key_verified,
        "evaluator_sha256_actual": actual_eval_sha,
        "evaluator_sha256_expected": expected_eval_sha,
        "evaluator_hash_verified": eval_verified,
        "status": "VERIFIED" if (key_verified and eval_verified) else ("KEY_VERIFIED_ONLY" if key_verified else "UNVERIFIED"),
    }

    if not key_verified:
        msg = (
            f"[INTEGRITY ERROR] Frozen key SHA-256 mismatch!\n"
            f"  Expected ({key_rel}): {expected_key_sha}\n"
            f"  Actual:                {actual_key_sha}"
        )
        if allow_unverified:
            print(msg + "\n  Proceeding ONLY because --allow-unverified was explicitly passed.", file=sys.stderr)
        else:
            print(msg + "\n  Refusing to score. Re-run knife4_freeze_prereg.py or verify manifest.", file=sys.stderr)
            raise SystemExit(2)

    return info


def norm_id(s: str) -> str:
    t = str(s or "").strip()
    if t.lower() in EMPTY_TOKENS:
        return ""
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return re.sub(r"[^A-Za-z0-9]+", "", t).upper()


def norm_site(s: str) -> str:
    t = str(s or "").strip().lower()
    if t in EMPTY_TOKENS:
        return ""
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = re.sub(r"[^a-z0-9]+", "", t)
    aliases = {
        "md": "mohenjodaro", "mohenjodaro": "mohenjodaro", "mjd": "mohenjodaro",
        "h": "harappa", "har": "harappa", "harappa": "harappa",
        "c": "chanhudaro", "chd": "chanhudaro", "chanhudaro": "chanhudaro",
        "l": "lothal", "lothal": "lothal",
        "k": "kalibangan", "klb": "kalibangan", "kalibangan": "kalibangan",
        "bnw": "banawali", "banawali": "banawali",
        "dhl": "dholavira", "dholavira": "dholavira",
        "rgr": "rakhigarhi", "rakhigarhi": "rakhigarhi",
        "frm": "farmana", "farmana": "farmana",
        "bgs": "bagasra", "bagasra": "bagasra",
        "skp": "shikarpur", "shikarpur": "shikarpur",
        "kmr": "kanmer", "kanmer": "kanmer",
        "blk": "balakot", "balakot": "balakot",
        "ald": "allahdino", "allahdino": "allahdino",
        "agr": "alamgirpur", "alamgirpur": "alamgirpur",
        "amri": "amri", "kdi": "kotdiji", "kotdiji": "kotdiji",
        "nsh": "nausharo", "nausharo": "nausharo",
        "mrg": "mehrgarh", "mehrgarh": "mehrgarh",
        "rpr": "ropar", "ropar": "ropar", "rupnagar": "ropar",
        "skt": "surkotada", "surkotada": "surkotada",
        "dmk": "desalpur", "desalpur": "desalpur",
        "bh": "bahrain", "bahrain": "bahrain",
        "flk": "failaka", "failaka": "failaka",
        "ur": "ur", "raj": "rasaljinz", "rasaljinz": "rasaljinz",
        "oman": "oman", "gulf": "gulf", "abroad": "abroad",
    }
    return aliases.get(t, t)


def strip_diacritics(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("ḵ", "k").replace("ḥ", "h").replace("ṃ", "m").replace("ṅ", "n").replace("ñ", "n")
    return re.sub(r"[^a-z]", "", s)


def norm_phon(s: str) -> str:
    return re.sub(r"([a-z])\1+", r"\1", strip_diacritics(s))


def dravidian_sandhi_joins_frozen(a: str, b: str) -> set[str]:
    """Frozen Old Tamil / Tolkappiyam compound sandhi rules (exact Key #7B/#8B spec)."""
    a0 = strip_diacritics(a)
    b0 = strip_diacritics(b)
    if not a0 or not b0:
        return set()
    V = set("aeiou")
    raw = {a0 + b0}
    if b0[0] in ("k", "c", "t", "p", "m", "n"):
        raw.add(a0 + b0[0] + b0)
    if a0[-1] in ("i", "e", "y") and b0[0] in V:
        raw.add(a0 + "y" + b0)
    if a0[-1] in ("u", "a", "o") and b0[0] in V:
        raw.add(a0 + "v" + b0)
    if a0.endswith("u") and len(a0) >= 3 and b0[0] in V:
        raw.add(a0[:-1] + b0)
    if a0.endswith("am") and len(a0) >= 4 and b0[0] not in V:
        stem = a0[:-1]
        raw.add(stem + b0)
        if b0[0] in ("k", "c", "t", "p"):
            raw.add(stem + b0[0] + b0)
        raw.add(stem + "tt" + b0)
    if a0.endswith("l") and b0.startswith("m"):
        raw.add(a0[:-1] + "n" + b0)
    if a0 == "iru" and b0[0] in V:
        raw.add("ir" + b0)
    if b0 == "iru" and a0[-1] not in V:
        raw.add(a0 + "ir")
    if a0 == "mu" and b0[0] in V:
        raw.add("muv" + b0)
    if a0 == "ai":
        if b0[0] in ("p", "m"):
            raw.add("aim" + b0)
        elif b0[0] in ("t", "n", "k"):
            raw.add("ain" + b0)
    if a0 == "nal" and b0[0] in ("m", "n", "t"):
        raw.add("nan" + b0)
        if b0[0] == "t":
            raw.add("nat" + b0)
    if len(a0) >= 4 and a0.endswith(("tu", "ru")) and a0[-3] in V:
        c = a0[-2]
        dbl_stem = a0[:-1] + c + "u"
        raw.add(dbl_stem + b0)
        if b0[0] in ("k", "c", "t", "p"):
            raw.add(dbl_stem + b0[0] + b0)
        if b0[0] in V:
            raw.add(a0[:-1] + c + b0)
    if a0.endswith("l") and len(a0) >= 2 and b0[0] in ("k", "c", "t", "p"):
        raw.add(a0[:-1] + "r" + b0)
        raw.add(a0[:-1] + "t" + b0)
    if a0.endswith("l") and len(a0) <= 3 and b0[0] in V:
        raw.add(a0 + "l" + b0)
    return {norm_phon(x) for x in raw}


def emp_p_ge(obs: float, arr: np.ndarray) -> float:
    return float((np.sum(arr >= obs - 1e-12) + 1) / (len(arr) + 1))


def z_score(obs: float, arr: np.ndarray) -> float:
    sd = float(np.std(arr))
    return float((obs - float(np.mean(arr))) / sd) if sd > 1e-12 else 0.0


# =============================================================================
# 2. UNIVERSAL INGESTOR + FULS 2022/2023 ICIT PARSER
# =============================================================================
def parse_dimensions_mm(dim_str: Any = "", h_val: Any = "", v_val: Any = "", area_val: Any = "") -> tuple[float, float, float]:
    """Parse Fuls ICIT 'dimensions_mm' (e.g. '25.4 x 25.4 x 6.2', '28x28 mm') or numeric columns."""
    h_mm = v_mm = area_mm2 = 0.0
    try:
        if h_val not in (None, "") and str(h_val).strip().lower() not in EMPTY_TOKENS:
            h_mm = float(h_val)
    except ValueError:
        pass
    try:
        if v_val not in (None, "") and str(v_val).strip().lower() not in EMPTY_TOKENS:
            v_mm = float(v_val)
    except ValueError:
        pass
    try:
        if area_val not in (None, "") and str(area_val).strip().lower() not in EMPTY_TOKENS:
            area_mm2 = float(area_val)
    except ValueError:
        pass

    if (h_mm <= 0 or v_mm <= 0) and dim_str not in (None, ""):
        nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", str(dim_str))]
        if len(nums) >= 2:
            h_mm, v_mm = nums[0], nums[1]
        elif len(nums) == 1 and area_mm2 <= 0:
            # Square single side dimension
            h_mm = v_mm = nums[0]

    if area_mm2 <= 0 and h_mm > 0 and v_mm > 0:
        area_mm2 = h_mm * v_mm
    return h_mm, v_mm, area_mm2


def parse_signs(raw_signs: Any, m77_crosswalk: dict[str, str]) -> tuple[list[str], list[str], bool, int]:
    """
    Parse ICIT / Wells / Mahadevan sign strings into canonical tokens.
    Returns: (all_tokens, wells_tokens_for_scoring, has_damage_marker, n_default_824)
    """
    if raw_signs is None:
        return [], [], True, 0
    if isinstance(raw_signs, list):
        raw_parts = [str(x).strip() for x in raw_signs]
    else:
        s = str(raw_signs).strip()
        s = s.strip("+").strip()
        raw_parts = re.split(r"[\s,\-+|/]+", s)

    all_toks = []
    wells_toks = []
    has_damage = False
    n_default_824 = 0
    for part in raw_parts:
        t = part.strip()
        if not t:
            continue
        if t in {"000", "0", "?", "??", "...", "[...]", "[]", "DAM", "LOST"} or t.startswith("["):
            has_damage = True
            continue
        if t in {"824a", "824b"}:
            all_toks.append(t)
            wells_toks.append(t)
            continue
        if t.isdigit():
            z = t.zfill(3)
            if z == "000":
                has_damage = True
                continue
            if z == "824":
                all_toks.append("824a")
                wells_toks.append("824a")
                n_default_824 += 1
            else:
                all_toks.append(z)
                wells_toks.append(z)
            continue
        # Handle M-prefixed Mahadevan sign codes via frozen crosswalk
        m_match = re.fullmatch(r"[Mm](\d+)", t)
        if m_match:
            mkey = f"M{int(m_match.group(1))}"
            mapped = m77_crosswalk.get(mkey)
            if mapped:
                if mapped == "824":
                    all_toks.append("824a")
                    wells_toks.append("824a")
                    n_default_824 += 1
                else:
                    all_toks.append(mapped)
                    wells_toks.append(mapped)
            else:
                all_toks.append(f"X{m_match.group(1)}")
            continue
        # Preserve unmapped/unknown token (e.g. X393)
        all_toks.append(t.upper())

    return all_toks, wells_toks, has_damage, n_default_824


def normalize_object_kind(raw_kind: str, raw_type: str = "", raw_material: str = "") -> str:
    """Normalize diverse catalogue object-type labels into canonical evaluation buckets."""
    combined = f"{raw_kind} {raw_type}".strip().lower()
    mat = str(raw_material or "").strip().lower()
    if "copper" in combined or "ctab" in combined or (mat == "copper" and ("tab" in combined or "plate" in combined)):
        return "copper tablets"
    if mat == "copper" or "axe" in combined or "blade" in combined or "celt" in combined or "chisel" in combined or "impl" in combined:
        return "copper implements"
    if "sealing" in combined or "tag" in combined or "bulla" in combined or "impression" in combined or "seal_imp" in combined:
        return "tags and sealings"
    if "tablet" in combined or "mtab" in combined or "btab" in combined or "tab:" in combined or "miniature" in combined or "prism" in combined:
        return "tablets"
    if "pot" in combined or "vessel" in combined or "jar" in combined or "sherd" in combined or "graffit" in combined or "ceramic" in combined:
        return "pots"
    if "seal" in combined or "stamp" in combined or "cylinder" in combined or "token" in combined:
        return "seals"
    if "bangle" in combined or "ban" in combined:
        return "bangles"
    return "other objects"


def extract_object_id_and_face(record_id: str, obj_id_raw: str, face_raw: str) -> tuple[str, str]:
    """Derive canonical base object ID and face label from ICIT/CISI/Lipi IDs."""
    rid = str(record_id or "").strip()
    oid = str(obj_id_raw or "").strip()
    fnum = str(face_raw or "").strip()
    if oid and oid.lower() not in EMPTY_TOKENS:
        return oid, (fnum if fnum and fnum.lower() not in EMPTY_TOKENS else "1")
    # Split patterns like ICIT-1234.a, 1020.1, H-1657-A, M-123_2
    m = re.match(r"^(.+?)[._]([A-Za-z0-9]{1,2})$", rid)
    if m:
        return m.group(1), (fnum if fnum and fnum.lower() not in EMPTY_TOKENS else m.group(2))
    return rid, (fnum if fnum and fnum.lower() not in EMPTY_TOKENS else "1")


def _first_nonempty(row: dict[str, Any], candidates: list[str]) -> str:
    lower_map = {k.lower().strip(): v for k, v in row.items()}
    for c in candidates:
        val = lower_map.get(c.lower())
        if val is not None and str(val).strip() != "" and str(val).strip().lower() not in EMPTY_TOKENS:
            return str(val).strip()
    return ""


def parse_icit_record(row: dict[str, Any], idx: int, m77_crosswalk: dict[str, str]) -> dict[str, Any]:
    """Parse a single record from Fuls 2022/2023 ICIT or any standard CSV/TSV/JSON inscription table."""
    icit_id = _first_nonempty(row, ["ICIT-ID", "icit_id", "icit", "id", "text_id", "record_id"]) or f"REC_{idx}"
    cisi_id = _first_nonempty(row, ["CISI-ID", "cisi_id", "cisi", "ref_id", "catalogue_id"])
    exc_id = _first_nonempty(row, ["excavation_id", "excavation-idno", "exc_id", "field_no", "museum_id"])
    obj_raw = _first_nonempty(row, ["object_id", "stone_id", "artifact_id", "obj_id"])
    face_raw = _first_nonempty(row, ["face", "side", "face_num", "sideline"])
    site = _first_nonempty(row, ["site", "provenance", "location", "findspot_site"])
    obj_type_raw = _first_nonempty(row, ["object_type", "type", "lipi_type", "cls", "artifact_type"])
    obj_kind_raw = _first_nonempty(row, ["object_kind", "kind", "class", "category"])
    material = _first_nonempty(row, ["material", "mat"])
    symbol = _first_nonempty(row, ["symbol", "icon", "motif", "animal", "stand_type", "iconography"])
    reverse_imp = _first_nonempty(row, ["reverse_impression", "reverse", "back_impression"])
    dim_str = _first_nonempty(row, ["dimensions_mm", "dimensions", "size_mm", "dims"])
    h_raw = _first_nonempty(row, ["h_mm", "height_mm", "horizontal(mm)", "length_mm", "width_mm"])
    v_raw = _first_nonempty(row, ["v_mm", "vertical(mm)", "breadth_mm"])
    area_raw = _first_nonempty(row, ["area_mm2", "area"])
    pres_raw = _first_nonempty(row, ["preservation", "condition", "status"])
    intact_raw = _first_nonempty(row, ["intact", "complete", "is_complete"])
    signs_raw = _first_nonempty(row, ["signs", "sign_sequence", "reading_order_text", "text", "icit_signs", "wells_signs"])

    all_toks, wells_toks, has_dmg_tok, n_def_824 = parse_signs(signs_raw, m77_crosswalk)
    h_mm, v_mm, area_mm2 = parse_dimensions_mm(dim_str, h_raw, v_raw, area_raw)
    obj_id, face_num = extract_object_id_and_face(icit_id, obj_raw, face_raw)
    object_kind = normalize_object_kind(obj_kind_raw or obj_type_raw, obj_type_raw, material)

    # Intactness determination
    intact = not has_dmg_tok
    if intact_raw:
        ir = intact_raw.lower()
        if ir in {"false", "0", "no", "n", "damaged", "broken", "incomplete", "fragment"}:
            intact = False
    if pres_raw:
        pr = pres_raw.lower()
        if any(w in pr for w in ("frag", "damag", "broken", "incomp", "lost", "partial")):
            intact = False

    # Dedup canonical sequence (824a/824b -> 824)
    dedup_seq = "-".join("824" if t in {"824a", "824b"} else t for t in wells_toks)
    dedup_seq_rev = "-".join(reversed(dedup_seq.split("-"))) if dedup_seq else ""

    return {
        "record_id": icit_id,
        "cisi_id": cisi_id,
        "excavation_id": exc_id,
        "obj_id": obj_id,
        "face_num": face_num,
        "site": site,
        "site_norm": norm_site(site),
        "object_kind": object_kind,
        "object_type_raw": obj_type_raw,
        "material": material.lower(),
        "symbol": symbol,
        "reverse_impression": reverse_imp.lower(),
        "h_mm": h_mm,
        "v_mm": v_mm,
        "area_mm2": area_mm2,
        "intact": intact,
        "all_toks": all_toks,
        "toks": wells_toks,
        "dedup_seq": dedup_seq,
        "dedup_seq_rev": dedup_seq_rev,
        "n_default_824": n_def_824,
    }


def parse_fuls_icit_text_block(raw_text: str, m77_crosswalk: dict[str, str]) -> list[dict[str, Any]]:
    """Helper parser for raw tab- or pipe-delimited Fuls 2022/2023 ICIT catalogue lines."""
    records = []
    header = ["ICIT-ID", "CISI-ID", "site", "object_type", "signs", "dimensions_mm"]
    for idx, line in enumerate(raw_text.splitlines()):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        sep = "\t" if "\t" in line else "|"
        parts = [p.strip() for p in line.split(sep)]
        if idx == 0 and any("icit" in p.lower() or "signs" in p.lower() for p in parts):
            header = parts
            continue
        row = {header[i]: parts[i] for i in range(min(len(header), len(parts)))}
        records.append(parse_icit_record(row, idx, m77_crosswalk))
    return records


def load_input_table(input_path: Path, m77_crosswalk: dict[str, str]) -> list[dict[str, Any]]:
    """Ingest CSV, TSV, JSON, JSONL, or pipe-delimited ICIT text tables."""
    suffix = input_path.suffix.lower()
    raw_rows: list[dict[str, Any]] = []
    if suffix == ".json":
        obj = json.loads(input_path.read_text(encoding="utf-8"))
        if isinstance(obj, list):
            raw_rows = obj
        elif isinstance(obj, dict):
            for k in ("inscriptions", "records", "faces", "data", "items"):
                if k in obj and isinstance(obj[k], list):
                    raw_rows = obj[k]
                    break
            if not raw_rows:
                raise ValueError(f"Unsupported JSON structure in {input_path}")
    elif suffix == ".jsonl":
        for line in input_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                raw_rows.append(json.loads(line))
    elif suffix in {".tsv", ".tab"}:
        with input_path.open(encoding="utf-8") as f:
            raw_rows = list(csv.DictReader(f, delimiter="\t"))
    elif suffix == ".txt":
        return parse_fuls_icit_text_block(input_path.read_text(encoding="utf-8"), m77_crosswalk)
    else:
        # Auto-detect delimiter (CSV vs TSV)
        sample = input_path.read_text(encoding="utf-8")[:4096]
        delim = "\t" if sample.count("\t") > sample.count(",") else ","
        with input_path.open(encoding="utf-8") as f:
            raw_rows = list(csv.DictReader(f, delimiter=delim))

    return [parse_icit_record(r, i, m77_crosswalk) for i, r in enumerate(raw_rows)]


def load_dry_run_m77_holdout(m77_crosswalk: dict[str, str]) -> list[dict[str, Any]]:
    """Load the existing 563 unseen Mahadevan 1977 holdout faces for validation-only self-test."""
    mah_meta = {}
    if MAH_PARSED_PATH.exists():
        with MAH_PARSED_PATH.open(encoding="utf-8") as f:
            for idx, r in enumerate(csv.DictReader(f)):
                mah_meta[str(idx)] = r

    records = []
    with CORPUS_R3_PATH.open(encoding="utf-8") as f:
        for i, r in enumerate(csv.DictReader(f)):
            if r["catalogue"] == "Lipi" or r["partnered"] != "False" or r["intact"] != "True":
                continue
            mm = mah_meta.get(r["id"], {})
            tnum = mm.get("textnum", r["id"])
            row = {
                "ICIT-ID": f"M77-{r['id']}",
                "CISI-ID": f"M-{tnum}",
                "object_id": f"M:{tnum}",
                "face": mm.get("sideline", "1"),
                "site": r["site"],
                "object_kind": r["object_kind"],
                "object_type": mm.get("cls", r["object_kind"]),
                "signs": r["signs"],
                "intact": r["intact"],
            }
            rec = parse_icit_record(row, i, m77_crosswalk)
            if rec["toks"]:
                records.append(rec)
    return records


# =============================================================================
# 3. STRICT PRE-1977 QUARANTINE ENGINE
# =============================================================================
def quarantine_seen_records(records: list[dict[str, Any]], seen_fp: dict[str, Any], skip_quarantine: bool = False) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Strictly remove every record matching ANY pre-1977 Lipi or Mahadevan 1977 ID or (site, signs)."""
    if skip_quarantine:
        intact = [r for r in records if r["intact"] and r["toks"]]
        return records, {
            "quarantine_applied": False,
            "reason": "VALIDATION_DRY_RUN_M77_HOLDOUT_NOT_PROSPECTIVE",
            "total_ingested": len(records),
            "quarantined_by_id": 0,
            "quarantined_by_site_signs_fwd": 0,
            "quarantined_by_site_signs_rev": 0,
            "quarantined_total": 0,
            "strictly_new_total": len(records),
            "strictly_new_intact_faces": len(intact),
            "strictly_new_damaged_or_empty_faces": len(records) - len(intact),
        }

    seen_ids = set(seen_fp["seen_ids_sorted"])
    seen_ss = set(seen_fp["seen_site_signs_sorted"])

    q_id = q_fwd = q_rev = 0
    kept = []
    q_samples = []

    for r in records:
        cand_ids = [norm_id(r["cisi_id"]), norm_id(r["excavation_id"]), norm_id(r["record_id"])]
        hit_id = next((cid for cid in cand_ids if cid and cid in seen_ids), "")
        if hit_id:
            q_id += 1
            if len(q_samples) < 15:
                q_samples.append({"record_id": r["record_id"], "reason": f"SEEN_ID:{hit_id}"})
            continue
        ss_fwd = f"{r['site_norm']}|{r['dedup_seq']}" if (r["site_norm"] and r["dedup_seq"]) else ""
        if ss_fwd and ss_fwd in seen_ss:
            q_fwd += 1
            if len(q_samples) < 15:
                q_samples.append({"record_id": r["record_id"], "reason": f"SEEN_SITE_SIGNS:{ss_fwd}"})
            continue
        ss_rev = f"{r['site_norm']}|{r['dedup_seq_rev']}" if (r["site_norm"] and r["dedup_seq_rev"]) else ""
        if ss_rev and len(r["toks"]) >= 2 and ss_rev in seen_ss:
            q_rev += 1
            if len(q_samples) < 15:
                q_samples.append({"record_id": r["record_id"], "reason": f"SEEN_SITE_SIGNS_REVERSED:{ss_rev}"})
            continue
        kept.append(r)

    intact_kept = [r for r in kept if r["intact"] and r["toks"]]
    report = {
        "quarantine_applied": True,
        "total_ingested": len(records),
        "quarantined_by_id": q_id,
        "quarantined_by_site_signs_fwd": q_fwd,
        "quarantined_by_site_signs_rev": q_rev,
        "quarantined_total": q_id + q_fwd + q_rev,
        "strictly_new_total": len(kept),
        "strictly_new_intact_faces": len(intact_kept),
        "strictly_new_damaged_or_empty_faces": len(kept) - len(intact_kept),
        "quarantined_examples": q_samples,
    }
    return kept, report


# =============================================================================
# 4. ALL 8 PRE-REGISTERED TESTS (P1-P8)
# =============================================================================
def eval_p1_coverage(intact_faces: list[dict[str, Any]], key: dict[str, Any]) -> dict[str, Any]:
    s_t1 = set(key["sign_sets"]["tier1_signs"])
    s_t12 = s_t1 | set(key["sign_sets"]["tier2_signs"])
    s_all = set(key["sign_sets"]["all_272_signs"])
    th = key["predictions_p1_to_p8"]["P1_coverage"]["thresholds"]

    n_faces = len(intact_faces)
    tot_wells = sum(len(f["toks"]) for f in intact_faces)
    tot_raw = sum(len(f["all_toks"]) for f in intact_faces)

    c_t1 = sum(1 for f in intact_faces for t in f["toks"] if t in s_t1)
    c_t12 = sum(1 for f in intact_faces for t in f["toks"] if t in s_t12)
    c_272 = sum(1 for f in intact_faces for t in f["toks"] if t in s_all)

    f_t1_100 = sum(1 for f in intact_faces if all(t in s_t1 for t in f["toks"]))
    f_t12_100 = sum(1 for f in intact_faces if all(t in s_t12 for t in f["toks"]))
    f_272_100 = sum(1 for f in intact_faces if all(t in s_all for t in f["toks"]))
    f_272_100_strict_raw = sum(1 for f in intact_faces if f["all_toks"] and all(t in s_all for t in f["all_toks"]))

    pct_t1 = round(100.0 * c_t1 / max(1, tot_wells), 2)
    pct_t12 = round(100.0 * c_t12 / max(1, tot_wells), 2)
    pct_272 = round(100.0 * c_272 / max(1, tot_wells), 2)
    pct_face = round(100.0 * f_272_100 / max(1, n_faces), 2)

    passed = (
        n_faces > 0
        and pct_t1 >= th["tier1_89_token_pct_min"]
        and pct_t12 >= th["tier1_plus_2_190_token_pct_min"]
        and pct_272 >= th["full_272_token_pct_min"]
        and pct_face >= th["full_272_whole_face_100pct_min"]
    )
    return {
        "verdict": "PASS" if passed else ("UNDERPOWERED_EMPTY" if n_faces == 0 else "FAIL"),
        "n_intact_faces": n_faces,
        "total_wells_tokens": tot_wells,
        "total_raw_tokens_incl_unmapped": tot_raw,
        "tier1_89_tokens": c_t1,
        "tier1_89_token_pct": pct_t1,
        "tier1_plus_2_190_tokens": c_t12,
        "tier1_plus_2_190_token_pct": pct_t12,
        "full_272_tokens": c_272,
        "full_272_token_pct": pct_272,
        "full_272_raw_all_token_pct": round(100.0 * c_272 / max(1, tot_raw), 2),
        "tier1_100pct_faces": f_t1_100,
        "tier1_plus_2_100pct_faces": f_t12_100,
        "full_272_100pct_faces": f_272_100,
        "full_272_100pct_faces_pct": pct_face,
        "full_272_100pct_faces_strict_raw": f_272_100_strict_raw,
        "full_272_100pct_faces_strict_raw_pct": round(100.0 * f_272_100_strict_raw / max(1, n_faces), 2),
        "thresholds": th,
    }


def eval_p2_sov_syntax(intact_faces: list[dict[str, Any]], key: dict[str, Any]) -> dict[str, Any]:
    p2s = key["sign_sets"]["p2_syntax"]
    th = key["predictions_p1_to_p8"]["P2_sov_syntax"]["thresholds"]

    def dir_counts(set_a: set[str], set_b: set[str]) -> dict[str, Any]:
        fwd = rev = 0
        for f in intact_faces:
            t = f["toks"]
            for i in range(len(t) - 1):
                if t[i] in set_a and t[i + 1] in set_b:
                    fwd += 1
                elif t[i] in set_b and t[i + 1] in set_a:
                    rev += 1
        tot = fwd + rev
        p = float(binomtest(fwd, tot, 0.5, alternative="greater").pvalue) if tot > 0 else 1.0
        return {"fwd": fwd, "rev": rev, "total": tot, "fwd_pct": round(100.0 * fwd / max(1, tot), 2), "binom_p": p}

    # 1. Modifier-before-Head across frozen pairs
    mh_breakdown = {}
    tot_f = tot_r = 0
    for pair in p2s["modifier_head_pairs"]:
        d = dir_counts(set(pair["mod"]), set(pair["head"]))
        mh_breakdown[pair["name"]] = d
        tot_f += d["fwd"]
        tot_r += d["rev"]
    mh_tot = tot_f + tot_r
    mh_pct = round(100.0 * tot_f / max(1, mh_tot), 2)
    mh_p = float(binomtest(tot_f, mh_tot, 0.5, alternative="greater").pvalue) if mh_tot > 0 else 1.0

    # 2. HEAD + 060 postposition
    h060 = dir_counts(set(p2s["place_time_headers"]), set(p2s["postposition_060"]))

    # 3. Closing-role finality on multi-sign faces (len >= 2)
    closers = set(p2s["closing_role_signs"])
    c_fin = c_init = c_med = 0
    for f in intact_faces:
        t = f["toks"]
        if len(t) < 2:
            continue
        for i, s in enumerate(t):
            if s in closers:
                if i == len(t) - 1:
                    c_fin += 1
                elif i == 0:
                    c_init += 1
                else:
                    c_med += 1
    c_edge = c_fin + c_init
    c_pct = round(100.0 * c_fin / max(1, c_edge), 2)
    c_p = float(binomtest(c_fin, c_edge, 0.5, alternative="greater").pvalue) if c_edge > 0 else 1.0

    pass_mh = mh_tot > 0 and mh_pct >= th["mod_before_head_pct_min"] and mh_p < th["mod_before_head_p_max"]
    pass_060 = h060["total"] > 0 and h060["fwd_pct"] >= th["head_before_060_pct_min"] and h060["binom_p"] < th["head_before_060_p_max"]
    pass_fin = c_edge > 0 and c_pct >= th["closing_role_finality_pct_min"] and c_p < th["closing_role_finality_p_max"]

    return {
        "verdict": "PASS" if (pass_mh and pass_060 and pass_fin) else "FAIL",
        "modifier_before_head": {
            "fwd": tot_f, "rev": tot_r, "total": mh_tot,
            "fwd_pct": mh_pct, "binom_p": mh_p, "passed": pass_mh,
            "by_pair": mh_breakdown,
        },
        "head_before_060": {**h060, "passed": pass_060},
        "closing_role_finality": {
            "final": c_fin, "initial": c_init, "medial": c_med,
            "edge_total": c_edge, "final_edge_pct": c_pct,
            "binom_p": c_p, "passed": pass_fin,
        },
        "thresholds": th,
    }


def eval_p3_kalam_metrology(intact_faces: list[dict[str, Any]], key: dict[str, Any]) -> dict[str, Any]:
    p3s = key["sign_sets"]["p3_kalam_metrology"]
    th = key["predictions_p1_to_p8"]["P3_kalam_metrology"]["thresholds"]
    cup = p3s["cup_sign"]
    all_map = p3s["all_strokes_1_to_6"]
    short_map = p3s["short_strokes_1_to_6"]
    allowed = set(p3s["allowed_base12_divisors"])

    counts_all = Counter()
    counts_short = Counter()
    for f in intact_faces:
        t = f["toks"]
        for i, s in enumerate(t):
            if s != cup:
                continue
            if i > 0 and t[i - 1] in all_map:
                v = int(all_map[t[i - 1]])
                counts_all[v] += 1
                if t[i - 1] in short_map:
                    counts_short[v] += 1
            elif i + 1 < len(t) and t[i + 1] in all_map:
                v = int(all_map[t[i + 1]])
                counts_all[v] += 1
                if t[i + 1] in short_map:
                    counts_short[v] += 1

    n_tot = sum(counts_all.values())
    n_allowed = sum(c for v, c in counts_all.items() if v in allowed)
    n_five = counts_all[5]
    allowed_pct = round(100.0 * n_allowed / max(1, n_tot), 2)
    five_pct = round(100.0 * n_five / max(1, n_tot), 2)
    p_binom = float(binomtest(n_allowed, n_tot, p3s["null_prob_allowed"], alternative="greater").pvalue) if n_tot > 0 else 1.0

    rates_pass = n_tot > 0 and allowed_pct >= th["base12_divisor_pct_min"] and five_pct <= th["five_cup_rate_pct_max"]
    if n_tot == 0:
        verdict = "UNDERPOWERED_ZERO_HITS"
    elif rates_pass and p_binom < th["exact_binomial_p_max"]:
        verdict = "PASS"
    elif rates_pass and n_tot < th["min_power_n_for_p001"]:
        verdict = "UNDERPOWERED_DIRECTIONAL_PASS"
    else:
        verdict = "FAIL"

    return {
        "verdict": verdict,
        "n_cup_stroke_tokens": n_tot,
        "distribution_all_strokes": {str(k): counts_all.get(k, 0) for k in range(1, 7)},
        "distribution_short_001_006_only": {str(k): counts_short.get(k, 0) for k in range(1, 7)},
        "n_in_base12_divisors_1_2_3_4_6": n_allowed,
        "base12_divisor_pct": allowed_pct,
        "n_five_cup": n_five,
        "five_cup_rate_pct": five_pct,
        "exact_binomial_p_vs_uniform_1_to_6": p_binom,
        "min_n_for_p001_power": th["min_power_n_for_p001"],
        "thresholds": th,
    }


def eval_p4_seal_area(intact_faces: list[dict[str, Any]], key: dict[str, Any], rng: np.random.Generator) -> dict[str, Any]:
    lex = key["lexicon_272"]
    p4s = key["sign_sets"]["p4_seal_area_rank"]
    th = key["predictions_p1_to_p8"]["P4_seal_area_rank"]["thresholds"]
    n_perm = int(key["metadata"]["n_permutations"])

    ec = set(p4s["elite_closers"])
    em = set(p4s["elite_markers"])
    sc = set(p4s["subordinate_closers"])

    # Deduplicate square seals with area_mm2 > 0 by obj_id
    sq_seals = {}
    for f in intact_faces:
        if f["object_kind"] != "seals" or f["area_mm2"] <= 0:
            continue
        ot = f["object_type_raw"].upper()
        if "SEAL:R" in ot or "RECT" in ot or "CYL" in ot:
            continue
        if f["h_mm"] > 0 and f["v_mm"] > 0:
            ratio = min(f["h_mm"], f["v_mm"]) / max(f["h_mm"], f["v_mm"])
            if ratio < 0.75:
                continue
        if f["obj_id"] not in sq_seals:
            fams = [lex[t]["family"] for t in f["toks"] if t in lex]
            if fams:
                sq_seals[f["obj_id"]] = (f["area_mm2"], fams)

    elite_areas = []
    sub_areas = []
    for area, fams in sq_seals.values():
        last_f = fams[-1]
        if last_f in sc:
            sub_areas.append(area)
        elif last_f in ec or any(x in em for x in fams):
            elite_areas.append(area)

    n_e, n_s = len(elite_areas), len(sub_areas)
    out = {
        "n_square_seals_with_area": len(sq_seals),
        "n_elite": n_e,
        "n_subordinate": n_s,
        "median_elite_mm2": round(float(np.median(elite_areas)), 2) if n_e > 0 else None,
        "median_subordinate_mm2": round(float(np.median(sub_areas)), 2) if n_s > 0 else None,
        "median_diff_mm2": round(float(np.median(elite_areas) - np.median(sub_areas)), 2) if (n_e > 0 and n_s > 0) else None,
        "thresholds": th,
    }
    if n_e < th["min_n_elite"] or n_s < th["min_n_subordinate"]:
        out["verdict"] = "UNDERPOWERED_INSUFFICIENT_N"
        out["mwu_p_one_sided"] = None
        out["perm_p_one_sided"] = None
        return out

    u_stat, p_mwu = mannwhitneyu(elite_areas, sub_areas, alternative="greater")
    e_arr = np.asarray(elite_areas, dtype=float)
    s_arr = np.asarray(sub_areas, dtype=float)
    obs_diff = float(np.median(e_arr) - np.median(s_arr))
    pooled = np.concatenate([e_arr, s_arr])
    null_diffs = np.empty(n_perm)
    for i in range(n_perm):
        sh = rng.permutation(pooled)
        null_diffs[i] = np.median(sh[:n_e]) - np.median(sh[n_e:])
    p_perm = emp_p_ge(obs_diff, null_diffs)

    out["mwu_u"] = float(u_stat)
    out["mwu_p_one_sided"] = float(p_mwu)
    out["perm_p_one_sided"] = round(p_perm, 6)
    out["verdict"] = "PASS" if float(p_mwu) < th["mwu_one_sided_p_max"] else "FAIL"
    return out


def eval_p5_multiface(all_kept_records: list[dict[str, Any]], key: dict[str, Any], rng: np.random.Generator) -> dict[str, Any]:
    p5s = key["sign_sets"]["p5_double_entry_multiface"]
    th = key["predictions_p1_to_p8"]["P5_multiface_double_entry"]["thresholds"]
    n_perm = int(key["metadata"]["n_permutations"])

    num_set = set(p5s["num_val"].keys())
    s_meas = set(p5s["set_meas_all"])
    s_house = set(p5s["set_house"])
    s_office = set(p5s["set_office_title"])
    s_star = set(p5s["set_star"])
    s_hmaj = set(p5s["set_house_or_major_title"])

    def classify_face(toks: list[str]) -> str:
        ts = set(toks)
        if all(t in num_set for t in toks):
            return "COUNT_ONLY"
        has_meas = bool(ts & s_meas)
        has_who = bool(ts & (s_house | s_office | s_star))
        if has_meas and not has_who:
            return "MEASURE_RATION"
        if has_meas and len(toks) <= 3 and not bool(ts & s_hmaj):
            return "MEASURE_RATION"
        if bool(ts & s_house) or bool(ts & (s_office - {"060"})) or bool(ts & s_star):
            return "WHO_OFFICE_HOUSE"
        return "COMMODITY_TAX_OR_OTHER"

    # Group all faces by obj_id; require every face of the object to be intact
    by_obj_all = defaultdict(list)
    obj_has_dmg = defaultdict(bool)
    for r in all_kept_records:
        oid = r["obj_id"]
        if not r["intact"]:
            obj_has_dmg[oid] = True
        if r["toks"]:
            by_obj_all[oid].append(r)

    two_face_tablets_pool = []
    two_face_all_pool = []
    for oid, flist in sorted(by_obj_all.items()):
        if obj_has_dmg[oid] or len(flist) != 2:
            continue
        flist_s = sorted(flist, key=lambda x: str(x["face_num"]))
        if flist_s[0]["dedup_seq"] == flist_s[1]["dedup_seq"]:
            continue
        c0 = classify_face(flist_s[0]["toks"])
        c1 = classify_face(flist_s[1]["toks"])
        if c0 in {"WHO_OFFICE_HOUSE", "MEASURE_RATION"} and c1 in {"WHO_OFFICE_HOUSE", "MEASURE_RATION"}:
            rec = {
                "obj_id": oid,
                "site": flist_s[0]["site_norm"],
                "object_kind": flist_s[0]["object_kind"],
                "c0": c0,
                "c1": c1,
            }
            two_face_all_pool.append(rec)
            if flist_s[0]["object_kind"] == "tablets":
                two_face_tablets_pool.append(rec)

    def score_pool(pool: list[dict[str, Any]]) -> dict[str, Any]:
        n_p = len(pool)
        if n_p == 0:
            return {
                "n_objects": 0, "obs_complementary": 0, "obs_complementary_pct": 0.0,
                "obs_both_who": 0, "obs_both_meas": 0, "p_poolpair_5000": 1.0, "p_repair_5000": 1.0,
            }
        cA = np.array([1 if o["c0"] == "WHO_OFFICE_HOUSE" else 2 for o in pool], dtype=np.int32)
        cB = np.array([1 if o["c1"] == "WHO_OFFICE_HOUSE" else 2 for o in pool], dtype=np.int32)
        obs_comp = int(np.sum(((cA == 1) & (cB == 2)) | ((cA == 2) & (cB == 1))))
        obs_who = int(np.sum((cA == 1) & (cB == 1)))
        obs_meas = int(np.sum((cA == 2) & (cB == 2)))

        pooled = np.concatenate([cA, cB])
        null_pool = np.empty(n_perm)
        null_rep = np.empty(n_perm)
        for p in range(n_perm):
            pp = rng.permutation(pooled)
            p1, p2 = pp[:n_p], pp[n_p:]
            null_pool[p] = float(np.sum(((p1 == 1) & (p2 == 2)) | ((p1 == 2) & (p2 == 1))))
            pB = rng.permutation(cB)
            null_rep[p] = float(np.sum(((cA == 1) & (pB == 2)) | ((cA == 2) & (pB == 1))))

        return {
            "n_objects": n_p,
            "obs_complementary": obs_comp,
            "obs_complementary_pct": round(100.0 * obs_comp / n_p, 2),
            "obs_both_who": obs_who,
            "obs_both_meas": obs_meas,
            "null_poolpair_mean": round(float(null_pool.mean()), 2),
            "p_poolpair_5000": round(emp_p_ge(obs_comp, null_pool), 6),
            "null_repair_mean": round(float(null_rep.mean()), 2),
            "p_repair_5000": round(emp_p_ge(obs_comp, null_rep), 6),
        }

    tab_res = score_pool(two_face_tablets_pool)
    all_res = score_pool(two_face_all_pool)

    if tab_res["n_objects"] < th["min_n_objects"]:
        verdict = "UNDERPOWERED_INSUFFICIENT_N"
    elif tab_res["obs_complementary_pct"] >= th["complementary_split_pct_min"] and tab_res["p_poolpair_5000"] < th["perm_p_max"]:
        verdict = "PASS"
    else:
        verdict = "FAIL"

    return {
        "verdict": verdict,
        "primary_2face_tablets": tab_res,
        "diagnostic_all_2face_objects": all_res,
        "thresholds": th,
    }


def build_sangam_precomp(key: dict[str, Any]):
    """Precompute family root tuples and exact sandhi hit maps against Frozen-50, Frozen-212, and Prakrit-30."""
    lex = key["lexicon_272"]
    sc = key["sangam_controls"]

    w50_map = {d["phon_form"]: d["compound"] for d in sc["frozen_50_pure_dravidian"]}
    w212_map = {d["phon_form"]: d["compound"] for d in sc["frozen_212_pure_dravidian"]}
    wprak_map = {d["phon_form"]: d["compound"] for d in sc["frozen_30_prakrit_controls"]}

    fam_roots_set: dict[str, set[str]] = defaultdict(set)
    for s, info in lex.items():
        if info["is_phonetic_locked"]:
            for r in info["roots_phonetic"]:
                fam_roots_set[info["family"]].add(r)

    fam_roots = {f: sorted(rs) for f, rs in fam_roots_set.items() if rs}
    unique_rts = sorted({tuple(v) for v in fam_roots.values()})
    rt_to_id = {rt: i for i, rt in enumerate(unique_rts)}
    true_rtid = {f: rt_to_id[tuple(rs)] for f, rs in fam_roots.items()}

    hit_50: dict[tuple[int, int], tuple[str, ...]] = {}
    hit_212: dict[tuple[int, int], tuple[str, ...]] = {}
    hit_prak: dict[tuple[int, int], tuple[str, ...]] = {}

    n_rt = len(unique_rts)
    for i in range(n_rt):
        ra_list = unique_rts[i]
        for j in range(n_rt):
            if i == j:
                continue
            rb_list = unique_rts[j]
            s50, s212, sp = set(), set(), set()
            for ra in ra_list:
                for rb in rb_list:
                    ph = dravidian_sandhi_joins_frozen(ra, rb)
                    for x in ph:
                        if x in w50_map:
                            s50.add(w50_map[x])
                        if x in w212_map:
                            s212.add(w212_map[x])
                        if x in wprak_map:
                            sp.add(wprak_map[x])
            if s50:
                hit_50[(i, j)] = tuple(sorted(s50))
            if s212:
                hit_212[(i, j)] = tuple(sorted(s212))
            if sp:
                hit_prak[(i, j)] = tuple(sorted(sp))

    return true_rtid, hit_50, hit_212, hit_prak


def eval_p6_sangam(intact_faces: list[dict[str, Any]], key: dict[str, Any], rng: np.random.Generator, precomp) -> dict[str, Any]:
    lex = key["lexicon_272"]
    th = key["predictions_p1_to_p8"]["P6_sangam_generalization"]["thresholds"]
    n_perm = int(key["metadata"]["n_permutations"])
    true_rtid, hit_50, hit_212, hit_prak = precomp

    # Count distinct-family bigrams in unseen intact faces
    fam_bi = Counter()
    for f in intact_faces:
        t = f["toks"]
        for i in range(len(t) - 1):
            a, b = t[i], t[i + 1]
            if a in lex and b in lex:
                fa, fb = lex[a]["family"], lex[b]["family"]
                if fa != fb and fa in true_rtid and fb in true_rtid:
                    fam_bi[(fa, fb)] += 1

    bi_items = list(fam_bi.items())
    if not bi_items:
        return {
            "verdict": "UNDERPOWERED_ZERO_BIGRAMS",
            "n_distinct_family_bigrams": 0,
            "total_bigram_tokens": 0,
        }

    def score_mapping(f_to_rt: dict[str, int]):
        w50, w212, wpr = set(), set(), set()
        m50 = m212 = mpr = 0
        for (fa, fb), cnt in bi_items:
            ia, ib = f_to_rt.get(fa, -1), f_to_rt.get(fb, -1)
            if ia < 0 or ib < 0:
                continue
            k = (ia, ib)
            if k in hit_50:
                w50.update(hit_50[k])
                m50 += cnt
            if k in hit_212:
                w212.update(hit_212[k])
                m212 += cnt
            if k in hit_prak:
                wpr.update(hit_prak[k])
                mpr += cnt
        return w50, m50, w212, m212, wpr, mpr

    obs_w50, obs_m50, obs_w212, obs_m212, obs_wpr, obs_mpr = score_mapping(true_rtid)

    # 5,000 global family-to-root shuffles preserving corpus bigram frequencies
    fams_sorted = sorted(true_rtid.keys())
    rt_vals = np.array([true_rtid[f] for f in fams_sorted], dtype=np.int32)
    n_f = len(fams_sorted)
    fam_idx = {f: i for i, f in enumerate(fams_sorted)}
    bi_idx = [(fam_idx[fa], fam_idx[fb], cnt) for (fa, fb), cnt in bi_items]

    null_w50 = np.empty(n_perm)
    null_m50 = np.empty(n_perm)
    null_w212 = np.empty(n_perm)
    null_m212 = np.empty(n_perm)
    for p in range(n_perm):
        perm_rt = rt_vals[rng.permutation(n_f)]
        sw50, sw212 = set(), set()
        sm50 = sm212 = 0
        for ia, ib, cnt in bi_idx:
            k = (int(perm_rt[ia]), int(perm_rt[ib]))
            if k in hit_50:
                sw50.update(hit_50[k])
                sm50 += cnt
            if k in hit_212:
                sw212.update(hit_212[k])
                sm212 += cnt
        null_w50[p] = len(sw50)
        null_m50[p] = sm50
        null_w212[p] = len(sw212)
        null_m212[p] = sm212

    p_w50 = emp_p_ge(len(obs_w50), null_w50)
    p_m50 = emp_p_ge(obs_m50, null_m50)
    p_w212 = emp_p_ge(len(obs_w212), null_w212)
    p_m212 = emp_p_ge(obs_m212, null_m212)

    passed = (
        (p_w50 < th["perm_p_max"] or p_m50 < th["perm_p_max"])
        and len(obs_wpr) <= th["prakrit_control_hits_max"]
    )
    return {
        "verdict": "PASS" if passed else "FAIL",
        "n_distinct_family_bigrams": len(bi_items),
        "total_bigram_tokens": sum(c for _, c in bi_items),
        "frozen_50_pure_dravidian": {
            "obs_distinct_compounds": len(obs_w50),
            "null_mean_compounds": round(float(null_w50.mean()), 2),
            "z_compounds": round(z_score(len(obs_w50), null_w50), 3),
            "p_compounds_5000": round(p_w50, 6),
            "obs_token_mass": obs_m50,
            "null_mean_mass": round(float(null_m50.mean()), 2),
            "z_mass": round(z_score(obs_m50, null_m50), 3),
            "p_mass_5000": round(p_m50, 6),
            "matched_compounds": sorted(obs_w50),
        },
        "frozen_212_pure_dravidian": {
            "obs_distinct_compounds": len(obs_w212),
            "null_mean_compounds": round(float(null_w212.mean()), 2),
            "z_compounds": round(z_score(len(obs_w212), null_w212), 3),
            "p_compounds_5000": round(p_w212, 6),
            "obs_token_mass": obs_m212,
            "null_mean_mass": round(float(null_m212.mean()), 2),
            "z_mass": round(z_score(obs_m212, null_m212), 3),
            "p_mass_5000": round(p_m212, 6),
        },
        "frozen_30_prakrit_controls": {
            "obs_distinct_hits": len(obs_wpr),
            "obs_token_mass": obs_mpr,
            "matched_controls": sorted(obs_wpr),
        },
        "thresholds": th,
    }


def _dedup_objects_for_arch(intact_faces: list[dict[str, Any]], key: dict[str, Any]) -> list[dict[str, Any]]:
    lex = key["lexicon_272"]
    by_obj: dict[str, dict[str, Any]] = {}
    for f in intact_faces:
        oid = f["obj_id"]
        if oid not in by_obj:
            by_obj[oid] = {
                "obj_id": oid,
                "site_norm": f["site_norm"],
                "object_kind": f["object_kind"],
                "object_type_raw": f["object_type_raw"],
                "material": f["material"],
                "symbol": f["symbol"],
                "reverse_impression": f["reverse_impression"],
                "signs_set": set(f["toks"]),
                "bigrams_set": {f"{f['toks'][i]}-{f['toks'][i+1]}" for i in range(len(f["toks"]) - 1)},
                "fams_set": {lex[t]["family"] for t in f["toks"] if t in lex},
            }
        else:
            by_obj[oid]["signs_set"].update(f["toks"])
            by_obj[oid]["bigrams_set"].update(f"{f['toks'][i]}-{f['toks'][i+1]}" for i in range(len(f["toks"]) - 1))
            by_obj[oid]["fams_set"].update(lex[t]["family"] for t in f["toks"] if t in lex)
    return list(by_obj.values())


def _target_mask_for_anchor(anchor: dict[str, Any], objs: list[dict[str, Any]], coastal_sites: set[str]) -> tuple[np.ndarray, np.ndarray]:
    """Return (target_mask, eligible_mask) for a frozen P7 anchor."""
    tk = anchor["target_kind"]
    n = len(objs)
    elig = np.ones(n, dtype=np.int32)
    targ = np.zeros(n, dtype=np.int32)
    for i, o in enumerate(objs):
        ok = o["object_kind"]
        mat = o["material"]
        sym = o["symbol"].upper()
        if tk == "copper_any":
            if "copper" in ok or mat == "copper":
                targ[i] = 1
        elif tk == "copper_tablet":
            if ok == "copper tablets":
                targ[i] = 1
        elif tk == "tags_sealings":
            if ok == "tags and sealings":
                targ[i] = 1
        elif tk == "w_stand_unicorn":
            # Evaluate strictly on unicorn seals with stand/icon code
            is_uni = ("BULL1" in sym or "UNI" in sym) and (":" in sym or "STAND" in sym)
            if not is_uni:
                elig[i] = 0
            elif ":W" in sym or "W-STAND" in sym or "W_STAND" in sym:
                targ[i] = 1
        elif tk == "tablets":
            if ok == "tablets":
                targ[i] = 1
        elif tk == "pots":
            if ok == "pots":
                targ[i] = 1
        elif tk == "tablets_or_pots":
            if ok in ("tablets", "pots"):
                targ[i] = 1
        elif tk == "coastal_site":
            if not o["site_norm"]:
                elig[i] = 0
            elif o["site_norm"] in coastal_sites:
                targ[i] = 1
    return targ, elig


def eval_p7_hardware(intact_faces: list[dict[str, Any]], key: dict[str, Any], rng: np.random.Generator) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    p7s = key["sign_sets"]["p7_hardware_anchors"]
    th = key["predictions_p1_to_p8"]["P7_hardware_alignment"]["thresholds"]
    n_perm = int(key["metadata"]["n_permutations"])
    coastal = set(p7s["coastal_port_sites"])

    objs = _dedup_objects_for_arch(intact_faces, key)
    n_objs = len(objs)

    anchor_reports = []
    active_items = []
    for anc in p7s["anchors"]:
        trig_s = set(anc["trigger_signs"])
        trig_b = set(anc["trigger_bigrams"])
        s_vec = np.array(
            [1 if (bool(o["signs_set"] & trig_s) or bool(o["bigrams_set"] & trig_b)) else 0 for o in objs],
            dtype=np.int32,
        )
        t_vec, e_vec = _target_mask_for_anchor(anc, objs, coastal)
        idx_e = np.where(e_vec == 1)[0]
        if len(idx_e) == 0:
            anchor_reports.append({"id": anc["id"], "label": anc["label"], "status": "SKIPPED_NO_METADATA"})
            continue
        se = s_vec[idx_e]
        te = t_vec[idx_e]
        n_s = int(se.sum())
        n_t = int(te.sum())
        if n_s == 0 or n_t == 0 or n_t == len(idx_e):
            anchor_reports.append({
                "id": anc["id"], "label": anc["label"],
                "status": f"SKIPPED_ZERO_MARGIN(n_trigger={n_s}, n_target={n_t}, n_elig={len(idx_e)})",
            })
            continue
        a = int(np.sum(se & te))
        b = int(np.sum(se & (1 - te)))
        c = int(np.sum((1 - se) & te))
        d = int(np.sum((1 - se) & (1 - te)))
        or_raw, p_fish = fisher_exact([[a, b], [c, d]], alternative="greater")
        lo = math.log(((a + 0.5) * (d + 0.5)) / ((b + 0.5) * (c + 0.5)))
        rec = {
            "id": anc["id"],
            "label": anc["label"],
            "status": "ACTIVE",
            "n_eligible": int(len(idx_e)),
            "a_both": a, "b_trig_only": b, "c_targ_only": c, "d_neither": d,
            "odds_ratio": "inf" if math.isinf(or_raw) else round(float(or_raw), 3),
            "log_or_haldane": round(lo, 4),
            "fisher_p_greater": float(p_fish),
            "directional_gt1": bool(lo > 0),
        }
        anchor_reports.append(rec)
        active_items.append((anc, idx_e, se, te, lo))

    n_active = len(active_items)
    if n_active == 0:
        return {
            "verdict": "UNDERPOWERED_NO_ACTIVE_ANCHORS",
            "n_dedup_objects": n_objs,
            "n_active_anchors": 0,
            "anchors": anchor_reports,
            "thresholds": th,
        }, objs

    obs_sum_lo = float(sum(x[4] for x in active_items))
    n_pos = sum(1 for x in active_items if x[4] > 0)
    dir_share = round(n_pos / n_active, 4)

    # 5,000 permutations jointly shuffling object-metadata rows across all objects
    null_sum = np.zeros(n_perm, dtype=float)
    # Pre-store full-length s_vec, t_vec, e_vec per active anchor
    full_active = []
    for anc, _, _, _, _ in active_items:
        trig_s = set(anc["trigger_signs"])
        trig_b = set(anc["trigger_bigrams"])
        sv = np.array([1 if (bool(o["signs_set"] & trig_s) or bool(o["bigrams_set"] & trig_b)) else 0 for o in objs], dtype=np.int32)
        tv, ev = _target_mask_for_anchor(anc, objs, coastal)
        full_active.append((sv, tv, ev))

    for p in range(n_perm):
        perm_idx = rng.permutation(n_objs)
        tot = 0.0
        for sv, tv, ev in full_active:
            tv_p = tv[perm_idx]
            ev_p = ev[perm_idx]
            m = ev_p == 1
            se = sv[m]
            te = tv_p[m]
            a = int(np.sum(se & te))
            b = int(np.sum(se & (1 - te)))
            c = int(np.sum((1 - se) & te))
            d = int(np.sum((1 - se) & (1 - te)))
            tot += math.log(((a + 0.5) * (d + 0.5)) / ((b + 0.5) * (c + 0.5)))
        null_sum[p] = tot

    p_perm = emp_p_ge(obs_sum_lo, null_sum)
    passed = (
        n_active >= 2
        and obs_sum_lo > th["sum_log_or_min"]
        and dir_share >= th["min_directional_share"]
        and p_perm < th["perm_p_max"]
    )
    return {
        "verdict": "PASS" if passed else "FAIL",
        "n_dedup_objects": n_objs,
        "n_active_anchors": n_active,
        "n_directional_positive": n_pos,
        "directional_share": dir_share,
        "obs_sum_log_or": round(obs_sum_lo, 4),
        "null_mean_sum_log_or": round(float(null_sum.mean()), 4),
        "null_std_sum_log_or": round(float(null_sum.std()), 4),
        "z_sum_log_or": round(z_score(obs_sum_lo, null_sum), 3),
        "perm_p_5000": round(p_perm, 6),
        "anchors": anchor_reports,
        "thresholds": th,
    }, objs


def eval_p8_anti_elasticity(
    intact_faces: list[dict[str, Any]],
    objs: list[dict[str, Any]],
    key: dict[str, Any],
    rng: np.random.Generator,
    precomp,
) -> dict[str, Any]:
    """5,000 within-slot family shuffles collapsing Sangam AND object alignment on unseen faces."""
    lex = key["lexicon_272"]
    th = key["predictions_p1_to_p8"]["P8_anti_gloss_elasticity"]["thresholds"]
    n_perm = int(key["metadata"]["n_permutations"])
    true_rtid, hit_50, hit_212, _ = precomp
    p7s = key["sign_sets"]["p7_hardware_anchors"]
    coastal = set(p7s["coastal_port_sites"])

    # Map every family to its frozen coarse 3-slot & fine 8-role (majority / dominant sign vote)
    fam_to_signs = defaultdict(list)
    for s, info in lex.items():
        fam_to_signs[info["family"]].append(s)
    fams = sorted(fam_to_signs.keys())
    fam_to_idx = {f: i for i, f in enumerate(fams)}

    # Unseen bigram list over family indices
    fam_bi = Counter()
    for f in intact_faces:
        t = f["toks"]
        for i in range(len(t) - 1):
            a, b = t[i], t[i + 1]
            if a in lex and b in lex:
                fa, fb = lex[a]["family"], lex[b]["family"]
                if fa != fb and fa in true_rtid and fb in true_rtid:
                    fam_bi[(fam_to_idx[fa], fam_to_idx[fb])] += 1
    bi_idx = [(ia, ib, cnt) for (ia, ib), cnt in fam_bi.items()]

    # True root-id array indexed by family idx (-1 if non-phonetic)
    rt_by_fidx = np.array([true_rtid.get(f, -1) for f in fams], dtype=np.int32)

    # Precompute object-by-family binary matrix for fast within-slot object-alignment shuffles
    n_objs = len(objs)
    fam_obj_mat = np.zeros((len(fams), n_objs), dtype=np.uint8)
    for j, o in enumerate(objs):
        for fm in o["fams_set"]:
            if fm in fam_to_idx:
                fam_obj_mat[fam_to_idx[fm], j] = 1

    # Active family-level object-alignment anchors
    active_obj_ancs = []
    for anc in p7s["anchors"]:
        tfams = [fam_to_idx[fm] for fm in anc["trigger_families"] if fm in fam_to_idx]
        if not tfams:
            continue
        t_vec, e_vec = _target_mask_for_anchor(anc, objs, coastal)
        idx_e = np.where(e_vec == 1)[0]
        if len(idx_e) == 0:
            continue
        te = t_vec[idx_e]
        n_t = int(te.sum())
        if n_t == 0 or n_t == len(idx_e):
            continue
        # Check observed trigger has > 0 hits
        trig_obs = np.any(fam_obj_mat[tfams][:, idx_e], axis=0).astype(np.int32)
        if int(trig_obs.sum()) == 0:
            continue
        active_obj_ancs.append((anc["id"], tfams, idx_e, te))

    def eval_obj_lo_for_perm(inv_perm: np.ndarray) -> float:
        # inv_perm[target_fam_idx] = original_fam_idx carrying that meaning under shuffle
        tot = 0.0
        for _, tfams, idx_e, te in active_obj_ancs:
            mapped_f = inv_perm[tfams]
            if len(mapped_f) == 1:
                se = fam_obj_mat[mapped_f[0], idx_e]
            else:
                se = np.bitwise_or.reduce(fam_obj_mat[mapped_f][:, idx_e], axis=0)
            a = int(np.sum((se == 1) & (te == 1)))
            b = int(np.sum((se == 1) & (te == 0)))
            c = int(np.sum((se == 0) & (te == 1)))
            d = int(np.sum((se == 0) & (te == 0)))
            tot += math.log(((a + 0.5) * (d + 0.5)) / ((b + 0.5) * (c + 0.5)))
        return tot

    def eval_sangam_for_perm(perm_rt: np.ndarray) -> tuple[int, int]:
        m50 = m212 = 0
        for ia, ib, cnt in bi_idx:
            ra, rb = int(perm_rt[ia]), int(perm_rt[ib])
            if ra < 0 or rb < 0:
                continue
            k = (ra, rb)
            if k in hit_50:
                m50 += cnt
            if k in hit_212:
                m212 += cnt
        return m50, m212

    id_perm = np.arange(len(fams), dtype=np.int32)
    obs_m50, obs_m212 = eval_sangam_for_perm(rt_by_fidx)
    obs_obj_lo = eval_obj_lo_for_perm(id_perm) if active_obj_ancs else 0.0

    def run_mode(slot_key: str, mode_name: str) -> dict[str, Any]:
        buckets = defaultdict(list)
        for fidx, f in enumerate(fams):
            # Majority slot among signs in family
            c = Counter(lex[s][slot_key] for s in fam_to_signs[f])
            slot = c.most_common(1)[0][0]
            buckets[slot].append(fidx)
        bucket_arrs = [np.array(v, dtype=np.int32) for v in buckets.values()]

        arr_m50 = np.empty(n_perm, dtype=float)
        arr_m212 = np.empty(n_perm, dtype=float)
        arr_obj = np.empty(n_perm, dtype=float)

        perm = np.empty(len(fams), dtype=np.int32)
        inv_perm = np.empty(len(fams), dtype=np.int32)
        for p in range(n_perm):
            for b in bucket_arrs:
                sh = b[rng.permutation(len(b))]
                perm[b] = sh
                inv_perm[sh] = b
            perm_rt = rt_by_fidx[perm]
            m50, m212 = eval_sangam_for_perm(perm_rt)
            arr_m50[p] = m50
            arr_m212[p] = m212
            arr_obj[p] = eval_obj_lo_for_perm(inv_perm) if active_obj_ancs else 0.0

        def pack(obs: float, arr: np.ndarray) -> dict[str, Any]:
            mu = float(arr.mean())
            drop = round(100.0 * (obs - mu) / obs, 2) if abs(obs) > 1e-9 else 0.0
            return {
                "obs": round(float(obs), 3),
                "shuffle_mean": round(mu, 3),
                "shuffle_std": round(float(arr.std()), 3),
                "collapse_drop_pct": drop,
                "z": round(z_score(obs, arr), 3),
                "p_5000": round(emp_p_ge(obs, arr), 6),
            }

        # Combined standardized Z (Sangam-50 + Object Alignment)
        sd_s = float(arr_m50.std())
        sd_o = float(arr_obj.std())
        z_s_arr = (arr_m50 - arr_m50.mean()) / sd_s if sd_s > 1e-12 else np.zeros(n_perm)
        z_o_arr = (arr_obj - arr_obj.mean()) / sd_o if sd_o > 1e-12 else np.zeros(n_perm)
        comb_arr = z_s_arr + z_o_arr
        obs_comb = (
            ((obs_m50 - float(arr_m50.mean())) / sd_s if sd_s > 1e-12 else 0.0)
            + ((obs_obj_lo - float(arr_obj.mean())) / sd_o if sd_o > 1e-12 else 0.0)
        )

        return {
            "mode": mode_name,
            "n_shuffles": n_perm,
            "slot_sizes": {k: len(v) for k, v in sorted(buckets.items())},
            "n_active_obj_anchors": len(active_obj_ancs),
            "E1_sangam_frozen50_mass": pack(obs_m50, arr_m50),
            "E1_sangam_frozen212_mass": pack(obs_m212, arr_m212),
            "E2_object_alignment_sum_log_or": pack(obs_obj_lo, arr_obj),
            "E3_combined_z_sum": pack(obs_comb, comb_arr),
        }

    coarse_res = run_mode("slot_coarse_3", "COARSE_3SLOT_WITHIN_SLOT")
    fine_res = run_mode("slot_fine_8", "FINE_8ROLE_WITHIN_SLOT")

    p_s = coarse_res["E1_sangam_frozen50_mass"]["p_5000"]
    p_o = coarse_res["E2_object_alignment_sum_log_or"]["p_5000"]
    p_c = coarse_res["E3_combined_z_sum"]["p_5000"]

    if not bi_idx and not active_obj_ancs:
        verdict = "UNDERPOWERED_EMPTY"
    elif p_s < th["sangam_collapse_p_max"] and p_o < th["object_collapse_p_max"]:
        verdict = "PASS"
    elif p_c < th["combined_collapse_p_max"] and (p_s < th["sangam_collapse_p_max"] or p_o < th["object_collapse_p_max"]):
        verdict = "PARTIAL_PASS_COMBINED_ONLY"
    else:
        verdict = "FAIL"

    return {
        "verdict": verdict,
        "coarse_3slot": coarse_res,
        "fine_8role": fine_res,
        "thresholds": th,
    }


# =============================================================================
# 5. MARKDOWN SCORECARD WRITER & CLI ENTRYPOINT
# =============================================================================
def write_scorecard_md(results: dict[str, Any], out_md: Path) -> None:
    meta = results["meta"]
    integ = results["integrity"]
    quar = results["quarantine"]
    sc = results["scorecard"]
    summ = results["summary"]

    lines = [
        f"# Knife 4 — Blind Prospective Evaluation Scorecard: `{meta['corpus_name']}`",
        "",
        f"> **Evaluation Mode:** `{meta['evaluation_mode']}`",
        f"> **Vault Integrity Status:** `{integ['status']}` (`prereg_frozen_key_v1.json` SHA-256: `{integ['key_sha256_actual']}`)",
        f"> **Input SHA-256:** `{meta['input_sha256']}` | **Seed:** `{meta['rng_seed']}` | **Permutations:** `{meta['n_permutations']:,}`",
        "",
        "---",
        "",
        "## 1. Quarantine & Deduplication Ledger",
        "",
        f"- **Total Records Ingested:** `{quar['total_ingested']:,}`",
        f"- **Quarantined (Pre-1977 Seen ID):** `{quar['quarantined_by_id']:,}`",
        f"- **Quarantined (Pre-1977 Site+Signs Forward):** `{quar['quarantined_by_site_signs_fwd']:,}`",
        f"- **Quarantined (Pre-1977 Site+Signs Reversed):** `{quar['quarantined_by_site_signs_rev']:,}`",
        f"- **Strictly-New Retained Faces:** `{quar['strictly_new_total']:,}` (`{quar['strictly_new_intact_faces']:,}` intact, `{quar['strictly_new_damaged_or_empty_faces']:,}` damaged/empty)",
        "",
        "---",
        "",
        f"## 2. Pre-Registered Predictions Verdict (`{summ['n_pass']}` PASS / `{summ['n_powered_tests']}` powered; `{summ['n_underpowered']}` underpowered, `{summ['n_fail']}` FAIL)",
        "",
        "| Test | Prediction | Headline Measurement | Verdict |",
        "| :--- | :--- | :--- | :--- |",
    ]

    p1 = sc["P1_coverage"]
    lines.append(
        f"| **P1** | Token & Whole-Face Coverage | Tier1={p1['tier1_89_token_pct']}%, T1+2={p1['tier1_plus_2_190_token_pct']}%, Full272={p1['full_272_token_pct']}%, 100%-Faces={p1['full_272_100pct_faces_pct']}% (`n={p1['n_intact_faces']}`) | **{p1['verdict']}** |"
    )
    p2 = sc["P2_sov_syntax"]
    lines.append(
        f"| **P2** | SOV Syntax & Postposition `060` | Mod-Head={p2['modifier_before_head']['fwd_pct']}% (`P={p2['modifier_before_head']['binom_p']:.2e}`), `HEAD+060`={p2['head_before_060']['fwd_pct']}% (`P={p2['head_before_060']['binom_p']:.2e}`), Finality={p2['closing_role_finality']['final_edge_pct']}% (`P={p2['closing_role_finality']['binom_p']:.2e}`) | **{p2['verdict']}** |"
    )
    p3 = sc["P3_kalam_metrology"]
    lines.append(
        f"| **P3** | Base-12 *Kalam* Cup Metrology | `{{1,2,3,4,6}}`={p3['n_in_base12_divisors_1_2_3_4_6']}/{p3['n_cup_stroke_tokens']} ({p3['base12_divisor_pct']}%), `5`-cup={p3['five_cup_rate_pct']}%, binom `P={p3['exact_binomial_p_vs_uniform_1_to_6']:.4f}` | **{p3['verdict']}** |"
    )
    p4 = sc["P4_seal_area_rank"]
    lines.append(
        f"| **P4** | Physical Seal Area by Rank | `n_elite={p4['n_elite']}`, `n_sub={p4['n_subordinate']}`, med diff={p4['median_diff_mm2']} mm², MWU `P={p4['mwu_p_one_sided']}` | **{p4['verdict']}** |"
    )
    p5 = sc["P5_multiface_double_entry"]
    p5t = p5["primary_2face_tablets"]
    lines.append(
        f"| **P5** | Multi-Face Double-Entry Tablets | Tablets `n={p5t['n_objects']}`: comp={p5t['obs_complementary']}/{p5t['n_objects']} ({p5t['obs_complementary_pct']}%), `P={p5t['p_poolpair_5000']}` | **{p5['verdict']}** |"
    )
    p6 = sc["P6_sangam_generalization"]
    if "frozen_50_pure_dravidian" in p6:
        f50 = p6["frozen_50_pure_dravidian"]
        fpr = p6["frozen_30_prakrit_controls"]
        lines.append(
            f"| **P6** | Pure-Dravidian Sangam vs Prakrit | Frozen-50: {f50['obs_distinct_compounds']} words (`P={f50['p_compounds_5000']}`), mass={f50['obs_token_mass']} (`P={f50['p_mass_5000']}`); Prakrit hits={fpr['obs_distinct_hits']}/30 | **{p6['verdict']}** |"
        )
    else:
        lines.append(f"| **P6** | Pure-Dravidian Sangam vs Prakrit | No bigrams | **{p6['verdict']}** |")

    p7 = sc["P7_hardware_alignment"]
    if p7.get("n_active_anchors", 0) > 0:
        lines.append(
            f"| **P7** | Hardware / Site & Object Alignment | {p7['n_directional_positive']}/{p7['n_active_anchors']} `OR>1`, `Σ log-OR={p7['obs_sum_log_or']:+.3f}` (null `{p7['null_mean_sum_log_or']:+.3f}`, `z={p7['z_sum_log_or']:+.2f}`, `P={p7['perm_p_5000']}`) | **{p7['verdict']}** |"
        )
    else:
        lines.append(f"| **P7** | Hardware / Site & Object Alignment | 0 active anchors | **{p7['verdict']}** |")

    p8 = sc["P8_anti_gloss_elasticity"]
    c3 = p8["coarse_3slot"]
    lines.append(
        f"| **P8** | Anti-Gloss-Elasticity (Within-Slot) | Sangam-50 mass drop={c3['E1_sangam_frozen50_mass']['collapse_drop_pct']}% (`P={c3['E1_sangam_frozen50_mass']['p_5000']}`); Obj `Σ log-OR` drop={c3['E2_object_alignment_sum_log_or']['collapse_drop_pct']}% (`P={c3['E2_object_alignment_sum_log_or']['p_5000']}`); Comb `P={c3['E3_combined_z_sum']['p_5000']}` | **{p8['verdict']}** |"
    )

    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Knife 4 Cryptographically Verified Prospective Blind Evaluator")
    parser.add_argument("--input", type=Path, help="Path to post-1977 inscription table (CSV/TSV/JSON/JSONL/TXT)")
    parser.add_argument("--corpus-name", type=str, default="", help="Human-readable corpus name for scorecard")
    parser.add_argument("--dry-run-m77", action="store_true", help="Validation-only self-test on existing 563 unseen M77 holdout faces (NOT prospective)")
    parser.add_argument("--key", type=Path, default=DEFAULT_KEY_PATH, help="Path to frozen pre-registration JSON key")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST_PATH, help="Path to SHA-256 manifest file")
    parser.add_argument("--out-json", type=Path, default=None, help="Output JSON scorecard path")
    parser.add_argument("--out-md", type=Path, default=None, help="Output Markdown scorecard path")
    parser.add_argument("--allow-unverified", action="store_true", help="Allow running even if SHA-256 verification fails (stamps warning)")
    args = parser.parse_args()

    if not args.dry_run_m77 and args.input is None:
        parser.error("Provide either --input <post1977_file> OR --dry-run-m77 for validation self-test.")

    # 1. Cryptographically verify frozen key BEFORE reading/scoring anything
    integrity = verify_prereg_integrity(args.key, args.manifest, allow_unverified=args.allow_unverified)
    key = json.loads(args.key.read_text(encoding="utf-8"))
    rng_seed = int(key["metadata"]["rng_seed"])
    n_perm = int(key["metadata"]["n_permutations"])
    rng = np.random.default_rng(rng_seed)
    m77_cw = key["m77_to_wells_crosswalk"]

    # 2. Load records & apply strict pre-1977 quarantine
    if args.dry_run_m77:
        eval_mode = "VALIDATION_DRY_RUN_M77_HOLDOUT_NOT_PROSPECTIVE"
        corpus_name = args.corpus_name or "Validation_DryRun_M77_Unseen_563"
        input_sha = sha256_file(CORPUS_R3_PATH)
        raw_records = load_dry_run_m77_holdout(m77_cw)
        kept_records, quar_report = quarantine_seen_records(raw_records, key["seen_corpus_fingerprints"], skip_quarantine=True)
        out_json = args.out_json or (KNIVES_DIR / "knife4_dryrun_m77.json")
        out_md = args.out_md or (KNIVES_DIR / "knife4_dryrun_m77.md")
    else:
        eval_mode = "PROSPECTIVE_POST1977_BLIND_EVALUATION"
        corpus_name = args.corpus_name or args.input.stem
        input_sha = sha256_file(args.input)
        raw_records = load_input_table(args.input, m77_cw)
        kept_records, quar_report = quarantine_seen_records(raw_records, key["seen_corpus_fingerprints"], skip_quarantine=False)
        out_json = args.out_json or (KNIVES_DIR / f"knife4_prospective_{args.input.stem}.json")
        out_md = args.out_md or (KNIVES_DIR / f"knife4_prospective_{args.input.stem}.md")

    intact_faces = [r for r in kept_records if r["intact"] and r["toks"]]
    print("=" * 78)
    print(f"KNIFE 4 EVALUATOR | MODE={eval_mode}")
    print(f"Corpus: {corpus_name} | Vault Integrity: {integrity['status']}")
    print(f"Ingested: {quar_report['total_ingested']} | Quarantined: {quar_report['quarantined_total']} | Retained Intact Faces: {len(intact_faces)}")
    print("=" * 78)

    # 3. Run all 8 pre-registered tests (P1-P8)
    precomp = build_sangam_precomp(key)
    p1 = eval_p1_coverage(intact_faces, key)
    p2 = eval_p2_sov_syntax(intact_faces, key)
    p3 = eval_p3_kalam_metrology(intact_faces, key)
    p4 = eval_p4_seal_area(intact_faces, key, rng)
    p5 = eval_p5_multiface(kept_records, key, rng)
    p6 = eval_p6_sangam(intact_faces, key, rng, precomp)
    p7, objs = eval_p7_hardware(intact_faces, key, rng)
    p8 = eval_p8_anti_elasticity(intact_faces, objs, key, rng, precomp)

    scorecard = {
        "P1_coverage": p1,
        "P2_sov_syntax": p2,
        "P3_kalam_metrology": p3,
        "P4_seal_area_rank": p4,
        "P5_multiface_double_entry": p5,
        "P6_sangam_generalization": p6,
        "P7_hardware_alignment": p7,
        "P8_anti_gloss_elasticity": p8,
    }

    n_pass = sum(1 for v in scorecard.values() if v["verdict"] == "PASS")
    n_under = sum(1 for v in scorecard.values() if v["verdict"].startswith("UNDERPOWERED"))
    n_partial = sum(1 for v in scorecard.values() if v["verdict"].startswith("PARTIAL"))
    n_fail = sum(1 for v in scorecard.values() if v["verdict"] == "FAIL")

    results = {
        "meta": {
            "evaluation_mode": eval_mode,
            "is_prospective_post1977": not args.dry_run_m77,
            "corpus_name": corpus_name,
            "input_path": str(args.input) if args.input else CORPUS_R3_PATH.relative_to(ROOT).as_posix(),
            "input_sha256": input_sha,
            "protocol_version": key["metadata"]["protocol_version"],
            "freeze_date_utc": key["metadata"]["freeze_date_utc"],
            "rng_seed": rng_seed,
            "n_permutations": n_perm,
            "n_default_824_mapped_to_824a": sum(r["n_default_824"] for r in intact_faces),
        },
        "integrity": integrity,
        "quarantine": quar_report,
        "summary": {
            "n_total_tests": 8,
            "n_powered_tests": 8 - n_under,
            "n_pass": n_pass,
            "n_partial_pass": n_partial,
            "n_underpowered": n_under,
            "n_fail": n_fail,
            "verdicts_by_test": {k: v["verdict"] for k, v in scorecard.items()},
        },
        "scorecard": scorecard,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(results, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    write_scorecard_md(results, out_md)

    for k, v in scorecard.items():
        print(f"  {k:28s}: {v['verdict']}")
    print("-" * 78)
    print(f"SUMMARY: {n_pass} PASS / {8 - n_under} powered ({n_under} underpowered, {n_partial} partial, {n_fail} FAIL)")
    print(f"Wrote JSON: {out_json.relative_to(ROOT) if out_json.is_relative_to(ROOT) else out_json}")
    print(f"Wrote MD:   {out_md.relative_to(ROOT) if out_md.is_relative_to(ROOT) else out_md}")


if __name__ == "__main__":
    main()
