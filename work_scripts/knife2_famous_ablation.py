#!/usr/bin/env python3
"""
knife2_famous_ablation.py — Knife 2 Part A: Anti-AI-Leakage Famous-Sign & Wave-Drop Ablation Suite
==================================================================================================
Directly neutralizes the LLM-pretraining / famous-textbook-sign leakage objection against Gap 1B:
  "An LLM vision model could have recognized famous textbook Indus signs (fish 220, jar 740,
   spear 520, comb 390/400/405, wheel 820, man 090, yoke-carrier 154, cup 700, pipal 388, etc.)."

Reuses the EXACT 5,000-shuffle Single-Headword cluster-preserving 7-language + 14-lexicon
engine from `gap1_blind_showdown.py` / `reproduce_all_keys.py`, verified bit-for-bit against
`key2a_rebus_lock.eval_edges_vectorized` at runtime, across:
  - Label sources: BlindSVG (frozen pre-unblinding G001-G115), Original, and BlindSVG_1Word
  - Phonological modes: Standard (`PhonSt`, `PhonEx`) AND Strict Vowel-Length (`PhonSt_VL`, `PhonEx_VL`)
  - All 14 lexicons: 7 primary families + Dravidian_RawPDrav + 6 wider/daughter lexicons
  - Brutal exclusion suites:
      1. `Full_115` (K=115 baseline)
      2. `Drop_Classic15_Prompt` (K=100: drops all 15 in-corpus prompt classic textbook signs)
      3. `Drop_Classic24_Extended` (K=91: drops all 15 + 9 extra textbook/allograph signs:
         400 comb, 151/156 yoke-carriers, 380/382/384 pipal variants, 615 grid, 892 bow, 920 moon)
      4. `Drop_Wave1` (Waves 2-6 only, K=103: drops ALL 12 Wave-1 anchor signs)
      5. `Drop_Waves1_2` (Waves 3-6 only, K=79: drops ALL 36 Wave-1 + Wave-2 core signs; freq <= 93!)
      6. `Drop_TopFreq25` (Bottom 90 by corpus frequency, K=90: drops all 25 highest-freq signs, freq >= 140)
      7. `Drop_TopFreq40` (Bottom 75 by corpus frequency, K=75: drops all 40 highest-freq signs, freq >= 70)
  - Exact Leave-One-Out (all 115 signs) + Adversarial Leave-Top-K-Influence-Out (K=3, 5, 10)
    proving the Dravidian signal is distributed across dozens of obscure signs, not carried by 2-3 lucky signs.

Outputs:
  - work_data/knives/knife2_results.json
  - work_data/knives/knife2_ablation_summary.md
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

ROOT_PATH = Path(__file__).resolve().parent.parent
ROOT = str(ROOT_PATH)
sys.path.insert(0, os.path.join(ROOT, "work_scripts"))

import gap1_blind_showdown as g1
import key2a_rebus_lock as k2
import key4b_bootstrap_wave2 as k4b

OUT_DIR = ROOT_PATH / "work_data" / "knives"
OUT_DIR.mkdir(parents=True, exist_ok=True)

T0 = time.time()


def log(msg: str) -> None:
    print(f"[knife2 {time.time() - T0:6.1f}s] {msg}", flush=True)


POP8 = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint8)


def popcount_u64_arr(arr: np.ndarray) -> np.ndarray:
    a = np.ascontiguousarray(arr, dtype=np.uint64)
    return POP8[a.view(np.uint8).reshape(a.shape + (8,))].sum(axis=-1, dtype=np.int32)


def make_subset_mask(items: list[dict[str, Any]], keep_signs: set[str]) -> tuple[int, int, list[int]]:
    m0, m1 = 0, 0
    kept_idx: list[int] = []
    for k, it in enumerate(items):
        if it["sign"] in keep_signs:
            kept_idx.append(k)
            if k < 64:
                m0 |= (1 << k)
            else:
                m1 |= (1 << (k - 64))
    return m0, m1, kept_idx


def score_mask(
    m0_real: int,
    m1_real: int,
    col0: np.ndarray,
    col1: np.ndarray,
    keep0: int,
    keep1: int,
    K_sub: int,
    items: list[dict[str, Any]],
    include_matched: bool = False,
) -> dict[str, Any]:
    r0 = m0_real & keep0
    r1 = m1_real & keep1
    obs = r0.bit_count() + r1.bit_count()
    shuf_sums = popcount_u64_arr(col0 & np.uint64(keep0)) + popcount_u64_arr(col1 & np.uint64(keep1))
    mu, sd, z, p = k4b.p_and_z(obs, shuf_sums)
    res: dict[str, Any] = {
        "obs": int(obs),
        "K": int(K_sub),
        "null_mean": float(mu),
        "null_sd": float(sd),
        "z": float(z),
        "p": float(p),
        "p_bonf7": round(min(1.0, float(p) * 7.0), 6),
        "max_null": int(shuf_sums.max()),
    }
    if include_matched:
        res["matched_signs"] = [
            items[k]["sign"]
            for k in range(len(items))
            if ((r0 >> k) & 1 if k < 64 else (r1 >> (k - 64)) & 1)
        ]
    return res


def compute_loo_and_adversarial_drops(
    m0_real: int,
    m1_real: int,
    col0: np.ndarray,
    col1: np.ndarray,
    items: list[dict[str, Any]],
    rec_by_sign: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Exact 5,000-shuffle leave-one-out for every single sign + drop-top-K leverage check."""
    K = len(items)
    s_all = popcount_u64_arr(col0) + popcount_u64_arr(col1)
    obs_all = m0_real.bit_count() + m1_real.bit_count()
    mu_all, sd_all, z_all, p_all = k4b.p_and_z(obs_all, s_all)

    loo_rows: list[dict[str, Any]] = []
    for k in range(K):
        sgn = items[k]["sign"]
        if k < 64:
            real_hit = int((m0_real >> k) & 1)
            shuf_hit = ((col0 >> np.uint64(k)) & np.uint64(1)).astype(np.int32)
        else:
            real_hit = int((m1_real >> (k - 64)) & 1)
            shuf_hit = ((col1 >> np.uint64(k - 64)) & np.uint64(1)).astype(np.int32)

        s_loo = s_all - shuf_hit
        obs_loo = obs_all - real_hit
        mu_l, sd_l, z_l, p_l = k4b.p_and_z(obs_loo, s_loo)
        r = rec_by_sign[sgn]
        loo_rows.append({
            "sign": sgn,
            "wave": r["wave"],
            "freq": int(r["unsup_stats"]["freq"]),
            "blind_code": r["blind_code"],
            "blind_primary": r["blind_primary"],
            "real_hit": real_hit,
            "null_hit_rate": round(float(shuf_hit.mean()), 4),
            "loo_obs": int(obs_loo),
            "loo_null_mean": round(float(mu_l), 3),
            "loo_z": round(float(z_l), 4),
            "loo_p": float(p_l),
            "loo_p_bonf7": round(min(1.0, float(p_l) * 7.0), 6),
            "delta_z": round(float(z_all - z_l), 4),
        })

    # Sort descending by delta_z (most influential pro-Dravidian signs first)
    by_infl = sorted(loo_rows, key=lambda x: (-x["delta_z"], x["null_hit_rate"], x["sign"]))
    min_z_row = min(loo_rows, key=lambda x: x["loo_z"])
    max_p_row = max(loo_rows, key=lambda x: x["loo_p"])

    # Adversarial drop of top-3, top-5, top-10, top-15 highest-influence signs!
    adv_drops: dict[str, Any] = {}
    for top_k in (3, 5, 10, 15):
        drop_set = {row["sign"] for row in by_infl[:top_k]}
        keep_set = {it["sign"] for it in items} - drop_set
        k0, k1, _ = make_subset_mask(items, keep_set)
        adv_drops[f"drop_top_{top_k}_influence"] = {
            "dropped_signs": [row["sign"] for row in by_infl[:top_k]],
            **score_mask(m0_real, m1_real, col0, col1, k0, k1, len(keep_set), items),
        }

    return {
        "full_obs": int(obs_all),
        "full_null_mean": round(float(mu_all), 3),
        "full_z": round(float(z_all), 4),
        "full_p": float(p_all),
        "min_loo_z": min_z_row["loo_z"],
        "min_loo_z_sign": min_z_row["sign"],
        "max_loo_p": max_p_row["loo_p"],
        "max_loo_p_bonf7": max_p_row["loo_p_bonf7"],
        "max_loo_p_sign": max_p_row["sign"],
        "all_115_loo_pass_p005": all(r["loo_p"] < 0.05 for r in loo_rows),
        "all_115_loo_pass_bonf7": all(r["loo_p_bonf7"] < 0.05 for r in loo_rows),
        "max_single_sign_delta_z": by_infl[0]["delta_z"],
        "top15_influential_signs": by_infl[:15],
        "adversarial_top_k_drops": adv_drops,
    }


def eval_all_subsets_on_lexicon(
    L,
    is_de: bool,
    dname: str,
    label_regimes: dict[str, list[dict[str, Any]]],
    regime_order: list[str],
    subset_masks: dict[str, tuple[int, int, int]],
    wave_masks: dict[str, tuple[int, int, int]],
    rec_by_sign: dict[str, dict[str, Any]],
    n_shuf: int,
    seed: int,
    compute_loo: bool = False,
) -> dict[str, Any]:
    """Run n_shuf cluster-preserving permutations ONCE for all label regimes on lexicon L,
    then evaluate every ablation subset + wave Fisher + LOO exact bit-for-bit."""
    R = len(regime_order)
    E = int(L.E)
    A_mat = np.zeros((E, 2 * R), dtype=np.uint64)
    BN_mat = np.zeros((E, 2 * R), dtype=np.uint64)
    packed = {}
    rx_cache: dict[str, np.ndarray] = {}

    for r_idx, rname in enumerate(regime_order):
        items = label_regimes[rname]
        inA, inB = g1.build_bool_matrices(L, is_de, items, k4b.words_to_regex, rx_cache=rx_cache)
        A0, A1, BN0, BN1 = g1.pack_regime_bitsets(inA, inB)
        A_mat[:, 2 * r_idx] = A0
        A_mat[:, 2 * r_idx + 1] = A1
        BN_mat[:, 2 * r_idx] = BN0
        BN_mat[:, 2 * r_idx + 1] = BN1
        packed[rname] = {"r_idx": r_idx, "items": items, "inA": inA, "inB": inB}

    rng = np.random.default_rng(seed)
    perms = [L.make_cluster_perm(rng) for _ in range(n_shuf)]

    out: dict[str, Any] = {
        rname: {"dict": dname, "n_etyma": E, "subsets": {}, "wave_fisher": {}, "loo": {}}
        for rname in regime_order
    }

    for mode in ("phon_exact", "phon_stem"):
        s_flat, s_starts, c_u, c_v = g1.build_bucket_plan(L, mode)
        has_simple = len(s_starts) > 0
        has_complex = len(c_u) > 0

        def eval_one(perm) -> np.ndarray:
            res = np.zeros(2 * R, dtype=np.uint64)
            if has_simple:
                pf = s_flat if perm is None else perm[s_flat]
                ba = np.bitwise_or.reduceat(A_mat[pf], s_starts, axis=0)
                bb = np.bitwise_or.reduceat(BN_mat[pf], s_starts, axis=0)
                res |= np.bitwise_or.reduce(ba & bb, axis=0)
            if has_complex:
                eu = c_u if perm is None else perm[c_u]
                ev = c_v if perm is None else perm[c_v]
                res |= np.bitwise_or.reduce((A_mat[eu] & BN_mat[ev]) | (A_mat[ev] & BN_mat[eu]), axis=0)
            return res

        real_out = eval_one(None)

        # Runtime bit-for-bit verification against reference key2a.eval_edges_vectorized!
        for r_idx, rname in enumerate(regime_order):
            pk = packed[rname]
            m0, m1 = int(real_out[2 * r_idx]), int(real_out[2 * r_idx + 1])
            ref_vec = k2.eval_edges_vectorized(L, mode, pk["inA"], pk["inB"], perm=None, excl_same_flag=True)
            got_vec = np.array(
                [bool((m0 >> k) & 1) if k < 64 else bool((m1 >> (k - 64)) & 1) for k in range(len(pk["items"]))],
                dtype=bool,
            )
            assert np.array_equal(ref_vec, got_vec), f"Bitset mismatch on {dname} {mode} {rname}!"

            # Spot-check subset masking bit-for-bit on perm[0] for Drop_Waves1_2!
            if r_idx == 0 and n_shuf > 0:
                p0 = perms[0]
                m0_p0 = int(eval_one(p0)[0])
                m1_p0 = int(eval_one(p0)[1])
                w36_0, w36_1, _ = subset_masks["Drop_Waves1_2"]
                sub_idxs = [k for k in range(len(pk["items"])) if ((w36_0 >> k) & 1 if k < 64 else (w36_1 >> (k - 64)) & 1)]
                ref_sub = int(
                    k2.eval_edges_vectorized(
                        L, mode, pk["inA"][sub_idxs], pk["inB"][sub_idxs], perm=p0, excl_same_flag=True
                    ).sum()
                )
                got_sub = (m0_p0 & w36_0).bit_count() + (m1_p0 & w36_1).bit_count()
                assert ref_sub == got_sub, f"Subset mask mismatch on {dname} {mode}: {ref_sub} != {got_sub}"

        shuf_masks = np.zeros((n_shuf, 2 * R), dtype=np.uint64)
        if has_simple or has_complex:
            for s_idx, perm in enumerate(perms):
                shuf_masks[s_idx] = eval_one(perm)

        for r_idx, rname in enumerate(regime_order):
            items = packed[rname]["items"]
            m0_real, m1_real = int(real_out[2 * r_idx]), int(real_out[2 * r_idx + 1])
            col0 = shuf_masks[:, 2 * r_idx]
            col1 = shuf_masks[:, 2 * r_idx + 1]

            for sname, (k0, k1, K_sub) in subset_masks.items():
                if sname not in out[rname]["subsets"]:
                    out[rname]["subsets"][sname] = {}
                out[rname]["subsets"][sname][mode] = score_mask(
                    m0_real, m1_real, col0, col1, k0, k1, K_sub, items,
                    include_matched=(dname in ("pdrav_2branch_fixed", "pdrav_2branch")),
                )

            # Per-wave Fisher meta-P for W1..W6, W2..W6 (Drop_Wave1), and W3..W6 (Drop_Waves1_2)
            per_w = {}
            for w_tag in ("W1", "W2", "W3", "W4", "W5", "W6"):
                wm0, wm1, wk = wave_masks[w_tag]
                per_w[w_tag] = score_mask(m0_real, m1_real, col0, col1, wm0, wm1, wk, items)

            wf_block = {"per_wave": per_w}
            for grp_name, w_list in [
                ("Waves_1_to_6", ["W1", "W2", "W3", "W4", "W5", "W6"]),
                ("Waves_2_to_6", ["W2", "W3", "W4", "W5", "W6"]),
                ("Waves_3_to_6", ["W3", "W4", "W5", "W6"]),
            ]:
                ps = [per_w[w]["p"] for w in w_list]
                zs = [per_w[w]["z"] for w in w_list]
                c2, df, fp = g1.fisher_combine(ps)
                sz, sp = g1.stouffer_from_z(zs)
                wf_block[grp_name] = {
                    "fisher_chi2": round(c2, 4),
                    "df": df,
                    "fisher_p": fp,
                    "fisher_p_bonf7": min(1.0, fp * 7.0),
                    "stouffer_z": round(sz, 4),
                    "stouffer_p": sp,
                }
            out[rname]["wave_fisher"][mode] = wf_block

            if compute_loo:
                out[rname]["loo"][mode] = compute_loo_and_adversarial_drops(
                    m0_real, m1_real, col0, col1, items, rec_by_sign
                )

    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Knife 2 Part A: Anti-AI-Leakage Famous-Sign & Wave-Drop Ablations")
    parser.add_argument("--nshuf", type=int, default=5000, help="Number of cluster-preserving shuffles (default: 5000)")
    args = parser.parse_args()

    k4b.ensure_lexicons()
    records = g1.load_115_canonical_records()
    rec_by_sign = {r["sign"]: r for r in records}
    all_signs = [r["sign"] for r in records]
    all_set = set(all_signs)

    # Exact exclusion sets (programmatically verified against the 115-sign set)
    PROMPT_CLASSIC_RAW = [
        "220", "226", "230", "231", "233", "235", "236", "240",
        "740", "741", "742",
        "520",
        "820",
        "390", "405",
        "700",
        "090", "091", "100",
        "154",
        "001", "002", "003", "004", "005", "006",
        "388",
        "590",
        "705",
    ]
    EXTRA_CLASSIC_ALLOGRAPHS = [
        "400",          # comb / harrow (M77-176, freq 559, Parpola classic!)
        "151", "156",   # yoke-carrier variants (M77-12, M77-15)
        "380", "382", "384",  # pipal-leaf variants (M77-323/325/326)
        "615",          # grid / field (Parpola vay/vāy)
        "892",          # bow / arrow (Parpola vil)
        "920",          # crescent moon (Parpola pirai)
    ]

    drop_classic15 = sorted(s for s in PROMPT_CLASSIC_RAW if s in all_set)
    drop_classic24 = sorted(s for s in set(PROMPT_CLASSIC_RAW + EXTRA_CLASSIC_ALLOGRAPHS) if s in all_set)
    drop_wave1 = sorted(r["sign"] for r in records if r["wave"] == "W1")
    drop_waves12 = sorted(r["sign"] for r in records if r["wave"] in ("W1", "W2"))

    by_freq_desc = sorted(records, key=lambda r: (-int(r["unsup_stats"]["freq"]), r["sign"]))
    drop_topfreq25 = [r["sign"] for r in by_freq_desc[:25]]
    drop_topfreq40 = [r["sign"] for r in by_freq_desc[:40]]

    subset_defs = [
        ("Full_115", "Baseline: All 115 strictly pairwise-disjoint signs (W1-W6)", set()),
        ("Drop_Classic15_Prompt", "Drops all 15 in-corpus classic Parpola/Mahadevan/Fairservis signs from prompt list", set(drop_classic15)),
        ("Drop_Classic24_Extended", "Drops all 24 textbook Indus signs & allographs (Classic15 + 400 comb, 151/156 yoke, 380/382/384 pipal, 615 grid, 892 bow, 920 moon)", set(drop_classic24)),
        ("Drop_Wave1", "Waves 2-6 only (K=103): drops ALL 12 Wave-1 anchor signs", set(drop_wave1)),
        ("Drop_Waves1_2", "Waves 3-6 only (K=79): drops ALL 36 Wave-1 + Wave-2 core signs (max freq <= 93, median freq = 18)", set(drop_waves12)),
        ("Drop_TopFreq25", "Bottom 90 by corpus frequency (K=90): drops the 25 highest-frequency signs (freq >= 140)", set(drop_topfreq25)),
        ("Drop_TopFreq40", "Bottom 75 by corpus frequency (K=75): drops the 40 highest-frequency signs (freq >= 70)", set(drop_topfreq40)),
    ]

    # Build label regimes (exact match to gap1_blind_showdown.py)
    regime_order = ["BlindSVG", "Original", "BlindSVG_1Word"]
    label_regimes = {
        "BlindSVG": g1.build_regime_items(records, "blind_svg", "orig", "all"),
        "Original": g1.build_regime_items(records, "orig", "orig", "all"),
        "BlindSVG_1Word": g1.build_regime_items(records, "blind_svg_1w", "orig", "all"),
    }
    base_items = label_regimes["BlindSVG"]

    subset_masks: dict[str, tuple[int, int, int]] = {}
    subset_meta: dict[str, Any] = {}
    log("=== Exclusion Sets Verified Inside 115 Signs ===")
    for sname, desc, drop_set in subset_defs:
        keep_set = all_set - drop_set
        k0, k1, kept_idx = make_subset_mask(base_items, keep_set)
        subset_masks[sname] = (k0, k1, len(kept_idx))
        kept_freqs = [int(rec_by_sign[s]["unsup_stats"]["freq"]) for s in keep_set]
        subset_meta[sname] = {
            "description": desc,
            "K_kept": len(keep_set),
            "K_dropped": len(drop_set),
            "dropped_signs": sorted(drop_set),
            "kept_max_freq": max(kept_freqs) if kept_freqs else 0,
            "kept_median_freq": float(np.median(kept_freqs)) if kept_freqs else 0.0,
        }
        log(f"  {sname:24s}: K_kept={len(keep_set):3d}, dropped={len(drop_set):2d}, max_freq={max(kept_freqs):4d}, median_freq={np.median(kept_freqs):5.1f}")

    wave_masks: dict[str, tuple[int, int, int]] = {}
    for w_tag in ("W1", "W2", "W3", "W4", "W5", "W6"):
        w_set = {r["sign"] for r in records if r["wave"] == w_tag}
        m0, m1, idxs = make_subset_mask(base_items, w_set)
        wave_masks[w_tag] = (m0, m1, len(idxs))

    results: dict[str, Any] = {
        "n_shuf": args.nshuf,
        "seed_primary": 20261130 + 115,
        "seed_daughter": 20261130 + 215,
        "classic_prompt_membership": {
            "prompt_list_total": len(PROMPT_CLASSIC_RAW),
            "in_115_count": len(drop_classic15),
            "in_115_signs": drop_classic15,
            "not_in_115_signs": sorted(s for s in PROMPT_CLASSIC_RAW if s not in all_set),
            "extended_classic24_extra_signs": sorted(set(drop_classic24) - set(drop_classic15)),
            "extended_classic24_signs": drop_classic24,
        },
        "subsets": subset_meta,
        "primary_8_lexicons": {"standard": {}, "vowel_len_preserved": {}},
        "daughter_6_lexicons": {"standard": {}, "vowel_len_preserved": {}},
    }

    # 1. Run ALL 8 primary+raw lexicons in BOTH Standard and Vowel-Length-Preserved modes
    for vl_flag, vl_tag in [(False, "standard"), (True, "vowel_len_preserved")]:
        log(f"=== Primary 8 Lexicons ({vl_tag}, N={args.nshuf}) ===")
        for fam_label, dict_name, is_de, single_hw in g1.LEX_SPECS:
            t_f = time.time()
            L = k4b.load_single_hw_lex(fam_label, dict_name, is_de=is_de, single_hw=single_hw, keep_vowel_len=vl_flag)
            res_f = eval_all_subsets_on_lexicon(
                L, is_de, dict_name, label_regimes, regime_order,
                subset_masks, wave_masks, rec_by_sign,
                n_shuf=args.nshuf, seed=20261130 + 115,
                compute_loo=(fam_label in ("Dravidian", "Dravidian_RawPDrav")),
            )
            results["primary_8_lexicons"][vl_tag][fam_label] = res_f
            log(f"  [{vl_tag:19s}] {fam_label:20s} (E={L.E:4d}) done in {time.time() - t_f:5.1f}s")

    # 2. Run ALL 6 wider/daughter lexicons in BOTH Standard and Vowel-Length-Preserved modes
    for vl_flag, vl_tag in [(False, "standard"), (True, "vowel_len_preserved")]:
        log(f"=== Daughter 6 Lexicons ({vl_tag}, N={args.nshuf}) ===")
        for fam_label, dict_name, is_de, single_hw in g1.DAUGHTER_EXTRA_SPECS:
            t_f = time.time()
            L = k4b.load_single_hw_lex(fam_label, dict_name, is_de=is_de, single_hw=single_hw, keep_vowel_len=vl_flag)
            res_f = eval_all_subsets_on_lexicon(
                L, is_de, dict_name, label_regimes, regime_order,
                subset_masks, wave_masks, rec_by_sign,
                n_shuf=args.nshuf, seed=20261130 + 215,
                compute_loo=False,
            )
            results["daughter_6_lexicons"][vl_tag][fam_label] = res_f
            log(f"  [{vl_tag:19s}] {fam_label:24s} (E={L.E:5d}) done in {time.time() - t_f:5.1f}s")

    # Print live headline digest
    rivals = [f for f in g1.PRIMARY_7_FAMILIES if f != "Dravidian"]
    for reg in ("BlindSVG", "Original", "BlindSVG_1Word"):
        log(f"================ HEADLINE DIGEST: {reg} ================")
        for sname, _, _ in subset_defs:
            std = results["primary_8_lexicons"]["standard"]
            vl = results["primary_8_lexicons"]["vowel_len_preserved"]
            d_st = std["Dravidian"][reg]["subsets"][sname]["phon_stem"]
            d_ex = std["Dravidian"][reg]["subsets"][sname]["phon_exact"]
            v_st = vl["Dravidian"][reg]["subsets"][sname]["phon_stem"]
            v_ex = vl["Dravidian"][reg]["subsets"][sname]["phon_exact"]
            br_st = max((std[f][reg]["subsets"][sname]["phon_stem"]["z"], f) for f in rivals)
            br_ex = max((std[f][reg]["subsets"][sname]["phon_exact"]["z"], f) for f in rivals)
            log(
                f"  {sname:24s} (K={d_st['K']:3d}) | "
                f"St:{d_st['obs']:2d}/{d_st['null_mean']:5.2f} Z={d_st['z']:+5.2f} P={g1.format_p(d_st['p'])} [Riv:{br_st[1][:4]} {br_st[0]:+5.2f}] | "
                f"Ex:{d_ex['obs']:2d}/{d_ex['null_mean']:5.2f} Z={d_ex['z']:+5.2f} P={g1.format_p(d_ex['p'])} [Riv:{br_ex[1][:4]} {br_ex[0]:+5.2f}] | "
                f"StVL:Z={v_st['z']:+5.2f} ExVL:Z={v_ex['z']:+5.2f}"
            )

    for reg in ("BlindSVG", "Original"):
        log(f"--- LOO & Adversarial Top-K Drop Check ({reg}, Dravidian) ---")
        for vl_tag, m_lbl in [("standard", "Std"), ("vowel_len_preserved", "VL")]:
            for mode in ("phon_stem", "phon_exact"):
                loo = results["primary_8_lexicons"][vl_tag]["Dravidian"][reg]["loo"][mode]
                d3 = loo["adversarial_top_k_drops"]["drop_top_3_influence"]
                d5 = loo["adversarial_top_k_drops"]["drop_top_5_influence"]
                d10 = loo["adversarial_top_k_drops"]["drop_top_10_influence"]
                log(
                    f"  {reg:8s} {m_lbl:3s} {mode:10s}: Full Z={loo['full_z']:+5.2f} | "
                    f"LOO minZ={loo['min_loo_z']:+5.2f} (sign {loo['min_loo_z_sign']}, maxP={g1.format_p(loo['max_loo_p'])}, maxDeltaZ={loo['max_single_sign_delta_z']:+.2f}) | "
                    f"DropTop3 Z={d3['z']:+5.2f} (P={g1.format_p(d3['p'])}) | "
                    f"DropTop5 Z={d5['z']:+5.2f} (P={g1.format_p(d5['p'])}) | "
                    f"DropTop10 Z={d10['z']:+5.2f} (P={g1.format_p(d10['p'])})"
                )

    out_json = OUT_DIR / "knife2_results.json"
    out_json.write_text(json.dumps(results, indent=2), encoding="utf-8")
    log(f"Wrote {out_json.relative_to(ROOT_PATH)}")


if __name__ == "__main__":
    main()
