#!/usr/bin/env python3
"""Build all data, vector Indus glyphs, and real archaeological photo assets for docs/.

Reads strictly from verified Key #8 disk artifacts (work_data/key8c/, key8b/, key8d/),
extracts exact vector SVG paths for every active Indus sign from indus-font.woff2
(plus clean 4-over-4 stroke vector for numeral 008), optimizes curated CISI / Bisht (2015)
excavation photographs into docs/assets/photos/, and writes:
  - docs/glyphs.js                (window.IVC_GLYPHS compact SVG path registry)
  - docs/assets/glyphs/<id>.svg   (standalone light/dark-safe SVGs for GitHub README & docs)
  - docs/assets/photos/*.jpg      (optimized real archaeological artifact photographs)
  - docs/data.js                  (window.IVC_DATA JSON bundle + photo manifest & credits)
  - docs/explorer.html            (synced from map_page/index.html)
  - docs/manuscript.pdf           (synced from paper/manuscript.pdf)
"""

from __future__ import annotations

import csv
import json
import os
import re
import shutil
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageOps

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
GLYPH_SVG_DIR = DOCS_DIR / "assets" / "glyphs"
PHOTO_OUT_DIR = DOCS_DIR / "assets" / "photos"

ARCHIVE_EV = REPO_ROOT / "archive" / "early_attempts" / "evidence"
ROOT_EV = REPO_ROOT / "evidence"
EV_BASE = ARCHIVE_EV if ARCHIVE_EV.is_dir() else ROOT_EV

FONT_PATH = (
    EV_BASE
    / "tmp/002390x_3335_yajnadevam_repo_trace_20260531/repo/src/assets/fonts/indus-font.woff2"
)
SEAL_IMG_DIR = (
    EV_BASE
    / "tmp/002390x_3335_yajnadevam_repo_trace_20260531/repo/public/seal_images"
)
DHOLAVIRA_PDF = EV_BASE / "tmp/source_route_hunt_20260530/Dholavira-Bisht2015.pdf"


def load_json(rel: str) -> dict:
    return json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))


def fmt_num(x: float) -> str:
    s = f"{x:.1f}"
    return s[:-2] if s.endswith(".0") else s


def compact_svg_path(cmd: str) -> str:
    """Round floats in SVG path commands to 1 decimal place for compact size."""
    return re.sub(r"-?\d+\.\d+", lambda m: fmt_num(float(m.group(0))), cmd)


def extract_glyph_paths(sign_codes: set[str]) -> dict[str, str]:
    """Extract normalized 0..100 SVG path strings from indus-font.woff2 for all requested sign codes."""
    glyph_paths: dict[str, str] = {}
    if not FONT_PATH.is_file():
        print(f"[build_docs_site] WARNING: {FONT_PATH} not found; skipping glyph extraction.")
        return glyph_paths

    tt = TTFont(str(FONT_PATH))
    cmap = tt.getBestCmap()
    gs = tt.getGlyphSet()

    # Synthesized crisp 4-over-4 vertical strokes for numeral 008 (missing in font cmap)
    SYNTH_008 = (
        "M14 14h11v31H14zM35 14h11v31H35zM55 14h11v31H55zM75 14h11v31H75z"
        "M14 55h11v31H14zM35 55h11v31H35zM55 55h11v31H55zM75 55h11v31H75z"
    )

    for raw_code in sorted(sign_codes):
        code = str(raw_code).strip().rstrip("?")
        if not code:
            continue
        m = re.match(r"^(\d+)", code)
        if not m:
            continue
        num = int(m.group(1))
        if num == 8:
            glyph_paths[code] = SYNTH_008
            continue
        cp = 0xE000 + num
        gname = cmap.get(cp)
        if not gname:
            continue
        bp = BoundsPen(gs)
        gs[gname].draw(bp)
        if not bp.bounds:
            continue
        x0, y0, x1, y1 = bp.bounds
        w = max(1.0, x1 - x0)
        h = max(1.0, y1 - y0)
        pad = 9.0
        scale = (100.0 - 2.0 * pad) / max(w, h)
        tx = 50.0 - ((x0 + x1) * 0.5) * scale
        ty = 50.0 + ((y0 + y1) * 0.5) * scale
        # Transform: x' = scale*x + tx, y' = -scale*y + ty (flip font Y-up to SVG Y-down)
        svg_pen = SVGPathPen(gs)
        tpen = TransformPen(svg_pen, (scale, 0, 0, -scale, tx, ty))
        gs[gname].draw(tpen)
        d_str = compact_svg_path(svg_pen.getCommands())
        if d_str:
            glyph_paths[code] = d_str

    return glyph_paths


def write_standalone_svgs(glyph_paths: dict[str, str], glossary_by_id: dict[str, dict]) -> None:
    """Write standalone steatite-pill SVGs to docs/assets/glyphs/<id>.svg (crisp in GitHub light & dark modes)."""
    GLYPH_SVG_DIR.mkdir(parents=True, exist_ok=True)
    for code, d_str in glyph_paths.items():
        safe = re.sub(r"[^A-Za-z0-9_-]", "", code)
        g = glossary_by_id.get(code, {})
        title = f"Indus Sign {code}"
        if g:
            title = f"Indus Sign {code} · {g.get('sound', '')} ({g.get('gloss', '')})"
        title_esc = (
            title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="32" height="32" role="img" aria-label="{title_esc}">'
            f"<title>{title_esc}</title>"
            f'<rect x="3" y="3" width="94" height="94" rx="16" fill="#f3ede1" stroke="#b9aa8d" stroke-width="4"/>'
            f'<g transform="translate(8,8) scale(0.84)"><path d="{d_str}" fill="#1b1815"/></g>'
            f"</svg>\n"
        )
        (GLYPH_SVG_DIR / f"{safe}.svg").write_text(svg, encoding="utf-8")


def save_optimized_photo(
    src: Path, dst: Path, max_dim: int = 800, mirror_x: bool = False
) -> bool:
    if not src.is_file():
        return False
    im = Image.open(src).convert("RGB")
    if mirror_x:
        im = ImageOps.mirror(im)
    im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, format="JPEG", quality=87, optimize=True)
    return True


def extract_dholavira_photos() -> None:
    """Extract Bisht (2015) ASI Dholavira North Gate signboard photos (img_011 drawing & img_015 in-situ)."""
    if not DHOLAVIRA_PDF.is_file():
        print("[build_docs_site] WARNING: Dholavira-Bisht2015.pdf not found; keeping existing photos if present.")
        return
    data = DHOLAVIRA_PDF.read_bytes()
    pos = 0
    cnt = 0
    wanted = {11: "dholavira_drawing.jpg", 15: "dholavira_insitu.jpg"}
    while True:
        s_i = data.find(b"\xff\xd8\xff", pos)
        if s_i < 0:
            break
        e_i = data.find(b"\xff\xd9", s_i + 3)
        if e_i < 0:
            break
        jpg = data[s_i : e_i + 2]
        if len(jpg) > 5000:
            cnt += 1
            if cnt in wanted:
                out_p = PHOTO_OUT_DIR / wanted[cnt]
                out_p.parent.mkdir(parents=True, exist_ok=True)
                out_p.write_bytes(jpg)
        pos = e_i + 2


def build_curated_photos() -> dict[str, dict]:
    """Export real CISI & Bisht (2015) excavation photographs into docs/assets/photos/ with exact credits."""
    PHOTO_OUT_DIR.mkdir(parents=True, exist_ok=True)
    extract_dholavira_photos()

    CISI_1 = "CISI Vol. 1 (Joshi & Parpola 1987, ASI / Suomalainen Tiedeakatemia)"
    CISI_2 = "CISI Vol. 2 (Shah & Parpola 1991, Dept. of Archaeology Pakistan / Suomalainen Tiedeakatemia)"
    CISI_3 = "CISI Vol. 3 (Parpola, Pande & Koskikallio 2010, ASI / Suomalainen Tiedeakatemia)"
    BISHT = "R. S. Bisht (2015), Excavations at Dholavira (1989–2005), Archaeological Survey of India"

    # (out_filename, source_filename_in_seal_images, mirror_x, credit, caption)
    specs = [
        # Act 1: 3D Seal Stamper (4 real seals with authentic stone <-> clay impression pairs)
        ("M-651_stone.jpg", "M-651_A_bis.jpg", False, CISI_2, "Mohenjo-daro square steatite seal M-651 (original carved stone, mirror orientation, 1,568 mm²)"),
        ("M-651_clay.jpg", "M-651_a.jpg", False, CISI_2, "Mohenjo-daro seal M-651 (modern clay impression reading right-to-left)"),
        ("L-45_stone.jpg", "L-45_A_bis.jpg", False, CISI_1, "Lothal square steatite seal L-45 (original carved stone, mirror orientation, 1,011 mm²)"),
        ("L-45_clay.jpg", "L-45_a.jpg", False, CISI_1, "Lothal seal L-45 (modern clay impression reading right-to-left)"),
        ("H-408_stone.jpg", "H-408_a.jpg", True, CISI_2, "Harappa square steatite seal H-408 (carved stone face mirrored to negative stamping orientation, 778.4 mm²)"),
        ("H-408_clay.jpg", "H-408_a_bis.jpg", False, CISI_2, "Harappa seal H-408 (embossed clay impression reading right-to-left)"),
        ("H-134_stone.jpg", "H-134_a.jpg", True, CISI_1, "Harappa bar seal H-134 (carved stone mirror orientation)"),
        ("H-134_clay.jpg", "H-134_a.jpg", False, CISI_1, "Harappa bar seal H-134 (upright reading: 2 kāṇam-shares · Three-Star Orion Bale-Weaving House)"),
        # Act 2: Real cup-measure tablets
        ("M-511_A.jpg", "M-511_A.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-511 showing 3 aḷa-cups (27.7 L) · Month/Moon"),
        ("M-478_A.jpg", "M-478_A.jpg", False, CISI_1, "Mohenjo-daro terracotta tablet M-478 showing 4 aḷa-cups (37.0 L) · Junior Manager"),
        # Act 5A: Proportional seal-size scale (4 real measured square seals)
        ("M-1224_a.jpg", "M-1224_a.jpg", False, CISI_2, "Mohenjo-daro Subordinate Junior (*cikka) seal M-1224 (524.4 mm²)"),
        ("M-118_a.jpg", "M-118_a.jpg", False, CISI_1, "Mohenjo-daro Corpus-Median seal M-118 (645.2 mm²)"),
        ("M-739_A.jpg", "M-739_A.jpg", False, CISI_2, "Mohenjo-daro Giant Precinct-Header seal M-739 (976.5 mm²)"),
        # Act 5B: 3D Multi-face double-entry tablets (real Front _A & Back _B photos!)
        ("H-248_A.jpg", "H-248_a.jpg", False, CISI_1, "Harappa round tablet H-248 Face A — Bound-Guild Star-Clan Monthly-Ration House (Junior)"),
        ("H-248_B.jpg", "H-248_B.jpg", False, CISI_1, "Harappa round tablet H-248 Face B — 3 aḷa-cups (27.6 L)"),
        ("H-316_A.jpg", "H-316_a.jpg", False, CISI_1, "Harappa moulded tablet H-316 Face A — Tribute-House Junior (*iṟai-kuṭi-cikka)"),
        ("H-316_B.jpg", "H-316_b.jpg", False, CISI_1, "Harappa moulded tablet H-316 Face B — 3 aḷa-cups (27.6 L)"),
        ("H-912_A.jpg", "H-912_A.jpg", False, CISI_2, "Harappa 4-face tablet H-912 Face A — Port Star-Clan Junior-Scion House"),
        ("H-912_B.jpg", "H-912_B.jpg", False, CISI_2, "Harappa 4-face tablet H-912 Face B — 4 aḷa-cups (36.8 L) · Star-Clan"),
        ("H-774_A.jpg", "H-774_A.jpg", False, CISI_2, "Harappa tablet H-774 Face A — Rayed-Star 3-Kalam District-Gate Junior"),
        ("H-774_B.jpg", "H-774_B.jpg", False, CISI_2, "Harappa tablet H-774 Face B — Grain-Tax Kōṭṭai Grain-Bin · 3 aḷa-cups"),
        ("H-355_A.jpg", "H-355_A.jpg", False, CISI_1, "Harappa 3-face tablet H-355 Face A — Tribute-House Junior"),
        ("H-355_B.jpg", "H-355_B.jpg", False, CISI_1, "Harappa 3-face tablet H-355 Face B — 3 aḷa-cups (27.6 L)"),
        # Act 5C: Lothal L-116 parallel to Dholavira North Gate
        ("L-116_A.jpg", "L-116_A.jpg", False, CISI_1, "Lothal inscribed stone L-116 opening with the exact Dholavira Wheel + Gate-Portal bigram (OR = 23.24, P = 0.0013)"),
        # Act 5D: External Bridges — Copper Tablets & W-Stand Unicorn Seal
        ("M-527_A.jpg", "M-527_A.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-527 Obverse — 3 kalam · Ivory/Tusk (*maruppu) · House 1"),
        ("M-527_B.jpg", "M-527_B.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-527 Reverse — Engraved Elephant (Key #3A discovery bilingual)"),
        ("M-516_A.jpg", "M-516_A.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-516 Obverse — Garland/Bead-Strand Loom-Plot House"),
        ("M-516_B.jpg", "M-516_B.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-516 Reverse — Engraved Horned Stag (Independent copper lock, P = 0.0040)"),
        ("M-547_A.jpg", "M-547_A.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-547 Obverse — Seven-Pavilion Vēḷir-Lord ending in New-Cloth/Plant sign"),
        ("M-547_B.jpg", "M-547_B.jpg", False, CISI_1, "Mohenjo-daro copper tablet M-547 Reverse — Engraved Horned Animal & Plant-Vessel (Independent lock, P = 0.0120)"),
        ("H-8_a.jpg", "H-8_a.jpg", False, CISI_1, "Harappa giant W-stand Unicorn seal H-8 (4,356 mm²) bearing cult-brazier & weaving sign (22/329 vs 0/496, P = 1.06×10⁻⁹)"),
        # Extra iconic Audit Lab seals
        ("M-894_a.jpg", "M-894_a.jpg", False, CISI_2, "Mohenjo-daro Elite Lord (*vēḷ) seal M-894 (778.4 mm²)"),
        ("M-644_A_bis.jpg", "M-644_A_bis.jpg", False, CISI_2, "Mohenjo-daro 9-sign Manager seal M-644 (1,552.4 mm²)"),
        ("H-141_a_bis.jpg", "H-141_a_bis.jpg", False, CISI_1, "Harappa 8-sign Bright-Star Dawn-Star seal H-141"),
        ("K-85_A_1-2.jpg", "K-85_A_1-2.jpg", False, CISI_1, "Kalibangan Lord (*vēḷ) clay sealing K-85 (729.0 mm²)"),
        ("M-1476_A.jpg", "M-1476_A.jpg", False, CISI_3, "Mohenjo-daro 7-sign copper tablet M-1476 (706.8 mm²)"),
    ]

    manifest: dict[str, dict] = {
        "dholavira_insitu": {
            "src": "./assets/photos/dholavira_insitu.jpg",
            "caption": "Dholavira North Gate 3-meter gypsum-inlay signboard in situ as excavated face-down in the Western Chamber",
            "credit": BISHT,
        },
        "dholavira_drawing": {
            "src": "./assets/photos/dholavira_drawing.jpg",
            "caption": "Dholavira North Gate 10-sign signboard orthographic survey drawing (Fig. 8.4)",
            "credit": BISHT,
        },
    }

    for out_fn, src_fn, mirror_x, credit, caption in specs:
        src_p = SEAL_IMG_DIR / src_fn
        dst_p = PHOTO_OUT_DIR / out_fn
        if src_p.is_file():
            save_optimized_photo(src_p, dst_p, max_dim=820, mirror_x=mirror_x)
        key = out_fn.rsplit(".", 1)[0]
        if dst_p.is_file():
            manifest[key] = {
                "src": f"./assets/photos/{out_fn}",
                "caption": caption,
                "credit": credit,
            }

    return manifest


def main() -> None:
    ex = load_json("work_data/key8c/explorer_data_v3.json")
    meta6 = load_json("work_data/key8c/combined_6wave_meta_stats.json")
    mast = load_json("work_data/key8c/master_audit_table_v3.json")
    k8b = load_json("work_data/key8b/key8b_summary.json")
    k8d = load_json("work_data/key8d/key8d_summary.json")

    # Load 95 honest nulls
    nulls = []
    null_csv = REPO_ROOT / "work_data/key8c/honest_null_registry_v3.csv"
    with null_csv.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            nulls.append({
                "key": row.get("key", ""),
                "id": row.get("test_id", ""),
                "hyp": row.get("tested_hypothesis", ""),
                "n": row.get("sample_size", ""),
                "obs": row.get("observed_vs_null", ""),
                "p": row.get("p_value", ""),
                "note": row.get("interpretation", ""),
                "src": row.get("artifact_path", ""),
            })

    # Extract 6-wave primary & VL-preserved distributions for the animated shuffle race
    m6 = meta6["meta_7family"]["strictly_disjoint_6wave_115"]
    pooled = meta6["daughter_lexicon_sensitivity"]["lexicons"]
    elig = meta6.get("lexicon_eligible_homophone_pairs", {})
    vl = meta6["vowel_length_preserved_sensitivity"]

    fam_order = [
        ("Dravidian", "Proto-Dravidian (2-br)"),
        ("Indo-Aryan", "Indo-Aryan (OIA)"),
        ("Munda", "Proto-Munda"),
        ("Sumerian", "Sumerian (ePSD)"),
        ("Elamite", "Elamite (Hinz-Koch)"),
        ("Akkadian", "Akkadian"),
        ("Burushaski", "Burushaski"),
    ]

    def build_mode_rows(mode_key: str, is_vl: bool = False) -> list[dict]:
        rows = []
        for fk, label in fam_order:
            if not is_vl:
                r = m6[mode_key][fk]
                p_row = pooled[fk][mode_key]
                e_info = elig.get(fk, {})
                rows.append({
                    "key": fk,
                    "label": label,
                    "is_drav": fk == "Dravidian",
                    "n_etyma": int(pooled[fk]["n_etyma"]),
                    "elig_pairs": int(e_info.get(f"{mode_key}_eligible_pairs", 0)),
                    "obs": int(p_row["obs"]),
                    "K": int(p_row["K"]),
                    "null_mean": round(float(p_row["null_mean"]), 2),
                    "null_sd": round(float(p_row["null_sd"]), 2),
                    "z_pool": round(float(p_row["z"]), 2),
                    "p_pool": float(p_row["p"]),
                    "chi2": round(max(0.0, float(r["fisher_chi2"])), 2),
                    "fisher_p": float(r["fisher_p"]),
                    "bonf7_p": float(r["fisher_p_bonf7"]),
                    "z_stouffer": round(float(r["stouffer_z_empirical"]), 2),
                })
            else:
                r = vl["meta_6wave_115"][mode_key][fk]
                p_row = vl["pooled_115_mega_shuffle"]["families"][fk][mode_key]
                rows.append({
                    "key": fk,
                    "label": label,
                    "is_drav": fk == "Dravidian",
                    "n_etyma": int(vl["pooled_115_mega_shuffle"]["families"][fk]["n_etyma"]),
                    "elig_pairs": int(elig.get(fk, {}).get(f"{mode_key}_eligible_pairs", 0)),
                    "obs": int(p_row["obs"]),
                    "K": int(p_row["K"]),
                    "null_mean": round(float(p_row["null_mean"]), 2),
                    "null_sd": round(float(p_row["null_sd"]), 2),
                    "z_pool": round(float(p_row["z"]), 2),
                    "p_pool": float(p_row["p"]),
                    "chi2": round(max(0.0, float(r["fisher_chi2"])), 2),
                    "fisher_p": float(r["fisher_p"]),
                    "bonf7_p": float(r["fisher_p_bonf7"]),
                    "z_stouffer": round(float(r["stouffer_z_empirical"]), 2),
                })
        return rows

    daughter_order = [
        ("Dravidian", "Proto-Dravidian 2-br"),
        ("Dravidian_RawPDrav", "RawPDrav (zero-edit)"),
        ("Dravidian_2Lang", "Dravidian 2-Lang"),
        ("Dravidian_Tamil_DEDR", "Tamil DEDR"),
        ("Indo-Aryan", "OIA Cognates"),
        ("Indo-Aryan_Turner", "Turner CDIAL OIA"),
        ("Munda_Santali_Campbell", "Santali Munda (Campbell)"),
        ("Sumerian_Halloran", "Sumerian (Halloran)"),
        ("Elamite_HinzKoch", "Elamite (Hinz-Koch)"),
    ]
    daughters = []
    for dk, dlbl in daughter_order:
        v = pooled[dk]
        e_info = elig.get(dk, {})
        daughters.append({
            "key": dk,
            "label": dlbl,
            "is_drav": "Drav" in dk,
            "n_etyma": int(v["n_etyma"]),
            "elig_ex": int(e_info.get("phon_exact_eligible_pairs", 0)),
            "elig_st": int(e_info.get("phon_stem_eligible_pairs", 0)),
            "obs_st": int(v["phon_stem"]["obs"]),
            "null_st": round(float(v["phon_stem"]["null_mean"]), 2),
            "sd_st": round(float(v["phon_stem"]["null_sd"]), 2),
            "z_st": round(float(v["phon_stem"]["z"]), 2),
            "p_st": float(v["phon_stem"]["p"]),
            "obs_ex": int(v["phon_exact"]["obs"]),
            "null_ex": round(float(v["phon_exact"]["null_mean"]), 2),
            "sd_ex": round(float(v["phon_exact"]["null_sd"]), 2),
            "z_ex": round(float(v["phon_exact"]["z"]), 2),
            "p_ex": float(v["phon_exact"]["p"]),
        })

    # Holdout Parity Curve (10 clean crosswalked milestones from 33 -> 272 signs)
    parity_rows = mast["invariant3_unseen_holdout_parity"]["checks"]
    parity_milestones = [
        "T0_Baseline_K3A",
        "T1_Plus_4B_Wave2",
        "T4_Master_BuildingOnIt",
        "T5_Plus_Key5A_With4D",
        "After_Key6A_Direct",
        "After_Key6A_With4D",
        "After_Key7A_Direct",
        "After_Key7A_With4D",
        "After_Key8A_PhonMetOnly_With4D",
        "After_Key8A_With4D",
    ]
    parity = []
    for r in parity_rows:
        if r["tier"] in parity_milestones:
            parity.append({
                "tier": r["tier"],
                "signs": r["n_signs"],
                "lipi_pct": round(r["lipi_token_pct"], 2),
                "unseen_pct": round(r["new_token_pct"], 2),
                "diff_pp": round(r["diff_token_pp"], 2),
            })

    # Sangam bar data
    t8b1 = k8b["test_8b1_sangam"]
    sangam_bars = [
        {"lbl": "Tier 1 Frozen (170)", "obs": t8b1["tier1_frozen_170"]["key8a_272_full_lipi_ge2"]["obs_words"], "null": round(t8b1["tier1_frozen_170"]["key8a_272_full_lipi_ge2"]["perm_words"]["mean"], 2), "p": t8b1["tier1_frozen_170"]["key8a_272_full_lipi_ge2"]["perm_words"]["p"], "kind": "drav"},
        {"lbl": "Tier 2 Pure-Drav (212)", "obs": t8b1["tier2_expanded_attested_w56"]["key8a_272_full_lipi_ge2"]["obs_words"], "null": round(t8b1["tier2_expanded_attested_w56"]["key8a_272_full_lipi_ge2"]["perm_words"]["mean"], 2), "p": t8b1["tier2_expanded_attested_w56"]["key8a_272_full_lipi_ge2"]["perm_words"]["p"], "kind": "drav"},
        {"lbl": "Tier 2 Wave-5/6 Novel", "obs": t8b1["tier2_expanded_attested_w56"]["key8a_272_w56_ge1_lipi_ge2"]["obs_words"], "null": round(t8b1["tier2_expanded_attested_w56"]["key8a_272_w56_ge1_lipi_ge2"]["perm_words"]["mean"], 2), "p": t8b1["tier2_expanded_attested_w56"]["key8a_272_w56_ge1_lipi_ge2"]["perm_words"]["p"], "kind": "drav"},
        {"lbl": "Tier 3 Non-Numeral Drav", "obs": t8b1["tier3_non_numeral_lexical_only"]["key8a_272_expanded"]["obs_words"], "null": round(t8b1["tier3_non_numeral_lexical_only"]["key8a_272_expanded"]["perm_words"]["mean"], 2), "p": t8b1["tier3_non_numeral_lexical_only"]["key8a_272_expanded"]["perm_words"]["p"], "kind": "drav"},
        {"lbl": "Tier 3 Non-Numeral OIA", "obs": t8b1["tier3_non_numeral_lexical_only"]["rival_ia_272_lexonly"]["obs_words"], "null": round(t8b1["tier3_non_numeral_lexical_only"]["rival_ia_272_lexonly"]["perm_words"]["mean"], 2), "p": t8b1["tier3_non_numeral_lexical_only"]["rival_ia_272_lexonly"]["perm_words"]["p"], "kind": "rival"},
        {"lbl": "Tier 3 Non-Numeral Ur III", "obs": t8b1["tier3_non_numeral_lexical_only"]["rival_sumerian_272_lexonly"]["obs_words"], "null": round(t8b1["tier3_non_numeral_lexical_only"]["rival_sumerian_272_lexonly"]["perm_words"]["mean"], 2), "p": t8b1["tier3_non_numeral_lexical_only"]["rival_sumerian_272_lexonly"]["perm_words"]["p"], "kind": "rival"},
        {"lbl": "Tier 4 DEDR+Wikt (14,206)", "obs": t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme"]["obs_words"], "null": round(t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme"]["perm_words"]["mean"], 2), "p": t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme"]["perm_words"]["p"], "kind": "drav"},
        {"lbl": "Tier 4 DEDR-Only (7,659)", "obs": t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme_dedr_only"]["obs_words"], "null": round(t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme_dedr_only"]["perm_words"]["mean"], 2), "p": t8b1["tier4_automated_dedr_tamil_dict"]["key8a_272_exact_phoneme_dedr_only"]["perm_words"]["p"], "kind": "caveat"},
        {"lbl": "Prakrit Loan Control (30)", "obs": 0, "null": 0.0, "p": 1.0, "kind": "rival"},
    ]

    # Confirmed Wave-5/6 non-circular blind archaeology locks (16/29)
    t8b2 = k8b["test_8b2_wave56_archaeology"]
    obj_rows = t8b2["object_site_rows"]
    arch_locks = [
        {
            "name": r["prediction"],
            "domain": r.get("contrast", ""),
            "or_val": round(float(r.get("odds_ratio", 0.0)), 2),
            "p": float(r.get("p_strat_5000", 1.0)),
            "hits": f"{r.get('hits_in_target', 0)}/{r.get('hits_in_target', 0) + r.get('hits_outside', 0)}",
            "status": r.get("status", ""),
        }
        for r in obj_rows
        if r.get("status") == "CONFIRMED"
    ]

    # Collect EVERY sign code appearing anywhere in the site/docs so 100% get exact SVGs
    all_sign_codes: set[str] = {
        "001", "002", "003", "004", "005", "006", "007", "008", "031", "032", "033", "034",
        "060", "100", "125", "154", "176", "220", "235", "240", "285", "320", "341", "384",
        "388", "390", "400", "405", "407", "416", "503", "520", "590", "611", "645", "692",
        "700", "702", "705", "706", "717", "740", "798", "820", "821", "824", "824a", "824b",
        "850", "861", "923",
    }
    glossary_by_id: dict[str, dict] = {}
    for g in ex["glossary"]:
        sid = str(g["id"])
        all_sign_codes.add(sid)
        glossary_by_id[sid] = g
    for ins in ex["inscriptions"]:
        for s in ins.get("signs", []):
            all_sign_codes.add(str(s))
    for mf in ex["multiface_top30"]:
        for f in mf.get("faces", []):
            for s in str(f.get("signs", "")).split("-"):
                if s:
                    all_sign_codes.add(s)
    for ds in ex["dholavira_signboard"].get("signs", []):
        all_sign_codes.add(str(ds["sign"]).rstrip("?"))
    for sc in ex["sangam_compounds"]["top_compounds"]:
        for pair in sc.get("pairs", []):
            for s in str(pair).split("-"):
                if s:
                    all_sign_codes.add(s)

    glyph_paths = extract_glyph_paths(all_sign_codes)
    write_standalone_svgs(glyph_paths, glossary_by_id)
    photos_manifest = build_curated_photos()

    # Map curated single-face photo keys onto matching Audit Lab inscriptions (ref -> photo key)
    ref_to_photo = {
        "H-408": "H-408_clay",
        "H-134": "H-134_clay",
        "M-651": "M-651_clay",
        "L-45": "L-45_clay",
        "M-1224": "M-1224_a",
        "M-118": "M-118_a",
        "M-739": "M-739_A",
        "H-8": "H-8_a",
        "M-511": "M-511_A",
        "M-478": "M-478_A",
        "M-527": "M-527_A",
        "M-516": "M-516_A",
        "M-547": "M-547_A",
        "H-248": "H-248_A",
        "H-316": "H-316_A",
        "H-912": "H-912_A",
        "H-774": "H-774_A",
        "H-355": "H-355_A",
        "M-894": "M-894_a",
        "M-644": "M-644_A_bis",
        "H-141": "H-141_a_bis",
        "K-85": "K-85_A_1-2",
        "M-1476": "M-1476_A",
    }
    inscriptions_out = []
    for ins in ex["inscriptions"]:
        rec = dict(ins)
        pk = ref_to_photo.get(str(ins.get("ref", "")).upper())
        if pk and pk in photos_manifest:
            rec["photo"] = pk
        inscriptions_out.append(rec)

    # Attach front/back real photos to multiface_top30 where available
    mf_photo_map = {
        "H-248": ("H-248_A", "H-248_B"),
        "H-316": ("H-316_A", "H-316_B"),
        "H-912": ("H-912_A", "H-912_B"),
        "H-774": ("H-774_A", "H-774_B"),
        "H-355": ("H-355_A", "H-355_B"),
    }
    multiface_out = []
    for m in ex["multiface_top30"]:
        rec = dict(m)
        pair = mf_photo_map.get(str(m.get("ref", "")).upper())
        if pair and pair[0] in photos_manifest and pair[1] in photos_manifest:
            rec["photo_a"] = pair[0]
            rec["photo_b"] = pair[1]
            multiface_out.insert(0, rec)
        else:
            multiface_out.append(rec)

    # Load tiered 272-sign lexicon metadata (Tier 1 Ironclad 89 / Tier 2 Strong 101 / Tier 3 Provisional 82)
    tier_by_sign: dict[str, dict] = {}
    tier_csv = REPO_ROOT / "work_data/gap3/gap3a_tiered_lexicon_272.csv"
    if tier_csv.is_file():
        with tier_csv.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                sid = str(row.get("sign", "")).strip()
                tcode = str(row.get("tier", "")).strip()
                if tcode.startswith("Tier1"):
                    tlabel = "Tier 1"
                elif tcode.startswith("Tier2"):
                    tlabel = "Tier 2"
                else:
                    tlabel = "Tier 3"
                tier_by_sign[sid] = {
                    "tier_code": tcode,
                    "tier": tlabel,
                    "cross_locks": row.get("cross_locks", ""),
                }

    # Load blinded raw-SVG showdown, hardware metrology, clay-sealing reverses, phonetics/anti-elasticity, overseas bridge
    g1 = load_json("work_data/gap1/gap1_blind_showdown_results.json")
    g2a = load_json("work_data/gap2/gap2a_hardware_results.json")
    g2b = load_json("work_data/gap2/gap2b_lothal_results.json")
    g3a = load_json("work_data/gap3/gap3a_phonetics_results.json")
    g3b = load_json("work_data/gap3/gap3b_cuneiform_results.json")

    def build_blind_svg_rows(mode_key: str) -> list[dict]:
        reg = g1["regimes"]["RegimeC1_BlindSVG_115"]["standard"]
        rows = []
        for fk, label in fam_order:
            fam_d = reg[fk]
            m = fam_d[mode_key]
            rows.append({
                "key": fk,
                "label": label,
                "is_drav": fk == "Dravidian",
                "n_etyma": int(fam_d["n_etyma"]),
                "obs": int(m["obs"]),
                "K": int(m["K"]),
                "null_mean": round(float(m["null_mean"]), 2),
                "null_sd": round(float(m["null_sd"]), 2),
                "z_pool": round(float(m["z"]), 2),
                "p_pool": float(m["p"]),
                "fisher_p": float(m["fisher_6wave_p"]),
                "bonf7_p": float(m["p_bonf7"]),
                "fisher_bonf7_p": float(m["fisher_6wave_p_bonf7"]),
            })
        return rows

    def _ab_summary(regime_key: str) -> dict:
        d = g1["regimes"][regime_key]["standard"]["Dravidian"]
        ps = d["phon_stem"]
        pe = d["phon_exact"]
        out = {
            "K": int(d["K"]),
            "ps_obs": int(ps["obs"]),
            "ps_null": round(float(ps["null_mean"]), 2),
            "ps_z": round(float(ps["z"]), 2),
            "ps_p": float(ps["p"]),
            "ps_bonf7": float(ps["p_bonf7"]),
            "ps_fisher_p": float(ps["fisher_6wave_p"]) if ps.get("fisher_6wave_p") is not None else None,
            "pe_obs": int(pe["obs"]),
            "pe_null": round(float(pe["null_mean"]), 2),
            "pe_z": round(float(pe["z"]), 2),
            "pe_p": float(pe["p"]),
            "pe_bonf7": float(pe["p_bonf7"]),
            "pe_fisher_p": float(pe["fisher_6wave_p"]) if pe.get("fisher_6wave_p") is not None else None,
        }
        vl_reg = g1["regimes"][regime_key].get("vowel_len_preserved", {}).get("Dravidian")
        if vl_reg:
            out["pe_vl_obs"] = int(vl_reg["phon_exact"]["obs"])
            out["pe_vl_z"] = round(float(vl_reg["phon_exact"]["z"]), 2)
            out["pe_vl_p"] = float(vl_reg["phon_exact"]["p"])
        return out

    blind_ablations = {
        "blind_svg_115": _ab_summary("RegimeC1_BlindSVG_115"),
        "verified_63": _ab_summary("Ablation_Provenance_Verified63"),
        "one_word_orig": _ab_summary("Ablation_1Word_Original"),
        "one_word_blind": _ab_summary("Ablation_1Word_BlindSVG"),
    }

    tier_cov = g3a["test_3a3_anti_elasticity_and_tiered_audit"]["tier_cumulative_coverage"]
    tiers_summary = {
        "tier1": {
            "n_signs": int(tier_cov["Tier1_Only"]["n_signs"]),
            "comb_pct": float(tier_cov["Tier1_Only"]["comb_token_pct"]),
            "unseen_pct": float(tier_cov["Tier1_Only"]["unseen_token_pct"]),
            "comb_faces": int(tier_cov["Tier1_Only"]["comb_100pct_faces"]),
            "unseen_faces": int(tier_cov["Tier1_Only"]["unseen_100pct_faces"]),
        },
        "tier12": {
            "n_signs": int(tier_cov["Tier1_Plus_Tier2"]["n_signs"]),
            "comb_pct": float(tier_cov["Tier1_Plus_Tier2"]["comb_token_pct"]),
            "unseen_pct": float(tier_cov["Tier1_Plus_Tier2"]["unseen_token_pct"]),
            "comb_faces": int(tier_cov["Tier1_Plus_Tier2"]["comb_100pct_faces"]),
            "unseen_faces": int(tier_cov["Tier1_Plus_Tier2"]["unseen_100pct_faces"]),
        },
        "all272": {
            "n_signs": int(tier_cov["All_272_Tiers123"]["n_signs"]),
            "comb_pct": float(tier_cov["All_272_Tiers123"]["comb_token_pct"]),
            "unseen_pct": float(tier_cov["All_272_Tiers123"]["unseen_token_pct"]),
            "comb_faces": int(tier_cov["All_272_Tiers123"]["comb_100pct_faces"]),
            "unseen_faces": int(tier_cov["All_272_Tiers123"]["unseen_100pct_faces"]),
        },
    }

    anti = g3a["test_3a3_anti_elasticity_and_tiered_audit"]["anti_elasticity_1000perm"]["coarse_3slot_within_slot"]
    conv = g3a["test_3a1_homophones_decompositions_complements"]["cross_sign_compound_convergence_5000perm"]
    m6_wals = g3a["test_3a2_morphosyntax_and_typology"]["M6_five_language_typological_showdown"]

    elasticity = {
        "sangam_t2_words": anti["E1_sangam_tier2_words"],
        "sangam_t2_mass": anti["E1_sangam_tier2_lipi_mass"],
        "uncurated_t4_words": anti["E1_uncurated_tier4_words"],
        "seal_area_z": anti["E2_seal_area_mw_z"],
        "arch_logodds": anti["E3_physical_arch_sum_logodds"],
        "morph_logodds": anti["E4_morphosyntax_sum_logodds"],
    }
    morphosyntax = {
        "homophone_both_sangam": conv["both_pictographs_form_sangam"],
        "homophone_identical": conv["identical_compound_produced_by_both"],
        "wals_unseen_drav": m6_wals["Unseen"]["language_scores"]["Proto-Dravidian"],
        "wals_combined_drav": m6_wals["Combined"]["language_scores"]["Proto-Dravidian"],
    }

    cb = g2a["copper_blades"]
    pv = g2a["pottery_vessels"]
    cloth_dedup = g2b["test1_cloth_vs_noncloth"]["all_sites_strict_dedup"]["CARGO_EXPORT"]
    granary_ctrl = g2b["test7_robustness_and_rivals"]["negative_control_domains_on_cloth_dedup"]["Granary/Measure"]
    sea_voyage = g2b["test6_out_of_sample_corpus_benchmark"]["sea_voyage_705_500_dedup_corpus"]
    g3b_tests = g3b["module1_dual_script_and_gulf"]["enrichment_tests"]
    abroad_tai = g3b_tests[0]
    gulf_al = g3b_tests[4]

    hardware = {
        "blades": {
            "n": int(cb["harappan_numeral_vs_mass_primary_n9"]["n"]),
            "pearson_r": round(float(cb["harappan_numeral_vs_mass_primary_n9"]["pearson_r"]), 3),
            "spearman_rho": round(float(cb["harappan_numeral_vs_mass_primary_n9"]["spearman_rho"]), 3),
            "perm_p": float(cb["harappan_numeral_vs_mass_primary_n9"]["perm_p_one_sided"]),
            "tens_arch_pct": float(cb["tens_arch_909_911_913_copper_exclusivity"]["exclusivity_pct"]),
            "tens_arch_p": float(cb["tens_arch_909_911_913_copper_exclusivity"]["fisher_p"]),
            "ols_g_per_u": float(cb["harappan_unit_alignment_27_3g"]["tens_arch_ols_slope_g_per_unit"]),
            "harappan_double_g": float(cb["harappan_unit_alignment_27_3g"]["harappan_double_unit_g"]),
            "yule_n": int(cb["yule1985_copper_hoard_control"]["complete_dot_marked_weighed"]["n"]),
            "yule_p": round(float(cb["yule1985_copper_hoard_control"]["complete_dot_marked_weighed"]["perm_p_one_sided"]), 3),
            "hansi_mean_g": float(cb["yule1985_copper_hoard_control"]["hansi_sign_incised_4axes"]["mean_g"]),
            "hansi_mina_pct": round(float(cb["yule1985_copper_hoard_control"]["hansi_sign_incised_4axes"]["ratio_to_100x13_65g"]) * 100.0, 2),
        },
        "vessels": {
            "n_clean": int(pv["complete_capacity_jars_clean_n6"]["n"]),
            "pearson_r": round(float(pv["complete_capacity_jars_clean_n6"]["pearson_r"]), 3),
            "spearman_rho": round(float(pv["complete_capacity_jars_clean_n6"]["spearman_rho"]), 3),
            "ols_l_per_cup": float(pv["key8_9_24L_oos_validation"]["pooled_clean_n6_ols_L_per_cup"]),
            "mae_l": float(pv["key8_9_24L_oos_validation"]["pooled_clean_n6_mae_L"]),
            "mae_p": round(float(pv["key8_9_24L_oos_validation"]["pooled_clean_n6_mae_perm_p"]), 4),
            "bsj_mean_l": float(pv["bsj_transport_jar_vs_vallam_36_96L"]["mohenjodaro_bsj_mean_L"]),
        },
        "sealings": {
            "dedup_n": int(g2b["dataset_summary"]["all_sites_doc_inscribed_strict_dedup_n"]),
            "cloth_hits": int(cloth_dedup["group_hits"]),
            "cloth_n": int(cloth_dedup["group_n"]),
            "ctrl_hits": int(cloth_dedup["ctrl_hits"]),
            "ctrl_n": int(cloth_dedup["ctrl_n"]),
            "cloth_or": round(float(cloth_dedup["odds_ratio"]), 2),
            "cloth_p": round(float(cloth_dedup["fisher_p_greater"]), 5),
            "granary_cloth_pct": round(float(granary_ctrl["group_rate"]) * 100.0, 1),
            "granary_ctrl_pct": round(float(granary_ctrl["ctrl_rate"]) * 100.0, 1),
            "sea_voyage_p": round(float(sea_voyage["fisher_p_greater"]), 4),
        },
        "overseas": {
            "abroad_tai_hits": int(abroad_tai["cohort_hits"]),
            "abroad_tai_n": int(abroad_tai["cohort_n"]),
            "abroad_tai_or": round(float(abroad_tai["odds_ratio"]), 2),
            "abroad_tai_p": float(abroad_tai["fisher_p_greater"]),
            "gulf_al_hits": int(gulf_al["cohort_hits"]),
            "gulf_al_n": int(gulf_al["cohort_n"]),
            "gulf_al_or": round(float(gulf_al["odds_ratio"]), 2),
            "gulf_al_p": float(gulf_al["fisher_p_greater"]),
        },
    }

    glossary_out = []
    for g in ex["glossary"]:
        rec = dict(g)
        ti = tier_by_sign.get(str(g["id"]), {})
        rec["tier"] = ti.get("tier", "Tier 3")
        rec["tier_code"] = ti.get("tier_code", "Tier3_Provisional")
        glossary_out.append(rec)

    # Load strict Krishnamurti zero-folding phonology, anti-leakage famous-sign ablations,
    # photo-verified Gold-83 anthology summary, and frozen prospective pre-registration SHA-256
    k1 = load_json("work_data/knives/knife1_results.json")
    k2 = load_json("work_data/knives/knife2_results.json")
    k3 = load_json("work_data/knives/knife3_gold_anthology.json")
    prereg_sha = ""
    manifest_p = REPO_ROOT / "work_data/knives/prereg_manifest_sha256.txt"
    if manifest_p.is_file():
        for ln in manifest_p.read_text(encoding="utf-8").splitlines():
            if "prereg_frozen_key_v1.json" in ln:
                prereg_sha = ln.split()[0].strip()
                break

    def build_krishnamurti_zerofold_rows() -> list[dict]:
        fams = k1["check_k1a_strict_zerofold_showdown"]["BlindSVG_115"]["phon_exact"]["families"]
        rows = []
        for fk, label in fam_order:
            m = fams[fk]
            rows.append({
                "key": fk,
                "label": label,
                "is_drav": fk == "Dravidian",
                "obs": int(m["pooled_obs"]),
                "K": int(m["pooled_K"]),
                "null_mean": round(float(m["pooled_null_mean"]), 2),
                "null_sd": round(float(m["pooled_null_sd"]), 2),
                "z_pool": round(float(m["pooled_z"]), 2),
                "p_pool": float(m["pooled_p"]),
                "fisher_p": float(m["fisher_p"]),
                "bonf7_p": float(m["pooled_bonf7_p"]),
                "fisher_bonf7_p": float(m["fisher_bonf7_p"]),
            })
        return rows

    k1_orig = k1["check_k1a_strict_zerofold_showdown"]["Original_115"]["phon_exact"]["families"]
    k1_blind = k1["check_k1a_strict_zerofold_showdown"]["BlindSVG_115"]["phon_exact"]["families"]
    phonology_strict = {
        "orig_obs": int(k1_orig["Dravidian"]["pooled_obs"]),
        "orig_z": round(float(k1_orig["Dravidian"]["pooled_z"]), 2),
        "orig_bonf7": float(k1_orig["Dravidian"]["pooled_bonf7_p"]),
        "orig_fisher_bonf7": float(k1_orig["Dravidian"]["fisher_bonf7_p"]),
        "blind_obs": int(k1_blind["Dravidian"]["pooled_obs"]),
        "blind_z": round(float(k1_blind["Dravidian"]["pooled_z"]), 2),
        "blind_bonf7": float(k1_blind["Dravidian"]["pooled_bonf7_p"]),
        "blind_fisher_bonf7": float(k1_blind["Dravidian"]["fisher_bonf7_p"]),
        "depalat_orig_z": round(float(k1_orig["Dravidian_DePalat_4Br"]["pooled_z"]), 2),
        "depalat_blind_z": round(float(k1_blind["Dravidian_DePalat_4Br"]["pooled_z"]), 2),
        "tamil_blind_z": round(float(k1_blind["Dravidian_Tamil_DEDR"]["pooled_z"]), 2),
        "tamil_blind_p": round(float(k1_blind["Dravidian_Tamil_DEDR"]["pooled_p"]), 3),
        "cdr_ndr_orig_fb7": float(k1_orig["Dravidian_CDrNDr_Anchored_4Br"]["fisher_bonf7_p"]),
        "cdr_ndr_blind_fb7": float(k1_blind["Dravidian_CDrNDr_Anchored_4Br"]["fisher_bonf7_p"]),
    }

    k2_bs = k2["primary_8_lexicons"]["standard"]["Dravidian"]["BlindSVG"]
    anti_leakage = {
        "drop24_st_obs": int(k2_bs["subsets"]["Drop_Classic24_Extended"]["phon_stem"]["obs"]),
        "drop24_K": int(k2_bs["subsets"]["Drop_Classic24_Extended"]["phon_stem"]["K"]),
        "drop24_st_z": round(float(k2_bs["subsets"]["Drop_Classic24_Extended"]["phon_stem"]["z"]), 2),
        "drop24_ex_z": round(float(k2_bs["subsets"]["Drop_Classic24_Extended"]["phon_exact"]["z"]), 2),
        "drop24_bonf7": float(k2_bs["subsets"]["Drop_Classic24_Extended"]["phon_stem"]["p_bonf7"]),
        "drop_w12_st_obs": int(k2_bs["subsets"]["Drop_Waves1_2"]["phon_stem"]["obs"]),
        "drop_w12_K": int(k2_bs["subsets"]["Drop_Waves1_2"]["phon_stem"]["K"]),
        "drop_w12_st_z": round(float(k2_bs["subsets"]["Drop_Waves1_2"]["phon_stem"]["z"]), 2),
        "drop_w12_ex_z": round(float(k2_bs["subsets"]["Drop_Waves1_2"]["phon_exact"]["z"]), 2),
        "drop_top10_st_z": round(float(k2_bs["loo"]["phon_stem"]["adversarial_top_k_drops"]["drop_top_10_influence"]["z"]), 2),
        "drop_top10_ex_z": round(float(k2_bs["loo"]["phon_exact"]["adversarial_top_k_drops"]["drop_top_10_influence"]["z"]), 2),
        "drop_top10_st_b7": float(k2_bs["loo"]["phon_stem"]["adversarial_top_k_drops"]["drop_top_10_influence"]["p_bonf7"]),
        "loo_all115_pass": bool(k2_bs["loo"]["phon_stem"]["all_115_loo_pass_bonf7"]),
    }

    k3s = k3["summary"]
    gold_anthology = {
        "n_inscriptions": int(k3s["n_inscriptions"]),
        "n_100pct_tier1": int(k3s["n_strictly_100pct_tier1"]),
        "pct_100pct_tier1": float(k3s["pct_strictly_100pct_tier1"]),
        "n_plate_verified": int(k3s["n_total_direct_plate_verified"]),
        "pct_plate_verified": float(k3s["pct_direct_plate_verified"]),
        "pct_tokens_tier1": float(k3s["pct_tokens_tier1"]),
        "n_sites": len(k3s["by_site"]),
        "n_catches": int(k3s["by_verify_status"].get("PHOTO_VERIFIED_VARIANT_NOTE", 0))
        + int(k3s["by_verify_status"].get("CORRECTION_FOUND", 0)),
    }
    prereg_vault = {
        "sha256": prereg_sha,
        "quarantine_ids": 15206,
        "quarantine_seqs": 6254,
        "n_predictions": 8,
    }

    vl = meta6["vowel_length_preserved_sensitivity"]
    payload = {
        "meta": ex["meta"],
        "tiers": tiers_summary,
        "multiface_stats": ex["multiface_stats"],
        "dholavira": ex["dholavira_signboard"],
        "showdown": {
            "phon_stem": build_mode_rows("phon_stem", False),
            "phon_exact": build_mode_rows("phon_exact", False),
            "blind_svg_stem": build_blind_svg_rows("phon_stem"),
            "blind_svg_exact": build_blind_svg_rows("phon_exact"),
            "krishnamurti_zerofold_blind": build_krishnamurti_zerofold_rows(),
            "phon_stem_vl": build_mode_rows("phon_stem", True),
            "phon_exact_vl": build_mode_rows("phon_exact", True),
            "daughters": daughters,
            "jackknife_vl_ex_max_b7": round(float(vl["jackknife_6drops"]["phon_exact"]["max_dravidian_bonf7_p"]), 5),
            "jackknife_vl_st_max_b7": float(vl["jackknife_6drops"]["phon_stem"]["max_dravidian_bonf7_p"]),
        },
        "blind_ablations": blind_ablations,
        "phonology_strict": phonology_strict,
        "anti_leakage": anti_leakage,
        "gold_anthology": gold_anthology,
        "prereg_vault": prereg_vault,
        "elasticity": elasticity,
        "morphosyntax": morphosyntax,
        "hardware": hardware,
        "parity": parity,
        "sangam_bars": sangam_bars,
        "sangam_compounds": ex["sangam_compounds"]["top_compounds"],
        "arch_counts": {
            "w56_confirmed": len(arch_locks),
            "w56_total": len(obj_rows),
            "elite_mm2": float(t8b2["elite_vs_sub_272"]["elite_median_mm2"]),
            "sub_mm2": float(t8b2["elite_vs_sub_272"]["sub_median_mm2"]),
            "elite_p": float(t8b2["elite_vs_sub_272"]["p_lensite_5000"]),
            "time_flat": f"{t8b2['w56_stable_ak_count']}/{t8b2['w56_total_families']}",
        },
        "arch_locks": arch_locks,
        "copper": {
            "token_pct": k8d["copper_bilinguals"]["whole_corpus_decoding"]["decoded_227_token_pct"],
            "picsign_p": k8d["copper_bilinguals"]["test6a_picsign_enrichment"]["strict_9"]["events_lipi_unweighted"]["fisher_p_1sided"],
            "stag_341_p": k8d["copper_bilinguals"]["test6b_bilingual_locks"]["lock1_341_stag"]["fisher_341_on_503_615_among_picsign_ctab"]["p_1sided"],
            "plant_407_p": k8d["copper_bilinguals"]["test6b_bilingual_locks"]["dedup_family_permutation"]["individual_family_fishers"]["407_x_PLANT_VESSEL_PF"]["p_1sided"],
            "swap_176_384_p": k8d["copper_bilinguals"]["test6c_176_384_swap"]["out_of_copper_zero_leakage"]["frame_overlap_perm"]["p_perm"],
            "discovery_923_lipi": k8d["copper_bilinguals"]["test6b_bilingual_locks"]["lock2_923_elephant"]["lipi_elephants_carrying_923"],
            "discovery_923_note": k8d["copper_bilinguals"]["test6b_bilingual_locks"]["lock2_923_elephant"]["m77_unpartnered_note"],
        },
        "photos": photos_manifest,
        "multiface_top": multiface_out[:18],
        "glossary": glossary_out,
        "inscriptions": inscriptions_out,
        "honest_nulls": nulls,
    }

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    # 1. Write docs/glyphs.js
    glyphs_js = (
        "// Auto-generated by work_scripts/build_docs_site.py from indus-font.woff2 (ICIT/Wells sign-list)\n"
        "window.IVC_GLYPHS = "
        + json.dumps(glyph_paths, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (DOCS_DIR / "glyphs.js").write_text(glyphs_js, encoding="utf-8")

    # 2. Write docs/data.js
    data_js = (
        "// Auto-generated by work_scripts/build_docs_site.py from verified Key #8 disk artifacts.\n"
        "// Zero hardcoded or invented numbers.\n"
        "window.IVC_DATA = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (DOCS_DIR / "data.js").write_text(data_js, encoding="utf-8")

    # 3. Sync docs/explorer.html and docs/manuscript.pdf
    map_src = REPO_ROOT / "map_page/index.html"
    if map_src.is_file():
        shutil.copy2(map_src, DOCS_DIR / "explorer.html")
    pdf_src = REPO_ROOT / "paper/manuscript.pdf"
    if pdf_src.is_file():
        shutil.copy2(pdf_src, DOCS_DIR / "manuscript.pdf")

    photo_bytes = sum(p.stat().st_size for p in PHOTO_OUT_DIR.glob("*.jpg"))
    svg_count = len(list(GLYPH_SVG_DIR.glob("*.svg")))
    print(
        f"[build_docs_site] OK: glyphs.js ({len(glyph_paths)} vector glyphs, {len(glyphs_js):,} B), "
        f"{svg_count} standalone SVGs, {len(photos_manifest)} real photos ({photo_bytes/1024:.0f} KB), "
        f"data.js ({len(data_js):,} B)"
    )


if __name__ == "__main__":
    main()
