#!/usr/bin/env python3
"""
gap1_blind_showdown.py — Gap 1 Coder-Independent Blind Iconography & Unsupervised-Slot 7-Language Showdown
===========================================================================================================
Strictly rerunnable, zero-hardcoding adversarial audit reusing the EXACT 7-language + 14-lexicon
5,000-shuffle Single-Headword cluster-preserving phonetic showdown engine from
`reproduce_all_keys.py` / `key2a_rebus_lock.py` / `key4b_bootstrap_wave2.py`, accelerated via a
bit-for-bit verified `uint64` bitset formulation (verified identically equal to
`key2a_rebus_lock.eval_edges_vectorized` on every regime & lexicon at runtime).

Tests across all 115 strictly pairwise-disjoint signs (W1=12, W2=24, W3=8, W4=19, W5=27, W6=25)
in BOTH Standard Consonant-Place Phonemic (`PhonEx`, `PhonSt`) AND Strict Vowel-Length-Preserved
(`PhonEx_VL`, `PhonSt_VL`), across all 7 Primary Language Families (+ Dravidian_RawPDrav + 6 wider
daughter lexicons):

  - Baseline (`Original_115`): Exact reproduction of `reproduce_all_keys.py` pooled 115-sign showdown.
  - Regime A (`RegimeA_Wells_115`, `RegimeA_Wells_1A_115`): Algorithmic verbatim concrete-noun
    extraction from `work_data/sign_shapes.csv` (+3 verbatim Mayig-M77 recoveries in 1A) + existing
    functional slots (zero Dravidian tuning).
  - Regime B (`RegimeB_M77_Blind3Rater_115`, `RegimeB_M77_Combined_115`, `RegimeB_M77_Sec11_5_Only_115`):
    External Mahadevan 1977 iconography from `work_data/gap1/external_iconography_115.csv` (Agent 1A):
    separately testing the pre-existing 2026-11-17 3-rater blind visual consensus on raw M77 drawings
    (`pictures_blind.csv`, created before Keys #2A-#8A), M77 combined (+ §11.5), and §11.5 alone.
  - Regime C1 (`RegimeC1_BlindSVG_115`): Purely blinded raw-SVG visual labels (`blind_svg_labels_115.json`,
    assigned from anonymized vector sheets G001-G115 BEFORE unblinding) + existing functional slots.
  - Regime C2 (`RegimeC2_DoubleBlind_Tight_115`, `RegimeC2_DoubleBlind_Broad_115`): DOUBLE-BLIND
    (Blinded raw-SVG visual labels + purely unsupervised 8-archetype distributional functional slots
    derived algorithmically from the 5,466 raw inscriptions in `events_lipi.json` + `events_new.json`).
  - Regime C3 (`RegimeC3_OrigPic_UnsupTight_115`): Original visual labels + unsupervised tight slots.
  - Regime C4 (`RegimeC4_M77Blind_UnsupTight_115`): DOUBLE-EXTERNAL DOUBLE-BLIND (2026-11-17 3-rater
    blind M77 consensus + purely unsupervised tight 8-archetype corpus distributional slots!).
  - Lexical-Synonym & Provenance Ablations:
      * `Ablation_1Word_Original`, `Ablation_1Word_BlindSVG`, `Ablation_1Word_M77Blind`, `Ablation_1Word_Wells`
      * `Ablation_Provenance_Verified63`: Original restricted ONLY to the 63 signs externally verified
        by Wells verbatim or M77 3-rater blind consensus (all 45 departures + 7 W6 photo signs stripped!).
      * `Ablation_Departures45_BlindSVG` & `Ablation_Departures45_M77Blind`: ONLY the 45 pipeline-departure
        signs flagged by Agent 1A, re-scored with Blind SVG / M77 3-rater blind nouns!
      * `Ablation_Hybrid_Verified63_BlindSVG52`: Full 115 signs keeping verified 63 + replacing ALL 52
        unverified signs (45 departures + 7 W6 photo-coded) strictly with Blind SVG labels!

Strict zero-overlap invariant: For every sign in every non-baseline regime, any word in Domain-A
sharing an exact word or 4-char prefix stem with Domain-B is programmatically stripped before scoring.

Outputs:
  - work_data/gap1/gap1_blind_showdown_results.json
  - work_data/gap1/gap1_sign_table.csv
  - work_data/gap1/gap1_summary.md
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import math
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

ROOT_PATH = Path(__file__).resolve().parent.parent
ROOT = str(ROOT_PATH)
sys.path.insert(0, os.path.join(ROOT, "work_scripts"))

OUT_DIR = ROOT_PATH / "work_data" / "gap1"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PRIMARY_7_FAMILIES = [
    "Dravidian",
    "Indo-Aryan",
    "Munda",
    "Sumerian",
    "Elamite",
    "Akkadian",
    "Burushaski",
]

LEX_SPECS = [
    ("Dravidian", "pdrav_2branch_fixed", False, True),
    ("Indo-Aryan", "oia_cognates", False, True),
    ("Munda", "pmunda_cognates", False, True),
    ("Sumerian", "sumerian_roots", False, True),
    ("Elamite", "elamite_roots", True, True),
    ("Akkadian", "akkadian_roots", False, True),
    ("Burushaski", "burushaski_all", False, True),
    ("Dravidian_RawPDrav", "pdrav_2branch", False, True),
]

DAUGHTER_EXTRA_SPECS = [
    ("Dravidian_2Lang", "pdrav_2lang_fixed", False, True),
    ("Dravidian_Tamil_DEDR", "dedr_tamil", False, True),
    ("Indo-Aryan_Turner", "oia_turner", False, True),
    ("Munda_Santali_Campbell", "santali_campbell", False, True),
    ("Sumerian_Halloran", "sumerian_halloran", False, True),
    ("Elamite_HinzKoch", "elamite_hinzkoch", True, True),
]

T0 = time.time()


def log(msg: str) -> None:
    print(f"[gap1 {time.time() - T0:6.1f}s] {msg}", flush=True)


# ==============================================================================
# STATISTICAL HELPERS (EXACT MATCH TO reproduce_all_keys.py)
# ==============================================================================
def chi2_sf_even_df(x: float, df: int) -> float:
    assert df % 2 == 0 and df >= 2
    k = df // 2
    if x <= 0.0:
        return 1.0
    half = x / 2.0
    term = 1.0
    s = 1.0
    for j in range(1, k):
        term *= half / j
        s += term
    return min(1.0, max(0.0, math.exp(-half) * s))


def fisher_combine(pvals: list[float]) -> tuple[float, int, float]:
    k = len(pvals)
    stat = -2.0 * sum(math.log(max(float(p), 1e-300)) for p in pvals)
    p_comb = chi2_sf_even_df(stat, 2 * k)
    return stat, 2 * k, p_comb


def norm_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def stouffer_from_z(zvals: list[float]) -> tuple[float, float]:
    z_comb = sum(float(z) for z in zvals) / math.sqrt(len(zvals))
    return z_comb, norm_sf(z_comb)


# ==============================================================================
# NEUTRAL ENGLISH -> GERMAN CONCRETE NOUN & SLOT TRANSLATION DICTIONARY
# (100% Elamite parity across all external/blind nouns)
# ==============================================================================
EN_TO_DE: dict[str, list[str]] = {
    "acorn": ["eichel"],
    "allotment": ["anteil", "los"],
    "allowance": ["ration", "lohn"],
    "altar": ["altar"],
    "angle": ["winkel", "ecke"],
    "animal": ["tier"],
    "antelope": ["antilope", "hirsch"],
    "arch": ["bogen", "tor"],
    "arc": ["bogen", "sichel"],
    "arm": ["arm"],
    "arrow": ["pfeil"],
    "axe": ["axt", "beil"],
    "bag": ["beutel", "sack"],
    "bale": ["ballen", "bundel"],
    "band": ["band"],
    "banner": ["banner", "fahne"],
    "bar": ["balken", "stange", "riegel"],
    "barley": ["gerste", "korn"],
    "basket": ["korb"],
    "bead": ["perle"],
    "beam": ["balken", "strahl"],
    "bearer": ["trager"],
    "bed": ["bett", "lager"],
    "beetle": ["kafer"],
    "bell": ["glocke"],
    "bench": ["bank"],
    "bend": ["biegen", "krumm"],
    "bifurcate": ["gabel", "spalten"],
    "bird": ["vogel"],
    "blade": ["klinge", "blatt"],
    "block": ["block", "klotz"],
    "boat": ["boot", "schiff"],
    "body": ["korper", "leib"],
    "bolt": ["bolzen", "blitz"],
    "bow": ["bogen"],
    "bowl": ["schale", "becher"],
    "bowtie": ["schleife", "bogen"],
    "box": ["kasten", "kiste"],
    "branch": ["ast", "zweig"],
    "breast": ["brust"],
    "brick": ["ziegel"],
    "bridge": ["brucke"],
    "bright": ["hell", "glanz"],
    "bronze": ["bronze", "kupfer"],
    "broom": ["besen"],
    "brush": ["burste", "besen"],
    "bucket": ["eimer"],
    "bud": ["knospe"],
    "bulb": ["zwiebel", "knolle"],
    "bull": ["stier", "rind"],
    "bundle": ["bundel", "pack"],
    "burden": ["last", "burde"],
    "bush": ["busch", "strauch"],
    "butterfly": ["schmetterling"],
    "cage": ["kafig", "gitter"],
    "canopy": ["dach", "schirm"],
    "capacity": ["mass", "menge"],
    "caret": ["winkel", "dach"],
    "cargo": ["fracht", "ladung"],
    "carrier": ["trager"],
    "carry": ["tragen", "last"],
    "cart": ["wagen", "karren"],
    "caterpillar": ["raupe"],
    "cell": ["zelle", "kammer"],
    "chair": ["stuhl", "sitz"],
    "chariot": ["wagen"],
    "cheek": ["wange"],
    "chest": ["truhe", "kasten"],
    "chief": ["furst", "herr", "haupt"],
    "circle": ["kreis", "ring"],
    "city": ["stadt"],
    "clan": ["geschlecht", "familie"],
    "clasp": ["spange", "klammer"],
    "claw": ["klaue", "kralle"],
    "cloth": ["tuch", "gewebe"],
    "club": ["keule", "stock"],
    "column": ["saule", "pfeiler"],
    "comb": ["kamm"],
    "compass": ["zirkel"],
    "cone": ["kegel"],
    "container": ["gefass", "behalter"],
    "copper": ["kupfer", "erz"],
    "cord": ["schnur", "seil"],
    "corner": ["ecke", "winkel"],
    "cot": ["bett", "bank"],
    "court": ["hof"],
    "courtyard": ["hof"],
    "cow": ["kuh", "rind"],
    "crab": ["krebs"],
    "crane": ["kranich"],
    "crate": ["kiste", "kasten"],
    "creature": ["tier", "wesen"],
    "crescent": ["sichel", "mond"],
    "crook": ["haken", "krumm"],
    "cross": ["kreuz"],
    "crossbar": ["querbalken", "riegel"],
    "crossroad": ["kreuzung"],
    "crouch": ["hocken"],
    "crown": ["krone"],
    "cup": ["becher", "schale"],
    "curve": ["krumm", "bogen"],
    "cut": ["schneiden", "spalten"],
    "dagger": ["dolch"],
    "dancer": ["tanzer"],
    "dart": ["pfeil", "wurfspiess"],
    "deer": ["hirsch"],
    "deity": ["gott"],
    "diamond": ["raute"],
    "dish": ["schale", "teller"],
    "divide": ["teilen", "spalten"],
    "dog": ["hund"],
    "door": ["tur", "tor"],
    "dot": ["punkt"],
    "drop": ["tropfen"],
    "drum": ["trommel"],
    "duck": ["ente"],
    "dwelling": ["wohnung", "haus"],
    "ear": ["ohr", "ahre"],
    "elbow": ["ellbogen"],
    "enclosure": ["gehege", "hof"],
    "estate": ["gut", "feld"],
    "eye": ["auge"],
    "family": ["familie", "haus"],
    "fan": ["facher"],
    "feather": ["feder"],
    "fence": ["zaun", "hecke"],
    "fern": ["farn"],
    "field": ["feld", "acker"],
    "fig": ["feige"],
    "figure": ["figur", "gestalt"],
    "fin": ["flosse"],
    "finger": ["finger"],
    "fire": ["feuer"],
    "first": ["erste", "haupt"],
    "fish": ["fisch"],
    "flag": ["fahne", "banner"],
    "flame": ["flamme"],
    "flower": ["blume", "blute"],
    "foot": ["fuss"],
    "fork": ["gabel"],
    "fort": ["burg", "festung"],
    "fowl": ["huhn", "vogel"],
    "fraction": ["bruch", "anteil"],
    "frame": ["rahmen", "gestell"],
    "fringe": ["franse"],
    "frog": ["frosch"],
    "fruit": ["frucht"],
    "gable": ["giebel", "dach"],
    "garland": ["kranz"],
    "garlic": ["knoblauch"],
    "gate": ["tor", "pforte"],
    "gift": ["gabe", "opfer"],
    "glow": ["glanz", "leucht"],
    "goat": ["ziege", "bock"],
    "god": ["gott"],
    "goose": ["gans"],
    "governor": ["herr", "furst"],
    "grain": ["korn", "getreide"],
    "granary": ["speicher"],
    "grant": ["gabe", "lehen"],
    "great": ["gross", "hoch"],
    "grid": ["gitter", "netz"],
    "guard": ["wache", "huter", "schutz"],
    "hair": ["haar"],
    "hand": ["hand"],
    "handle": ["griff", "henkel"],
    "harpoon": ["harpune"],
    "harrow": ["egge", "rechen"],
    "hat": ["hut", "kappe"],
    "hatch": ["strich", "streifen"],
    "head": ["kopf", "haupt"],
    "headphone": ["bogen"],
    "heart": ["herz"],
    "hedge": ["hecke", "zaun"],
    "hero": ["held", "herr"],
    "hide": ["haut", "fell"],
    "hill": ["hugel", "berg"],
    "hoe": ["hacke"],
    "hollow": ["hohl"],
    "hook": ["haken"],
    "horn": ["horn"],
    "hourglass": ["sanduhr"],
    "house": ["haus", "wohnung"],
    "human": ["mensch"],
    "hut": ["hutte", "haus"],
    "insect": ["insekt", "kafer"],
    "iron": ["eisen"],
    "jar": ["krug", "topf"],
    "join": ["verbinden", "fugen"],
    "jug": ["krug", "kanne"],
    "junior": ["jung", "klein"],
    "king": ["konig", "herr"],
    "kite": ["drachen"],
    "knee": ["knie"],
    "knife": ["messer"],
    "knot": ["knoten", "band"],
    "ladder": ["leiter", "treppe"],
    "lamp": ["lampe"],
    "lance": ["lanze", "speer"],
    "land": ["land", "feld"],
    "lattice": ["gitter", "netz"],
    "leaf": ["blatt"],
    "leg": ["bein"],
    "lens": ["linse"],
    "light": ["licht", "hell"],
    "limb": ["glied", "ast"],
    "line": ["linie", "strich"],
    "lineage": ["geschlecht", "familie"],
    "lintel": ["balken", "sturz"],
    "load": ["last", "ladung"],
    "loom": ["webstuhl"],
    "loop": ["schleife", "ring"],
    "lord": ["herr", "furst"],
    "lotus": ["lotos", "blume"],
    "lozenge": ["raute"],
    "man": ["mann", "mensch"],
    "mark": ["zeichen", "mal"],
    "mast": ["mast", "stange"],
    "master": ["herr", "meister"],
    "measure": ["mass", "messen"],
    "merchant": ["kaufmann", "handler"],
    "metal": ["metall", "erz"],
    "milk": ["milch"],
    "moon": ["mond"],
    "mortar": ["morser"],
    "mountain": ["berg"],
    "mouth": ["mund", "offnung"],
    "neck": ["hals"],
    "needle": ["nadel"],
    "nest": ["nest"],
    "net": ["netz"],
    "noble": ["edel", "herr"],
    "offering": ["opfer", "gabe"],
    "officer": ["beamter", "aufseher"],
    "oil": ["ol", "fett"],
    "old": ["alt"],
    "oval": ["oval", "ei"],
    "pack": ["pack", "bundel"],
    "pair": ["paar"],
    "palm": ["palme", "hand"],
    "paw": ["pfote", "tatze"],
    "peak": ["gipfel", "spitze"],
    "person": ["mensch", "mann", "person"],
    "pestle": ["stossel"],
    "phallus": ["glied"],
    "pillar": ["pfeiler", "saule"],
    "pincer": ["zange"],
    "pipal": ["feige", "baum"],
    "pitcher": ["krug", "kanne"],
    "pitchfork": ["gabel", "heugabel"],
    "place": ["ort", "platz"],
    "plant": ["pflanze", "kraut"],
    "plot": ["grundstuck", "feld"],
    "plough": ["pflug"],
    "plow": ["pflug"],
    "pod": ["schote"],
    "point": ["spitze"],
    "pole": ["stange", "pfahl"],
    "porter": ["trager"],
    "portion": ["anteil", "teil"],
    "post": ["pfahl", "pfosten"],
    "pot": ["topf", "krug"],
    "precinct": ["bezirk", "hof"],
    "prince": ["furst", "prinz"],
    "prism": ["prisma", "strahl"],
    "prong": ["zinke", "gabel"],
    "property": ["besitz", "gut"],
    "pure": ["rein", "hell"],
    "quadruped": ["tier", "vierfusser"],
    "quarter": ["viertel"],
    "rack": ["gestell", "rahmen"],
    "raise": ["heben"],
    "rake": ["rechen", "harke"],
    "rank": ["rang", "stand"],
    "ration": ["ration", "lohn"],
    "ray": ["strahl"],
    "rectangle": ["rechteck", "kasten"],
    "reed": ["schilf", "rohr"],
    "rhomboid": ["raute"],
    "rib": ["rippe"],
    "ring": ["ring", "kreis"],
    "road": ["weg", "strasse"],
    "rod": ["stab", "rute"],
    "roof": ["dach"],
    "room": ["raum", "kammer"],
    "root": ["wurzel"],
    "rope": ["seil", "strick"],
    "rule": ["herrschen", "regel"],
    "ruler": ["herrscher", "furst"],
    "rung": ["sprosse"],
    "sack": ["sack"],
    "sacred": ["heilig"],
    "sail": ["segel"],
    "saw": ["sage"],
    "scale": ["waage", "schuppe"],
    "scissors": ["schere"],
    "scorpion": ["skorpion"],
    "seat": ["sitz", "stuhl"],
    "seed": ["samen", "korn"],
    "semicircle": ["halbkreis", "bogen"],
    "servant": ["diener", "knecht"],
    "shaft": ["schaft", "stiel"],
    "share": ["anteil", "teil"],
    "shell": ["muschel", "schale"],
    "shield": ["schild"],
    "shine": ["glanz", "leucht", "schein"],
    "ship": ["schiff", "boot"],
    "shoot": ["spross", "schiessen"],
    "shoulder": ["schulter"],
    "sickle": ["sichel"],
    "sign": ["zeichen"],
    "sit": ["sitzen"],
    "skirt": ["rock"],
    "slant": ["schief", "schrag"],
    "slash": ["schnitt", "hieb"],
    "sling": ["schleuder"],
    "slope": ["hang", "schief"],
    "small": ["klein", "jung"],
    "snail": ["schnecke"],
    "snake": ["schlange"],
    "son": ["sohn", "kind"],
    "spade": ["spaten", "schaufel"],
    "spear": ["speer", "lanze"],
    "spider": ["spinne"],
    "spindle": ["spindel"],
    "spiral": ["spirale"],
    "split": ["spalten", "teilen"],
    "spoke": ["speiche"],
    "sprout": ["spross", "trieb"],
    "square": ["quadrat", "viereck"],
    "staff": ["stab", "stock"],
    "stair": ["treppe", "stufe"],
    "stalk": ["halm", "stengel"],
    "stand": ["stehen", "gestell"],
    "star": ["stern"],
    "stem": ["stengel", "stamm"],
    "step": ["stufe", "schritt"],
    "stick": ["stock", "stab"],
    "stool": ["hocker", "schemel"],
    "store": ["speicher", "vorrat"],
    "strap": ["riemen"],
    "stride": ["schritt"],
    "stripe": ["streifen"],
    "strong": ["stark", "kraft"],
    "sun": ["sonne"],
    "table": ["tisch", "tafel"],
    "tablet": ["tafel"],
    "tail": ["schwanz"],
    "tassel": ["quaste"],
    "tax": ["steuer", "abgabe", "tribut"],
    "temple": ["tempel"],
    "tent": ["zelt"],
    "thigh": ["schenkel"],
    "thorn": ["dorn", "stachel"],
    "thread": ["faden", "garn"],
    "threshing": ["dreschen", "tenne"],
    "tile": ["kachel", "ziegel"],
    "tine": ["zinke"],
    "title": ["titel", "name"],
    "tongs": ["zange"],
    "tool": ["werkzeug", "gerat"],
    "tooth": ["zahn"],
    "tortoise": ["schildkrote"],
    "tower": ["turm"],
    "trap": ["falle"],
    "trapezoid": ["trapez", "viereck"],
    "treasury": ["schatz", "speicher"],
    "tree": ["baum"],
    "triangle": ["dreieck"],
    "tribute": ["tribut", "abgabe"],
    "trident": ["dreizack"],
    "twig": ["zweig", "ast"],
    "umbrella": ["schirm"],
    "urn": ["urne", "krug"],
    "vessel": ["gefass", "topf"],
    "waist": ["taille", "mitte"],
    "wall": ["mauer", "wand"],
    "warrior": ["krieger", "held"],
    "water": ["wasser"],
    "weapon": ["waffe"],
    "weave": ["weben", "tuch"],
    "weight": ["gewicht", "last"],
    "wheat": ["weizen", "korn"],
    "wheel": ["rad"],
    "whisker": ["bart", "borste"],
    "window": ["fenster"],
    "wing": ["flugel"],
    "woman": ["frau", "weib"],
    "wood": ["holz", "baum"],
    "worker": ["arbeiter", "diener"],
    "worm": ["wurm"],
    "yoke": ["joch", "trage"],
    "young": ["jung", "klein"],
    "zigzag": ["zickzack"],
}


def en_list_to_de(words_en: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for w in words_en:
        wl = w.lower().strip()
        for gw in EN_TO_DE.get(wl, []):
            if gw not in seen:
                seen.add(gw)
                out.append(gw)
    return out


# ==============================================================================
# STRICT ZERO-OVERLAP ENFORCER (ZERO SHARED WORDS OR 4-CHAR STEMS)
# ==============================================================================
def _stem4(w: str) -> str:
    w = re.sub(r"[^a-z]", "", w.lower())
    return w[:4] if len(w) >= 4 else w


def enforce_zero_overlap(words_a: list[str], words_b: list[str]) -> tuple[list[str], list[str]]:
    b_exact = {w.lower().strip() for w in words_b if w.strip()}
    b_stems = {_stem4(w) for w in b_exact if len(_stem4(w)) >= 4}
    clean_a: list[str] = []
    for w in words_a:
        wl = w.lower().strip()
        if not wl or wl in b_exact:
            continue
        st = _stem4(wl)
        if len(st) >= 4 and st in b_stems:
            continue
        if wl not in clean_a:
            clean_a.append(wl)
    clean_b: list[str] = []
    for w in words_b:
        wl = w.lower().strip()
        if wl and wl not in clean_b:
            clean_b.append(wl)
    return clean_a, clean_b


def regex_to_wordlist(rx_str: str) -> list[str]:
    m = re.search(r"\(([^)]+)\)", rx_str)
    if not m:
        return [t.lower() for t in re.findall(r"[a-zA-Z]+", rx_str) if len(t) >= 2]
    parts = [p.strip().lower() for p in m.group(1).split("|") if p.strip()]
    return [re.sub(r"[^a-z]", "", p) for p in parts if re.sub(r"[^a-z]", "", p)]


# ==============================================================================
# REGIME A: ALGORITHMIC CONCRETE NOUN EXTRACTOR FROM VERBATIM sign_shapes.csv
# ==============================================================================
WELLS_STOP = {
    "a", "an", "the", "with", "of", "on", "in", "at", "to", "from", "by", "or", "and", "for",
    "into", "out", "off", "over", "under", "through", "across", "around", "between", "against",
    "near", "next", "above", "below", "inside", "outside", "behind", "toward", "towards", "away",
    "each", "both", "all", "no", "not", "other", "same", "very", "more", "most", "some", "several",
    "multiple", "single", "double", "triple", "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "first", "second", "third", "half", "full", "entire", "part", "bit",
    "small", "smallish", "large", "larger", "tall", "taller", "short", "long", "wide", "narrow",
    "thin", "thick", "round", "rounded", "slight", "slightly", "prominent", "central",
    "simple", "classic", "unknown", "asymmetric", "symmetric", "symetrically", "singly", "even",
    "vertical", "vertically", "horizontal", "horizontally", "diagonal", "angled", "slanted",
    "slanting", "curved", "curving", "pointed", "pointing", "straight", "upright", "upward",
    "downward", "leftward", "rightward", "inward", "outward", "backward", "forward", "upside",
    "down", "up", "left", "right", "top", "bottom", "middle", "center", "centre", "side", "sides",
    "end", "ends", "edge", "corner", "corners", "vertex", "point", "points", "tip", "tips",
    "area", "midsection", "midsections", "midpoint", "height", "length", "underside", "upper",
    "lower", "low", "high", "inner", "outer", "open", "closed", "broken", "missing", "removed",
    "connected", "connecting", "connection", "linked", "attached", "inserted", "inscribed",
    "surrounding", "enclosing", "touching", "overlapping", "stacked", "nested", "facing",
    "standing", "sitting", "coming", "going", "dropping", "hanging", "swooping", "formed",
    "drawn", "made", "oriented", "bracketed", "caged", "capped", "decorated", "striped",
    "hatched", "bifurcated", "serifed", "rotated", "possibly", "perhaps", "almost", "only",
    "just", "also", "like", "but", "as", "is", "are", "be", "may", "has", "have", "where",
    "that", "which", "who", "its", "their", "see", "similarity", "continuation", "formation",
    "decoration", "decorations", "symbol", "symbols", "motif", "shape", "shaped", "pattern",
    "outline", "sketch", "character", "letter", "capital", "greek", "gamma", "lambda", "japanese",
    "parenthesis", "parentheses", "paren", "caret", "greater", "less", "than", "serif",
    "perpendicular", "perpendiculars", "isoceles", "isocolese", "isocoles", "isosceles",
    "triangular", "parallels", "opposite", "throughout", "partially", "fully", "forming",
    "abutting", "squashed", "extra", "either", "meet", "carrying", "degrees", "degree",
    "prismed", "headed", "pronged", "lightly",
    "u", "x", "h", "m", "t", "y", "a", "i", "e", "p303", "p260", "p205", "ri", "ie", "vs",
    "stroke", "strokes", "line", "lines", "bar", "bars", "hatch", "hatches", "hatching",
    "stripe", "stripes", "striping", "gap", "space", "dot", "dots",
}

WELLS_LEMMA = {
    "persons": "person", "people": "person",
    "burdens": "burden", "handles": "handle", "heads": "head",
    "branches": "branch", "branching": "branch", "spokes": "spoke",
    "leaves": "leaf", "diamonds": "diamond", "breasts": "breast",
    "arms": "arm", "fins": "fin", "legs": "leg", "wings": "wing",
    "tines": "tine", "pitchforks": "pitchfork", "pitckfork": "pitchfork",
    "boxes": "box", "teeth": "tooth", "birds": "bird", "stems": "stem",
    "rays": "ray", "triangles": "triangle", "triange": "triangle",
    "rectangles": "rectangle", "squares": "square", "circles": "circle",
    "cirles": "circle", "semicircle": "circle", "cells": "cell",
    "hats": "hat", "trees": "tree", "flowering": "flower", "flowers": "flower",
    "feet": "foot", "knees": "knee", "ears": "ear", "eyes": "eye",
    "horns": "horn", "tails": "tail", "whiskers": "whisker", "cheeks": "cheek",
    "angles": "angle", "bodies": "body", "headphones": "headphone",
    "bowtie": "bow", "crossbar": "bar", "raised": "raise",
}


def extract_wells_nouns(desc: str) -> list[str]:
    if not desc or desc.strip() == "?":
        return []
    d = re.sub(r"\(see[^)]*\)", " ", desc, flags=re.I)
    d = re.sub(r"\b(?:no|without)\s+[a-zA-Z]+\b", " ", d, flags=re.I)
    toks = re.findall(r"[a-zA-Z]+", d.lower())
    out: list[str] = []
    seen: set[str] = set()
    for t in toks:
        t0 = WELLS_LEMMA.get(t, t)
        if t0 in WELLS_STOP or len(t0) <= 2:
            continue
        if t0 not in seen:
            seen.add(t0)
            out.append(t0)
    return out


# ==============================================================================
# REGIME B PARSERS FOR AGENT 1A's external_iconography_115.csv
# ==============================================================================
M77_SEC11_5_MAP: dict[str, list[str]] = {
    "I": ["human", "man", "body"],
    "II": ["animal", "fish", "bird"],
    "III": ["stroke", "mark"],
    "IV": ["line"],
    "V": ["triangle"],
    "VI": ["rectangle", "rhomboid"],
    "VII": ["curve", "bow"],
    "VIII": ["cup", "jar"],
    "IX": ["oval", "circle"],
}


def parse_m77_components(m77_desc: str) -> tuple[list[str], list[str]]:
    """Return (m77_blind_3rater_nouns, m77_sec11_5_nouns) parsed cleanly from mahadevan_1977_desc."""
    blind_3rater: list[str] = []
    m_b = re.search(r"M77_blind_3rater\([^)]*\):\s*([^|\[]+)", m77_desc)
    if m_b:
        txt = m_b.group(1).strip()
        if txt and txt.upper() != "NONE":
            for w in re.split(r"[;,|]+", txt):
                wl = w.strip().lower()
                if wl and wl not in blind_3rater:
                    blind_3rater.append(wl)

    sec_nouns: list[str] = []
    m_s = re.search(r"M77\s*§11\.5\s+([IVX]+)\s*:", m77_desc)
    if m_s:
        sec_nouns = list(M77_SEC11_5_MAP.get(m_s.group(1), []))
    return blind_3rater, sec_nouns


# ==============================================================================
# REGIME C2: PURELY UNSUPERVISED DISTRIBUTIONAL FUNCTIONAL SLOTS (5,466 TEXTS)
# ==============================================================================
STROKE_NUMS = {f"{i:03d}" for i in list(range(1, 21)) + list(range(31, 36))}

# Broad (9-word) and Tight (4-word) fixed, language-agnostic Bronze-Age slot archetypes
UNSUP_SLOT_TEMPLATES_BROAD: dict[str, tuple[list[str], list[str]]] = {
    "CLOSER_OFFICE_HOUSE": (
        ["chief", "lord", "ruler", "house", "family", "servant", "guard", "officer", "master"],
        ["furst", "herr", "herrscher", "haus", "familie", "diener", "wache", "beamter", "meister"],
    ),
    "OPENER_HEADER_SHARE": (
        ["share", "portion", "quarter", "tax", "tribute", "field", "land", "place", "offering"],
        ["anteil", "teil", "viertel", "steuer", "tribut", "feld", "land", "ort", "opfer"],
    ),
    "PENULT_TITLE_MODIFIER": (
        ["chief", "head", "young", "small", "first", "great", "old", "servant", "son", "rank"],
        ["furst", "haupt", "jung", "klein", "erste", "gross", "alt", "diener", "sohn", "rang"],
    ),
    "COPPER_TABLET_METAL_VOTIVE": (
        ["copper", "metal", "bronze", "star", "bright", "offering", "god", "lord", "field"],
        ["kupfer", "metall", "bronze", "stern", "hell", "opfer", "gott", "herr", "feld"],
    ),
    "TAG_CARGO_STORE": (
        ["bundle", "bale", "cargo", "store", "ship", "merchant", "pack", "guard", "house"],
        ["bundel", "ballen", "fracht", "speicher", "schiff", "kaufmann", "pack", "wache", "haus"],
    ),
    "POT_VESSEL_COMMODITY": (
        ["grain", "barley", "oil", "water", "measure", "ration", "store", "house", "offering"],
        ["korn", "gerste", "ol", "wasser", "mass", "ration", "speicher", "haus", "opfer"],
    ),
    "NUMERAL_RATION_MEASURE": (
        ["measure", "grain", "barley", "ration", "weight", "bundle", "load", "share", "cloth"],
        ["mass", "korn", "gerste", "ration", "gewicht", "bundel", "last", "anteil", "tuch"],
    ),
    "INTERIOR_NAME_COMPOUND": (
        ["star", "bright", "shine", "lord", "great", "strong", "cloth", "weave", "grain"],
        ["stern", "hell", "glanz", "herr", "gross", "stark", "tuch", "weben", "korn"],
    ),
}

UNSUP_SLOT_TEMPLATES_TIGHT: dict[str, tuple[list[str], list[str]]] = {
    "CLOSER_OFFICE_HOUSE": (
        ["chief", "lord", "house", "servant"],
        ["furst", "herr", "haus", "diener"],
    ),
    "OPENER_HEADER_SHARE": (
        ["share", "quarter", "tax", "field"],
        ["anteil", "viertel", "steuer", "feld"],
    ),
    "PENULT_TITLE_MODIFIER": (
        ["head", "young", "small", "first"],
        ["haupt", "jung", "klein", "erste"],
    ),
    "COPPER_TABLET_METAL_VOTIVE": (
        ["copper", "metal", "star", "offering"],
        ["kupfer", "metall", "stern", "opfer"],
    ),
    "TAG_CARGO_STORE": (
        ["bundle", "cargo", "store", "ship"],
        ["bundel", "fracht", "speicher", "schiff"],
    ),
    "POT_VESSEL_COMMODITY": (
        ["grain", "oil", "measure", "ration"],
        ["korn", "ol", "mass", "ration"],
    ),
    "NUMERAL_RATION_MEASURE": (
        ["measure", "grain", "ration", "weight"],
        ["mass", "korn", "ration", "gewicht"],
    ),
    "INTERIOR_NAME_COMPOUND": (
        ["star", "bright", "lord", "cloth"],
        ["stern", "hell", "herr", "tuch"],
    ),
}


def compute_unsupervised_slots(sign_ids: list[str]) -> dict[str, dict[str, Any]]:
    ev_lipi = json.loads((ROOT_PATH / "work_data/sem/events_lipi.json").read_text(encoding="utf-8"))
    ev_new = json.loads((ROOT_PATH / "work_data/sem/events_new.json").read_text(encoding="utf-8"))
    events = ev_lipi + ev_new

    kind_tot = collections.Counter()
    total_toks = 0
    stats = {s: collections.Counter() for s in sign_ids}

    for e in events:
        k = e.get("kind", "other")
        for face in e.get("faces", []):
            toks = [str(x).strip().zfill(3) for x in face]
            n = len(toks)
            for i, t in enumerate(toks):
                kind_tot[k] += 1
                total_toks += 1
                if t in stats:
                    st = stats[t]
                    st["freq"] += 1
                    st[f"kind_{k}"] += 1
                    if n == 1:
                        st["solo"] += 1
                    else:
                        st["multi"] += 1
                        if i == 0:
                            st["first"] += 1
                        elif i == n - 1:
                            st["last"] += 1
                        elif i == 1:
                            st["second"] += 1
                        elif i == n - 2:
                            st["before_last"] += 1
                        else:
                            st["inner"] += 1
                        if i > 0 and toks[i - 1] in STROKE_NUMS:
                            st["after_num"] += 1
                        if i + 1 < n and toks[i + 1] in STROKE_NUMS:
                            st["before_num"] += 1

    base_kind = {k: v / max(1, total_toks) for k, v in kind_tot.items()}
    out: dict[str, dict[str, Any]] = {}
    for s in sign_ids:
        st = stats[s]
        f = max(1, st["freq"])
        m = max(1, st["multi"])
        p_first = st["first"] / m
        p_last = st["last"] / m
        p_before_last = st["before_last"] / m
        p_after_num = st["after_num"] / m
        p_adj_num = (st["after_num"] + st["before_num"]) / m
        lift_ctab = (st["kind_ctab"] / f) / max(1e-6, base_kind.get("ctab", 0.01))
        lift_mtab = (st["kind_mtab"] / f) / max(1e-6, base_kind.get("mtab", 0.01))
        lift_tag = (st["kind_tag"] / f) / max(1e-6, base_kind.get("tag", 0.01))
        lift_pot = (st["kind_pot"] / f) / max(1e-6, base_kind.get("pot", 0.01))

        if p_last >= 0.45:
            slot = "CLOSER_OFFICE_HOUSE"
        elif p_first >= 0.40:
            slot = "OPENER_HEADER_SHARE"
        elif p_before_last >= 0.35:
            slot = "PENULT_TITLE_MODIFIER"
        elif lift_ctab >= 2.5 and st["kind_ctab"] >= 2:
            slot = "COPPER_TABLET_METAL_VOTIVE"
        elif lift_tag >= 2.0 and st["kind_tag"] >= 2:
            slot = "TAG_CARGO_STORE"
        elif lift_pot >= 2.0 and st["kind_pot"] >= 2:
            slot = "POT_VESSEL_COMMODITY"
        elif p_after_num >= 0.15 or (lift_mtab >= 1.8 and st["kind_mtab"] >= 3):
            slot = "NUMERAL_RATION_MEASURE"
        else:
            slot = "INTERIOR_NAME_COMPOUND"

        en_b, de_b = UNSUP_SLOT_TEMPLATES_BROAD[slot]
        en_t, de_t = UNSUP_SLOT_TEMPLATES_TIGHT[slot]
        out[s] = {
            "slot": slot,
            "freq": int(st["freq"]),
            "p_first": round(p_first, 3),
            "p_last": round(p_last, 3),
            "p_before_last": round(p_before_last, 3),
            "p_after_num": round(p_after_num, 3),
            "p_adj_num": round(p_adj_num, 3),
            "lift_ctab": round(lift_ctab, 2),
            "lift_mtab": round(lift_mtab, 2),
            "lift_tag": round(lift_tag, 2),
            "lift_pot": round(lift_pot, 2),
            "en_broad": list(en_b),
            "de_broad": list(de_b),
            "en_tight": list(en_t),
            "de_tight": list(de_t),
        }
    return out


# ==============================================================================
# LOAD ALL 115 STRICTLY PAIRWISE-DISJOINT SIGNS IN UNIFIED CANONICAL FORM
# ==============================================================================
def load_115_canonical_records() -> list[dict[str, Any]]:
    import key2a_rival_audit as k2r
    import key4b_bootstrap_wave2 as k4b
    import key5a_big_six_strike as k5a
    import key6a_wave4_strike as k6a
    import key7a_wave5_90pct as k7a
    import key8a_wave6_95pct as k8a

    meta = json.loads((ROOT_PATH / "work_data/key8c/combined_6wave_meta_stats.json").read_text(encoding="utf-8"))
    waves = meta["disjointness_audit"]["strictly_disjoint_wave_signs"]

    w1_map = {rec[0]: rec for rec in k2r.ULTRA_CLEAN_12}
    w2_map = {rec[0]: rec for rec in k4b.WAVE2_SPECS}
    w3_map = {rec[0]: rec for rec in k5a.TRACK_A_SPECS}
    w4_map = {rec[0]: rec for rec in k6a.TRACK_A_WAVE4_SPECS}
    w5_map = {rec[0]: rec for rec in k7a.TRACK_A_WAVE5_FRESH_SPECS}
    w6_map = {rec[0]: rec for rec in k8a.TRACK_A_WAVE6_FRESH_SPECS}

    shapes: dict[str, str] = {}
    with open(ROOT_PATH / "work_data/sign_shapes.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            s = r["lipi_wells_number"].strip().zfill(3)
            shapes[s] = r["shape_description"].strip()

    blind_key = json.loads((OUT_DIR / "blind_svg_key.json").read_text(encoding="utf-8"))
    blind_raw = json.loads((OUT_DIR / "blind_svg_labels_115.json").read_text(encoding="utf-8"))["labels"]
    blind_by_sign: dict[str, dict[str, Any]] = {
        sign_id: {"blind_code": code, **blind_raw[code]} for code, sign_id in blind_key.items()
    }

    ext_csv_path = OUT_DIR / "external_iconography_115.csv"
    ext_by_sign: dict[str, dict[str, str]] = {}
    if ext_csv_path.exists():
        with open(ext_csv_path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                s = r.get("icit_id", r.get("sign", "")).strip().zfill(3)
                ext_by_sign[s] = r
        log(f"Loaded Agent 1A external_iconography_115.csv ({len(ext_by_sign)} rows).")
    else:
        log("WARNING: external_iconography_115.csv not found; Regime B skipped.")

    all_115_ids = [s for w in ["W1", "W2", "W3", "W4", "W5", "W6"] for s in waves[w]]
    assert len(all_115_ids) == 115 and len(set(all_115_ids)) == 115
    unsup_slots = compute_unsupervised_slots(all_115_ids)

    records: list[dict[str, Any]] = []
    for w_tag, w_map in [
        ("W1", w1_map), ("W2", w2_map), ("W3", w3_map),
        ("W4", w4_map), ("W5", w5_map), ("W6", w6_map),
    ]:
        for s in waves[w_tag]:
            rec = w_map[s]
            if w_tag == "W1":
                _sgn, _desc, enA_rx, deA_rx, enB_rx, deB_rx = rec
                if s == "705":
                    orig_pic_en = regex_to_wordlist(enB_rx)
                    orig_pic_de = regex_to_wordlist(deB_rx)
                    orig_func_en = regex_to_wordlist(enA_rx)
                    orig_func_de = regex_to_wordlist(deA_rx)
                else:
                    orig_pic_en = regex_to_wordlist(enA_rx)
                    orig_pic_de = regex_to_wordlist(deA_rx)
                    orig_func_en = regex_to_wordlist(enB_rx)
                    orig_func_de = regex_to_wordlist(deB_rx)
                orig_raw_rx = (enA_rx, deA_rx, enB_rx, deB_rx)
            else:
                orig_pic_en = list(rec[3])
                orig_func_en = list(rec[4])
                orig_pic_de = list(rec[5])
                orig_func_de = list(rec[6])
                orig_raw_rx = None

            wells_desc = shapes.get(s, "")
            wells_en = extract_wells_nouns(wells_desc)
            wells_de = en_list_to_de(wells_en)

            bs = blind_by_sign[s]
            blind_en = list(bs["en"])
            blind_de = list(bs["de"])
            blind_primary = bs["primary"]

            ext = ext_by_sign.get(s, {})
            m77_desc = ext.get("mahadevan_1977_desc", "").strip()
            m77_nouns_raw = ext.get("m77_nouns", "").strip()
            m77_en = [x.strip().lower() for x in re.split(r"[|,;]+", m77_nouns_raw) if x.strip()] if m77_nouns_raw else []
            m77_de = en_list_to_de(m77_en)

            m77_blind3_en, m77_sec115_en = parse_m77_components(m77_desc)
            m77_blind3_de = en_list_to_de(m77_blind3_en)
            m77_sec115_de = en_list_to_de(m77_sec115_en)

            ext_wells_raw = ext.get("wells_nouns", "").strip()
            ext_wells_en = [x.strip().lower() for x in re.split(r"[|,;]+", ext_wells_raw) if x.strip()] if ext_wells_raw else []
            ext_wells_de = en_list_to_de(ext_wells_en)

            records.append({
                "sign": s,
                "wave": w_tag,
                "blind_code": bs["blind_code"],
                "orig_raw_rx": orig_raw_rx,
                "orig_pic_en": orig_pic_en,
                "orig_pic_de": orig_pic_de,
                "orig_func_en": orig_func_en,
                "orig_func_de": orig_func_de,
                "wells_desc": wells_desc,
                "wells_en": wells_en,
                "wells_de": wells_de,
                "ext_wells_en": ext_wells_en,
                "ext_wells_de": ext_wells_de,
                "m77_id": ext.get("m77_id", ""),
                "m77_desc": m77_desc,
                "m77_en": m77_en,
                "m77_de": m77_de,
                "m77_blind3_en": m77_blind3_en,
                "m77_blind3_de": m77_blind3_de,
                "m77_sec115_en": m77_sec115_en,
                "m77_sec115_de": m77_sec115_de,
                "provenance_flag": ext.get("provenance_flag", ""),
                "blind_primary": blind_primary,
                "blind_en": blind_en,
                "blind_de": blind_de,
                "unsup_slot": unsup_slots[s]["slot"],
                "unsup_stats": unsup_slots[s],
                "unsup_func_broad_en": unsup_slots[s]["en_broad"],
                "unsup_func_broad_de": unsup_slots[s]["de_broad"],
                "unsup_func_tight_en": unsup_slots[s]["en_tight"],
                "unsup_func_tight_de": unsup_slots[s]["de_tight"],
            })
    return records


# ==============================================================================
# REGIME SPEC BUILDERS (WITH STRICT ZERO-OVERLAP ENFORCEMENT)
# ==============================================================================
VERIFIED_PROV_FLAGS = {
    "VERBATIM_WELLS_CORE_MATCH",
    "VERBATIM_WELLS_SECONDARY_MATCH",
    "WELLS_PARAPHRASED_MATCHES_M77_BLIND",
    "MAYIG_M77_PARAPHRASED_MATCHES_BLIND",
}
DEPARTURE_PROV_FLAGS = {
    "PIPELINE_INTERPRETED_DEPARTURE",
    "MAYIG_M77_PARAPHRASED",
}


def build_regime_items(
    records: list[dict[str, Any]],
    pic_mode: str,
    func_mode: str,
    filter_mode: str = "all",
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for r in records:
        prov = r["provenance_flag"]

        # Subset filters first
        if filter_mode == "prov_verified63" and prov not in VERIFIED_PROV_FLAGS:
            continue
        if filter_mode == "prov_departures45" and prov not in DEPARTURE_PROV_FLAGS:
            continue

        # Select picture words
        if pic_mode == "orig":
            p_en, p_de = list(r["orig_pic_en"]), list(r["orig_pic_de"])
        elif pic_mode == "orig_1w":
            p_en = r["orig_pic_en"][:1]
            p_de = r["orig_pic_de"][:1] or en_list_to_de(p_en)
        elif pic_mode == "wells":
            p_en, p_de = list(r["wells_en"]), list(r["wells_de"])
        elif pic_mode == "wells_1w":
            p_en = r["wells_en"][:1]
            p_de = en_list_to_de(p_en)
        elif pic_mode == "ext_wells":
            p_en, p_de = list(r["ext_wells_en"]), list(r["ext_wells_de"])
        elif pic_mode == "m77_combined":
            p_en, p_de = list(r["m77_en"]), list(r["m77_de"])
        elif pic_mode == "m77_blind3":
            p_en, p_de = list(r["m77_blind3_en"]), list(r["m77_blind3_de"])
        elif pic_mode == "m77_blind3_1w":
            p_en = r["m77_blind3_en"][:1]
            p_de = en_list_to_de(p_en)
        elif pic_mode == "m77_sec115":
            p_en, p_de = list(r["m77_sec115_en"]), list(r["m77_sec115_de"])
        elif pic_mode == "blind_svg":
            p_en, p_de = list(r["blind_en"]), list(r["blind_de"])
        elif pic_mode == "blind_svg_1w":
            p_en = [r["blind_primary"]]
            p_de = en_list_to_de(p_en)
        elif pic_mode == "hybrid_ver63_blind52":
            if prov in VERIFIED_PROV_FLAGS:
                p_en, p_de = list(r["orig_pic_en"]), list(r["orig_pic_de"])
            else:
                p_en, p_de = list(r["blind_en"]), list(r["blind_de"])
        else:
            raise ValueError(f"Unknown pic_mode: {pic_mode}")

        # Select function words
        if func_mode == "orig":
            f_en, f_de = list(r["orig_func_en"]), list(r["orig_func_de"])
        elif func_mode == "unsup_broad":
            f_en, f_de = list(r["unsup_func_broad_en"]), list(r["unsup_func_broad_de"])
        elif func_mode == "unsup_tight":
            f_en, f_de = list(r["unsup_func_tight_en"]), list(r["unsup_func_tight_de"])
        else:
            raise ValueError(f"Unknown func_mode: {func_mode}")

        use_raw_rx = (
            (pic_mode == "orig" or (pic_mode == "hybrid_ver63_blind52" and prov in VERIFIED_PROV_FLAGS))
            and func_mode == "orig"
            and r["orig_raw_rx"] is not None
        )
        if not use_raw_rx:
            p_en, f_en = enforce_zero_overlap(p_en, f_en)
            p_de, f_de = enforce_zero_overlap(p_de, f_de)

        if filter_mode == "covered" and not p_en:
            continue

        items.append({
            "sign": r["sign"],
            "wave": r["wave"],
            "enA": p_en,
            "enB": f_en,
            "deA": p_de,
            "deB": f_de,
            "raw_rx": r["orig_raw_rx"] if use_raw_rx else None,
        })
    return items


# ==============================================================================
# BIT-FOR-BIT VERIFIED ULTRA-FAST UINT64 BITSET SCORER
# ==============================================================================
def build_bool_matrices(L, is_de: bool, items: list[dict[str, Any]], words_to_regex_fn, rx_cache: dict[str, np.ndarray] | None = None):
    K = len(items)
    inA = np.zeros((K, L.E), dtype=bool)
    inB = np.zeros((K, L.E), dtype=bool)
    cache = rx_cache if rx_cache is not None else {}

    def _match(rx_pat: str, rx_obj=None) -> np.ndarray:
        hit = cache.get(rx_pat)
        if hit is not None:
            return hit
        if rx_obj is None:
            rx_obj = re.compile(rx_pat, re.I)
        arr = L.match_regex_bool(rx_obj)
        cache[rx_pat] = arr
        return arr

    for idx, it in enumerate(items):
        if it["raw_rx"] is not None:
            enA_rx, deA_rx, enB_rx, deB_rx = it["raw_rx"]
            inA[idx] = _match(deA_rx if is_de else enA_rx)
            inB[idx] = _match(deB_rx if is_de else enB_rx)
        else:
            wA = it["deA"] if is_de else it["enA"]
            wB = it["deB"] if is_de else it["enB"]
            if wA:
                rx_a = words_to_regex_fn(wA)
                inA[idx] = _match(rx_a.pattern, rx_a)
            if wB:
                rx_b = words_to_regex_fn(wB)
                inB[idx] = _match(rx_b.pattern, rx_b)
    return inA, inB


def pack_regime_bitsets(inA: np.ndarray, inB: np.ndarray):
    """Pack (K <= 128, E) bool matrices into two uint64 arrays each for A and (B & ~A)."""
    K, E = inA.shape
    assert K <= 128, f"Bitset packer supports K <= 128, got {K}"
    inBN = inB & (~inA)
    A0 = np.zeros(E, dtype=np.uint64)
    A1 = np.zeros(E, dtype=np.uint64)
    BN0 = np.zeros(E, dtype=np.uint64)
    BN1 = np.zeros(E, dtype=np.uint64)
    for k in range(K):
        bit = np.uint64(1) << np.uint64(k & 63)
        if k < 64:
            A0[inA[k]] |= bit
            BN0[inBN[k]] |= bit
        else:
            A1[inA[k]] |= bit
            BN1[inBN[k]] |= bit
    return A0, A1, BN0, BN1


def build_bucket_plan(L, mode: str):
    """Split homophone buckets into:
      (1) simple buckets (all etyma in bucket have distinct cluster IDs) -> O(E) np.bitwise_or.reduceat
      (2) complex buckets (>=2 etyma share a cluster ID) -> tiny cross-cluster edge array (cu, cv)
    100% mathematically equivalent to L.edges[mode] filtered by cid_int[u] != cid_int[v]."""
    kmap = L.key_maps[mode]
    simple_flat: list[int] = []
    simple_starts: list[int] = []
    cu_list: list[int] = []
    cv_list: list[int] = []
    seen_c_pair: set[tuple[int, int]] = set()
    for idxs in kmap.values():
        u_idxs = list(dict.fromkeys(idxs))
        if len(u_idxs) < 2:
            continue
        by_c: dict[int, list[int]] = collections.defaultdict(list)
        for x in u_idxs:
            by_c[int(L.cid_int[x])].append(x)
        if len(by_c) < 2:
            continue
        if all(len(v) == 1 for v in by_c.values()):
            simple_starts.append(len(simple_flat))
            simple_flat.extend(u_idxs)
        else:
            groups = list(by_c.values())
            for gi in range(len(groups)):
                for gj in range(gi + 1, len(groups)):
                    for a in groups[gi]:
                        for b in groups[gj]:
                            pr = (a, b) if a < b else (b, a)
                            if pr not in seen_c_pair:
                                seen_c_pair.add(pr)
                                cu_list.append(pr[0])
                                cv_list.append(pr[1])
    return (
        np.array(simple_flat, dtype=np.int32),
        np.array(simple_starts, dtype=np.int32),
        np.array(cu_list, dtype=np.int32),
        np.array(cv_list, dtype=np.int32),
    )


def eval_all_regimes_on_lexicon(
    L,
    is_de: bool,
    dname: str,
    regimes_items: dict[str, dict[str, Any]],
    regime_names: list[str],
    n_shuf: int,
    seed: int,
    k2_mod,
    k4b_mod,
    compute_waves_for_115: bool = True,
) -> dict[str, dict[str, Any]]:
    """Evaluate ALL requested regimes on lexicon L in a SINGLE vectorized C-loop pass over
    n_shuf permutations. Mathematically bit-for-bit identical to key2a_rebus_lock.eval_edges_vectorized
    (asserted at runtime on every regime and mode)."""
    wave_order = ["W1", "W2", "W3", "W4", "W5", "W6"]
    R = len(regime_names)
    E = int(L.E)

    A_mat = np.zeros((E, 2 * R), dtype=np.uint64)
    BN_mat = np.zeros((E, 2 * R), dtype=np.uint64)
    packed = {}
    rx_cache: dict[str, np.ndarray] = {}
    for r_idx, rname in enumerate(regime_names):
        items = regimes_items[rname]["items"]
        K = len(items)
        inA, inB = build_bool_matrices(L, is_de, items, k4b_mod.words_to_regex, rx_cache=rx_cache)
        A0, A1, BN0, BN1 = pack_regime_bitsets(inA, inB)
        A_mat[:, 2 * r_idx] = A0
        A_mat[:, 2 * r_idx + 1] = A1
        BN_mat[:, 2 * r_idx] = BN0
        BN_mat[:, 2 * r_idx + 1] = BN1

        wave_masks = None
        if compute_waves_for_115 and K == 115:
            wm = {}
            for w in wave_order:
                m0, m1, cnt_w = 0, 0, 0
                for idx, it in enumerate(items):
                    if it["wave"] == w:
                        cnt_w += 1
                        if idx < 64:
                            m0 |= (1 << idx)
                        else:
                            m1 |= (1 << (idx - 64))
                wm[w] = (m0, m1, cnt_w)
            wave_masks = wm
        packed[rname] = {
            "r_idx": r_idx,
            "items": items,
            "K": K,
            "inA": inA,
            "inB": inB,
            "k_nonempty_A": int(sum(1 for it in items if (it["raw_rx"] is not None or bool(it["deA" if is_de else "enA"])))),
            "wave_masks": wave_masks,
        }

    # Pre-generate n_shuf permutations ONCE using exact deterministic seed
    rng = np.random.default_rng(seed)
    perms = [L.make_cluster_perm(rng) for _ in range(n_shuf)]

    out_by_regime: dict[str, dict[str, Any]] = {
        rname: {
            "dict": dname,
            "n_etyma": E,
            "K": packed[rname]["K"],
            "k_nonempty_A": packed[rname]["k_nonempty_A"],
        }
        for rname in regime_names
    }

    for mode in ("phon_exact", "phon_stem"):
        s_flat, s_starts, c_u, c_v = build_bucket_plan(L, mode)
        has_simple = len(s_starts) > 0
        has_complex = len(c_u) > 0

        def eval_one(perm) -> np.ndarray:
            out = np.zeros(2 * R, dtype=np.uint64)
            if has_simple:
                pf = s_flat if perm is None else perm[s_flat]
                ba = np.bitwise_or.reduceat(A_mat[pf], s_starts, axis=0)
                bb = np.bitwise_or.reduceat(BN_mat[pf], s_starts, axis=0)
                out |= np.bitwise_or.reduce(ba & bb, axis=0)
            if has_complex:
                eu = c_u if perm is None else perm[c_u]
                ev = c_v if perm is None else perm[c_v]
                out |= np.bitwise_or.reduce((A_mat[eu] & BN_mat[ev]) | (A_mat[ev] & BN_mat[eu]), axis=0)
            return out

        real_out = eval_one(None)

        # Runtime bit-for-bit verification against reference key2a.eval_edges_vectorized on ALL regimes!
        for r_idx, rname in enumerate(regime_names):
            pk = packed[rname]
            m0, m1 = int(real_out[2 * r_idx]), int(real_out[2 * r_idx + 1])
            ref_vec = k2_mod.eval_edges_vectorized(L, mode, pk["inA"], pk["inB"], perm=None, excl_same_flag=True)
            got_vec = np.array(
                [bool((m0 >> k) & 1) if k < 64 else bool((m1 >> (k - 64)) & 1) for k in range(pk["K"])],
                dtype=bool,
            )
            assert np.array_equal(ref_vec, got_vec), f"Bitset mismatch on {dname} {mode} {rname}!"

        # Run all n_shuf shuffles across ALL R regimes simultaneously!
        shuf_masks = np.zeros((n_shuf, 2 * R), dtype=np.uint64)
        if has_simple or has_complex:
            for s_idx, perm in enumerate(perms):
                shuf_masks[s_idx] = eval_one(perm)

        # Convert 64-bit masks to popcounts via fast uint8 lookup table (vectorized C popcount!)
        POP8 = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint8)

        def popcount_u64_arr(arr: np.ndarray) -> np.ndarray:
            a = np.ascontiguousarray(arr, dtype=np.uint64)
            return POP8[a.view(np.uint8).reshape(a.shape + (8,))].sum(axis=-1, dtype=np.int32)

        for r_idx, rname in enumerate(regime_names):
            pk = packed[rname]
            K = pk["K"]
            m0_real, m1_real = int(real_out[2 * r_idx]), int(real_out[2 * r_idx + 1])
            obs = m0_real.bit_count() + m1_real.bit_count()
            col0 = shuf_masks[:, 2 * r_idx]
            col1 = shuf_masks[:, 2 * r_idx + 1]
            shuf_sums = popcount_u64_arr(col0) + popcount_u64_arr(col1)
            mu, sd, z, p = k4b_mod.p_and_z(obs, shuf_sums)
            matched_signs = [
                pk["items"][k]["sign"] for k in range(K)
                if ((m0_real >> k) & 1 if k < 64 else (m1_real >> (k - 64)) & 1)
            ]
            mode_res: dict[str, Any] = {
                "obs": int(obs),
                "K": K,
                "null_mean": float(mu),
                "null_sd": float(sd),
                "z": float(z),
                "p": float(p),
                "p_bonf7": round(min(1.0, float(p) * 7.0), 6),
                "max_null": int(shuf_sums.max()),
                "matched_signs": matched_signs,
            }
            wm = pk["wave_masks"]
            if wm is not None:
                per_wave = {}
                ps, zs = [], []
                for w in wave_order:
                    wm0, wm1, cnt_w = wm[w]
                    w_obs = (m0_real & wm0).bit_count() + (m1_real & wm1).bit_count()
                    w_shuf = (
                        popcount_u64_arr(col0 & np.uint64(wm0))
                        + popcount_u64_arr(col1 & np.uint64(wm1))
                    )
                    w_mu, w_sd, w_z, w_p = k4b_mod.p_and_z(w_obs, w_shuf)
                    per_wave[w] = {
                        "K": cnt_w, "obs": int(w_obs),
                        "null_mean": float(w_mu), "z": float(w_z), "p": float(w_p),
                    }
                    ps.append(w_p)
                    zs.append(w_z)
                chi2, df, fp = fisher_combine(ps)
                sz, sp = stouffer_from_z(zs)
                mode_res["fisher_6wave_chi2"] = round(chi2, 4)
                mode_res["fisher_6wave_df"] = df
                mode_res["fisher_6wave_p"] = fp
                mode_res["fisher_6wave_p_bonf7"] = min(1.0, fp * 7.0)
                mode_res["stouffer_6wave_z"] = round(sz, 4)
                mode_res["stouffer_6wave_p"] = sp
                mode_res["per_wave"] = per_wave
            out_by_regime[rname][mode] = mode_res

    return out_by_regime


def format_p(p: float) -> str:
    if p < 1e-4:
        return f"{p:.2e}"
    return f"{p:.4f}"


# ==============================================================================
# MAIN PIPELINE
# ==============================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="Gap 1 Coder-Independent Blind Showdown across 7+14 lexicons.")
    parser.add_argument("--nshuf", type=int, default=5000, help="Number of cluster-preserving shuffles (default: 5000)")
    parser.add_argument("--skip-daughters", action="store_true", help="Skip the 6 extra daughter lexicons")
    args = parser.parse_args()

    import key2a_rebus_lock as k2
    import key4b_bootstrap_wave2 as k4b

    k4b.ensure_lexicons()
    records = load_115_canonical_records()
    has_m77 = any(bool(r["m77_en"]) for r in records)
    has_ext_wells = any(bool(r["ext_wells_en"]) for r in records)

    # Save transparent per-sign table
    sign_csv_path = OUT_DIR / "gap1_sign_table.csv"
    with open(sign_csv_path, "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f)
        wr.writerow([
            "wave", "sign", "blind_code", "provenance_flag", "orig_pic_en", "orig_func_en",
            "wells_en", "ext_wells_1a_en", "m77_id", "m77_blind3_en", "m77_combined_en",
            "blind_primary", "blind_svg_en", "unsup_slot", "unsup_tight_en",
            "freq", "p_first", "p_last", "p_after_num",
        ])
        for r in records:
            us = r["unsup_stats"]
            wr.writerow([
                r["wave"], r["sign"], r["blind_code"], r["provenance_flag"],
                "|".join(r["orig_pic_en"]), "|".join(r["orig_func_en"]),
                "|".join(r["wells_en"]), "|".join(r["ext_wells_en"]),
                r["m77_id"], "|".join(r["m77_blind3_en"]), "|".join(r["m77_en"]),
                r["blind_primary"], "|".join(r["blind_en"]),
                r["unsup_slot"], "|".join(r["unsup_func_tight_en"]),
                us["freq"], us["p_first"], us["p_last"], us["p_after_num"],
            ])
    log(f"Wrote {sign_csv_path.relative_to(ROOT_PATH)} (115 signs).")

    regime_defs: list[tuple[str, str, str, str, str]] = [
        ("Original_115", "Baseline: Original 6-Wave 115-sign specs (reproduce_all_keys.py)", "orig", "orig", "all"),
        ("RegimeA_Wells_115", "Regime A: Verbatim sign_shapes.csv algorithmic nouns (all 115)", "wells", "orig", "all"),
    ]
    if has_ext_wells:
        regime_defs.append(
            ("RegimeA_Wells_1A_115", "Regime A (1A): Verbatim Wells+Mayig nouns from external_iconography_115.csv (94 non-empty)", "ext_wells", "orig", "all")
        )
    if has_m77:
        regime_defs.extend([
            ("RegimeB_M77_Blind3Rater_115", "Regime B (Pure 2026-11-17 3-Rater Blind M77 consensus, NO §11.5 geometric fallback; 94 non-empty)", "m77_blind3", "orig", "all"),
            ("RegimeB_M77_Combined_115", "Regime B (Combined): M77 3-Rater Blind + verbatim M77 §11.5 class nouns (114 non-empty)", "m77_combined", "orig", "all"),
            ("RegimeB_M77_Sec11_5_Only_115", "Regime B (Control): Mahadevan 1977 §11.5 9 coarse classes ONLY (114 non-empty)", "m77_sec115", "orig", "all"),
        ])
    regime_defs.extend([
        ("RegimeC1_BlindSVG_115", "Regime C1: Purely blinded raw-SVG visual labels (G001-G115 frozen pre-unblinding) + existing slots", "blind_svg", "orig", "all"),
        ("RegimeC2_DoubleBlind_Tight_115", "Regime C2 (Tight): DOUBLE-BLIND (Blinded raw-SVG + Unsupervised 8-archetype 4-word corpus slots)", "blind_svg", "unsup_tight", "all"),
        ("RegimeC2_DoubleBlind_Broad_115", "Regime C2 (Broad): DOUBLE-BLIND (Blinded raw-SVG + Unsupervised 8-archetype 9-word corpus slots)", "blind_svg", "unsup_broad", "all"),
        ("RegimeC3_OrigPic_UnsupTight_115", "Regime C3: Original pictures + Unsupervised 8-archetype 4-word corpus slots", "orig", "unsup_tight", "all"),
    ])
    if has_m77:
        regime_defs.append(
            ("RegimeC4_M77Blind_UnsupTight_115", "Regime C4 (DOUBLE-EXTERNAL): 2026-11-17 3-Rater Blind M77 + Unsupervised 8-archetype 4-word slots", "m77_blind3", "unsup_tight", "all")
        )
    regime_defs.extend([
        ("Ablation_1Word_Original", "Ablation (1-word): Single literal primary noun per sign from Original", "orig_1w", "orig", "all"),
        ("Ablation_1Word_BlindSVG", "Ablation (1-word): Single frozen primary noun per sign from Blinded raw-SVG", "blind_svg_1w", "orig", "all"),
        ("Ablation_1Word_Wells", "Ablation (1-word): Single first noun per sign from Wells sign_shapes.csv", "wells_1w", "orig", "covered"),
    ])
    if has_m77:
        regime_defs.extend([
            ("Ablation_1Word_M77Blind", "Ablation (1-word): Single first agreed noun per sign from 2026-11-17 Blind M77", "m77_blind3_1w", "orig", "covered"),
            ("Ablation_Provenance_Verified63", "Ablation (Verified-63): Original restricted strictly to 63 externally verified signs (0 departures)", "orig", "orig", "prov_verified63"),
            ("Ablation_Departures45_Original", "Ablation (Departures-45 Orig): ONLY the 45 pipeline-departure signs with Original glosses", "orig", "orig", "prov_departures45"),
            ("Ablation_Departures45_BlindSVG", "Ablation (Departures-45 BlindSVG): ONLY the 45 pipeline-departure signs re-labeled by Blind SVG", "blind_svg", "orig", "prov_departures45"),
            ("Ablation_Departures45_M77Blind", "Ablation (Departures-45 M77Blind): ONLY the 45 pipeline-departure signs re-labeled by M77 Blind", "m77_blind3", "orig", "prov_departures45"),
            ("Ablation_Hybrid_Ver63_BlindSVG52", "Ablation (Hybrid-115): Verified 63 + ALL 52 unverified signs replaced strictly by Blind SVG", "hybrid_ver63_blind52", "orig", "all"),
        ])

    regimes_items = {
        rname: {
            "description": desc,
            "pic_mode": pm,
            "func_mode": fm,
            "filter_mode": flt,
            "items": build_regime_items(records, pm, fm, flt),
        }
        for rname, desc, pm, fm, flt in regime_defs
    }
    all_regime_names = [r[0] for r in regime_defs]

    for rname in all_regime_names:
        rd = regimes_items[rname]
        nonempty = sum(1 for it in rd["items"] if (it["raw_rx"] is not None or bool(it["enA"])))
        log(f"  Regime {rname:35s}: K={len(rd['items']):3d}, non-empty Domain-A={nonempty:3d}")

    results: dict[str, Any] = {
        "n_shuf": args.nshuf,
        "seed": 20261130 + 115,
        "has_mahadevan_1977": has_m77,
        "unsupervised_slot_counts": dict(collections.Counter(r["unsup_slot"] for r in records)),
        "provenance_counts": dict(collections.Counter(r["provenance_flag"] for r in records)),
        "regimes": {
            rname: {
                "description": regimes_items[rname]["description"],
                "K": len(regimes_items[rname]["items"]),
                "k_nonempty_A_en": sum(1 for it in regimes_items[rname]["items"] if (it["raw_rx"] is not None or bool(it["enA"]))),
                "pic_mode": regimes_items[rname]["pic_mode"],
                "func_mode": regimes_items[rname]["func_mode"],
                "filter_mode": regimes_items[rname]["filter_mode"],
                "standard": {},
                "vowel_len_preserved": {},
            }
            for rname in all_regime_names
        },
        "daughter_lexicons": {},
    }

    # Run all regimes in BOTH Standard and Vowel-Length-Preserved modes across all 8 primary+raw lexicons
    for vl_flag, vl_tag in [(False, "standard"), (True, "vowel_len_preserved")]:
        log(f"=== Running {len(all_regime_names)} regimes x 8 lexicons (mode={vl_tag}, n_shuf={args.nshuf}) ===")
        for fam_label, dict_name, is_de, single_hw in LEX_SPECS:
            t_f = time.time()
            L = k4b.load_single_hw_lex(fam_label, dict_name, is_de=is_de, single_hw=single_hw, keep_vowel_len=vl_flag)
            fam_res_by_regime = eval_all_regimes_on_lexicon(
                L, is_de, dict_name, regimes_items, all_regime_names,
                n_shuf=args.nshuf, seed=20261130 + 115, k2_mod=k2, k4b_mod=k4b,
                compute_waves_for_115=True,
            )
            for rname in all_regime_names:
                results["regimes"][rname][vl_tag][fam_label] = fam_res_by_regime[rname]
            log(f"  [{vl_tag:19s}] {fam_label:20s} ({dict_name:20s}, E={L.E:4d}) done in {time.time() - t_f:5.1f}s")

        # Print live executive digest for this mode
        log(f"--- Executive Digest ({vl_tag}, N={args.nshuf}) ---")
        for rname in all_regime_names:
            fam_out = results["regimes"][rname][vl_tag]
            dr = fam_out["Dravidian"]
            best_riv_st = max(fam_out[f]["phon_stem"]["z"] for f in PRIMARY_7_FAMILIES if f != "Dravidian")
            best_riv_ex = max(fam_out[f]["phon_exact"]["z"] for f in PRIMARY_7_FAMILIES if f != "Dravidian")
            log(
                f"  {rname:35s} | St:{dr['phon_stem']['obs']:2d}/{dr['K']:3d} "
                f"(null={dr['phon_stem']['null_mean']:5.2f}, Z={dr['phon_stem']['z']:+5.2f}, P={format_p(dr['phon_stem']['p'])}) [RivZ={best_riv_st:+5.2f}] | "
                f"Ex:{dr['phon_exact']['obs']:2d}/{dr['K']:3d} "
                f"(null={dr['phon_exact']['null_mean']:5.2f}, Z={dr['phon_exact']['z']:+5.2f}, P={format_p(dr['phon_exact']['p'])}) [RivZ={best_riv_ex:+5.2f}]"
            )

    # Wider / Daughter 6-lexicon sensitivity on headline blind regimes
    if not args.skip_daughters:
        headline_for_daughters = [
            "Original_115",
            "RegimeA_Wells_1A_115" if has_ext_wells else "RegimeA_Wells_115",
            "RegimeC1_BlindSVG_115",
            "RegimeC2_DoubleBlind_Tight_115",
        ]
        if has_m77:
            headline_for_daughters.insert(2, "RegimeB_M77_Blind3Rater_115")
            headline_for_daughters.insert(3, "RegimeB_M77_Combined_115")
            headline_for_daughters.append("RegimeC4_M77Blind_UnsupTight_115")

        log(f"=== Running 6 wider/daughter lexicons on {len(headline_for_daughters)} headline regimes (n_shuf={args.nshuf}) ===")
        for fam_label, dict_name, is_de, single_hw in DAUGHTER_EXTRA_SPECS:
            t_f = time.time()
            L = k4b.load_single_hw_lex(fam_label, dict_name, is_de=is_de, single_hw=single_hw, keep_vowel_len=False)
            results["daughter_lexicons"][fam_label] = eval_all_regimes_on_lexicon(
                L, is_de, dict_name, regimes_items, headline_for_daughters,
                n_shuf=args.nshuf, seed=20261130 + 215, k2_mod=k2, k4b_mod=k4b,
                compute_waves_for_115=False,
            )
            log(f"  Daughter {fam_label:24s} ({dict_name:20s}, E={L.E:5d}) done in {time.time() - t_f:5.1f}s")

    json_path = OUT_DIR / "gap1_blind_showdown_results.json"
    json_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    log(f"Wrote {json_path.relative_to(ROOT_PATH)}")

    write_summary_markdown(results, OUT_DIR / "gap1_summary.md")
    log(f"Wrote {(OUT_DIR / 'gap1_summary.md').relative_to(ROOT_PATH)}")


def write_summary_markdown(results: dict[str, Any], out_path: Path) -> None:
    n_shuf = results["n_shuf"]
    lines: list[str] = []
    lines.append("# Gap 1 — Coder-Independent Blind Iconography & Unsupervised-Slot 7-Language Showdown")
    lines.append("")
    lines.append(f"**Engine:** Exact Single-Headword cluster-preserving phonetic showdown from `reproduce_all_keys.py` (`N = {n_shuf:,}` shuffles, `excl_same_etymon = True`, strict zero word/4-char-stem overlap between Domain-A and Domain-B, bit-for-bit verified against `key2a_rebus_lock.eval_edges_vectorized`).")
    lines.append("**Corpus:** All 115 strictly pairwise-disjoint signs (`W1=12, W2=24, W3=8, W4=19, W5=27, W6=25`). Unsupervised distributional slots derived algorithmically from all 5,466 raw inscriptions (`events_lipi.json` + `events_new.json`).")
    lines.append("")

    # Table 1: Executive Comparison across all regimes
    lines.append("## 1. Headline Regime Comparison — Dravidian vs Best of 6 Rival Families")
    lines.append("")
    lines.append("| Regime | K (NonEmpty A) | `PhonSt` Drav (Obs/Null, Z, P) | Best Rival `PhonSt` | `PhonEx` Drav (Obs/Null, Z, P) | Best Rival `PhonEx` | `PhonSt_VL` Drav (Z, P) | `PhonEx_VL` Drav (Z, P) |")
    lines.append("|---|---:|---|---|---|---|---|---|")

    rivals = [f for f in PRIMARY_7_FAMILIES if f != "Dravidian"]
    for rname, rblock in results["regimes"].items():
        K = rblock["K"]
        kn = rblock["k_nonempty_A_en"]
        std = rblock["standard"]
        vl = rblock["vowel_len_preserved"]
        dr_st = std["Dravidian"]["phon_stem"]
        dr_ex = std["Dravidian"]["phon_exact"]
        dr_st_vl = vl["Dravidian"]["phon_stem"]
        dr_ex_vl = vl["Dravidian"]["phon_exact"]

        br_st_f = max(rivals, key=lambda f: std[f]["phon_stem"]["z"])
        br_ex_f = max(rivals, key=lambda f: std[f]["phon_exact"]["z"])
        br_st = std[br_st_f]["phon_stem"]
        br_ex = std[br_ex_f]["phon_exact"]

        lines.append(
            f"| `{rname}` | {K} ({kn}) "
            f"| **{dr_st['obs']}** / {dr_st['null_mean']:.2f} (Z={dr_st['z']:+.2f}, P={format_p(dr_st['p'])}) "
            f"| {br_st_f}: {br_st['obs']}/{br_st['null_mean']:.1f} (Z={br_st['z']:+.2f}, P={format_p(br_st['p'])}) "
            f"| **{dr_ex['obs']}** / {dr_ex['null_mean']:.2f} (Z={dr_ex['z']:+.2f}, P={format_p(dr_ex['p'])}) "
            f"| {br_ex_f}: {br_ex['obs']}/{br_ex['null_mean']:.1f} (Z={br_ex['z']:+.2f}, P={format_p(br_ex['p'])}) "
            f"| {dr_st_vl['obs']}/{dr_st_vl['null_mean']:.2f} (Z={dr_st_vl['z']:+.2f}, P={format_p(dr_st_vl['p'])}) "
            f"| {dr_ex_vl['obs']}/{dr_ex_vl['null_mean']:.2f} (Z={dr_ex_vl['z']:+.2f}, P={format_p(dr_ex_vl['p'])}) |"
        )
    lines.append("")

    # Table 2: Full 7-Language Breakdown for Key Headline Regimes
    key_regimes = [
        "Original_115",
        "RegimeA_Wells_115",
        "RegimeA_Wells_1A_115",
        "RegimeB_M77_Blind3Rater_115",
        "RegimeB_M77_Combined_115",
        "RegimeB_M77_Sec11_5_Only_115",
        "RegimeC1_BlindSVG_115",
        "RegimeC2_DoubleBlind_Tight_115",
        "RegimeC2_DoubleBlind_Broad_115",
        "RegimeC3_OrigPic_UnsupTight_115",
        "RegimeC4_M77Blind_UnsupTight_115",
        "Ablation_1Word_Original",
        "Ablation_1Word_BlindSVG",
        "Ablation_1Word_M77Blind",
        "Ablation_Provenance_Verified63",
        "Ablation_Departures45_Original",
        "Ablation_Departures45_BlindSVG",
        "Ablation_Departures45_M77Blind",
        "Ablation_Hybrid_Ver63_BlindSVG52",
    ]
    lines.append("## 2. Full 7-Language (+ Raw PDrav) Breakdown")
    lines.append("")
    for rname in key_regimes:
        if rname not in results["regimes"]:
            continue
        rblock = results["regimes"][rname]
        lines.append(f"### `{rname}` — {rblock['description']} (K={rblock['K']}, NonEmpty A={rblock['k_nonempty_A_en']})")
        lines.append("")
        lines.append("| Family | `PhonSt` Obs / Null | `PhonSt` Z | `PhonSt` P (Bonf7) | `PhonEx` Obs / Null | `PhonEx` Z | `PhonEx` P (Bonf7) | `PhonSt_VL` Z / P | `PhonEx_VL` Z / P |")
        lines.append("|---|---:|---:|---:|---:|---:|---:|---|---|")
        for fam in PRIMARY_7_FAMILIES + ["Dravidian_RawPDrav"]:
            s_st = rblock["standard"][fam]["phon_stem"]
            s_ex = rblock["standard"][fam]["phon_exact"]
            v_st = rblock["vowel_len_preserved"][fam]["phon_stem"]
            v_ex = rblock["vowel_len_preserved"][fam]["phon_exact"]
            lines.append(
                f"| **{fam}** | {s_st['obs']} / {s_st['null_mean']:.2f} | {s_st['z']:+.2f} | {format_p(s_st['p'])} ({format_p(s_st['p_bonf7'])}) "
                f"| {s_ex['obs']} / {s_ex['null_mean']:.2f} | {s_ex['z']:+.2f} | {format_p(s_ex['p'])} ({format_p(s_ex['p_bonf7'])}) "
                f"| {v_st['z']:+.2f} / {format_p(v_st['p'])} | {v_ex['z']:+.2f} / {format_p(v_ex['p'])} |"
            )
        lines.append("")

    # Table 3: 6-Wave Fisher Meta-P for 115-sign regimes
    lines.append("## 3. 6-Wave Strictly Disjoint Fisher `chi2_12` Meta-P (Dravidian vs Best Rival)")
    lines.append("")
    lines.append("| Regime (K=115) | `PhonSt` Drav Fisher chi2 (P, Bonf7) | `PhonSt` Best Rival Fisher P | `PhonEx` Drav Fisher chi2 (P, Bonf7) | `PhonEx` Best Rival Fisher P | `PhonSt_VL` Drav Fisher P | `PhonEx_VL` Drav Fisher P |")
    lines.append("|---|---|---|---|---|---|---|")
    for rname, rblock in results["regimes"].items():
        if rblock["K"] != 115:
            continue
        std = rblock["standard"]
        vl = rblock["vowel_len_preserved"]
        if "fisher_6wave_p" not in std["Dravidian"]["phon_stem"]:
            continue
        dst = std["Dravidian"]["phon_stem"]
        dex = std["Dravidian"]["phon_exact"]
        vst = vl["Dravidian"]["phon_stem"]
        vex = vl["Dravidian"]["phon_exact"]
        br_st_f = min(rivals, key=lambda f: std[f]["phon_stem"]["fisher_6wave_p"])
        br_ex_f = min(rivals, key=lambda f: std[f]["phon_exact"]["fisher_6wave_p"])
        lines.append(
            f"| `{rname}` "
            f"| {dst['fisher_6wave_chi2']:.1f} ({format_p(dst['fisher_6wave_p'])}, Bonf7={format_p(dst['fisher_6wave_p_bonf7'])}) "
            f"| {br_st_f}: {format_p(std[br_st_f]['phon_stem']['fisher_6wave_p'])} "
            f"| {dex['fisher_6wave_chi2']:.1f} ({format_p(dex['fisher_6wave_p'])}, Bonf7={format_p(dex['fisher_6wave_p_bonf7'])}) "
            f"| {br_ex_f}: {format_p(std[br_ex_f]['phon_exact']['fisher_6wave_p'])} "
            f"| {format_p(vst['fisher_6wave_p'])} "
            f"| {format_p(vex['fisher_6wave_p'])} |"
        )
    lines.append("")

    # Table 4: Daughter / Wider Lexicon Audit
    if results.get("daughter_lexicons"):
        lines.append("## 4. Wider / Daughter Lexicon Sensitivity (6 Extra Dictionaries)")
        lines.append("")
        d_regimes = list(next(iter(results["daughter_lexicons"].values())).keys())
        hdr = "| Daughter Lexicon | " + " | ".join(f"`{rn}`" for rn in d_regimes) + " |"
        sep = "|---|" + "|".join("---" for _ in d_regimes) + "|"
        lines.append(hdr)
        lines.append(sep)
        for fam, rmap in results["daughter_lexicons"].items():
            cells = []
            for rn in d_regimes:
                st = rmap[rn]["phon_stem"]
                ex = rmap[rn]["phon_exact"]
                cells.append(f"St:{st['obs']}/{st['null_mean']:.1f} (Z={st['z']:+.2f}, P={format_p(st['p'])}); Ex:{ex['obs']}/{ex['null_mean']:.1f} (Z={ex['z']:+.2f}, P={format_p(ex['p'])})")
            lines.append(f"| **{fam}** | " + " | ".join(cells) + " |")
        lines.append("")

    lines.append("## 5. Unsupervised Distributional Slot Archetype Counts (5,466 Raw Inscriptions)")
    lines.append("")
    for slot, cnt in sorted(results["unsupervised_slot_counts"].items(), key=lambda kv: -kv[1]):
        lines.append(f"- `{slot}`: **{cnt}** signs")
    lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
