# Gap 1A — External Verbatim Iconography Audit (115 Disjoint Signs, Waves 1–6)

## Headline Findings

- **Dataset built**: `work_data/gap1/external_iconography_115.csv` covers all **115/115** strictly pairwise-disjoint signs across Waves 1–6 (`W1=12, W2=24, W3=8, W4=19, W5=27, W6=25`) matching `work_scripts/reproduce_all_keys.py` and `work_data/key8c/combined_6wave_meta_stats.json`.
- **Source A (External Wells/Mayig Verbatim)**: **105/115 (91.3%)** signs have direct verbatim descriptions in `work_data/sign_shapes.csv` (pulled unmodified from the independent external repo `mayig/indus-valley-script-corpus`, commit `ad2f1e218a34b8c33c57de0d6cb8d99272765bbb`); **+3** additional signs (`320`→`M182`/`P303`, `585`→`M194`/`P288`, `136`→`M38`/`P022`) are recovered verbatim from the same pinned `mayig_commit.zip` via crosswalked M77 ID (**108/115 = 93.9%** total external Mayig/Wells coverage; **94/115** yield non-empty algorithmic `wells_nouns`). Only **7/115** signs (`150, 250, 519, 698, 792, 794, 844`, all in Wave 6) are absent from Mayig.
- **Source B (Primary Mahadevan 1977 PDF + Blind M77 Panel)**: Direct visual inspection of `ivc_sources/Mahadevan_1977_Indus_Script.pdf` (pp. vii–viii, 14–27, 31–35, 785–798) proves **Mahadevan (1977) intentionally publishes NO per-sign verbal pictorial descriptions** for his 417 signs — his Sign List (pp. 32–35) prints drawings and numbers only, while **§11.5 (p. 16)** assigns all 417 signs to **9 verbatim morphological classes** (`I. Human beings` 1–49, `II. Other living beings` 50–85, `III. Strokes and 'numerals'` 86–122, `IV. Other linear signs` 123–203, `V. Triangular signs` 204–235, `VI. Rectangular and rhomboid signs` 236–286, `VII. Curves` 287–327, `VIII. Cups` 328–372, `IX. Ovals and circles` 373–417). Crosswalk + external Mayig JSON maps **114/115 (99.1%)** signs to M77 IDs (only `792` is unmapped). Pairing Mahadevan §11.5 with the pre-existing 2026-11-17 3-rater blind visual consensus on raw M77 drawings (`work_data/pictures/pictures_blind.csv`, created before Keys #2A–#8A) yields concrete blind object consensus on **94/115 (81.7%)** signs and non-empty `m77_nouns` on **114/115 (99.1%)** signs.
- **Honest Provenance Audit of Current Pipeline Picture Glosses (`current_pic_gloss`)**:
  - **42/115 (36.5%)** share at least one **verbatim lemma** directly with external Wells/Mayig text (**32** core 1st/2nd-word match in `sign_shapes.csv`, **10** secondary-word match in `sign_shapes.csv`, **0** via Mayig M77).
  - **21/115 (18.3%)** paraphrase Wells's geometric wording (`Simple U`, `Upside-down heart`, `Tall rectangle`, etc.) in a way that **independently matches** the pre-existing 3-rater blind M77 panel (`cup`, `jar`, `leaf`, `door`, `window`, `comb`, `rake`, `hill`, `tent`, `fork`, `man`, `ladder`).
  - **45/115 (39.1%)** are **pipeline-interpreted departures** where `current_pic_gloss` introduces concrete pictorial interpretations absent verbatim from BOTH Wells/Mayig and the blind M77 panel (e.g., `850` diamond→`eye`, `455` three triangles→`wing/feather`, `460` three triangles→`shoot/sprout`, `630/636` toothed rectangle→`birdcage`, `510` square→`loom`, `679` X with table hat→`roof/shelter`, `167` headphones→`tongs/yoke`, `335/336` M-shape→`trough`, `831` hatched leaf→`blade/feather`).
  - **7/115 (6.1%)** were absent from Wells/Mayig entirely and coded from CISI seal photographs in Wave 6 (**0** matches M77 blind panel, **7** photo-coded only).

## Exact Breakdown by Provenance Flag

| Provenance Flag | Count | Share (N=115) | Meaning |
|---|---:|---:|---|
| `PIPELINE_INTERPRETED_DEPARTURE` | 43 | 37.4% | External `sign_shapes.csv` exists, but `current_pic_gloss` shares 0 verbatim lemmas with Wells or M77 blind consensus |
| `VERBATIM_WELLS_CORE_MATCH` | 32 | 27.8% | 1st or 2nd word in `current_pic_gloss` appears verbatim (lemma) in `sign_shapes.csv` |
| `WELLS_PARAPHRASED_MATCHES_M77_BLIND` | 20 | 17.4% | No verbatim Wells word overlap, but `current_pic_gloss` matches blind 3-rater M77 consensus verbatim |
| `VERBATIM_WELLS_SECONDARY_MATCH` | 10 | 8.7% | 3rd+ word in `current_pic_gloss` appears verbatim (lemma) in `sign_shapes.csv` |
| `MISSING_WELLS_PHOTO_CODED` | 7 | 6.1% | Absent from Mayig/Wells; coded from CISI seal photographs in Wave 6 |
| `MAYIG_M77_PARAPHRASED` | 2 | 1.7% | Missing in `sign_shapes.csv`, recovered via Mayig M77; 0 verbatim lemma overlap |
| `MAYIG_M77_PARAPHRASED_MATCHES_BLIND` | 1 | 0.9% | Missing in `sign_shapes.csv`, recovered via Mayig M77; matches M77 blind consensus |

## Per-Wave Provenance Breakdown

| Wave | N | Verbatim Wells (Core+Sec) | Paraphrase Matches M77 Blind | Pipeline Departure | Missing in `sign_shapes.csv` (Mayig-M77 / Photo) |
|---|---:|---:|---:|---:|---:|
| W1 | 12 | 6 (50%) | 2 (17%) | 3 (25%) | 1 (1 / 0) |
| W2 | 24 | 14 (58%) | 4 (17%) | 6 (25%) | 0 (0 / 0) |
| W3 | 8 | 2 (25%) | 1 (12%) | 4 (50%) | 1 (1 / 0) |
| W4 | 19 | 4 (21%) | 3 (16%) | 12 (63%) | 0 (0 / 0) |
| W5 | 27 | 9 (33%) | 5 (19%) | 13 (48%) | 0 (0 / 0) |
| W6 | 25 | 7 (28%) | 5 (20%) | 5 (20%) | 8 (1 / 7) |

## Primary-Source Verification of `Mahadevan_1977_Indus_Script.pdf`

Direct visual inspection of the scanned ASI Memoir No. 77 (`Mahadevan_1977_Indus_Script.pdf`, 842 PDF pages) established:
- **Contents (PDF p. 8)**: Preface (p. vii), Introduction (pp. 3–27), Sign List (pp. 32–35), Texts (p. 39), Concordance (p. 163), Tables I–IX (pp. 717–780), Appendix I List of Sign Variants (pp. 785–792), Appendix II List of Field Symbols (pp. 793–798).
- **Sign List (pp. 32–35, PDF pp. 43–46; Postscript addendum signs 418–419 on p. 25, PDF p. 36)**: Prints strictly numbered glyph drawings (`1`–`417`) with **zero per-sign verbal pictorial descriptions**.
- **§11.5 Morphological classification of signs (p. 16, PDF p. 27)**: Mahadevan explicitly groups all 417 signs into 9 coarse shape/form categories and warns: *"It needs to be emphasised that the classification is merely conventional and no stress is laid on any identification, even in respect of signs included in the first two categories of 'living beings'."*
- **Appendix II (pp. 793–798)**: Verbal descriptions apply exclusively to seal **field symbols** (unicorn, bull, tiger, kino tree, scenes), not script signs.
- **Crosswalk Audit (`lipi_mahadevan_crosswalk.csv` vs external `mayig_commit.zip`)**:
  - **98/115** signs agree identically between `lipi_mahadevan_crosswalk.csv` and Mayig's external `mahadevan_graphemes` field.
  - **3/115** signs absent from `lipi_mahadevan_crosswalk.csv` were resolved directly from Mayig's external JSON and visually verified on Mahadevan 1977 Sign List pp. 32–33: `347`→`M50` (deer facing right), `098`→`M7` (person with raised arm), `417`→`M172` (opposing pitchforks).
  - **1/115** low-n crosswalk collision was fixed using Mayig's external JSON and visually verified on p. 33: `411` (`Wheat shaft`) → `M168` (crosswalk rank-1 had mapped it to `M328` U-cup on only 3 positions).
  - **2/115** low-n Wave 6 crosswalks (`519`→`M292` on 2 positions; `698`→`M6` on 3 positions) are known noisy alignments from `photo_audit_key8a.csv`; their raw crosswalk IDs are preserved in `m77_id` for full traceability without manual substitution, and Mayig's M77 fallback was deliberately NOT applied to them.
  - **1/115** sign (`792`) is unmapped in both `lipi_mahadevan_crosswalk.csv` and Mayig.

## Complete List of Pipeline-Interpreted Departures (`45` Signs)

These are the exact signs where our Wave 1–6 pipeline's `current_pic_gloss` shares **zero verbatim lemmas** with both external Wells/Mayig text and the pre-existing 3-rater blind M77 consensus. Stripping these away in Agent 1B's blind showdown is the decisive test of Gap 1:

| Wave | ICIT | M77 | Current `pic_gloss` | External Wells/Mayig Verbatim | Algorithmic `wells_nouns` | M77 `m77_nouns` |
|---|---|---|---|---|---|---|
| W1 | `320` | `M182` | `step|stair|ladder|rung|threshold|sill` | [mayig_P303_via_M182] H with two horizontal bars across the middle, with vertical lines dropping down from the crossbar | `bar|crossbar` | `stool|bed|gate|line` |
| W1 | `705` | `M336` | `measure|bushel|threshing|grain|barley` | U with a long vertical stroke inserted into the gap of U | `` | `jar|cup` |
| W1 | `850` | `M261` | `eye|eyes|sight|pupil|vision` | Simple leaf or diamond, possibly rotated 45 degrees | `leaf|diamond` | `rectangle|rhomboid` |
| W1 | `861` | `M267` | `enclosure|courtyard|court|plot|land|field` | Diamond or leaf shape with a small diamond attached to the top | `diamond|leaf` | `house|rectangle|rhomboid` |
| W2 | `231` | `M70` | `pierce|stab|plant|stick|line|stroke` | Fish with a small vertical stroke in the body | `fish|body` | `fish|leaf|animal|body` |
| W2 | `233` | `M72` | `split|halve|divide|cut|slice|cleave|crack` | Fish with a horizontal line through body | `fish|body` | `fish|leaf|animal|body` |
| W2 | `690` | `M149` | `knot|tie|bind|fasten|clasp|link` | Two nested greater-than symbols, touching two nested less-than symbols | `` | `line` |
| W2 | `760` | `M347` | `sprout|shoot|bud|twig|tendril` | U with decorated branching at top | `branch` | `jar|cup` |
| W2 | `817` | `M267` | `eye|seed|kernel|bud|lozenge|sight` | Diamond or leaf shape with a small diamond attached to the top | `diamond|leaf` | `house|rectangle|rhomboid` |
| W2 | `920` | `M293` | `moon|crescent|lunar|arc` | Right parenthesis with small leaf at middle | `leaf` | `curve` |
| W3 | `435` | `M130` | `hook|prong|fork|peg|spike|barbed` | Vertical line with diagonal going down from top right, diagonal going up from bottom left | `` | `line` |
| W3 | `440` | `M127` | `corner|angle|nook|crook|elbow` | Rectangle, but with bottom line missing, and bottom-half of left line missing (like backward greek capital gamma with a prominent serif) | `rectangle` | `line` |
| W3 | `527` | `M254` | `crossbar|bolt|latch|plank|panel|hinge` | Small box with horizontal hatching, vertical lines coming from top left and bottom right corners | `box|hatch|corner` | `ladder|rectangle|rhomboid` |
| W3 | `692` | `M150` | `cross|intersect|transverse|criss` | An X but drawn in outline | `` | `line` |
| W4 | `104` | `M41` | `leap|skip|jump|stride|dance` | Person with a half-height caret coming off the right foot | `person|caret|foot` | `man|hill|human|body` |
| W4 | `165` | `M319` | `bend|curve|hump|snail|spiral` | A left and right paren connected only at the top, with the left paren swooping upward into the center from the bottom | `` | `leaf|curve` |
| W4 | `171` | `M409` | `hang|suspend|swing|yoke|pendulum` | Capital 'T' with a small leaf oriented vertically attached to both sides of the top bar | `leaf|bar` | `tree|oval|circle` |
| W4 | `335` | `M192` | `trough|basin|frame|double|rack` | M with the bottom of the legs connected by a horizontal line, and vertical lines connected at midpoint by horizontal line | `leg` | `cup|box|line` |
| W4 | `350` | `M175` | `stall|manger|fence|harrow|rake` | Horizontal line with multiple lines out the top, lines or U out the bottom | `` | `fork|line` |
| W4 | `455` | `M233` | `wing|tail|feather|butterfly|plume` | Three triangles, one large isocoles pointing right on left, two small on right, all linked at the point of the left triangle | `triangle|point` | `triangle` |
| W4 | `460` | `M230` | `shoot|sprout|thorn|shrub|spike` | Three tall, thin isoceles triangles | `triangle` | `hill|triangle` |
| W4 | `480` | `M134` | `point|sharp|wedge|cone|peak` | Tall, slightly narrow caret (mountain motif) | `caret|mountain` | `hill|roof|line` |
| W4 | `482` | `M135` | `mountain|hill|peak|sharpness|apex` | Tall caret drawn in outline, with diamond inscribed at the point | `caret|diamond|point` | `roof|line` |
| W4 | `630` | `M244` | `birdcage|coop|cage|pen|nest|hive` | Rectangle, taller than wide, with vertical strokes for teeth inside on top and bottom | `rectangle|tooth` | `rectangle|rhomboid` |
| W4 | `645` | `M137` | `cross|intersect|scissors|diagonal` | An 'X' with no decoration | `` | `line` |
| W4 | `831` | `M379` | `blade|wing|feather|quill|plume` | Leaf with diagonal-stroke central decoration | `leaf` | `oval|circle` |
| W5 | `065` | `M125` | `hook|peg|twig|branch|thorn|barb` | Vertical stroke with a small slightly downward horizontal stroke at the left middle | `` | `line` |
| W5 | `167` | `M321` | `tongs|yoke|handle|arch|loop|ring` | The 'headphones' motif. Upside down U with small cirles on each end | `headphone|circle` | `leaf|curve` |
| W5 | `315` | `M186` | `stool|cot|bench|portal|table|altar` | Large 'H', possibly with top points connected by horizontal bar | `point|bar` | `ladder|line` |
| W5 | `321` | `M183` | `ladder|loom|comb|bench|harrow|rack` | H with two horizontal bars across the middle, with vertical lines dropping down from the crossbar. All connected by a short diagonal to a tall vertical stroke on left | `bar|crossbar` | `line` |
| W5 | `336` | `M193` | `trough|basin|cradle|basket|bin|rack` | M with the bottom of the legs connected by horizontal lines, and vertical line decoration | `leg` | `line` |
| W5 | `468` | `M178` | `plough|hoe|mattock|pickaxe|fork|spade` | A with right leg only partially formed, possibly with pitchfork foot on right | `leg|pitchfork|foot` | `tent|comb|line` |
| W5 | `484` | `M136` | `mountain|peak|hill|wedge|cone|point` | Tall caret drawn in outline, with hatching throughout | `caret|hatch` | `ladder|roof|line` |
| W5 | `510` | `M253` | `loom|frame|lattice|window|cage` | Square in middle, possibly with horizontal lines across, and lines coming from top and bottom | `square` | `rectangle|rhomboid` |
| W5 | `565` | `M224` | `pincers|tongs|fork|trident|claw|shears` | X with vertical connection on left two tips, right tips both have a slight vertical line toward each other, and three lines off the tip away from each other. Line with three downward lines coming off left | `` | `rake|arrow|comb|triangle` |
| W5 | `636` | `M244` | `birdcage|coop|cage|pen|box|bin` | Rectangle, taller than wide, with vertical strokes for teeth inside on top and bottom | `rectangle|tooth` | `rectangle|rhomboid` |
| W5 | `679` | `M139` | `roof|shelter|shed|hut|cover|canopy` | An 'X' with a 'table' hat | `table|hat` | `line` |
| W5 | `906` | `M303` | `pair|twin|double|arc|crescent|shell` | Right parenthesis next to left parenthesis | `` | `bow|curve` |
| W5 | `921` | `M301` | `crescent|moon|horn|sickle|ear|curve` | Left parenthesis with small semicircle against the very middle | `semicircle` | `bow|curve` |
| W6 | `064` | `M161` | `fork|branch|twig|prong|bough` | Singly, symetrically bifurcated tall vertical stroke | `bifurcate` | `tree|line` |
| W6 | `111` | `M32` | `jar|pot|vessel|bearer|pitcher` | Person with U | `person` | `man|cup|human|body` |
| W6 | `136` | `M38` | `yoke|porter|pole|burden|carrier` | [mayig_P022_via_M38] Person with pitchfork head across waist | `person|pitchfork|head|waist` | `man|comb|rake|human|body` |
| W6 | `204` | `M56` | `crab|spider|scorpion|beetle|insect` | Two stacked leaves, with lines coming away on the right of each leaf | `leaf` | `fish|animal|body` |
| W6 | `285` | `M395` | `crest|tuft|comb|plume|peacock` | Oval with several short strokes coming off the bottom, and a very small tree-like shape at the top. | `oval|tree` | `rake|brush|oval|circle` |
| W6 | `504` | `M206` | `tent|roof|canopy|hut|wedge` | Horizontally striped isocolese triange, with serifed T on top | `stripe|triangle` | `tree|hill|triangle` |

## Algorithmic Noun Extraction Rules (Zero Dravidian Guidance)

To guarantee zero coder bias in `wells_nouns`:
1. Only tokens literally present in `wells_verbatim_desc` are retained (zero external synonyms added).
2. Three literal spelling typos in Mayig's raw CSV (`cirles`→`circle`, `triange`→`triangle`, `pitckfork`→`pitchfork`) and regular English inflections/plurals (`spokes`→`spoke`, `leaves`→`leaf`, `teeth`→`tooth`, `burdens`→`burden`) are normalized.
3. Closed-class English stopwords, spatial/layout adjectives (`tall`, `small`, `left`, `right`, `vertical`, `horizontal`, `diagonal`, `inside`, `two`, `three`), single-letter ASCII metaphors (`U`, `X`, `H`, `M`, `T`), and catalogue meta-words (`symbol`, `motif`, `decoration`, `line`, `stroke`, `parenthesis`) are stripped.
4. For `m77_nouns`, the pre-existing 2026-11-17 3-rater blind M77 agreed nouns (`work_data/pictures/pictures_blind.csv`) are combined with Mahadevan 1977 §11.5's verbatim morphological class head-noun(s), with both components separately parseable inside `mahadevan_1977_desc`.
