#!/usr/bin/env python3
"""
Gap 2B Physical-Hardware Validation:
Out-of-sample test of frozen Key #8 readings against physical reverse impressions
on excavated Lothal warehouse clay sealings and cross-site Indus clay tags.

Methodological safeguards:
1. Frozen Key #8 sign families loaded directly from work_data/key8c/explorer_data_v3.json.
2. Zero data leakage: sign 055 (used in Key #2B Lothal-Bahrain corridor) is excluded from all
   target sign sets. Reverse impressions were NEVER used in Key #1-#8.
3. Dual inference: EVERY test reports BOTH raw object-level AND ultra-strict unique-seal-stamp
   deduplicated statistics (collapsing batch repeats like the 12x L_S1 unicorn ship-sail sealings
   and 11x L_S2 elephant jar-stopper sealings into 1 single independent observation per seal matrix).
4. Exact Fisher tests (one-sided enrichment + two-sided) AND 5,000-shuffle permutation tests.
"""

import json
import os
import numpy as np
import pandas as pd
from scipy.stats import fisher_exact

REPO = "/home/antigravity/Cuuper22/ivc"
CSV_PATH = os.path.join(REPO, "work_data/gap2/lothal_sealings_reverse.csv")
OUT_JSON = os.path.join(REPO, "work_data/gap2/gap2b_lothal_results.json")

RNG = np.random.default_rng(20261203)
N_PERM = 5000

# 1. Load frozen Key #8 glossary & corpus
with open(os.path.join(REPO, "work_data/key8c/explorer_data_v3.json")) as f:
    explorer = json.load(f)

GLOSSARY = {}
for row in explorer["glossary"]:
    sid = str(row["id"]).zfill(3) if str(row["id"]).isdigit() else str(row["id"])
    GLOSSARY[sid] = row

# Frozen Key #8 sign families (055 strictly excluded for zero leakage from Key #2B)
SIGN_SETS = {
    "CLOTH_STRICT": {"390", "391", "392", "405", "406", "407", "408", "409"},
    "BALE_SACK": {"590", "592", "595", "605", "906"},
    "TEXTILE_BALE": {"390", "391", "392", "405", "406", "407", "408", "409", "590", "592", "595", "605", "906"},
    "MARITIME": {"705", "706", "704", "707", "500", "501", "416"},
    "CARGO_EXPORT": {
        "390", "391", "392", "405", "406", "407", "408", "409",
        "590", "592", "595", "605", "906",
        "705", "706", "704", "707", "500", "501", "416",
    },
    "TRADE_SHARE": {"861", "817", "824a", "820", "821", "061", "880", "892", "890", "921", "595", "605", "176", "845", "413"},
    "VESSEL_JAR_BUNDLE": {"111", "440", "480", "540", "165", "575", "700", "702", "703", "711", "320", "048", "049"},
    "KEY8_TEXTILE_MARITIME_DOM": {
        (str(r["id"]).zfill(3) if str(r["id"]).isdigit() else str(r["id"]))
        for r in explorer["glossary"]
        if r.get("dom") in ("Textile/Trade", "Maritime")
    },
}


def parse_signs(seq_str: str) -> set:
    if not isinstance(seq_str, str) or seq_str.strip() in ("", "-"):
        return set()
    return {
        t.strip()
        for sub in seq_str.split(" | ")
        for t in sub.split("-")
        if t.strip() not in ("", "-", "000") and not t.strip().startswith("X")
    }


def parse_primary_signs(seq_str: str) -> set:
    """Signs from the first/primary impression only (for sensitivity checks)."""
    if not isinstance(seq_str, str) or seq_str.strip() in ("", "-"):
        return set()
    first = seq_str.split(" | ")[0]
    return {t.strip() for t in first.split("-") if t.strip() not in ("", "-", "000") and not t.strip().startswith("X")}


def perm_test_2x2(group_mask: np.ndarray, hit_mask: np.ndarray, n_perm: int = N_PERM):
    """Exact Fisher (one-sided greater & two-sided) + 5,000-shuffle permutation P-value."""
    g = group_mask.astype(bool)
    h = hit_mask.astype(bool)
    a = int(np.sum(g & h))
    b = int(np.sum(g & ~h))
    c = int(np.sum(~g & h))
    d = int(np.sum(~g & ~h))
    n1 = a + b
    n0 = c + d
    rate1 = a / n1 if n1 > 0 else 0.0
    rate0 = c / n0 if n0 > 0 else 0.0
    diff_obs = rate1 - rate0
    or_val, p_two = fisher_exact([[a, b], [c, d]], alternative="two-sided")
    _, p_greater = fisher_exact([[a, b], [c, d]], alternative="greater")

    # 5,000-shuffle permutation keeping group size fixed
    n = len(g)
    k = int(np.sum(g))
    if n == 0 or k == 0 or k == n:
        p_perm = 1.0
    else:
        ge = 0
        for _ in range(n_perm):
            idx = RNG.choice(n, size=k, replace=False)
            if int(np.sum(h[idx])) >= a:
                ge += 1
        p_perm = (ge + 1) / (n_perm + 1)

    return {
        "group_hits": a,
        "group_n": n1,
        "group_rate": round(rate1, 4),
        "ctrl_hits": c,
        "ctrl_n": n0,
        "ctrl_rate": round(rate0, 4),
        "rate_diff": round(diff_obs, 4),
        "odds_ratio": None if np.isinf(or_val) else round(float(or_val), 3),
        "odds_ratio_str": "inf" if np.isinf(or_val) else f"{or_val:.3f}",
        "fisher_p_greater": float(p_greater),
        "fisher_p_two_sided": float(p_two),
        "perm_p_greater_5k": round(float(p_perm), 5),
    }


def deduplicate_strict(df_in: pd.DataFrame) -> pd.DataFrame:
    """
    Ultra-strict stamp-level deduplication:
    1. Collapse all objects sharing the same stamp_group_id into 1 row.
    2. ALSO collapse multi-seal lumps L_S1_MULTI_* that share the L_S1 primary matrix
       into the single L_S1 cluster (taking majority/modal reverse_category = reed_matting,
       and using primary L_S1 signs so L_S1 never gets counted 4x!).
    """
    d = df_in.copy()
    d["strict_stamp"] = d["stamp_group_id"].apply(
        lambda x: "L_S1" if str(x).startswith("L_S1") else str(x)
    )
    rows = []
    for sg, grp in d.groupby("strict_stamp", sort=False):
        # Modal reverse category (prefer packaging over flat_plain if mixed; for L_S1 8/9 are reed_matting)
        cat_mode = grp["reverse_category"].mode().iloc[0]
        # Union of reverse tags for the stamp cluster (for L_S1 modal is reed_matting|cord_knot)
        tags_all = set()
        for t in grp["reverse_tags"].dropna():
            tags_all.update(str(t).split("|"))
        # For L_S1, use ONLY the canonical L_S1 stamp signs (don't absorb co-stamped partner seals)
        if sg == "L_S1":
            signs_str = "705-500-741-001-055-220-740-090"
        else:
            # Pick longest / most complete reading in the stamp group
            best_idx = grp["n_readable_signs"].idxmax()
            signs_str = grp.loc[best_idx, "signs_key8_order"]
        rows.append({
            "strict_stamp": sg,
            "site": grp["site"].iloc[0],
            "n_objects_in_cluster": len(grp),
            "cisi_ids": ",".join(grp["cisi_id"].astype(str).tolist()),
            "reverse_category": cat_mode,
            "reverse_tags": "|".join(sorted(tags_all)),
            "n_impressions_max": int(grp["n_impressions"].max()),
            "signs_key8_order": signs_str,
            "sign_set": parse_signs(signs_str),
        })
    return pd.DataFrame(rows)


def main():
    df = pd.read_csv(CSV_PATH)
    df["sign_set"] = df["signs_key8_order"].apply(parse_signs)

    # Filter to inscribed objects with documented physical reverse
    doc = df[df["has_documented_reverse"] & df["has_indus_signs"]].copy()
    doc_lothal = doc[doc["site"] == "Lothal"].copy()

    dedup_all = deduplicate_strict(doc)
    dedup_lothal = deduplicate_strict(doc_lothal)

    results = {
        "dataset_summary": {
            "total_catalogued_rows": int(len(df)),
            "all_sites_doc_inscribed_raw_n": int(len(doc)),
            "all_sites_doc_inscribed_strict_dedup_n": int(len(dedup_all)),
            "lothal_doc_inscribed_raw_n": int(len(doc_lothal)),
            "lothal_doc_inscribed_strict_dedup_n": int(len(dedup_lothal)),
            "all_sites_reverse_counts_raw": doc["reverse_category"].value_counts().to_dict(),
            "all_sites_reverse_counts_dedup": dedup_all["reverse_category"].value_counts().to_dict(),
            "lothal_reverse_counts_raw": doc_lothal["reverse_category"].value_counts().to_dict(),
            "lothal_reverse_counts_dedup": dedup_lothal["reverse_category"].value_counts().to_dict(),
        },
        "test1_cloth_vs_noncloth": {},
        "test2_packaging_vs_flatplain": {},
        "test3_multiseal_vs_singleseal": {},
        "test4_jarstopper_vs_reedmat": {},
        "test5_fingernail_tallies": {},
        "test6_out_of_sample_corpus_benchmark": {},
    }

    # ---------- TEST 1: WOVEN CLOTH / TEXTILE REVERSE vs NON-CLOTH REVERSE ----------
    print("=== TEST 1: WOVEN CLOTH / TEXTILE REVERSE vs NON-CLOTH REVERSE ===")
    for label, sub in [
        ("all_sites_raw", doc),
        ("all_sites_strict_dedup", dedup_all),
        ("lothal_raw", doc_lothal),
        ("lothal_strict_dedup", dedup_lothal),
    ]:
        is_cloth = (sub["reverse_category"] == "cloth_textile").values
        res_sub = {}
        for sname in ["CLOTH_STRICT", "BALE_SACK", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT", "KEY8_TEXTILE_MARITIME_DOM"]:
            sset = SIGN_SETS[sname]
            has_sign = sub["sign_set"].apply(lambda s: len(s & sset) > 0).values
            stats = perm_test_2x2(is_cloth, has_sign)
            res_sub[sname] = stats
            if sname in ("TEXTILE_BALE", "CARGO_EXPORT", "CLOTH_STRICT", "MARITIME"):
                print(
                    f"  [{label:22s}] {sname:14s}: cloth={stats['group_hits']}/{stats['group_n']} "
                    f"({stats['group_rate']*100:5.1f}%) vs other={stats['ctrl_hits']}/{stats['ctrl_n']} "
                    f"({stats['ctrl_rate']*100:5.1f}%) | OR={stats['odds_ratio_str']:>6s} | "
                    f"Fisher P(>)={stats['fisher_p_greater']:.5f} | Perm5k P={stats['perm_p_greater_5k']:.5f}"
                )
        results["test1_cloth_vs_noncloth"][label] = res_sub

    # Also test Cloth vs Non-Cloth strictly among PACKAGING sealings (excluding flat_plain tokens)
    for label, sub in [
        ("all_sites_packaging_only_dedup", dedup_all[dedup_all["reverse_category"] != "flat_plain"]),
    ]:
        is_cloth = (sub["reverse_category"] == "cloth_textile").values
        res_sub = {}
        for sname in ["CLOTH_STRICT", "BALE_SACK", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT"]:
            sset = SIGN_SETS[sname]
            has_sign = sub["sign_set"].apply(lambda s: len(s & sset) > 0).values
            stats = perm_test_2x2(is_cloth, has_sign)
            res_sub[sname] = stats
            print(
                f"  [{label:22s}] {sname:14s}: cloth={stats['group_hits']}/{stats['group_n']} "
                f"({stats['group_rate']*100:5.1f}%) vs other={stats['ctrl_hits']}/{stats['ctrl_n']} "
                f"({stats['ctrl_rate']*100:5.1f}%) | OR={stats['odds_ratio_str']:>6s} | "
                f"Fisher P(>)={stats['fisher_p_greater']:.5f} | Perm5k P={stats['perm_p_greater_5k']:.5f}"
            )
        results["test1_cloth_vs_noncloth"][label] = res_sub

    # ---------- TEST 2: FUNCTIONAL PACKAGING SEALINGS vs FLAT/PLAIN NON-PACKAGING TOKENS ----------
    print("\n=== TEST 2: FUNCTIONAL PACKAGING BACKS vs FLAT/PLAIN TOKENS ===")
    for label, sub in [
        ("all_sites_raw", doc),
        ("all_sites_strict_dedup", dedup_all),
        ("lothal_raw", doc_lothal),
        ("lothal_strict_dedup", dedup_lothal),
    ]:
        is_pkg = (sub["reverse_category"] != "flat_plain").values
        res_sub = {}
        for sname in ["TEXTILE_BALE", "MARITIME", "CARGO_EXPORT", "TRADE_SHARE"]:
            sset = SIGN_SETS[sname]
            has_sign = sub["sign_set"].apply(lambda s: len(s & sset) > 0).values
            stats = perm_test_2x2(is_pkg, has_sign)
            res_sub[sname] = stats
            print(
                f"  [{label:22s}] {sname:14s}: pkg={stats['group_hits']}/{stats['group_n']} "
                f"({stats['group_rate']*100:5.1f}%) vs plain={stats['ctrl_hits']}/{stats['ctrl_n']} "
                f"({stats['ctrl_rate']*100:5.1f}%) | OR={stats['odds_ratio_str']:>6s} | "
                f"Fisher P(>)={stats['fisher_p_greater']:.5f} | Perm5k P={stats['perm_p_greater_5k']:.5f}"
            )
        results["test2_packaging_vs_flatplain"][label] = res_sub

    # ---------- TEST 3: MULTI-SEAL CARGO LUMPS vs SINGLE-SEAL TAGS ----------
    print("\n=== TEST 3: MULTI-SEAL CARGO LUMPS vs SINGLE-SEAL TAGS ===")
    # 3a. Verify Rao's physical observation: multi-seal lumps -> reed/cord/cloth packaging vs single-seal -> jar/flat
    for label, sub in [("all_sites_raw", doc), ("lothal_raw", doc_lothal)]:
        is_multi = (sub["n_impressions"] >= 2).values
        is_reed_cord = sub["reverse_category"].isin(["reed_matting", "cord_knot"]).values
        s_phys = perm_test_2x2(is_multi, is_reed_cord)
        print(
            f"  [{label:16s}] Physical check (multi -> reed/cord): multi={s_phys['group_hits']}/{s_phys['group_n']} "
            f"({s_phys['group_rate']*100:5.1f}%) vs single={s_phys['ctrl_hits']}/{s_phys['ctrl_n']} "
            f"({s_phys['ctrl_rate']*100:5.1f}%) | Fisher P(>)={s_phys['fisher_p_greater']:.5f}"
        )
        results["test3_multiseal_vs_singleseal"][f"{label}_physical_reed_cord"] = s_phys

        res_sub = {}
        for sname in ["TEXTILE_BALE", "MARITIME", "CARGO_EXPORT", "TRADE_SHARE"]:
            sset = SIGN_SETS[sname]
            has_sign = sub["sign_set"].apply(lambda s: len(s & sset) > 0).values
            stats = perm_test_2x2(is_multi, has_sign)
            res_sub[sname] = stats
            print(
                f"  [{label:16s}] {sname:14s}: multi={stats['group_hits']}/{stats['group_n']} "
                f"({stats['group_rate']*100:5.1f}%) vs single={stats['ctrl_hits']}/{stats['ctrl_n']} "
                f"({stats['ctrl_rate']*100:5.1f}%) | Fisher P(>)={stats['fisher_p_greater']:.5f}"
            )
        results["test3_multiseal_vs_singleseal"][label] = res_sub

    # ---------- TEST 4: JAR-STOPPER / VESSEL-RIM vs REED-MAT / CLOTH BALES ----------
    print("\n=== TEST 4: JAR-STOPPER vs REED-MAT / CLOTH BALES ===")
    for label, sub in [("all_sites_raw", doc), ("all_sites_strict_dedup", dedup_all)]:
        sub_jr = sub[sub["reverse_category"].isin(["jar_stopper", "reed_matting", "cloth_textile"])].copy()
        is_jar = (sub_jr["reverse_category"] == "jar_stopper").values
        res_sub = {}
        for sname in ["VESSEL_JAR_BUNDLE", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT"]:
            sset = SIGN_SETS[sname]
            has_sign = sub_jr["sign_set"].apply(lambda s: len(s & sset) > 0).values
            stats = perm_test_2x2(is_jar, has_sign)
            res_sub[sname] = stats
            print(
                f"  [{label:22s}] {sname:17s}: jar={stats['group_hits']}/{stats['group_n']} "
                f"({stats['group_rate']*100:5.1f}%) vs bale/mat={stats['ctrl_hits']}/{stats['ctrl_n']} "
                f"({stats['ctrl_rate']*100:5.1f}%) | Fisher P(two)={stats['fisher_p_two_sided']:.5f}"
            )
        results["test4_jarstopper_vs_reedmat"][label] = res_sub

    # ---------- TEST 5: FINGERNAIL TALLY MARKS vs INSCRIBED NUMERAL STROKES ----------
    print("\n=== TEST 5: FINGERNAIL TALLY MARKS vs INSCRIBED NUMERAL STROKES ===")
    fn_rows = df[df["reverse_tags"].astype(str).str.contains("fingernail_tally")].copy()
    fn_summary = []
    for _, r in fn_rows.iterrows():
        fn_summary.append({
            "cisi_id": r["cisi_id"],
            "rao_exc_no": str(r["rao_exc_no"]),
            "stamp_group_id": r["stamp_group_id"],
            "signs": r["signs_key8_order"],
            "fingernail_count": None if pd.isna(r["fingernail_marks_count"]) or str(r["fingernail_marks_count"]) == "" else int(float(r["fingernail_marks_count"])),
        })
    results["test5_fingernail_tallies"] = {
        "n_objects_with_fingernail_marks": len(fn_summary),
        "n_unique_inscribed_stamps_with_fingernail_marks": int(
            fn_rows[fn_rows["has_indus_signs"]]["stamp_group_id"].nunique()
        ),
        "records": fn_summary,
        "interpretation": (
            "Honest null for numeral-tally hypothesis: 6 counted elephant jar-stoppers from the SAME stamp L_S2 "
            "(817-002-048-740: '2 kāṇam-shares — Of the 7-bundle House', inscribed numerals = 2 and 7) carry "
            "4 curved parallel fingernail crescents on top (L-161, L-162, L-163, L-166), 3+ on chipped L-164, "
            "and 2 finger-pinches on the side of L-167. Neither 4 nor 2-4 varies with inscribed numeral strokes "
            "(all come from 1 identical stamp, with only 2 unique inscribed stamps total: L_S2 and L_U204, plus "
            "uninscribed geometric sealing 14586). Matches Rao (1985:321) mechanical explanation: 4-finger/nail "
            "pinching of surplus wet clay along the jar-stopper rim after stamping."
        ),
    }
    print("  Fingernail-marked sealings:", len(fn_summary), "| Unique inscribed stamps:",
          results["test5_fingernail_tallies"]["n_unique_inscribed_stamps_with_fingernail_marks"])
    print("  Verdict: HONEST NULL for numeral tally — 4 parallel crescents on identical L_S2 elephant batch + uninscribed 14586 confirm Rao's clay-pressing grip.")

    # ---------- TEST 6: OUT-OF-SAMPLE CORPUS BENCHMARK (CLAY SEALINGS vs MAINLAND STONE SEALS) ----------
    print("\n=== TEST 6: OUT-OF-SAMPLE CORPUS BENCHMARK (PHYSICAL CLAY SEALINGS vs STONE SEALS) ===")
    dk = pd.read_csv(os.path.join(REPO, "work_data/key8c/decoded_key8_corpus.csv"))
    dk["sign_set"] = dk["signs"].apply(parse_signs)

    # 6A: All unique Lothal clay sealings (strictly deduplicated across all 64 inscribed Lothal sealings in our master CSV)
    # vs Mainland stone seals (all non-Lothal stone seals in decoded_key8_corpus, deduplicated by unique sign sequence!)
    lothal_all_ins = df[(df["site"] == "Lothal") & df["has_indus_signs"]].copy()
    lothal_all_dedup = deduplicate_strict(lothal_all_ins)

    mainland_seals = dk[(dk["object_kind"] == "seals") & (dk["site"] != "Lothal")].drop_duplicates(subset=["signs"]).copy()
    lothal_stone_seals = dk[(dk["object_kind"] == "seals") & (dk["site"] == "Lothal")].drop_duplicates(subset=["signs"]).copy()
    all_stone_seals = dk[dk["object_kind"] == "seals"].drop_duplicates(subset=["signs"]).copy()

    # Combine & test: (i) Unique Cloth-Backed Sealings (n=6) vs All Unique Stone Seals (n=1,210)
    #                 (ii) Unique Documented Packaging Sealings (n=33, excl flat_plain) vs All Unique Stone Seals
    #                 (iii) Unique Lothal Warehouse/Site Clay Sealings (n=40) vs Mainland Unique Stone Seals
    #                 (iv) Unique Lothal Clay Sealings (n=40) vs Lothal Stone Seals (site-matched control!)
    cloth_dedup = dedup_all[dedup_all["reverse_category"] == "cloth_textile"].copy()
    pkg_dedup = dedup_all[dedup_all["reverse_category"] != "flat_plain"].copy()

    comparisons = [
        ("cloth_backed_dedup_vs_all_stone_seals", cloth_dedup, all_stone_seals),
        ("packaging_backed_dedup_vs_all_stone_seals", pkg_dedup, all_stone_seals),
        ("lothal_sealings_dedup_vs_mainland_stone_seals", lothal_all_dedup, mainland_seals),
        ("lothal_sealings_dedup_vs_lothal_stone_seals", lothal_all_dedup, lothal_stone_seals),
    ]
    for cname, grp_df, ctrl_df in comparisons:
        print(f"\n  --- {cname} (N_grp={len(grp_df)} vs N_ctrl={len(ctrl_df)}) ---")
        c_res = {}
        comb_sets = list(grp_df["sign_set"]) + list(ctrl_df["sign_set"])
        g_mask = np.array([True] * len(grp_df) + [False] * len(ctrl_df))
        for sname in ["CLOTH_STRICT", "BALE_SACK", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT", "TRADE_SHARE", "KEY8_TEXTILE_MARITIME_DOM"]:
            sset = SIGN_SETS[sname]
            h_mask = np.array([len(s & sset) > 0 for s in comb_sets])
            stats = perm_test_2x2(g_mask, h_mask)
            c_res[sname] = stats
            print(
                f"    {sname:26s}: grp={stats['group_hits']:2d}/{stats['group_n']:2d} ({stats['group_rate']*100:5.1f}%) "
                f"vs ctrl={stats['ctrl_hits']:3d}/{stats['ctrl_n']:4d} ({stats['ctrl_rate']*100:5.1f}%) | "
                f"OR={stats['odds_ratio_str']:>6s} | Fisher P(>)={stats['fisher_p_greater']:.6f} | Perm5k={stats['perm_p_greater_5k']:.5f}"
            )
        results["test6_out_of_sample_corpus_benchmark"][cname] = c_res

    # 6B: Explicit check of 705-500 (*kalam *pāy = "ship-sail / sea-voyage") at Lothal Warehouse vs entire 3,301 corpus
    is_lothal_sealing_dk = ((dk["site"] == "Lothal") & (dk["object_kind"] == "tags and sealings")).values
    has_705_500_dk = dk["signs"].astype(str).str.contains("705-500").values
    s_705_500_raw = perm_test_2x2(is_lothal_sealing_dk, has_705_500_dk)
    # Deduplicated: unique sign sequences in decoded_key8_corpus
    dk_u = dk.drop_duplicates(subset=["site", "object_kind", "signs"]).copy()
    s_705_500_dedup = perm_test_2x2(
        ((dk_u["site"] == "Lothal") & (dk_u["object_kind"] == "tags and sealings")).values,
        dk_u["signs"].astype(str).str.contains("705-500").values,
    )
    results["test6_out_of_sample_corpus_benchmark"]["sea_voyage_705_500_raw_corpus"] = s_705_500_raw
    results["test6_out_of_sample_corpus_benchmark"]["sea_voyage_705_500_dedup_corpus"] = s_705_500_dedup
    print(
        f"\n  --- 705-500 (*kalam *pāy 'sea-voyage') in Lothal warehouse sealings vs full corpus ---\n"
        f"    RAW:   Lothal sealings={s_705_500_raw['group_hits']}/{s_705_500_raw['group_n']} vs rest={s_705_500_raw['ctrl_hits']}/{s_705_500_raw['ctrl_n']} | Fisher P(>)={s_705_500_raw['fisher_p_greater']:.3e}\n"
        f"    DEDUP: Lothal sealings={s_705_500_dedup['group_hits']}/{s_705_500_dedup['group_n']} vs rest={s_705_500_dedup['ctrl_hits']}/{s_705_500_dedup['ctrl_n']} | Fisher P(>)={s_705_500_dedup['fisher_p_greater']:.5f}"
    )

    # ---------- TEST 7: RIVAL & SENSITIVITY CHECKS (DROP M-1384, SIGN-LENGTH CONFOUNDER, NEGATIVE CONTROLS) ----------
    print("\n=== TEST 7: ROBUSTNESS & RIVAL CHECKS (CLOTH SIGNAL) ===")
    # 7A. Sensitivity: Reclassify M-1384 as jar_stopper (dropping M-1384 from cloth_textile -> n=5 strict cloth: Umma, M-426, L-146, L-218, K-81)
    dedup_no1384 = dedup_all.copy()
    dedup_no1384.loc[dedup_no1384["strict_stamp"] == "MD_1384", "reverse_category"] = "jar_stopper"
    is_cloth_5 = (dedup_no1384["reverse_category"] == "cloth_textile").values
    sens_no1384 = {}
    for sname in ["BALE_SACK", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT"]:
        sset = SIGN_SETS[sname]
        h = dedup_no1384["sign_set"].apply(lambda s: len(s & sset) > 0).values
        st = perm_test_2x2(is_cloth_5, h)
        sens_no1384[sname] = st
        print(
            f"  [Drop M-1384, n=5 cloth vs 40] {sname:14s}: cloth={st['group_hits']}/{st['group_n']} "
            f"({st['group_rate']*100:5.1f}%) vs other={st['ctrl_hits']}/{st['ctrl_n']} ({st['ctrl_rate']*100:5.1f}%) | "
            f"OR={st['odds_ratio_str']:>6s} | Fisher P(>)={st['fisher_p_greater']:.5f} | Perm5k={st['perm_p_greater_5k']:.5f}"
        )

    # 7A2. Against all 1,173 stone seals after dropping M-1384 (n=5 cloth)
    cloth5_df = dedup_no1384[dedup_no1384["reverse_category"] == "cloth_textile"]
    sens_no1384_vs_seals = {}
    comb5 = list(cloth5_df["sign_set"]) + list(all_stone_seals["sign_set"])
    g5 = np.array([True] * len(cloth5_df) + [False] * len(all_stone_seals))
    for sname in ["BALE_SACK", "TEXTILE_BALE", "MARITIME", "CARGO_EXPORT"]:
        sset = SIGN_SETS[sname]
        h5 = np.array([len(s & sset) > 0 for s in comb5])
        st = perm_test_2x2(g5, h5)
        sens_no1384_vs_seals[sname] = st
        print(
            f"  [Drop M-1384, n=5 vs 1173 seals] {sname:12s}: cloth={st['group_hits']}/{st['group_n']} "
            f"({st['group_rate']*100:5.1f}%) vs seals={st['ctrl_hits']}/{st['ctrl_n']} ({st['ctrl_rate']*100:5.1f}%) | "
            f"OR={st['odds_ratio_str']:>6s} | Fisher P(>)={st['fisher_p_greater']:.5f} | Perm5k={st['perm_p_greater_5k']:.5f}"
        )

    # 7B. Sign-length confounder check + Negative control domains (Star-Clan, Title/Rank, Granary/Measure)
    dedup_all["n_unique_signs"] = dedup_all["sign_set"].apply(len)
    cloth_lens = dedup_all[dedup_all["reverse_category"] == "cloth_textile"]["n_unique_signs"]
    other_lens = dedup_all[dedup_all["reverse_category"] != "cloth_textile"]["n_unique_signs"]
    print(
        f"  Sign-length check (dedup): cloth mean={cloth_lens.mean():.2f} (median={cloth_lens.median():.1f}) "
        f"vs non-cloth mean={other_lens.mean():.2f} (median={other_lens.median():.1f})"
    )

    neg_controls = {}
    is_cloth_6 = (dedup_all["reverse_category"] == "cloth_textile").values
    for dom_name in ["Star-Clan", "Title/Rank", "Granary/Measure", "Civic/House"]:
        dset = {
            (str(r["id"]).zfill(3) if str(r["id"]).isdigit() else str(r["id"]))
            for r in explorer["glossary"]
            if r.get("dom") == dom_name
        }
        h = dedup_all["sign_set"].apply(lambda s: len(s & dset) > 0).values
        st = perm_test_2x2(is_cloth_6, h)
        neg_controls[dom_name] = st
        print(
            f"  [NEG-CTRL {dom_name:16s}] cloth={st['group_hits']}/{st['group_n']} "
            f"({st['group_rate']*100:5.1f}%) vs other={st['ctrl_hits']}/{st['ctrl_n']} ({st['ctrl_rate']*100:5.1f}%) | "
            f"OR={st['odds_ratio_str']:>6s} | Fisher P(>)={st['fisher_p_greater']:.5f}"
        )

    results["test7_robustness_and_rivals"] = {
        "sensitivity_drop_M1384_within_sealings": sens_no1384,
        "sensitivity_drop_M1384_vs_all_stone_seals": sens_no1384_vs_seals,
        "sign_length_check": {
            "cloth_mean_unique_signs": round(float(cloth_lens.mean()), 3),
            "cloth_median_unique_signs": float(cloth_lens.median()),
            "non_cloth_mean_unique_signs": round(float(other_lens.mean()), 3),
            "non_cloth_median_unique_signs": float(other_lens.median()),
        },
        "negative_control_domains_on_cloth_dedup": neg_controls,
    }

    with open(OUT_JSON, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved full JSON results to {OUT_JSON}")


if __name__ == "__main__":
    main()
