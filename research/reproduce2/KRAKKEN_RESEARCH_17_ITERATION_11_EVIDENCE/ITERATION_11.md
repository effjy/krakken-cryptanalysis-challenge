
---

## Iteration 11 — Adversarial single-byte predictor search (2026-11-28)

### 17.57 — Scope and prospective design

The penultimate iteration follows the frozen roadmap: try to falsify the ideal-reference working hypothesis by selecting the strongest apparent predictors, then validate them on independent bases. Read the prior ledger and original scalar C/H; use unchanged source pins `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6` (C), `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c` (H). This extends iteration 4 from one direction and individual coordinate selection to many directions, every nonzero parity within each byte, and fitted balanced arbitrary byte classifiers. It is not a comprehensive search over input differences, full-state masks, or nonlinear attacks.

| ID | Result | Classification |
|---|---|---|
| R17-ADV-BYTE-034 | Exhaustive byte-local parity search over 24 selected directions at all eight depths | Adaptive discovery, descriptive |
| R17-ADV-TABLE-035 | Balanced 128-of-256 value classifiers, fit over all 256 output bytes per direction | Adaptive nonlinear discovery, descriptive |
| R17-ADV-HOLDOUT-036 | Frozen winners tested on fresh independent bases and matched independently selected ideal-reference winners | Prospective statistical experiment |

For each nonzero direction d define D_r(x)=P_r(x) XOR P_r(x XOR d). Directions: inherited unrestricted R1 DL control (iteration 4), H159 family 18 without conditioning (iteration 6), 16 evenly spaced H159 single-bit directions at floor(i*1272/16), three unrestricted two-bit directions, and three unrestricted dense random directions. H159 embedding is 159 bytes, 0x86, then 96 zero bytes. Each direction has 512 independent OS-random bases, identical across depths. Random selection of two-bit directions uses a NumPy PRNG seeded with OS entropy; final directions are saved. No claim of uniform sampling of all possible directions. Per depth search 24*256*255=1,566,720 byte parity masks; choose predicted parity sign from the same data. In parallel fit a balanced classifier for each of 24*256=6,144 direction/byte pairs: accept the 128 most frequent byte values, ties lowest value. This class includes affine and nonlinear functions; no requirement that the winner be nonlinear. Select maximum training success independently for each depth/class with frozen deterministic tie rules. The Walsh transform of the 256-bin byte histogram computes all byte-mask scores exactly. For balanced tables, choosing the 128 most frequent values maximizes empirical success among all balanced classifiers for that byte. Training scores are deliberately optimized and are not p-values.

The ideal training reference consists of independent uniform full-state differences at each depth; independently run the same search on it. Freeze winners.json and training outputs before drawing any validation inputs (FREEZE.sha256). For each actual winner draw 16,384 fresh bases from the corresponding input domain and use original P_r API, record selected output byte. Independently selected ideal winners receive fresh uniform bytes. All actual queries across training and validation (548,864 distinct states, counting each distinct state once across training depths) checked distinct. For an ideal permutation, iid full outputs can be coupled to lazy-sampled distinct outputs until an output repeats, including adaptive queries; independent ideal differences are uniform in the iid version. Conservative union bound across eight depths <=8*C(548864,2)/2^2048 < 2^-2007, conditional on independent uniform OS draws and with no reused queries. Uniqueness checks passed; the tiny input repeat probability under the generated distributions is not part of the output coupling bound. This is an iid projected reference, not a complete retained ideal oracle transcript; independent ideal references at each depth. Actual results need not be independent across depths.

Primary held-out test: fixed predictor success p=1/2 under the ideal null, one-sided exact binomial upper tail, threshold .01/16=0.000625 per model. This explicitly tests survival of the training-selected sign, not retrospective sign flips. Secondary two-sided sensitivity check was added after validation and is labeled post hoc. Per-model simultaneous 99% Hoeffding half-width sqrt(log(3200)/(2*16384))=0.01569409147 for the selected predictors' actual success probabilities under independent base sampling; individual exact 95% Clopper–Pearson intervals also saved. These do not cover unselected candidates. No optional stopping or validation-driven selection.

### 17.58 — Results

Each cell gives training successes /512, then held-out successes /16384.

| r | Actual parity | Actual balanced table | Ideal parity | Ideal balanced table |
|---:|---:|---:|---:|---:|
| 1 | 512 → 16384 | 512 → 16384 | 312 → 8243 | 423 → 8191 |
| 2 | 310 → 8072 | 422 → 8183 | 311 → 8223 | 423 → 8198 |
| 3 | 312 → 8130 | 418 → 8201 | 316 → 8315 | 418 → 8235 |
| 4 | 317 → 8263 | 421 → 8123 | 316 → 8323 | 419 → 8006 |
| 5 | 316 → 8163 | 423 → 8234 | 318 → 8232 | 420 → 8124 |
| 6 | 311 → 8137 | 421 → 8257 | 311 → 8179 | 422 → 8185 |
| 7 | 310 → 8147 | 422 → 8303 | 314 → 8219 | 421 → 8177 |
| 8 | 315 → 8195 | 419 → 8146 | 314 → 8163 | 421 → 8211 |

Both actual R1 winners achieved 16384/16384 on fresh bases (exact one-sided p=2^-16384; floating-point value underflows). They use the inherited control direction, byte 0. Historical bit0 control produced zero one-bits in 512 training differences. This is a positive control and sample result, not a new universal R1 theorem. All 14 later-round actual tests and all 16 ideal tests nonrejecting after correction. The post hoc two-sided sensitivity check also flags only the two R1 actual winners. Minimum actual later-round one-sided p=0.0421215694 (R7 table); minimum ideal later-round p=0.0207202610. No significant later-round deviation detected. R2–R8 table training success around 82%, yet held-out accuracy around 50%, illustrating strong overfitting in both actual and random reference data. R8 parity winner H159 bit 318, output byte 99; R8 table winner H159 bit 556, output byte 73 (zero-based indices). R8 actual parity 8195/16384=0.5001831055 (one-sided p=.4844203585, individual exact 95% interval [.4924970,.5078691]); R8 actual table 8146/16384=.4971923828 (p=.7662524616, interval [.4895069,.5048788]). Reference parity 8163/16384=.4982299805 and table 8211/16384=.5011596680. Neither R8 winner generalizes to detectable predictive advantage. Full candidate definitions and counts retained. The experiment cannot detect arbitrary small biases, or guarantee absence of stronger predictors in any untested direction or mask; no security-bit inference.

### 17.59 — Assurance, audit correction and checkpoint

12,288 training pairs, 262,144 held-out actual pairs; 548,864 distinct primary actual states; 196,608 training plus 2,359,296 held-out complete indexed round applications (2,555,904 total, excluding controls/replays). 12,533,760 distinct direction/byte/mask/depth parity candidates (sign selected), 49,152 fitted balanced table candidates per model. Reference same count of training/validation observations. Training direct layers checked against public API on 384 full outputs. Held-out uses public API. 1,024 held-out selected bytes reproduced by Clang. Independent Python audit recomputes all 32 selected predictor training and held-out counts using explicit bitwise parity and verifies balance; independently checks primary flags and post hoc two-sided results. Not an independent full search implementation or external peer review.

**Corrected analysis bug:** initial analyze.py compared full population count of a masked byte to a 0/1 parity prediction instead of reducing modulo 2. This produced erroneous held-out parity counts, including for the ideal controls. Corrected before final reporting; all frozen winners, input bytes, measured output bytes and planned tests unchanged. The original erroneous script/results are retained as `*_initial_bug.*`, explicitly invalid and not evidence. Corrected parity counts independently verified with an explicit per-bit loop in audit.py. Table counts unaffected. No source changes. Evidence zip includes frozen protocol, original C/H, raw training and held-out data, winner definitions, checksums, corrected and invalid audit trail, and reproduction scripts.

Checkpoint: iteration 11 of planned 12 complete; next ID 037. Iteration 12 is final synthesis and audit, not a promise of proof: reconcile all historical positive controls (including exact R2 rotational/DDT, reported R3 partial observations and all-depth related-schedule conjugacy), scope exact finite-witness theorems, quantify statistical sensitivity, separate conditional ideal-sponge bounds from unproven concrete security, record archive provenance and open problems. No significant fixed-production R8 deviation identified by Research 17 tests to date; this is not global indistinguishability. Preserve living ledger and evidence ZIPs.

