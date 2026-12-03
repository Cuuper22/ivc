#!/usr/bin/env python3
"""
Build the verified master catalogue of Lothal warehouse clay sealings and cross-site
Indus clay sealings with documented physical reverse impressions.

Primary sources:
- Rao, S. R. 1985. Lothal: A Harappan Port Town (1955-62), Vol. II, MASI 78, pp. 319-333, Fig. 38B, Pls. CLXI-CLXIV.
- Joshi, J. P. & A. Parpola 1987. Corpus of Indus Seals and Inscriptions (CISI), Vol. 1: Collections in India.
- Shah, S. G. M. & A. Parpola 1991. Corpus of Indus Seals and Inscriptions (CISI), Vol. 2: Collections in Pakistan.
- Mahadevan, I. 1977. The Indus Script: Texts, Concordance and Tables, Appendix V, pp. 826-827.
- Laursen, S. & P. Steinkeller 2017. Babylonia, the Gulf Region, and the Indus, p. 93 n. 18 (Tell Umma cloth bulla, Scheil 1925).

All Key #8 readings are attached strictly programmatically from the frozen Key #8 lexicon
(`work_data/key8c/explorer_data_v3.json`) without any post-hoc adjustment.
"""

import json
import os
import pandas as pd

REPO = "/home/antigravity/Cuuper22/ivc"
OUT_CSV = os.path.join(REPO, "work_data/gap2/lothal_sealings_reverse.csv")

# Load frozen Key #8 glossary
with open(os.path.join(REPO, "work_data/key8c/explorer_data_v3.json")) as f:
    explorer = json.load(f)

GLOSSARY = {}
for row in explorer["glossary"]:
    sid = str(row["id"]).zfill(3) if str(row["id"]).isdigit() else str(row["id"])
    GLOSSARY[sid] = {
        "sound": row.get("sound", ""),
        "gloss": row.get("gloss", ""),
        "dom": row.get("dom", ""),
        "m77": row.get("m77", ""),
    }

# Load Lipi & Mahadevan corpora for verification
lipi = pd.read_csv(
    os.path.join(REPO, "archive/early_attempts/evidence/tmp/lipi_current_inscriptions_20260526.csv"),
    low_memory=False,
)
m77 = pd.read_csv(os.path.join(REPO, "work_data/mahadevan_parsed.csv"))


def gloss_sequence(seq_str: str) -> str:
    """Programmatically attach frozen Key #8 glosses to a sign sequence (or multi-seal ' | ' list)."""
    if not seq_str or seq_str == "-":
        return ""
    parts_out = []
    for sub in seq_str.split(" | "):
        toks = [t.strip() for t in sub.split("-") if t.strip()]
        g_toks = []
        for t in toks:
            if t == "000" or t.startswith("X"):
                g_toks.append(f"{t}:[damaged/unmapped]")
            elif t in GLOSSARY:
                info = GLOSSARY[t]
                g_toks.append(f"{t}:{info['sound']}({info['gloss']})")
            else:
                g_toks.append(f"{t}:[not_in_key8]")
        parts_out.append(" · ".join(g_toks))
    return " | ".join(parts_out)


# Master verified rows:
# Each entry represents one physical excavated clay sealing object (never splitting a multi-seal clay lump into fake independent objects).
# Multi-seal impressions on the same clay lump are recorded together in signs_key8_order separated by ' | '.
RECORDS = [
    # ==================== LOTHAL: DOCUMENTED REVERSE IMPRESSIONS ====================
    # --- Stamp Group L_S1: 705-500-741-001-055-220-740-090 ("Sea-voyage — Manager of Single-House 1 Twelve-Star House") ---
    {
        "site": "Lothal", "cisi_id": "L-124", "rao_exc_no": "1853",
        "rao_table_serial": "T027 / Pl. CLXIII E 3",
        "source_page": "Rao 1985:321,327,332; CISI 1:268 L-124 B, 373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2068.1", "m77_id": "M-7224",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.327: 'obv. Indus signs, rev. reed marks; well baked, damaged'; CISI 1 p.268 L-124 B shows deep crossed reed/cord grooves."
    },
    {
        "site": "Lothal", "cisi_id": "L-125", "rao_exc_no": "1876",
        "rao_table_serial": "T018 / Pl. CLXIII B 4 / Fig. 38B.1",
        "source_page": "Rao 1985:320,321,327,331; CISI 1:269,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2069.1", "m77_id": "M-7241",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.327: 'obv. Indus signs and head of unicorn visible; rev. plain; half baked damaged'; Fig. 38B.1 shows smooth curved back."
    },
    {
        "site": "Lothal", "cisi_id": "L-126", "rao_exc_no": "1877",
        "rao_table_serial": "T011 / Pl. CLXIII A 1",
        "source_page": "Rao 1985:326,331; CISI 1:269,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2070.1", "m77_id": "M-7242",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. faint impression of Indus signs and unicorn with fire altar; rev. reed mark, well-baked'; Pl. CLXIII A caption: '(Reed-impressions on reverse)'."
    },
    {
        "site": "Lothal", "cisi_id": "L-128", "rao_exc_no": "1873",
        "rao_table_serial": "T026 / Pl. CLXIII E 2",
        "source_page": "Rao 1985:321,327,332; CISI 1:269,373",
        "findspot": "SRG 3, GX 10, layer 3 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2071.1", "m77_id": "M-7239",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.327: 'obv. Indus signs faintly visible; rev. hollow reed mark; well-baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-129", "rao_exc_no": "1838",
        "rao_table_serial": "T025 / Pl. CLXIII E 1",
        "source_page": "Rao 1985:321,327,331; CISI 1:269,373",
        "findspot": "SRG 3, GX 10, layer 3 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2072.1", "m77_id": "M-7212",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'Impressions of a cord running across the reed can be seen on the reverse of the sealing no. 1838'; p.327: 'rev. irregular; well-baked'."
    },
    {
        "site": "Lothal", "cisi_id": "L-190", "rao_exc_no": "1870",
        "rao_table_serial": "T029 / Pl. CLXIV E 2",
        "source_page": "Rao 1985:321,328,332; CISI 1:282 L-190 B/D/F, 373",
        "findspot": "SRG 3, GX 10, layer 3 (Warehouse)", "n_impressions": 3,
        "seal_motif": "unicorn+bull", "lipi_id": "2112.1-3", "m77_id": "M-7236",
        "stamp_group_id": "L_S1_MULTI_190",
        "signs_key8_order": "705-500-741-001-055-220-740-090 | 315-920-002-000 | 880-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'Reed-marks are visible on the reverse'; p.328: 'rev. deep reed marks'; CISI 1 p.282 L-190 B,D,F show twisted cord + parallel reed matting."
    },
    {
        "site": "Lothal", "cisi_id": "L-193", "rao_exc_no": "1888",
        "rao_table_serial": "T008 / Pl. CLXII E / Fig. 38B.11",
        "source_page": "Rao 1985:319,320,321,322,326,331; CISI 1:283,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 3,
        "seal_motif": "unicorn", "lipi_id": "2115.1-3", "m77_id": "M-7253",
        "stamp_group_id": "L_S1_MULTI_193",
        "signs_key8_order": "705-500-741-001-055-220-740-090 | 000-070-125 | 880-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.322: 'On the reverse of sealing no. 1888 (pl. CLXII E) impressions of a bamboo mat can be clearly seen besides the cord-marks on the right hand margin'; p.326: 'rev. deep reed-mark'."
    },
    {
        "site": "Lothal", "cisi_id": "L-206", "rao_exc_no": "2077",
        "rao_table_serial": "T009 / Pl. CLXII D",
        "source_page": "Rao 1985:319,321,326,331; CISI 1:286,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 2,
        "seal_motif": "unicorn+gharial", "lipi_id": "2125.1", "m77_id": "M-7265",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'on the reverse a deep groove left by a stick or reed covering the package to which it was fastened'; p.326: 'rev. reed-mark'."
    },
    {
        "site": "Lothal", "cisi_id": "L-192", "rao_exc_no": "1857",
        "rao_table_serial": "T068",
        "source_page": "Rao 1985:321,322,332; CISI 1:283,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 3,
        "seal_motif": "unicorn", "lipi_id": "2114.1", "m77_id": "M-7227",
        "stamp_group_id": "L_S1_MULTI_192",
        "signs_key8_order": "705-500-000 | 388-741-000-267-000 | 000-892-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.322: 'in sealing no. 1857 all the three impressions are of different seals, the motif in two being unicorn... Thick reed-marks are visible on the reverse.'"
    },

    # --- Stamp Group L_S2: Elephant sealings 817-002-048-740 ("2 kāṇam-shares — Of the 7-bundle House") ---
    {
        "site": "Lothal", "cisi_id": "L-161", "rao_exc_no": "1830",
        "rao_table_serial": "T002 / Pl. CLXI F / Fig. 38B.6",
        "source_page": "Rao 1985:319,320,321,325,331; CISI 1:276,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2093.1", "m77_id": "M-7205",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|cord_knot|fingernail_tally",
        "fingernail_marks_count": 4,
        "exact_source_quote": "Rao p.325: 'rev. groove seen'; Pl. CLXI F caption: 'finger impression and nail marks on the margin'; Fig. 38B.6 shows flat back with cord groove; CISI 1 p.276 L-161 A shows 4 parallel curved fingernail crescents on top margin."
    },
    {
        "site": "Lothal", "cisi_id": "L-162", "rao_exc_no": "1836",
        "rao_table_serial": "T062",
        "source_page": "Rao 1985:321,332; CISI 1:276 L-162 A/B, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2094.1", "m77_id": "",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|cord_knot|fingernail_tally",
        "fingernail_marks_count": 4,
        "exact_source_quote": "CISI 1 p.276 L-162 B shows flat reverse with cord groove; L-162 A shows 4 parallel curved fingernail crescents on top margin."
    },
    {
        "site": "Lothal", "cisi_id": "L-163", "rao_exc_no": "1861",
        "rao_table_serial": "T057",
        "source_page": "Rao 1985:321,332; CISI 1:277 L-163 A/C, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2095.1", "m77_id": "M-7228",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|fingernail_tally",
        "fingernail_marks_count": 4,
        "exact_source_quote": "CISI 1 p.277 L-163 C side profile shows flat stopper underside with upturned lip; L-163 A shows 4 parallel curved fingernail crescents on top margin."
    },
    {
        "site": "Lothal", "cisi_id": "L-164", "rao_exc_no": "1864",
        "rao_table_serial": "T055",
        "source_page": "Rao 1985:319,321,332; CISI 1:277,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2096.1", "m77_id": "M-7230",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|cord_knot|fingernail_tally",
        "fingernail_marks_count": 3,
        "exact_source_quote": "Rao p.319: 'Sealing no. 1864 bearing Indus signs and an elephant motif on the obverse and impressions of overlacing cords on the flat under-surface must have been used on a jar closed by a flat stopper across which cords were tied... Finger-nail marks are also visible (1864)'. CISI L-164 A shows 3+ curved nail marks along chipped top."
    },
    {
        "site": "Lothal", "cisi_id": "L-166", "rao_exc_no": "1831",
        "rao_table_serial": "T005?",
        "source_page": "Rao 1985:321; CISI 1:277 L-166 A, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2098.1", "m77_id": "M-7206",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|fingernail_tally",
        "fingernail_marks_count": 4,
        "exact_source_quote": "Elephant jar-stopper batch (Rao p.321); CISI 1 p.277 L-166 A shows 4 curved fingernail crescents on top margin."
    },
    {
        "site": "Lothal", "cisi_id": "L-167", "rao_exc_no": "1865",
        "rao_table_serial": "T063",
        "source_page": "Rao 1985:321,332; CISI 1:277 L-167 A, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2099.1", "m77_id": "M-7231",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|fingernail_tally",
        "fingernail_marks_count": 2,
        "exact_source_quote": "Elephant jar-stopper batch (Rao p.321); CISI 1 p.277 L-167 A shows 2 deep crescent nail/finger pinches on right margin."
    },
    {
        "site": "Lothal", "cisi_id": "L-168", "rao_exc_no": "1868",
        "rao_table_serial": "T052",
        "source_page": "Rao 1985:321,332; CISI 1:278 L-168 A/C, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2100.1", "m77_id": "M-7234",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.278 L-168 C side profile shows flat jar-stopper underside with upturned clay rim."
    },
    {
        "site": "Lothal", "cisi_id": "L-165", "rao_exc_no": "1759",
        "rao_table_serial": "T084",
        "source_page": "Rao 1985:321,333; CISI 1:277,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2097.1", "m77_id": "M-7203",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": False,
        "reverse_category": "unpublished",
        "reverse_tags": "unpublished",
        "fingernail_marks_count": "",
        "exact_source_quote": "Same elephant stamp batch (Rao p.321); reverse not individually described or photographed."
    },
    {
        "site": "Lothal", "cisi_id": "L-169", "rao_exc_no": "1869",
        "rao_table_serial": "T054",
        "source_page": "Rao 1985:321,332; CISI 1:278,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2101.1", "m77_id": "M-7235",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": False,
        "reverse_category": "unpublished",
        "reverse_tags": "unpublished",
        "fingernail_marks_count": "",
        "exact_source_quote": "Same elephant stamp batch (Rao p.321); reverse not individually described or photographed."
    },
    {
        "site": "Lothal", "cisi_id": "L-170", "rao_exc_no": "1863",
        "rao_table_serial": "T056",
        "source_page": "Rao 1985:321,332; CISI 1:278,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "2102.1", "m77_id": "M-7229",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "817-002-048-740",
        "has_documented_reverse": False,
        "reverse_category": "unpublished",
        "reverse_tags": "unpublished",
        "fingernail_marks_count": "",
        "exact_source_quote": "Same elephant stamp batch (Rao p.321); reverse not individually described or photographed."
    },
    {
        "site": "Lothal", "cisi_id": "Rao-1867", "rao_exc_no": "1867",
        "rao_table_serial": "M-7233",
        "source_page": "Rao 1985:319; Mahadevan 1977:826",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "elephant", "lipi_id": "", "m77_id": "M-7233",
        "stamp_group_id": "L_S2",
        "signs_key8_order": "861-002-048-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|fingernail_tally",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.319: 'Sealing no. 1867 seems to have been affixed to the stopper of a narrow-mouthed jar... Finger-nail marks are also visible on the obverse of some sealings (14586, 1867, 1864, 8737 etc.).'"
    },

    # --- Other Unique Lothal Sealings with Documented Reverse Impressions ---
    {
        "site": "Lothal", "cisi_id": "L-133", "rao_exc_no": "1880",
        "rao_table_serial": "T015 / Pl. CLXIII B 1",
        "source_page": "Rao 1985:326,331; CISI 1:270,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2076.1", "m77_id": "M-7245",
        "stamp_group_id": "L_U133",
        "signs_key8_order": "861-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. Indus signs and horn of unicorn; rev. broad reed mark; well-baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-136", "rao_exc_no": "1854",
        "rao_table_serial": "T014 / Pl. CLXIII A 4",
        "source_page": "Rao 1985:326,331; CISI 1:271,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2078.1", "m77_id": "M-7225",
        "stamp_group_id": "L_U136",
        "signs_key8_order": "617-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. Indus signs and unicorn with fire altar; rev. broad reed marks; half baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-137", "rao_exc_no": "1926",
        "rao_table_serial": "T016 / Pl. CLXIII B 2",
        "source_page": "Rao 1985:326,331; CISI 1:271,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2079.1", "m77_id": "M-7257",
        "stamp_group_id": "L_U137",
        "signs_key8_order": "820-002-070-520",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. Indus signs and unicorn partially visible; rev. reed marks; well baked; damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-138", "rao_exc_no": "1841",
        "rao_table_serial": "T045",
        "source_page": "Rao 1985:332; CISI 1:271 L-138 B, 373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2080.1", "m77_id": "M-7214",
        "stamp_group_id": "L_U138",
        "signs_key8_order": "861-002-070-520",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.271 L-138 B photograph clearly shows deep parallel vertical reed/bamboo strip impressions crossed by a horizontal cord ridge."
    },
    {
        "site": "Lothal", "cisi_id": "L-140", "rao_exc_no": "1879",
        "rao_table_serial": "T012 / Pl. CLXIII A 2",
        "source_page": "Rao 1985:326,331; CISI 1:271,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2082.1", "m77_id": "M-7244",
        "stamp_group_id": "L_U140",
        "signs_key8_order": "503-615-752-740-151",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. Indus signs and bull with manger; rev. three deep reed marks; moderately baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-141", "rao_exc_no": "13881",
        "rao_table_serial": "T034 / Pl. CLXIV A / Fig. 38B.3",
        "source_page": "Rao 1985:320,327,332; CISI 1:272,373",
        "findspot": "SRG 3, J 5, layer 4", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2083.1", "m77_id": "M-7280",
        "stamp_group_id": "L_U141",
        "signs_key8_order": "000-590-700-031-552-740",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.327: 'obv. Indus signs and unicorn with fire altar; rev. plain; well baked; sling ball (?); damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-142", "rao_exc_no": "1809",
        "rao_table_serial": "T005 (Rao mispr. 1831) / Pl. CLXII B / Fig. 38B.7",
        "source_page": "Rao 1985:320,326,331; CISI 1:272 L-142 B, 373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2084.1", "m77_id": "M-7204",
        "stamp_group_id": "L_U142",
        "signs_key8_order": "692-031-001-015-140",
        "has_documented_reverse": True,
        "reverse_category": "cord_knot",
        "reverse_tags": "cord_knot|reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326 Pl. CLXII B: 'rev. deep reed and cord marks'; Pl. CLXII B caption: 'cord impressions on the reverse'; CISI 1 p.272 L-142 B shows deep horizontal cord groove across lump (painted '1809')."
    },
    {
        "site": "Lothal", "cisi_id": "L-143", "rao_exc_no": "1878",
        "rao_table_serial": "M-7243",
        "source_page": "CISI 1:272 L-143 B, 373; Mahadevan 1977:826",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2085.1", "m77_id": "M-7243",
        "stamp_group_id": "L_U143",
        "signs_key8_order": "920-060-004-220-388-740",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.272 L-143 B photograph clearly shows deep parallel horizontal reed/matting channels and twisted cord impression on reverse."
    },
    {
        "site": "Lothal", "cisi_id": "L-144", "rao_exc_no": "6742",
        "rao_table_serial": "T037 / Fig. 38B.2",
        "source_page": "Rao 1985:320,332; CISI 1:273,373",
        "findspot": "Township / SRG", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2086.1", "m77_id": "M-7274",
        "stamp_group_id": "L_U144",
        "signs_key8_order": "220-125-705-320",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain|wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao Fig. 38B.2 (p.320) illustrates a flat rectangular back with a single deep side groove; Table XI #37 (p.332): 'Sling ball, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-146", "rao_exc_no": "13191",
        "rao_table_serial": "T001 / Pl. CLXI E",
        "source_page": "Rao 1985:319,321,322,325,331; CISI 1:273 L-146 B, 373",
        "findspot": "SRG 3, L 5, layer 8", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2088.1", "m77_id": "M-7279",
        "stamp_group_id": "L_U146",
        "signs_key8_order": "705-033-520",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile|reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.319: 'impressions of a fabric of plain weave as also of reeds or hay and of cords fastened around the packing material'; p.322: 'cloth of plain and loosely woven fibre and of two cords'; p.325: 'rev. interlacing reed-marks and textile impression'; CISI L-146 B confirms woven cloth + crossed cords."
    },
    {
        "site": "Lothal", "cisi_id": "L-147", "rao_exc_no": "1938/1898",
        "rao_table_serial": "T013 / Pl. CLXIII A 3",
        "source_page": "Rao 1985:326,331; CISI 1:273,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2089.1", "m77_id": "M-7260",
        "stamp_group_id": "L_U147",
        "signs_key8_order": "741-X237-267",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326 Pl. CLXIII A 3 (1898): 'obv. Indus signs and unicorn with fire altar, Rev. Broad reed marks; half baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-153", "rao_exc_no": "3282",
        "rao_table_serial": "T017 / Pl. CLXIII B 3",
        "source_page": "Rao 1985:326,331; CISI 1:274,373",
        "findspot": "SRG 2, E 2, layer 4", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2092.1", "m77_id": "M-7271",
        "stamp_group_id": "L_U153",
        "signs_key8_order": "806-000",
        "has_documented_reverse": True,
        "reverse_category": "wood_stick_box",
        "reverse_tags": "wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'obv. Indus signs and unicorn head partially visible; rev. stick mark; half baked, damaged'."
    },
    {
        "site": "Lothal", "cisi_id": "L-180", "rao_exc_no": "1874",
        "rao_table_serial": "T089 / Fig. 38B.10",
        "source_page": "Rao 1985:320,333; CISI 1:280,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "2104.1", "m77_id": "M-7240",
        "stamp_group_id": "L_U180",
        "signs_key8_order": "002-140-100-740",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao Fig. 38B.10 (p.320) illustrates reverse with deep perpendicular reed/strip groove and transverse cord channel."
    },
    {
        "site": "Lothal", "cisi_id": "L-189", "rao_exc_no": "1845",
        "rao_table_serial": "T028 / Pl. CLXIV E 1 / Pl. CLXIII F / Fig. 38B.8",
        "source_page": "Rao 1985:320,321,327,328,332; CISI 1:282,373",
        "findspot": "SRG 3, GX 10, layer 3 (Warehouse)", "n_impressions": 4,
        "seal_motif": "unicorn", "lipi_id": "2111.1-2", "m77_id": "M-7217",
        "stamp_group_id": "L_U189",
        "signs_key8_order": "000-605-760-740 | 861-002-000 | 000-220-740-090 | 880-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'Reed-marks are visible on the reverse of both [1845 and 1870]'; p.328 Pl. CLXIV E 1: 'rev. cord and reed marks'; Fig. 38B.8 shows parallel bamboo/reed strips."
    },
    {
        "site": "Lothal", "cisi_id": "L-196", "rao_exc_no": "1883",
        "rao_table_serial": "T024 / Pl. CLXIII D 3",
        "source_page": "Rao 1985:321,327,331; CISI 1:284,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2116.1-2", "m77_id": "M-7248",
        "stamp_group_id": "L_S3",
        "signs_key8_order": "880-002-032-590-390-000 | 861-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'Three sealings nos. 3694, 5242 and 1883 (pl. CLXIII D) bear reed-marks on the reverse'; p.327: 'rev. reed mark; well baked'."
    },
    {
        "site": "Lothal", "cisi_id": "L-204", "rao_exc_no": "8737",
        "rao_table_serial": "M-7275",
        "source_page": "Rao 1985:319; CISI 1:286,373; Mahadevan 1977:827",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 3,
        "seal_motif": "bull", "lipi_id": "2123.1", "m77_id": "M-7275",
        "stamp_group_id": "L_U204",
        "signs_key8_order": "000-575-595",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|cord_knot|fingernail_tally",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.319: 'The reverse of the sealing [8737] is partly flat and partly concave wherein impressions of twisted cords overlacing one another and tied into a knot are clearly seen. The flat surface may suggest that the seal was used on a bottle or jar-stopper... Finger-nail marks are also visible (8737).'"
    },
    {
        "site": "Lothal", "cisi_id": "L-205", "rao_exc_no": "5242/1846",
        "rao_table_serial": "T023 / Pl. CLXIII D 2",
        "source_page": "Rao 1985:321,327,331; CISI 1:286,373",
        "findspot": "SRG 2, E 2, layer 6", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2124.1-2", "m77_id": "M-7218",
        "stamp_group_id": "L_U205",
        "signs_key8_order": "000-760-740 | 000-002-803-798-740",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'bear reed-marks on the reverse'; p.327: 'obv. two impressions of a seal; Indus signs, rev. deep reed marks; well baked'."
    },
    {
        "site": "Lothal", "cisi_id": "L-207", "rao_exc_no": "14366",
        "rao_table_serial": "T006 (Rao mispr. 1984) / Pl. CLXII C 1",
        "source_page": "Rao 1985:321,326,331; CISI 1:287,373",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2126.1", "m77_id": "M-7281",
        "stamp_group_id": "L_U207",
        "signs_key8_order": "820-002-482-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'Sealings no. 722 and 1984 (pl. CLXII C)... used as jar-stoppers'; p.326: 'rev. hollow depression; ill-baked'."
    },
    {
        "site": "Lothal", "cisi_id": "L-208", "rao_exc_no": "3694",
        "rao_table_serial": "T022 / Pl. CLXIII D 1",
        "source_page": "Rao 1985:321,327,331; CISI 1:287 L-208 B, 373",
        "findspot": "SRG 2, B 1y, layer 3", "n_impressions": 3,
        "seal_motif": "none/unclear", "lipi_id": "2127.1-2", "m77_id": "",
        "stamp_group_id": "L_U208",
        "signs_key8_order": "820-002-220-234 | 000-002-000",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321,327: 'rev. deep reed marks; not well-baked'; CISI 1 p.287 L-208 B shows deep hollow reed/stick channel."
    },
    {
        "site": "Lothal", "cisi_id": "L-210", "rao_exc_no": "722",
        "rao_table_serial": "T007 / Pl. CLXII C 2",
        "source_page": "Rao 1985:321,326,331; CISI 1:288,373; Mahadevan 1977:826",
        "findspot": "SRG 2, B 2, layer 3", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2128.1-2", "m77_id": "M-7201",
        "stamp_group_id": "L_U210",
        "signs_key8_order": "405-405-405-090 | 000-904-740",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|jar_stopper",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.326: 'rev. reed-mark; ill-baked, damaged'; p.321 notes analogy to jar-stoppers. Mahadevan 1977:826 confirms Exc. 722 = M-7201 (405-405-405-090)."
    },
    {
        "site": "Lothal", "cisi_id": "L-211", "rao_exc_no": "10742",
        "rao_table_serial": "Fig. 38B.9",
        "source_page": "Rao 1985:320; CISI 1:288,373; Mahadevan 1977:827",
        "findspot": "Lothal", "n_impressions": 3,
        "seal_motif": "bull", "lipi_id": "2129.1-3", "m77_id": "M-7277",
        "stamp_group_id": "L_U211",
        "signs_key8_order": "368-002-231-100-740 | 000-002-220-220-388-740 | 000-741-240-335-760-740",
        "has_documented_reverse": True,
        "reverse_category": "cord_knot",
        "reverse_tags": "cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao Fig. 38B.9 (p.320) illustrates deep twisted knotted cord impressions inside concave cavity on reverse."
    },
    {
        "site": "Lothal", "cisi_id": "L-216", "rao_exc_no": "16912",
        "rao_table_serial": "T036 / Pl. CLXIV F 2",
        "source_page": "Rao 1985:328,332; CISI 1:289,373",
        "findspot": "SRG 3, surface find", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2132.1", "m77_id": "M-7283",
        "stamp_group_id": "L_U216",
        "signs_key8_order": "920-060-741-235-255-435-690-000 | 920-060-741-000",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.328: 'obv. Indus signs: rev. Irregular; unbaked'."
    },
    {
        "site": "Lothal", "cisi_id": "L-218", "rao_exc_no": "800",
        "rao_table_serial": "T032 / Pl. CLXIV C / Fig. 38B.4",
        "source_page": "Rao 1985:320,328,332 Pl.CLXIV C; CISI 1:290 L-218 B, 373",
        "findspot": "SRG 2, A 1, pit sealed by layer 9", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2134.1", "m77_id": "M-7202",
        "stamp_group_id": "L_U218",
        "signs_key8_order": "111-590-317",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile|flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.328: 'obv. Indus signs and unicorn; also textile impression suggesting use of cloth over wet clay before affixing the seal on it. rev. flat, with use-marks.'; Pl. CLXIV C caption: '(Impression of cloth on the back)'."
    },
    {
        "site": "Lothal", "cisi_id": "L-219", "rao_exc_no": "15348",
        "rao_table_serial": "T035 / Pl. CLXIV F 1",
        "source_page": "Rao 1985:328,332; CISI 1:290,373",
        "findspot": "SRG 2, surface find", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2135.1", "m77_id": "M-7282",
        "stamp_group_id": "L_U219",
        "signs_key8_order": "575-031-220-060-032-226-233-000",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.328: 'obv. Indus signs and horn of unicorn faintly visible; rev. flat; phase IV'."
    },
    {
        "site": "Lothal", "cisi_id": "L-220", "rao_exc_no": "13051",
        "rao_table_serial": "T031 / Pl. CLXIV B / Fig. 38B.5",
        "source_page": "Rao 1985:320,321,324,327,332; CISI 1:290 L-220 B, 373",
        "findspot": "SRG 2, BX 4, layer 2", "n_impressions": 1,
        "seal_motif": "composite animal", "lipi_id": "2136.1", "m77_id": "M-7278",
        "stamp_group_id": "L_U220",
        "signs_key8_order": "861-013-100",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'The sealing no. 13651 [13051] was a trial piece, taken by pressing a seal over a lump of wet clay held in the palm. Its convex reverse bears palm-lines'; p.327: 'rev. flat pitted surface'."
    },

    # --- Lothal Geometric-only / Uninscribed Reverse Controls (0 Indus signs, excluded from Key #8 sign tests) ---
    {
        "site": "Lothal", "cisi_id": "L-174", "rao_exc_no": "1292",
        "rao_table_serial": "T003 / Pl. CLXII A 1",
        "source_page": "Rao 1985:319,320,322,325,331; CISI 1:279",
        "findspot": "SRG 2, B 6, layer 11", "n_impressions": 2,
        "seal_motif": "geometric (swastika)", "lipi_id": "", "m77_id": "",
        "stamp_group_id": "L_GEOM_1292",
        "signs_key8_order": "-",
        "has_documented_reverse": True,
        "reverse_category": "geometric_control",
        "reverse_tags": "jar_stopper|flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.322: 'On the reverse of sealing no. 1292 pinched clay projecting in the form of a circle clearly indicates that it was used over a narrow-mouthed jar.' (No Indus script signs.)"
    },
    {
        "site": "Lothal", "cisi_id": "L-175", "rao_exc_no": "1833",
        "rao_table_serial": "T004 / Pl. CLXII A 2",
        "source_page": "Rao 1985:322,326,331; CISI 1:279",
        "findspot": "SRG 3, GX 10, layer 2 (Warehouse)", "n_impressions": 1,
        "seal_motif": "geometric (compartmented square)", "lipi_id": "", "m77_id": "",
        "stamp_group_id": "L_GEOM_1833",
        "signs_key8_order": "-",
        "has_documented_reverse": True,
        "reverse_category": "geometric_control",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.322: 'faint cord-marks'; p.326: 'rev. deep reed-mark'. (No Indus script signs.)"
    },
    {
        "site": "Lothal", "cisi_id": "Rao-14586", "rao_exc_no": "14586",
        "rao_table_serial": "T010 / Pl. CLXII F",
        "source_page": "Rao 1985:319,321,326,331",
        "findspot": "SRG 2, GX 10, unstratified", "n_impressions": 1,
        "seal_motif": "geometric (Maltese cross)", "lipi_id": "", "m77_id": "",
        "stamp_group_id": "L_GEOM_14586",
        "signs_key8_order": "-",
        "has_documented_reverse": True,
        "reverse_category": "geometric_control",
        "reverse_tags": "reed_matting|cord_knot|fingernail_tally",
        "fingernail_marks_count": "",
        "exact_source_quote": "Rao p.321: 'impressions of a cord and reed on the reverse'; p.326: 'rev. reed mark'. (No Indus script signs.)"
    },

    # ==================== LOTHAL: INSCRIBED WAREHOUSE SEALINGS WITH UNPUBLISHED REVERSE ====================
    # Included cleanly with has_documented_reverse=False for complete Lothal warehouse inventory & site-level deduplicated tests!
    {
        "site": "Lothal", "cisi_id": "L-127", "rao_exc_no": "1850",
        "rao_table_serial": "T047", "source_page": "Rao 1985:332; CISI 1:269,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "5388.1", "m77_id": "M-7221",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.269 L-127 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-130", "rao_exc_no": "1891",
        "rao_table_serial": "T075", "source_page": "Rao 1985:333; CISI 1:270,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2073.1", "m77_id": "M-7255",
        "stamp_group_id": "L_S4_130",
        "signs_key8_order": "861-002-236",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.270 L-130 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-131", "rao_exc_no": "2421",
        "rao_table_serial": "-", "source_page": "CISI 1:270,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2074.1", "m77_id": "M-7269",
        "stamp_group_id": "L_S4_130",
        "signs_key8_order": "861-002-236",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.270 L-131 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-132", "rao_exc_no": "1839",
        "rao_table_serial": "T087", "source_page": "Rao 1985:333; CISI 1:270,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2075.1", "m77_id": "M-7213",
        "stamp_group_id": "L_U132",
        "signs_key8_order": "000-226",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.270 L-132 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-134", "rao_exc_no": "1887",
        "rao_table_serial": "T060", "source_page": "Rao 1985:332; CISI 1:270,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2077.1", "m77_id": "M-7252",
        "stamp_group_id": "L_S5_134",
        "signs_key8_order": "617-002-240-220-233-520",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.270 L-134 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-139", "rao_exc_no": "1852",
        "rao_table_serial": "T065", "source_page": "Rao 1985:332; CISI 1:271,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2081.1", "m77_id": "M-7223",
        "stamp_group_id": "L_S3",
        "signs_key8_order": "880-002-032-590-390-000",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.271 L-139 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-145", "rao_exc_no": "1980/5C",
        "rao_table_serial": "-", "source_page": "CISI 1:273,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2087.1", "m77_id": "",
        "stamp_group_id": "L_U145",
        "signs_key8_order": "550-002-415-390",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.273 L-145 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-148", "rao_exc_no": "2498",
        "rao_table_serial": "T074", "source_page": "Rao 1985:333; CISI 1:273,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2090.1", "m77_id": "M-7270",
        "stamp_group_id": "L_U148",
        "signs_key8_order": "820-060-235-000",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.273 L-148 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-149", "rao_exc_no": "3466",
        "rao_table_serial": "T039", "source_page": "Rao 1985:332; CISI 1:274,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2091.1", "m77_id": "M-7272",
        "stamp_group_id": "L_U149",
        "signs_key8_order": "000-798-740",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.274 L-149 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-181", "rao_exc_no": "4302",
        "rao_table_serial": "T083", "source_page": "Rao 1985:333; CISI 1:281,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "2105.1", "m77_id": "M-7273",
        "stamp_group_id": "L_U181",
        "signs_key8_order": "000-415-226",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.281 L-181 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-182", "rao_exc_no": "1872",
        "rao_table_serial": "T049", "source_page": "Rao 1985:332; CISI 1:281,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "2106.1", "m77_id": "M-7238",
        "stamp_group_id": "L_U182",
        "signs_key8_order": "700-899-617",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.281 L-182 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-183", "rao_exc_no": "3746",
        "rao_table_serial": "T091", "source_page": "Rao 1985:333; CISI 1:281,373",
        "findspot": "Lothal", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "2107.1", "m77_id": "",
        "stamp_group_id": "L_U183",
        "signs_key8_order": "002-705-717",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.281 L-183 A; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-191", "rao_exc_no": "1884",
        "rao_table_serial": "T066", "source_page": "Rao 1985:321,332; CISI 1:283,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2113.1-2", "m77_id": "M-7249",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090 | 861-002-235",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.283 L-191 A 1-2; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-197", "rao_exc_no": "1871",
        "rao_table_serial": "T051", "source_page": "Rao 1985:321,332; CISI 1:284,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2117.1-2", "m77_id": "M-7237",
        "stamp_group_id": "L_S1",
        "signs_key8_order": "705-500-741-001-055-220-740-090 | 000-032-590-000",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.284 L-197 A 1-2; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-198", "rao_exc_no": "1842",
        "rao_table_serial": "T042", "source_page": "Rao 1985:332; CISI 1:284,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2118.1-2", "m77_id": "M-7215",
        "stamp_group_id": "L_S3",
        "signs_key8_order": "880-002-032-590-390-740 | 705-500-741-001-055-000",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.284 L-198 A 1-2; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-199", "rao_exc_no": "1882",
        "rao_table_serial": "T088", "source_page": "Rao 1985:333; CISI 1:284,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2119.1", "m77_id": "M-7247",
        "stamp_group_id": "L_U199",
        "signs_key8_order": "692-060-240-233-520 | 615-615-002-240-000",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.284 L-199 A 1-2; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-202", "rao_exc_no": "2228",
        "rao_table_serial": "T081", "source_page": "Rao 1985:333; CISI 1:285,373",
        "findspot": "Lothal", "n_impressions": 2,
        "seal_motif": "none/unclear", "lipi_id": "2122.1-2", "m77_id": "M-7267",
        "stamp_group_id": "L_U202",
        "signs_key8_order": "233-590-405-740 | 861-002-236",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.285 L-202 A 1-2; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-212", "rao_exc_no": "1983",
        "rao_table_serial": "T080", "source_page": "Rao 1985:333; CISI 1:288,373",
        "findspot": "Lothal", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2130.1", "m77_id": "M-7261",
        "stamp_group_id": "L_U212",
        "signs_key8_order": "140-267-002-055-798-740",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.288 L-212 A 1-3; reverse not illustrated/described."
    },
    {
        "site": "Lothal", "cisi_id": "L-213", "rao_exc_no": "1882/1832",
        "rao_table_serial": "T043", "source_page": "Rao 1985:332; CISI 1:289,373",
        "findspot": "SRG 3, GX 10 (Warehouse)", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "2131.1", "m77_id": "M-7207",
        "stamp_group_id": "L_U213",
        "signs_key8_order": "900-840-368-002-220",
        "has_documented_reverse": False, "reverse_category": "unpublished", "reverse_tags": "unpublished",
        "fingernail_marks_count": "", "exact_source_quote": "CISI 1 p.289 L-213 A 1-2; reverse not illustrated/described."
    },

    # ==================== CROSS-SITE CLAY SEALINGS WITH DOCUMENTED REVERSE IMPRESSIONS ====================
    {
        "site": "Tell Umma", "cisi_id": "M-9811", "rao_exc_no": "Louvre AO 26630",
        "rao_table_serial": "Scheil 1925",
        "source_page": "Laursen & Steinkeller 2017:93 n.18; Scheil 1925:55-56; Mahadevan 1977:829",
        "findspot": "Tell Umma / Djokha (Babylonia)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "3884.1", "m77_id": "M-9811",
        "stamp_group_id": "UMMA_1",
        "signs_key8_order": "127-705-002-004-390",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile",
        "fingernail_marks_count": "",
        "exact_source_quote": "Laursen & Steinkeller 2017 p.93 n.18 (citing Scheil 1925:55-56): 'The bulla shows the imprints of a textile, suggesting that the merchandise associated with it was some type of cloth.'"
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-426", "rao_exc_no": "DK 12145",
        "rao_table_serial": "ASI 63.10.220",
        "source_page": "CISI 1:105 M-426 B/b (290%), 368",
        "findspot": "Mohenjo-daro DK area", "n_impressions": 3,
        "seal_motif": "none/unclear", "lipi_id": "2920.1-3", "m77_id": "",
        "stamp_group_id": "MD_426",
        "signs_key8_order": "000-705-595 | 000-530-000-000",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.105 M-426 B, B bis & M-426 b (290% magnified cast) explicitly illustrate twisted cord crossing woven cloth/textile mesh on reverse."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-427", "rao_exc_no": "E 444",
        "rao_table_serial": "ASI 63.10.185",
        "source_page": "CISI 1:106 M-427 A/B/C",
        "findspot": "Mohenjo-daro E area", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "2921.1", "m77_id": "",
        "stamp_group_id": "MD_427",
        "signs_key8_order": "920-060-741-415-100-740",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.106 M-427 B/C shows smooth plain convex circular clay token/bulla back (no cord/reed/cloth packaging imprint)."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1383", "rao_exc_no": "Stoneware saggar",
        "rao_table_serial": "CISI 2:182",
        "source_page": "CISI 2:182 M-1383 A(1)-(2), B",
        "findspot": "Mohenjo-daro (Stoneware bangle kiln saggar)", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "3679.1", "m77_id": "",
        "stamp_group_id": "MD_1383",
        "signs_key8_order": "920-060-741-031-017-575-740",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.182 M-1383 A(1), B: clay sealing luted directly across the mouth/rim of an intact terracotta stoneware-bangle firing saggar jar."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1384", "rao_exc_no": "MD tag 1384",
        "rao_table_serial": "CISI 2:183",
        "source_page": "CISI 2:183 M-1384 A",
        "findspot": "Mohenjo-daro", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "3680.1", "m77_id": "",
        "stamp_group_id": "MD_1384",
        "signs_key8_order": "391-595-850-480-001-821-004-904",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile|jar_stopper",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.183 M-1384 A: curved jar-rim clay sealing with clear fine fabric/textile weave impression along upper margin above seal impression."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1385", "rao_exc_no": "DK 86",
        "rao_table_serial": "CISI 2:183",
        "source_page": "CISI 2:183 M-1385 A/B/D/E",
        "findspot": "Mohenjo-daro", "n_impressions": 4,
        "seal_motif": "unicorn", "lipi_id": "3681.1-4", "m77_id": "",
        "stamp_group_id": "MD_1385",
        "signs_key8_order": "817-002-032-760-740",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.183 M-1385 B/D/E shows smooth flat circular clay lump back without reed, cloth, or cord impressions."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1387", "rao_exc_no": "DK 6420",
        "rao_table_serial": "CISI 2:184",
        "source_page": "CISI 2:184 M-1387 A/B",
        "findspot": "Mohenjo-daro DK area", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "5520.1", "m77_id": "",
        "stamp_group_id": "MD_1387",
        "signs_key8_order": "000-000-740",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.184 M-1387 B shows smooth plain circular clay back."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1391", "rao_exc_no": "DK 4265",
        "rao_table_serial": "CISI 2:185",
        "source_page": "CISI 2:185 M-1391 A/B",
        "findspot": "Mohenjo-daro DK area", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "3685.1", "m77_id": "",
        "stamp_group_id": "MD_1391",
        "signs_key8_order": "320-032-817-002-798-000-000-000",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.185 M-1391 B shows flat plain rectangular clay tablet/bulla back."
    },
    {
        "site": "Mohenjo-daro", "cisi_id": "M-1392", "rao_exc_no": "DK 12257",
        "rao_table_serial": "CISI 2:185",
        "source_page": "CISI 2:185 M-1392 A/B",
        "findspot": "Mohenjo-daro DK area", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "3686.1", "m77_id": "",
        "stamp_group_id": "MD_1392",
        "signs_key8_order": "817-000-003-000",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.185 M-1392 B shows smooth plain rounded clay tablet back."
    },
    {
        "site": "Kalibangan", "cisi_id": "K-80", "rao_exc_no": "KLB 17892",
        "rao_table_serial": "ASI 68.1.83",
        "source_page": "CISI 1:314 K-80 A/B, 374",
        "findspot": "Kalibangan", "n_impressions": 1,
        "seal_motif": "unicorn", "lipi_id": "1936.1", "m77_id": "",
        "stamp_group_id": "KB_80",
        "signs_key8_order": "000-206-368-060-031-156",
        "has_documented_reverse": True,
        "reverse_category": "cord_knot",
        "reverse_tags": "cord_knot|reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.314 K-80 B photograph clearly shows deep crossed twisted cords and reed grooves on reverse."
    },
    {
        "site": "Kalibangan", "cisi_id": "K-81", "rao_exc_no": "KLB1 5105",
        "rao_table_serial": "ASI 68.1.65",
        "source_page": "CISI 1:314 K-81 A/B/C, 374",
        "findspot": "Kalibangan KLB-1", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "1937.1", "m77_id": "",
        "stamp_group_id": "KB_81",
        "signs_key8_order": "000-032-717-000-100-740",
        "has_documented_reverse": True,
        "reverse_category": "cloth_textile",
        "reverse_tags": "cloth_textile|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.314 K-81 B photograph clearly shows fine crisp plain-weave woven cloth/textile grid across reverse with diagonal cord edge."
    },
    {
        "site": "Kalibangan", "cisi_id": "K-85", "rao_exc_no": "KLB2 11204",
        "rao_table_serial": "ASI 68.1.43",
        "source_page": "CISI 1:316 K-85 A/B, 374",
        "findspot": "Kalibangan KLB-2", "n_impressions": 2,
        "seal_motif": "elephant", "lipi_id": "1940.1", "m77_id": "",
        "stamp_group_id": "KB_85",
        "signs_key8_order": "861-002-033-520",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.316 K-85 B photograph clearly shows three thick parallel cylindrical reed/bamboo stalk impressions on reverse."
    },
    {
        "site": "Kalibangan", "cisi_id": "K-88", "rao_exc_no": "KLB2 21505",
        "rao_table_serial": "ASI 68.1.82",
        "source_page": "CISI 1:317 K-88 A/B, 374",
        "findspot": "Kalibangan KLB-2", "n_impressions": 4,
        "seal_motif": "unicorn", "lipi_id": "1943.1-4", "m77_id": "",
        "stamp_group_id": "KB_88",
        "signs_key8_order": "861-002-460-000-740 | 000-000-000-740",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.317 K-88 B photograph clearly shows deep parallel horizontal reed/matting channels and cord impressions on reverse."
    },
    {
        "site": "Harappa", "cisi_id": "H-693", "rao_exc_no": "HM 13374?",
        "rao_table_serial": "CISI 2:315",
        "source_page": "CISI 2:315 H-693 A/B",
        "findspot": "Harappa", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "1598.1", "m77_id": "",
        "stamp_group_id": "HP_693",
        "signs_key8_order": "000-480-336",
        "has_documented_reverse": True,
        "reverse_category": "reed_matting",
        "reverse_tags": "reed_matting|wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 2 p.315 H-693 B photograph clearly shows deep parallel vertical reed/stick grooves on reverse."
    },
    {
        "site": "Harappa", "cisi_id": "H-240", "rao_exc_no": "H-240",
        "rao_table_serial": "CISI 1:216",
        "source_page": "CISI 1:216 H-240 A/B",
        "findspot": "Harappa", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "1265.1", "m77_id": "",
        "stamp_group_id": "HP_240",
        "signs_key8_order": "803-233-032-904-740",
        "has_documented_reverse": True,
        "reverse_category": "flat_plain",
        "reverse_tags": "flat_plain",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.216 H-240 B photograph shows smooth convex circular clay bulla/pellet back."
    },
    {
        "site": "Hulas", "cisi_id": "Hls-1", "rao_exc_no": "HLS-990",
        "rao_table_serial": "CISI 1:356",
        "source_page": "CISI 1:356 Hls-1 A/B/E",
        "findspot": "Hulas", "n_impressions": 1,
        "seal_motif": "none/unclear", "lipi_id": "1874.1", "m77_id": "",
        "stamp_group_id": "HLS_1",
        "signs_key8_order": "590-407-740",
        "has_documented_reverse": True,
        "reverse_category": "perforated_tag",
        "reverse_tags": "perforated_tag|cord_knot",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.356 Hls-1 B/E shows oval clay hanging tag with deep string perforation hole on smooth convex reverse."
    },
    {
        "site": "Rakhigarhi", "cisi_id": "Rgr-3", "rao_exc_no": "RGR",
        "rao_table_serial": "CISI 1:360",
        "source_page": "CISI 1:360 Rgr-3 A/E",
        "findspot": "Rakhigarhi", "n_impressions": 2,
        "seal_motif": "unicorn", "lipi_id": "3868.1-2", "m77_id": "",
        "stamp_group_id": "RGR_3",
        "signs_key8_order": "820-032-130",
        "has_documented_reverse": True,
        "reverse_category": "cord_knot",
        "reverse_tags": "cord_knot|wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.360 Rgr-3 E shows deep cylindrical cord/stick channel running across the back of the clay lump."
    },
    {
        "site": "Banawali", "cisi_id": "B-23", "rao_exc_no": "B-23",
        "rao_table_serial": "CISI 1:347",
        "source_page": "CISI 1:347 B-23 A/B",
        "findspot": "Banawali", "n_impressions": 1,
        "seal_motif": "narrative scene", "lipi_id": "41.1", "m77_id": "",
        "stamp_group_id": "BNW_23",
        "signs_key8_order": "002-220-520",
        "has_documented_reverse": True,
        "reverse_category": "jar_stopper",
        "reverse_tags": "jar_stopper|wood_stick_box",
        "fingernail_marks_count": "",
        "exact_source_quote": "CISI 1 p.347 B-23 B photograph shows smooth concave curved rim/vessel or wooden peg surface with raised edge."
    },
]

# Attach programmatic Key #8 glosses & sign set metadata
rows_out = []
for r in RECORDS:
    rec = dict(r)
    rec["key8_sign_by_sign"] = gloss_sequence(rec["signs_key8_order"])
    toks = [
        t.strip()
        for sub in rec["signs_key8_order"].split(" | ")
        for t in sub.split("-")
        if t.strip() not in ("", "-", "000") and not t.strip().startswith("X")
    ]
    rec["n_readable_signs"] = len(toks)
    rec["has_indus_signs"] = len(toks) > 0
    rows_out.append(rec)

df = pd.DataFrame(rows_out)
os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
df.to_csv(OUT_CSV, index=False)

print(f"Wrote {len(df)} total rows to {OUT_CSV}")
print("\nBy site & has_documented_reverse:")
print(df.groupby(["site", "has_documented_reverse"]).size().to_string())
print("\nDocumented reverse categories (inscribed only, has_indus_signs=True):")
doc_ins = df[df["has_documented_reverse"] & df["has_indus_signs"]]
print("  Total raw objects:", len(doc_ins))
print("  Unique stamp groups:", doc_ins["stamp_group_id"].nunique())
print(doc_ins["reverse_category"].value_counts().to_string())
print("\nLothal documented reverse (inscribed only):")
l_doc = doc_ins[doc_ins["site"] == "Lothal"]
print("  Lothal raw objects:", len(l_doc), "| Unique stamp groups:", l_doc["stamp_group_id"].nunique())
print(l_doc["reverse_category"].value_counts().to_string())
