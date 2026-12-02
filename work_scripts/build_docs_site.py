#!/usr/bin/env python3
"""
Build the data bundle (`docs/data.js`) and synced static assets (`docs/explorer.html`,
`docs/manuscript.pdf`) for the flagship GitHub Pages visual explainer (`docs/`).

Reads strictly from canonical disk artifacts under `work_data/`, `map_page/`, and `paper/`.
Portable repository root: ROOT = Path(__file__).resolve().parent.parent.
"""

from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"


def load_json(rel: str) -> Any:
    with (ROOT / rel).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def main() -> None:
    exp = load_json("work_data/key8c/explorer_data_v3.json")
    c6 = load_json("work_data/key8c/combined_6wave_meta_stats.json")
    audit = load_json("work_data/key8c/master_audit_table_v3.json")
    k8b = load_json("work_data/key8b/key8b_summary.json")
    k8d = load_json("work_data/key8d/key8d_summary.json")

    # Load all 95 honest nulls
    nulls: list[dict[str, str]] = []
    with (ROOT / "work_data/key8c/honest_null_registry_v3.csv").open("r", encoding="utf-8", newline="") as fh:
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
    m6 = c6["meta_7family"]["strictly_disjoint_6wave_115"]
    pooled = c6["daughter_lexicon_sensitivity"]["lexicons"]
    elig = c6.get("lexicon_eligible_homophone_pairs", {})
    vl = c6["vowel_length_preserved_sensitivity"]

    fam_order = [
        ("Dravidian", "Proto-Dravidian (2-br)"),
        ("Indo-Aryan", "Indo-Aryan (OIA)"),
        ("Munda", "Proto-Munda"),
        ("Sumerian", "Sumerian (ePSD)"),
        ("Elamite", "Elamite (Hinz-Koch)"),
        ("Akkadian", "Akkadian"),
        ("Burushaski", "Burushaski"),
    ]

    def build_mode_rows(mode_key: str, is_vl: bool = False) -> list[dict[str, Any]]:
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
    daughter_rows = []
    for dk, dlbl in daughter_order:
        v = pooled[dk]
        e_info = elig.get(dk, {})
        daughter_rows.append({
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

    # Clean unseen holdout parity trajectory from master_audit_table_v3
    parity_checks = [
        {
            "tier": r["tier"],
            "signs": int(r["n_signs"]),
            "lipi_pct": float(r["lipi_token_pct"]),
            "unseen_pct": float(r["new_token_pct"]),
            "diff_pp": round(float(r["new_token_pct"]) - float(r["lipi_token_pct"]), 2),
        }
        for r in audit["invariant3_unseen_holdout_parity"]["checks"]
        if r.get("new_faces") == 563
        and r["tier"] in (
            "T0_Baseline_K3A",
            "T1_Plus_4B_Wave2",
            "T2_Plus_4A_Ligatures",
            "T3_Plus_4D_PureAllo",
            "T5_Master_Plus_ExtNumsMeas",
            "T5_Plus_Key5A_With4D",
            "After_Key6A_With4D",
            "After_Key7A_With4D",
            "After_Key8A_PhonMetOnly_With4D",
            "After_Key8A_With4D",
        )
    ]

    # Sangam bars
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

    # Archaeology non-circular Wave-5/6 locks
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

    # Build clean docs payload
    payload = {
        "generated_from": "work_data/key8c/explorer_data_v3.json + combined_6wave_meta_stats.json + honest_null_registry_v3.csv",
        "meta": exp["meta"],
        "multiface_stats": exp["multiface_stats"],
        "dholavira": exp["dholavira_signboard"],
        "showdown": {
            "phon_stem": build_mode_rows("phon_stem", False),
            "phon_exact": build_mode_rows("phon_exact", False),
            "phon_stem_vl": build_mode_rows("phon_stem", True),
            "phon_exact_vl": build_mode_rows("phon_exact", True),
            "daughters": daughter_rows,
            "jackknife_vl_ex_max_b7": round(float(vl["jackknife_6drops"]["phon_exact"]["max_dravidian_bonf7_p"]), 5),
            "jackknife_vl_st_max_b7": float(vl["jackknife_6drops"]["phon_stem"]["max_dravidian_bonf7_p"]),
        },
        "parity": parity_checks,
        "sangam_bars": sangam_bars,
        "sangam_compounds": exp["sangam_compounds"]["top_compounds"],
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
        "multiface_top": exp["multiface_top30"][:18],
        "glossary": exp["glossary"],
        "inscriptions": exp["inscriptions"],
        "honest_nulls": nulls,
    }

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    out_js = DOCS_DIR / "data.js"
    js_body = (
        "/* Auto-generated by work_scripts/build_docs_site.py from work_data/key8c/ — do not hand-edit. */\n"
        "window.IVC_DATA = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    out_js.write_text(js_body, encoding="utf-8")
    print(f"[DOCS] Wrote {out_js} ({len(js_body):,} bytes)")

    # Sync full offline 5-tab 129-node DAG explorer & PDF into docs/ for direct GitHub Pages links
    shutil.copy2(ROOT / "map_page/index.html", DOCS_DIR / "explorer.html")
    shutil.copy2(ROOT / "paper/manuscript.pdf", DOCS_DIR / "manuscript.pdf")
    print(f"[DOCS] Synced docs/explorer.html and docs/manuscript.pdf")


if __name__ == "__main__":
    main()
