# Krakken research 17 — Ideal-permutation comparative study (KIPCS)

**28 November 2026 — iteration 1, completed.** Living ledger for the original, unchanged Krakken-2048 permutation, including its eight-round H159 digest. Append new iterations to this same file, with new permanent `R17-*` result IDs; preserve earlier results, assumptions, and evidence. Do not replace an old statement silently. No modification of Research 01–16 or of the cryptographic implementation is authorized by this study.

## 17.1 — Research objective and initial verdict

The purpose is to measure how the actual Krakken permutation differs from an ideal uniformly sampled 2048-bit permutation under defined cryptanalytic observations. The study is inspired by the hermetic sponge strategy: compare concrete propagation and structural properties to the random-permutation reference rather than treating statistical randomness tests as proofs of security. See the [Keccak team's sponge discussion](https://keccak.team/sponge_duplex.html) and [zero-sum note](https://keccak.team/2010/zero_sum_note.html).

**First result:** on the fixed 17-dimensional H159 family of Research 02 theorem -039, the exact eight-round differential-table minimum, maximum and worst row total-variation distance all lie within the range observed in **32 independently generated random reference projections**. On the 22-dimensional family of theorem -036, one fresh reference projection has a minimum identical to Krakken's, a slightly larger maximum, and a very similar worst-row TV. In total, **2,147,475,200 random-reference DDT cells** were examined exactly. The results give positive comparative evidence of random-like projected endpoint differential behavior, not merely closeness to a uniform vector or a NIST pass.

**Critical negative control:** the archived one-round results also fall within the 17D control ranges even though a separate exact integral distinguisher is known for one round. Thus these observables alone cannot identify an adequate number of rounds or certify overall security. There is no contradiction: different tests detect different structures.

| Result ID | New statement | Evidence class |
|---|---|---|
| R17-IDEAL-PROJ-001 | On q distinct inputs, iid uniform 8-bit reference values approximate the projected ideal 2048-bit permutation with transcript TV error at most q(q-1)/2^2049 | Analytic coupling theorem |
| R17-DDT-NULL-002 | For a random projection on a 2^k input cube, each nonzero-direction DDT cell is twice a Binomial(2^(k-1), 1/256) count; fixed-row mean TV and exceedance expectation follow exactly | Analytic theorem in reference model |
| R17-DDT17-COMP-003 | All three archived R8 DDT statistics fall inside 32 complete random reference DDT ranges, with descriptive two-sided rank values 0.909, 0.364, 0.667 | New reference computation, inherited Krakken results |
| R17-DDT22-COMP-004 | Direct matched 22D reference comparison: min 15308 in both; max 17464 vs 17564; maximum TV 0.0055890083 vs 0.0055594444 | New reference computation, inherited Krakken results; one reference |
| R17-DDT-LIMIT-005 | R1 is also typical by these three 17D statistics, despite the exact -020 integral distinguisher | Negative-control interpretation, inherited theorem and new reference computation |

No security bits, universal eight-round DP/linear hull ceiling, all-observable equivalence, or formal attack-work lower bound are claimed. The next unused ID is R17-006 (choose a descriptive prefix when assigning it).

## 17.2 — Scope, provenance and what was available

All 16 preceding ledger files are present, with SHA-256 fingerprints in `LEDGER_INPUTS.sha256` in the companion evidence package. The first comparison uses the following specifically identified prior results (Research 02):

- `WORK-DIFF-H159-R8-CUBE22-8BIT-036`: one fixed 22D affine family, SplitMix64 baseline seed `0x5A7C0C0A611BE291`, first 22 message bits vary, remaining 1250 bits fixed. H159 inputs are exactly 159 message bytes, followed by 0x86 and 96 zero capacity bytes. Projection coordinates `[11,94,139,210,0,52,128,242]`, in that order. All 1,073,741,568 entries were recorded previously, using one complete integer-FWHT algorithm plus partial independent direct and source checks.
- `WORK-DIFF-H159-R1R2R8-REFERENCE8-039`: fixed 17D reference subfamily, varying bits 0..16, same projection, at indexed depths 1, 2 and 8. All 33,554,176 cells per depth previously computed by two complete exact algorithms, plus source and direct-histogram checks.
- `WORK-DIST-REDUCED-R1-020` and `WORK-INT-VALID159-CUBE12-017`: existing reduced-round integral distinguisher, used as negative-control context in §17.7.
- `WORK-DIFF-H159-R8-MULTIFAMILY-8BIT-037`: existing five-family 17D result. Its global aggregate extrema are **not** substituted for the single-family -039 numbers; multiple families may overlap and require a matched sampling design of their own.

Original scalar C/H fingerprints recorded by -036:

```
krakken.c  4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6
krakken.h  83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c
```

**Availability boundary:** only the ledger texts, not the C/H files, original digest/projection data or previous reproducer packages, were supplied for this iteration. We reopened the precise theorem entries and inherited their recorded results; no fresh Krakken evaluation, source-level certificate verification or rerun of the prior SAT campaigns occurred. The new computations concern the reference side only. Neither the source files nor older ledgers were changed. This is not an external independent review.

## 17.3 — R17-IDEAL-PROJ-001: an ideal reference without an impossible codebook

Let M=2^2048, and choose P uniformly from the M! permutations on the state space. For distinct queried inputs x_1,...,x_q, the ordered output tuple (P(x_1),...,P(x_q)) is uniform over ordered q-tuples of distinct states. A general exact simulator can lazily sample a uniform unused output for each new input; maintain forward and inverse maps, and do the symmetric procedure for new inverse queries. This is an ideal oracle under a perfect randomness source. An OS CSPRNG provides a practical, not mathematically perfect, source.

For this forward-only study, we need only eight selected output bits at each of q distinct inputs. Let Z_i be independent uniform full states. Conditional on all Z_i being distinct, the joint distribution is exactly that of the ideal permutation outputs. By a union bound the probability of a repeated Z_i is at most binom(q,2)/M. The coupling inequality and deterministic projection then give

```
TV(Law(proj(P(x_1)),...,proj(P(x_q))), Uniform({0,...,255})^q)
    <= q(q-1)/2^2049.
```

Thus directly generating q iid uniform bytes is enough for this entire projected experiment, including all dependencies among differential rows. For q=2^17 the bound is <2^-2015 per reference; for q=2^22 it is <2^-2005. Across all 33 reference instances in this iteration, their combined ideal-model coupling error is <2^-2004. These bounds assume independent uniform random source bits; OS randomness is the practical implementation assumption, not a proof of entropy. No need to generate or retain the remaining 2040 output bits for this particular forward-only observable. Repeated projected bytes are permitted and necessary; they do NOT violate full-state injectivity.

This result does not turn the byte tables into actual full-state permutation oracles. They cannot be used for inverse queries, full-state comparisons or adaptive mixed forward/inverse attacks. Those require the full lazy-sampling simulator.

For reference, the exact output-XOR distribution for distinct full-state inputs has mass 1/(M-1) at each nonzero state difference and zero at the all-zero difference. The ideal eight-bit projected XOR has probabilities (2^2040-1)/(M-1) at zero and 2^2040/(M-1) at each nonzero target. The difference from 1/256 is negligible at this width, but the exact distinction is preserved in the model.

### Public permutation versus a conventional keyed PRP

A fixed, public Krakken function is trivially recognizable by evaluating it on a known input. A conventional secret-key PRP security experiment therefore cannot be directly applied to the public permutation itself. This study instead compares pre-specified structural observables, and ultimately attacks with meaningful query/time/memory costs, to the ideal reference. “Random-like under a specified test” is the intended statement, not literal equality of probability distributions for an identified deterministic function. Neither a small observed TV on a projection nor non-rejection of a statistical test proves ideality or the concrete security of the sponge.

## 17.4 — R17-DDT-NULL-002: exact random-projection differential baseline

Let n=2^k, m=n/2, B=256, and let Y:GF(2)^k -> GF(2)^8 be an iid uniform random function. For each nonzero d and target b define

```
N(d,b) = #{x : Y(x) XOR Y(x XOR d) = b}.
T(d) = (1/(2n)) sum_b |N(d,b) - n/B|.
S_min = min_(d!=0,b) N(d,b)
S_max = max_(d!=0,b) N(d,b)
S_TV  = max_(d!=0) T(d).
```

For a fixed nonzero d the domain is partitioned into m unordered pairs. All pairs use disjoint independent Y values; the pair XORs are iid uniform in GF(2)^8. Consequently the vector N(d,·)/2 is exactly Multinomial(m;1/B,...,1/B). In particular N(d,b)=2X, X~Binomial(m,p=1/B). Rows for different d are **not independent**, since they reuse the same Y values.

```
E[N(d,b)] = n/B
SD[N(d,b)] = 2 sqrt(m p (1-p)).
```

The expected fixed-row TV is B/(2m) times E|X-mp|. For integer mp, split the expectation at mp, and use x Pr(X=x)=mp Pr(Bin(m-1,p)=x-1). This gives E|X-mp|=2mp(1-p)Pr(Bin(m-1,p)=mp). Hence

```
E[T(d)] = (1-p) Pr(Bin(m-1,p)=mp).
```

| k | n | Mean cell count | Cell SD | Expected fixed-row TV |
|---:|---:|---:|---:|---:|
| 17 | 131072 | 512 | 31.93743885 | 0.02487704643 |
| 22 | 4194304 | 16384 | 180.66543665 | 0.00439906910 |

The expected **maximum** TV is not the expected fixed-row TV. Likewise, observing a six-standard-deviation cell is not surprising merely because it is a six-sigma cell: there are over a billion cells in a 22D scan. For threshold L (low) or H (high), with D=(n-1)B,

```
E[# cells N<=L] = D Pr(Bin(m,p)<=floor(L/2))
E[# cells N>=H] = D Pr(Bin(m,p)>=ceil(H/2)).
```

These expectations hold without assuming independence between cells or rows. They are also union upper bounds for the corresponding existence events, capped at 1; they are not the exact probability of global extrema. Binomial tail numbers here are numerical evaluations using SciPy, not new exact rational tail certificates. In the 22D case, for the observed Krakken low/high thresholds:

| Threshold | Per-cell probability | Expected number of cells at least as extreme |
|---|---:|---:|
| N <= 15308 | 8.9928113e-10 | 0.9655955 |
| N >= 17464 | 1.7042130e-9 | 1.8298843 |

These are order-one expected exceedance counts, so the extrema are on a plausible random scale. The lower-tail union bound is ~0.966 and the upper-tail bound is vacuous. This is **not** a calibrated global goodness-of-fit p-value. Use whole-table simulations rather than pretending the D cells are independent.

## 17.5 — R17-DDT17-COMP-003: 32 complete reference tables

### Protocol and method

The design record `DESIGN.md` was written before obtaining the first reference bytes. Draw 32 independent arrays of 131072 bytes from `/dev/urandom`, preserve all bytes (`refs17.bin`), no rejection or selection. Analyze each with the same projected DDT definitions as -039. The Krakken observations and their metrics were already known, so this is a retrospective matched comparison, not prospective validation on a held-out Krakken experiment.

The C++ implementation uses character autocorrelations. For s in GF(2)^8 define g_s(x)=(-1)^(s·Y(x)). Let W be the unnormalized integer Walsh-Hadamard transform. Then

```
C_s(d) = W((W(g_s))^2)(d)/n
N(d,b) = (1/256) sum_s (-1)^(s·b) C_s(d).
```

The s=0 correlation is n. The code uses int64 for the input transforms and squared spectra, checks divisibility, stores nonzero-direction correlations as checked int16, and inverts the output-character transform using int32. All DDT entries are checked for integer divisibility, nonnegativity and evenness, and all rows for sum n. It directly checks six histograms per reference, including the minimum, maximum and TV witnesses. An additional independent Python/NumPy implementation rechecks those histograms and extrema, not the whole DDT.

**Completed:** 32 × 131071 × 256 = **1,073,733,632** exact random-reference entries; 192 direct histogram checks in each implementation. No failed run or omitted reference. The OS-random inputs are retained and replay is deterministic. Reference computations finished with exit status 0.

### Results

The maximum TV is shown as the integer maximum L1 deviation, with denominator 2n=262144. All three metrics refer to global extrema over every nonzero difference and all 256 targets, not a selected individual row.

| Statistic | Random reference range (32) | Median | Mean | Krakken R1 | Krakken R2 | Krakken R8 |
|---|---:|---:|---:|---:|---:|---:|
| S_min | 330–356 | 347 | 345.4375 | 356 | 344 | **344** |
| S_max | 686–740 | 697 | 699.8125 | 698 | 692 | **690** |
| 2n S_TV | 7812–8140 | 7904 | 7937.125 | 7976 | 7868 | **7960** |
| S_TV | 0.02980042–0.03105164 | 0.03015137 | 0.03027773 | 0.03042603 | 0.03001404 | **0.03036499** |

**R8 is within the sampled random-reference range on all three measures.** Its maximum bucket count is relatively low within the controls but not exceptionally so in this sample. Krakken does not merely have a small deviation from the uniform mean; these finite-domain deviations are of the same size as those of independent random projections.

A descriptive two-sided Monte Carlo rank score is `min(1, 2(1+min(#refs<=obs,#refs>=obs))/(32+1))`. Including ties in both tails is conservative. Under exchangeability and a prospectively fixed statistic it gives a conservative rank-test p-value. Here the old Krakken results were known first, so the scores are reported as exploratory diagnostics, not an unconditional formal test of randomness. Dependence among the three statistics does not justify combining them as independent tests.

| Statistic | R8 value | # refs <= | # refs >= | Two-sided rank score |
|---|---:|---:|---:|---:|
| S_min | 344 | 14 | 23 | 0.909091 |
| S_max | 690 | 5 | 29 | 0.363636 |
| 2n S_TV | 7960 | 22 | 10 | 0.666667 |

The lowest possible two-sided score with 32 controls is 2/33=0.060606, so the experiment is too small for a nonrandomized 5% two-sided rejection, even for a single statistic. Bonferroni across three observables would require still more controls. These ranks are **not** probabilities that Krakken is ideal. They show no unusual position in this particular reference sample. The complete reference data, all 32 result rows and the exploratory R1/R2 rank scores are in the evidence package.

## 17.6 — R17-DDT22-COMP-004: direct billion-entry matched reference

After the 17D panel, a second design record `DESIGN_22.md` was written before drawing a new independent 4194304-byte table. This single additional reference was chosen to match the existing -036 theorem, not because of a selected favorable draw. All reference data and results were retained, without rerolling. This is a one-reference comparison, not a calibrated significance test.

**Completed:** the new reference analyzed all 4194303 nonzero input differences, each with all 256 possible targets, for **1,073,741,568 exact entries**. Same FWHT implementation, row invariants and six direct histogram checks as above; independent NumPy witness checks pass. The run exited with status 0.

| Metric | Krakken R8 (archived -036) | Random reference 22D (new) |
|---|---:|---:|
| Minimum cell count | **15308** | **15308** |
| Maximum cell count | **17464** | **17564** |
| Ideal expected cell count | 16384 | 16384 |
| Worst row L1 numerator | 46884 | 46636 |
| Worst row TV | **0.005589008331298828** | **0.005559444427490234** |
| Impossible projected differential entries | 0 | 0 |

The two worst-row TV values differ by only 248/8388608 = 0.00002956390380859375, or 0.0029564 percentage points. The maximum count differs by 100, about 0.55 individual-cell standard deviations, and the minimum is identical. The reference's extrema occurred at directions 2433682 (min), 1690582 (max) and 2061829 (TV), different from the recorded Krakken directions 989310, 1913404 and 2777555 respectively. Matching the numeric minimum is descriptive, not evidence that the tables coincide.

**Interpretation:** the biggest existing projected differential experiment now has a directly matched fresh random control. Both display comparable fluctuations around uniformity; the reference has slightly higher maximum cell count and Krakken slightly higher worst TV. This provides meaningful evidence for the hypothesis that Krakken behaves like an ideal permutation **under these particular projected differential statistics**, on this particular finite message family. One reference cannot establish how typical those deviations are across ideal permutations. A prospective comparison with many independent references and more statistics is needed for stronger calibrated statements.

Across both panels the reference campaign generated 8,388,608 projected output bytes and evaluated 2,147,475,200 DDT cells. These cells are dependent and are not that many independent cryptographic observations. No Krakken hash calls were performed in this iteration.

## 17.7 — R17-DDT-LIMIT-005: a decisive warning from the reduced-round control

All R1 and R2 -039 measurements also fall within the 32-control ranges. Yet `WORK-DIST-REDUCED-R1-020` gives a 4096-query distinguisher using 25 independent universally balanced full-state parities on a specified 12D H159 cube at R1. By the same ideal-permutation coupling argument its ideal acceptance probability is at most 2^-25 + 4096*4095/2^2049, whereas actual R1 accepts with probability one. The digest-visible one-dimensional mask gives advantage 1/2 against the ideal digest-function model (up to negligible permutation projection correction when using the ideal permutation). That inherited theorem is not re-proved here.

Thus a genuinely distinguishable reduced-round construction can show random-like behavior on all three of these DDT summaries. This makes a useful negative control: the experiment is detecting a specific property, not arbitrary deviations from ideality. We must retain positive reduced-round distinguishers and use them to design more sensitive tests. No conclusion that R1 is as secure as R8 follows from the table. No conclusion about R3–R7 is available from the matched -039 data; those depths must be evaluated when sources are supplied.

## 17.8 — Present scientific position and next iterations

| Question | Status after iteration 1 |
|---|---|
| Are the existing projected R8 DDT fluctuations on the scale of actual random controls? | **Yes, in both completed comparisons.** |
| Can we assign a distance to a concrete observable? | Yes: exact finite-family worst TV values; matched reference metrics and analytical baseline. |
| Have we measured full-state, unrestricted R8 differential behavior against an ideal oracle? | No. |
| Are the matched statistics sensitive to all reduced-round weaknesses? | No; the R1 negative-control result demonstrates the limitation. |
| Can we assert an overall indistinguishability advantage or 128/256-bit security? | No. |

**Priority for iteration 2:** source-pinned prospective comparative research. Required inputs: original scalar `krakken.c`/`krakken.h` (preferably the reference evaluator and inverse API) and, if available, original -036/-039 compact projection archives. The actual cryptographic implementation must remain unchanged. Record source fingerprints before executing. If sources are not available, further analytic or archive-based work remains possible, but must be identified as such.

1. Build full lazy-sampling reference with forward/inverse consistency checks. For fixed distinct forward queries use a coupling-backed iid full-state simulator where convenient. Establish reproducible sample protocols with retained raw data. No use of SHAKE/AES as a claim of a truly ideal permutation; those may be separately labeled practical controls.
2. Use exact same chosen inputs for depths R1–R8, including the known integral distinguisher as a positive detection control, the identity as a gross failure control, and ideal references as the null. Include unrestricted states and H159 separately. Quantify full-state endpoint and 256-bit digest observations without confusing them.
3. Compare higher-order derivative masks, rotational defects, differential-linear parity statistics and forward/inverse structure, with chosen-input tests informed by Research 01–16. Keep development and held-out datasets separate; predeclare statistics, sample sizes, multiplicity rules, and stopping conditions. Report positive findings and null results.
4. Expand the 22D DDT reference panel if justified, and test whole-distribution properties (row extrema, histograms of extrema, moments, mask selection) rather than just three summaries. More reference tables should be chosen for statistical power, not after inspecting favorable draws. For R1–R8 comparisons use depth-specific measurements and account for correlated tests.
5. For each potential structural distinguisher record ideal acceptance, Krakken acceptance, advantage, queries, computation and memory. Distinguish attack against the unrestricted permutation from attack on the H159 hash or general sponge. Maintain a separate practical comparator (e.g. Keccak-f[1600]) only with width/domain-normalized tests; it is not the ideal reference.

The project should converge toward precise comparative claims with stated observables and attack budgets, not a universal percentage of “ideality”. The present verdict is positive **within the tested domains**, and the research remains open. No promise of autonomous or background execution is implied; each subsequent iteration is performed and recorded when requested.

## 17.9 — Reproduction and evidence index

Companion archive: `KRAKKEN_RESEARCH_17_EVIDENCE.zip`. Its contents include both protocol records, `ddt.cpp`, `audit.py`, the exact retained random bytes `refs17.bin`/`refs22.bin`, all result CSVs, summary JSON, run statuses and logs, SHA-256 manifest, prior-ledger fingerprint list and `REPRODUCE.md`. The archive requires no fresh random bytes to reproduce the reported controls. The C++ code checks every row; the independent NumPy audit performs 198 direct histogram checks, including all extrema witnesses. It is not a second full-domain algorithm. No externally verified certificate or source replay is represented.

**Iteration 1 complete. Next iteration appends to this file.**

---

## 17.10 — Iteration 2 (28 November 2026): source-pinned positive-control distinguishers across R1–R8

**New source availability:** the original scalar C/H are now supplied; their SHA-256 fingerprints match §17.2 exactly. No source modification or lookup-table acceleration was made. The code calls the original indexed layers in the order of the original `krakken_permute_scalar_rounds` API. A direct original-prefix replay separately verifies selected complete observations. The prior iteration and its evidence remain intact.

**Result:** both known R1 structural distinguishers detect R1 very strongly on fresh inputs. None of the 28 predefined R2–R8 primary tests rejects the ideal reference at the fixed familywise 1% threshold. This is a positive comparative result for the tested observations only. In addition, all 2048 individual coordinate integral parities and all 2048 individual corrected rotational defect bits take both values on the retained finite samples at each depth R2–R8; this deterministically excludes universal constant single-coordinate relations in these two specific families, not arbitrary masks or small biases.

### Historical scope clarification

Research 02 `WORK-INT-VALID159-CUBE12-017` proves 25 universal balanced R1 output masks and names coordinates 11, 907 and 1374; explicit R2 counterexamples refute persistence of the 25 individual masks. `WORK-INT-FULL2048-BYTE-ALLMASK-R2-045` separately excludes every universally constant output parity for each of 256 single-byte cube geometries at R2. Research 11 `RX-001` establishes a near-perfect R1 bit-25 rotational carry predictor, with R2 statistical tests and a separate exact constant-parity exclusion. `REB-001-R3` records two consecutive partial unchanged-byte matches through R3 but explicitly no demonstrated useful R3 rebound advantage; neither chain persists through R4 (`REB-001-R4`). Partial matches, theoretical distinguishers, and attacks on the production hash must not be conflated. No assertion that all distinguishers stop by R3 is justified by these records.

| ID | New conclusion | Evidence class |
|---|---|---|
| R17-INTEGRAL-DEPTH-006 | All three known R1 coordinate integral balances reproduced, no R2–R8 primary flags; all 2048 coordinate parities nonconstant at each depth R2–R8 for the specified cube | Fresh exact finite witnesses plus calibrated statistical comparison |
| R17-RX-DEPTH-007 | Known near-perfect R1 rotational predicate reproduced (2 failures in 16384); no R2–R8 primary flags; all 2048 individual corrected defect bits nonconstant at each depth R2–R8 | Fresh exact finite witnesses plus calibrated statistical comparison |
| R17-CONTROL-CAL-008 | Both preselected known structures detected at R1; all 28 later-depth primary tests nonrejecting; no primary flags in matched reference panels | Joint statistical test with analytic reference calibration |

Next unused ID: R17-009.

### 17.11 — Experimental design and ideal null

Protocol `iteration2/DESIGN.md`, C runner, random inputs and reference data were fixed and hashed in `PRE_RUN.sha256` before running the original evaluator. Host little endian; GCC -O3, original C/H. Test A consists of 32 disjoint 4096-input H159 cubes, independent random fixed background bits, low 12 message bits varying exhaustively. Test B consists of 16384 independent random unrestricted states and their common per-word rotation T by 32; all 32768 inputs are distinct, checked before evaluation. Each group is evaluated at all eight indexed depths on the same inputs, retaining full 2048-bit observations. 131072 + 32768 = 163840 input trajectories; 1310720 complete indexed round applications in the primary run (excluding validation). For A, XOR the complete outputs of each cube. For B, calculate

```
E_r(x)=P_r(Tx) XOR T(P_r(x)) XOR Ink(rc[r-1] XOR T(rc[r-1])).
```

The three A bits (11,907,1374) and the B bit (25) were selected from existing proofs, not optimized on this sample. The exact ideal null can be approximated using iid full-state outputs: for each distinct query set the transcript coupling error is at most q(q-1)/2^2049. Within a depth, each group uses distinct outputs, so its cube XOR or corrected rotational defect is iid uniform in 2048 bits under the iid model (rotating one of two independent uniform outputs and XORing a constant preserves uniformity). Accordingly, each preselected bit count is Binomial(n,1/2). We directly generated independent uniform observation-level reference data at each depth; this is not a forward/inverse oracle. The actual depth measurements are correlated; the union bound does not require independence across depths. Across eight depths and both panels, the sum of the ideal-to-iid coupling errors is less than 2^-2011; OS randomness is a practical assumption. The 32 primary tests use exact two-sided binomial p-values, Bonferroni threshold 0.01/32 = 0.0003125. Reference controls are descriptive and do not enter the 32-test family. Hamming means and number of constant coordinates are descriptive secondary metrics. For A the fixed-depth probability that any of 2048 coordinate bits is constant across 32 independent uniform sums is at most 2048*2^-31=2^-20 under iid outputs. Identity would yield zero for every cube XOR, an analytic gross-failure control, not a separate executed run.

### 17.12 — R17-INTEGRAL-DEPTH-006: 12-bit integral comparison

| Depth | Bit 11 ones /32 | Bit 907 ones /32 | Bit 1374 ones /32 | Constant coordinates /2048 | Mean weight |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 3 | 1026.84375 |
| 2 | 15 | 19 | 20 | 0 | 1029.03125 |
| 3 | 11 | 13 | 13 | 0 | 1020.40625 |
| 4 | 15 | 14 | 16 | 0 | 1017.15625 |
| 5 | 21 | 21 | 16 | 0 | 1024.25 |
| 6 | 9 | 11 | 17 | 0 | 1026.375 |
| 7 | 19 | 16 | 21 | 0 | 1022.6875 |
| 8 | 16 | 15 | 19 | 0 | 1025.09375 |

Each R1 primary p=2^-31 (two-sided); every subsequent p>=0.0200616, above the prespecified threshold. At R8 the three exact p-values are 1, 0.86005, 0.37709 (rounded). The R8 reference bit counts were 15,18,17; no reference depth had any constant coordinate. The deterministic statement about all 2048 coordinates follows directly from the saved sums: for every coordinate there exists a base producing each parity at R2, R3, ..., R8. This refutes any universal constant for each single-coordinate mask, including digest positions, in this precise H159 cube geometry. It does not exclude other linear combinations (only 32 bases, insufficient for a full-state rank certificate), other cube geometries, or nonconstant biases. The R1 results corroborate earlier theorem -017; they do not re-prove its universal 25-dimensional statement. The R8 no-digest-mask theorem -030 remains stronger in its own scope.

### 17.13 — R17-RX-DEPTH-007: selected rotational carry predictor

| Depth | Defect bit 25 ones /16384 | Ideal reference ones | Exact two-sided null p (rounded) | Constant coordinates /2048 | Mean defect weight |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 8140 | <2^-16355 (iid) | 31 | 816.2214 |
| 2 | 8070 | 8199 | 0.057635 | 0 | 1024.0233 |
| 3 | 8294 | 8258 | 0.11275 | 0 | 1023.9231 |
| 4 | 8238 | 8323 | 0.47712 | 0 | 1023.9434 |
| 5 | 8301 | 8173 | 0.090013 | 0 | 1023.9803 |
| 6 | 8126 | 8275 | 0.30610 | 0 | 1023.8507 |
| 7 | 8178 | 8176 | 0.83294 | 0 | 1024.2327 |
| 8 | 8128 | 8101 | 0.32111 | 0 | 1023.9123 |

The exact iid R1 p is 2*(1+16384+C(16384,2))*2^-16384; floating-point p underflows, so use the formula or stored log2 p, not literal zero. For exact ideal permutation add the panel coupling bound <2^-2019. The inherited RX-001 R1 actual failure probability is (2^32-1)/2^47, so expected failures are approximately 0.5 in 16384 draws. Observed two failures are consistent with a near-perfect, not perfect, predictor. At R8 the selected success rate is 8256/16384 = 0.50390625; no evidence of a significant deviation from 1/2. At R2–R8 all 2048 single-coordinate corrected defect bits take both values within the retained sample, refuting universal constant single-bit relations for rotation 32 and these corrections. No claim about general masks, other rotations/corrections, subtle bias, or attack complexity. Under independent uniform actual base draws before distinctness conditioning, ordinary binomial population intervals could be used for the selected bit, but this iteration's p-values test the ideal reference, not a uniform actual-function security guarantee.

### 17.14 — R17-CONTROL-CAL-008: verdict and evidence

Four of 32 primary tests flag, all at R1: three integral coordinates and one rotational bit. All 28 R2–R8 tests are nonrejecting; matched ideal reference has no flags. Importantly, these tests are sensitive to real known reduced-round structure, unlike the three DDT summaries in iteration 1. The R1/R2 transition is pronounced: rotational mean Hamming weight jumps from 816.22 to 1024.02, and the selected near-perfect carry relation becomes statistically consistent with the null. This supports the user's recollection for these specific distinguishers. The two tests do not establish that R2 or R8 is an ideal permutation, that R3 is a universal stopping depth, or that 128/256 security bits follow. Sample resolution is finite (particularly 32 cube bases). No inverse oracle or new full-state global differential/linear hull bound was implemented in this iteration.

Fresh validation: 128 prefix comparisons and 16 H159 production-hash comparisons pass during primary run; a separate Python checker directly calls original prefix API to independently recompute all eight complete cube sums for the first cube (32768 prefix calls), plus 256 complete rotational defects (512 prefix calls), independently reconstructing constant correction and independently recounting all 64 primary data/control counts. The original source was unchanged; no external reproduction or separate cryptographic implementation was performed. Archive `KRAKKEN_RESEARCH_17_ITERATION_2_EVIDENCE.zip` contains the prospective design, sources, raw random bases and controls, raw full-state sums and defects, analysis and audit scripts, checksums and logs. Original iteration 1 archive remains unchanged. Reproduction: from iteration2 directory, `sha256sum -c PRE_RUN.sha256`; `gcc -O3 -pthread run.c krakken.c -o run; ./run`; `python analyze.py`; `gcc -O3 -shared -fPIC -pthread krakken.c -o liboriginal.so; python audit.py` (Python NumPy/SciPy). Do not run generate.py when reproducing the existing samples.

**Iteration 2 complete. Next priority:** independent full-state/inverse reference oracle and stronger held-out mask families or joint forward/backward observations; calibrate reduced-round positive controls and compare all depths. Preserve this same living ledger.


---

## 17.15 — Iteration 3: full-state mixed forward/inverse exchange comparison (28 November 2026)

**Completed.** The original C/H hashes match §17.2 and the files are unchanged. This new study extends Research 13 EXCH-PERM-001 (inverse-oracle Yoyo) with a different fixed exchange pattern, an additional forward bridge, an actual consistent lazy ideal-permutation oracle and a **joint 4096-bit all-mask affine-rank certificate**. Earlier Research 13 trials investigated full closures and weight statistics; Research 02 -048 examined midpoint byte-cube sums, a different observable. No historical result is rerun wholesale. The previous ledger hash is recorded in the iteration evidence. This is unrestricted permutation research, not an H159 sponge security theorem.

| ID | New result | Evidence class |
|---|---|---|
| R17-YOYO-JOINT-009 | Joint augmented rank 4097 at every depth R2–R8; rank 1 at R1 | Exact finite-witness exclusion of every universally constant nonzero affine mask for this exchange/bridge family |
| R17-LAZY-MIXED-010 | Consistent full-state ideal forward/inverse oracle; matched reference ranks 4097 at every depth | Analytic null and fresh OS-random computational controls |
| R17-MIXED-DEPTH-011 | 4160/4160 R1 closures, zero at every later depth; 14 later-depth preselected bit tests nonrejecting | Exact sample counts and calibrated statistical comparison |

### 17.16 — Definition and exact R1 control

Generate 4160 pairs of independent uniform unrestricted post-Chi states A,B using OS randomness. Exchange words 9,13 and 26,30 between A and B to obtain A',B'. These are two complete serial-Chi paired-word groups (y=1,p=1 and y=2,p=3), unlike the three patterns in Research 13. Let T_r denote Butterfly, Pressure, round constant r-1 and Ink. For each r=1,...,8 choose the four external output targets y_i=T_r(A),T_r(B),T_r(A'),T_r(B'), respectively. Verify all 16640 targets distinct per depth. The oracle receives four inverse queries x_i=P_r^-1(y_i), then one forward query at x*=x0 XOR x1 XOR x2. Define D=x* XOR x3, E=P_r(x*) XOR y3. D=0 iff E=0 by bijectivity; these events are not independent. The targets use public layer functions, not the challenge oracle. No access to hidden intermediate states is assumed. At r=1, undoing T_1 and Chi commutes with the whole-group exchange; the four pre-Chi inputs XOR to zero, and the inverse linear prefix preserves this relation. Hence both D and E vanish for every nondegenerate pair, giving an exact known positive control. At later depths the earlier rounds are nonlinear, so the argument no longer applies.

The new inverse implementation reverses Ink and constant translation, Pressure by subtraction in reverse dependency order, Butterfly shears in reverse order, Chi via inverse byte substitution, then Pi/Rho/MDS/Theta. Inverse MDS is computed by GF(256) elimination with polynomial 0x11D. Theta is self-inverse because XORing the same correction into four column words preserves the column parity. Every recovered x_i was checked by the unchanged original scalar P_r API: 133120/133120 full-state matches. Primary run: 33280 quartets, 133120 inverse queries, 33280 bridge forward queries, plus 133120 validation forward queries. The primary run entails 599040 inverse indexed round applications and 748800 forward indexed round applications including validation. Clang replays first 32 trials at each depth, 1024 inverse target checks, all target and defect bytes identical to GCC. These are implementation checks, not external verification. No cryptographic source changes.

### 17.17 — Ideal null and lazy sampling

Maintain two maps for a single randomly sampled permutation at each depth. On a new inverse target, choose a uniform unused input, store both directions. On a new forward input choose a uniform unused output; previously assigned mappings are reused. This is exact lazy sampling under independent uniform bits. OS CSPRNG is the practical randomness assumption. Each reference uses the same target order as the concrete test; all targets distinct; none of the bridge queries was cached in the observed ideal runs. Four inverse targets plus one forward query per quartet give a genuinely mixed transcript, not the projected iid oracle of iteration 1. For any fixed distinct quartet, under the exact ideal law the first three inverse images are distinct, x* differs from each of those three, and x3 is uniform over the remaining M-3 states, M=2^2048. Thus Pr[D=E=0]=1/(M-3). The known R1 four-inverse-query closure test has distinguishing advantage 1-1/(M-3).

For calibration couple to independent uniform 2048-bit x0..x3 and forward output z per trial, before rejecting collisions. Each trial D=x0 XOR x1 XOR x2 XOR x3 and E=z XOR y3 are independent uniform full words in that auxiliary model. Across trials they are independent. Bad events include repeated input candidates, collisions between XOR bridge inputs and any assigned input (including future inverse candidates), collisions between bridge outputs and any target or other bridge output. Every such equality is a nonzero linear equation on independent uniform random words, or equality with a fixed target, probability 1/M. Union bounding gives a conservative discrepancy <=100*n^2/M per depth, n=4160, less than 2^-2017 (and <2^-2014 across 8 depths). This justifies the 16 preselected two-sided binomial tests at 0.01/16=0.000625, with a negligible additional ideal-model coupling term. No independence across actual depths is assumed or needed. The exact R1 iid bit-test p=2^-4159; JSON stores floating underflow zero, not an exact probability zero. Under the auxiliary model, rank failure of the augmented 4097-column matrix has probability <=(2^4097-2)*2^-4160 <2^-63 by a union bound over all nonzero mask/constant pairs; add the coupling error for the actual ideal model. Full rank is thus expected, not evidence of being stronger than random.

### 17.18 — Exact sample outcomes and comparison

All bit counts out of 4160. Ranks are augmented with a constant one. Weight averages descriptive only. The primary design and actual C inputs were fixed and hashed before evaluation; the analysis implementation was written during execution. No adaptive tests were promoted to primary.

| Depth | Actual closures | Actual joint rank /4097 | Ideal joint rank /4097 | Actual D bit0 | Actual E bit0 | Ideal D bit0 | Ideal E bit0 | Actual D mean weight | Actual E mean weight |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4160 | 1 | 4097 | 0 | 0 | 2116 | 2072 | 0.00000 | 0.00000 |
| 2 | 0 | 4097 | 4097 | 2071 | 2120 | 2068 | 2048 | 1024.17548 | 1024.47163 |
| 3 | 0 | 4097 | 4097 | 2038 | 2050 | 2077 | 2124 | 1024.20000 | 1024.01346 |
| 4 | 0 | 4097 | 4097 | 2093 | 2077 | 2099 | 2092 | 1023.87163 | 1023.86322 |
| 5 | 0 | 4097 | 4097 | 2135 | 2001 | 2042 | 2106 | 1024.08365 | 1023.91226 |
| 6 | 0 | 4097 | 4097 | 2049 | 2052 | 2089 | 2057 | 1023.56923 | 1024.05817 |
| 7 | 0 | 4097 | 4097 | 2140 | 2055 | 2059 | 2092 | 1023.99663 | 1023.95216 |
| 8 | 0 | 4097 | 4097 | 2132 | 2090 | 2049 | 2114 | 1023.98269 | 1023.99327 |

All ideal closure counts are zero. At R1 both actual individual augmented ranks are 1; at R2–R8 each is 2049. The ideal individual ranks are 2049 at every depth. The lowest later-depth actual primary p-value is 0.0149155965 (R5 E); all 14 exceed the adjusted threshold. Both R1 tests reject. All 16 ideal primary tests nonrejecting. At R8 the actual D/E p-values are 0.11026642 and 0.76831696. R8 joint rank was additionally checked by opposite-pivot elimination on the same retained observations, for actual and ideal. These are not two independent cryptographic implementations.

**Exact theorem:** For each r=2,...,8 and every pair of masks (a,b) in GF(2)^2048 x GF(2)^2048, not both zero, neither identity a·D XOR b·E=c, c in {0,1}, can hold for all qualifying unrestricted post-Chi base pairs in this fixed exchange geometry. Proof: universal identity would annihilate all augmented observations with coefficient (a,b,c), contradicting rank 4097. This refutes every constant joint parity, including arbitrary-weight and mixed forward/inverse masks, by finite witnesses, not a statistical estimate. There are 2^4096-1 nonzero joint masks. It does not exclude biased or nonlinear joint relations, other exchange patterns or adaptive chains. The rank theorem does not imply D and E independent (indeed closure equivalence is exact), nor a 4096-bit security level. The earlier full closure exclusion in this finite sample is not a global bound for attacker-selected quartets. The comparison is against one ideal instance per depth and the exact calibrated null, not an all-observable equivalence.

### 17.19 — Evidence and next frontier

`KRAKKEN_RESEARCH_17_ITERATION_3_EVIDENCE.zip`: original sources, prospective DESIGN.md and PRE_RUN.sha256, random bases, all actual output targets, actual and ideal defect streams, analysis code, rank checker, results.json, GCC and Clang logs and spot-replay observations, reproduction instructions and hashes. The full historical random oracle mapping transcript was not saved; only target list and defect outputs are retained. Historical reference ranks and counts can be recomputed, or a new independent ideal reference generated. No external peer review, new linear/differential hull bound, or security-bit proof. Original prior iterations preserved. Next unused ID R17-012. Next suggested work: higher-order bidirectional nonlinear predictors or full-state linear-spectrum comparisons with structured masks and held-out controls; prioritize genuinely new attack classes rather than repeating the same exchange construction.

---

## 17.20 — Iteration 4: restricted linear spectra, held-out differential-linear search, and all-mask exclusions (28 November 2026)

**Completed, source-pinned.** The original scalar C/H hashes match §17.2. This iteration uses unchanged original layers and original indexed constants, with an independent Clang public-prefix replay. It extends Research 11 DL-STAT-001 from selected R1/R2 predictors to every depth R1–R8, adds a 96-mask full restricted Walsh spectrum, all-coordinate training search with fresh validation, matched ideal controls, and an exact augmented-rank certificate for the same fixed difference. Historical R1 formula is inherited, not promoted as new. Neither unrestricted linear hulls nor general differential hulls are bounded here. No earlier records changed.

| ID | Result | Evidence |
|---|---|---|
| R17-WALSH-CUBE14-012 | 12,582,912 exact restricted Walsh coefficients per system; only actual R1 rejects ideal null under global correction | Finite computation and calibrated ideal null |
| R17-DL-HELDOUT-013 | Three fixed/selected predictors per depth; three R1 rejections, no R2–R8 rejections on 65,536 independent bases | Statistical, 99% simultaneous intervals |
| R17-DL-AFFINE-014 | All-mask constant differential parity excluded at R2–R8 for one fixed unrestricted input difference | Exact finite-witness proof, post-hoc rank audit |

### 17.21 — Protocol and ideal-law coupling

Fix Delta as the inverse of the original linear Theta/MDS/Rho/Pi prefix on the state with byte 5 of word 10 and byte 1 of word 14 both 0x6d, all others zero (DL-STAT-001). Inverse prefix uses the GF(256) MDS inverse and inverse relocations from iteration 3; forward original prefix check succeeds. Let P_r be the original first r indexed rounds. Draw one random unrestricted base and 13 additional 2048-bit directions, verify all 14 directions including Delta independent, and enumerate all 2^14 inputs. Bit zero of cube index is Delta. The 96 output masks are 32 carry-free coordinate masks (Pressure bit-zero relocated through rotations and Ink), 32 word bit-63 masks, and 32 independent random dense masks. These are all nonzero (verified separately).

For each output mask b and each input index parity a in GF(2)^14, compute W_r(a,b)=sum_u (-1)^(a·u XOR b·P_r(x(u))). Normalize by 16384 to get correlation on this one affine family. Include the zero input parity. For each r, transform all 96 columns by exact integer FWHT; check Parseval for every column and direct recount for its global extremum. Same computation on independent uniform 2048-bit reference outputs on the same cube. This is a complete spectrum on the specified cube and 96 masks, **not** a complete 2048-bit LAT. The masks/directions are independent of the ideal permutation. All raw training outputs and reference outputs retained.

Under independent uniform output words, each fixed coefficient is a sum of N=16384 iid unbiased signs, even when input parity is zero. Its two-sided exact binomial tail is valid. Across K=8*96*16384=12,582,912 coefficients, Bonferroni controls the ideal null at 1% (no coefficient independence assumed); the reported adjusted p per round is evaluated at its largest absolute coefficient, i.e. the smallest adjusted p among that round’s coefficients. Reference panel has its own same correction. The distribution of a uniformly sampled ideal permutation at distinct inputs is coupled to iid output words with failure <= q(q-1)/2^2049 per depth. For training plus validation, q <= 16384+2*65536 < 2^18 per depth. Validation inputs may repeat or overlap training: iid base x and x XOR Delta are distinct within pair; each pair-to-pair or pair-to-training collision has probability 1/2^2048 per potential equality. Union bounding over all eight depths and the two classes of bad events gives a conservative total error <2^-2008. Under the coupling, fresh validation signs are uniform even conditional on training-selected masks. The OS CSPRNG is modeled as independent uniform bytes; no claim that it literally supplies perfect entropy. The design was locally written before any draws; training analysis code written after the run but before viewing its outputs, consistent with the design. No external preregistration.

### 17.22 — Exact restricted Walsh results

| Round | Actual max | Ideal max | Actual adjusted p (global correction) | Actual max / 16384 | Actual group maxima (carry-free / other / dense) |
|---:|---:|---:|---:|---:|---|
| 1 | 908 | 630 | 1.7156335e-05 | 0.05541992 | 908 / 804 / 646 |
| 2 | 658 | 640 | 1 | 0.04016113 | 594 / 658 / 634 |
| 3 | 634 | 610 | 1 | 0.03869629 | 634 / 622 / 612 |
| 4 | 642 | 648 | 1 | 0.03918457 | 600 / 606 / 642 |
| 5 | 674 | 616 | 1 | 0.04113770 | 674 / 620 / 590 |
| 6 | 642 | 656 | 1 | 0.03918457 | 642 / 638 / 626 |
| 7 | 614 | 620 | 1 | 0.03747559 | 598 / 594 / 614 |
| 8 | 668 | 680 | 1 | 0.04077148 | 668 / 604 / 616 |

Only R1 rejects; its extremum is signed -908 at physical output bit 1374, input index parity 1544, with globally adjusted p=1.715633528e-5. At R8, maximum is +668 (physical output bit 1675, input index parity 12395), while the independent ideal reference has 680. This is random-like on these spectra, not proof of a universal small correlation. Every reference depth is nonrejecting. RMS=128 for each table is forced by Parseval, not an independent randomness result. Complete maxima, group maxima, quantiles and exploratory zero counts are recorded in train_results.json; no post-hoc p-value is attached to the latter.

### 17.23 — Held-out differential-linear results

For each round choose the coordinate with largest absolute training differential signed sum on 8192 unordered Delta-pairs of the training cube (all 2048 candidate coordinates, ties lowest coordinate). Freeze all winners and training evidence hashes before drawing 65,536 independent uniform full-state bases. Evaluate three masks: fixed bit 210 (known exact R1 AC=-1/8), fixed parity of bits 11,1419,1630 (historical adapted R2 mask, R1 AC=+1/32), and newly selected coordinate. AC=E_x[(-1)^(b·(P_r(x) XOR P_r(x XOR Delta)))]. Validation uses 24 exact two-sided binomial tests against ideal null, Bonferroni at .01/24. Actual population simultaneous 99% Hoeffding radius sqrt(2 ln(2*24/.01)/65536)=0.01608347972976535. This confidence statement follows from iid base sampling for a fixed deterministic map, conditioning on training; no ideal assumption about Krakken is needed for the intervals. All three ideal reference parity signs are simulated consistently by sampling each distinct needed coordinate once per trial, including overlaps between masks. The exact ideal full-state difference is uniform on nonzero words for a distinct pair, captured by the negligible coupling correction above.

| Round | Winner bit | Training winner AC | Held-out bit210 AC | Held-out 3-bit AC | Held-out winner AC | Min adjusted p |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | +1.00000000 | -0.12768555 | +0.03579712 | +0.99993896 | 0 |
| 2 | 1188 | +0.03710938 | +0.00241089 | +0.00292969 | -0.01049805 | 0.17479426 |
| 3 | 68 | -0.03930664 | -0.00378418 | -0.00454712 | -0.00161743 | 1 |
| 4 | 724 | -0.04443359 | -0.00402832 | -0.00415039 | +0.00027466 | 1 |
| 5 | 1753 | +0.03637695 | -0.00445557 | +0.00619507 | +0.00195312 | 1 |
| 6 | 285 | +0.03710938 | +0.00262451 | +0.00692749 | +0.00231934 | 1 |
| 7 | 1052 | -0.04223633 | +0.00552368 | +0.00289917 | +0.00646973 | 1 |
| 8 | 1302 | +0.03979492 | +0.00198364 | +0.00119019 | +0.00207520 | 1 |

R1: all three reject; bit210 estimate agrees with exact -1/8. Selected bit0 appears perfect on the training cube, but fails on 2 of 65,536 fresh bases (65534 successes, 99.996948%); hence it is **not universally perfect** on unrestricted inputs. Its true null tail is 2*(1+65536+C(65536,2))/2^65536 before adjustment, not zero (floating-point underflow in JSON). This provides an additional positive detection control and an explicit warning against confusing training perfection with a global theorem. R2 winner has raw p about 0.00728, globally adjusted p=0.174794; it is not significant under the predeclared rule. All 21 later-depth tests nonrejecting; ideal minimum adjusted p=0.798269. At R8, simultaneous upper bounds on absolute correlation are 0.01806713 (bit210), 0.01727367 (3-bit), and 0.01815868 (winner bit1302), yielding at most half these numbers in prediction advantage, not cryptographic-scale bounds. The experiment does not show true correlations are zero.

### 17.24 — Exact all-mask fixed-difference affine certificate (post-hoc)

Using the retained training outputs, construct 8192 augmented 2049-bit vectors (P_r(x) XOR P_r(x XOR Delta),1). Eliminate over GF(2) with highest-pivot and lowest-pivot orders independently applied to the same raw rows. Ranks and first full-rank prefix row counts agree. This is a deterministic follow-up after the statistical study, not a new predeclared p-value.

| Round | Actual augmented rank | Ideal augmented rank | Actual rows used |
|---:|---:|---:|---:|
| 1 | 1890 | 2049 | 8192 |
| 2 | 2049 | 2049 | 2051 |
| 3 | 2049 | 2049 | 2051 |
| 4 | 2049 | 2049 | 2049 |
| 5 | 2049 | 2049 | 2050 |
| 6 | 2049 | 2049 | 2052 |
| 7 | 2049 | 2049 | 2050 |
| 8 | 2049 | 2049 | 2051 |

**Theorem R17-DL-AFFINE-014:** For the fixed nonzero unrestricted Delta above, every r in 2..8, every nonzero 2048-bit output mask b, and either c in {0,1}, the relation b·(P_r(x) XOR P_r(x XOR Delta))=c cannot hold for every unrestricted x. In fact both parity values occur already on the specified affine training family. Proof: if a constant relation held, the nonzero vector (b,c) would annihilate all augmented rows, contradicting rank 2049. This excludes 2^2048-1 nonzero masks at each depth for this one Delta. It does not exclude probabilistic near-perfect relations or other input differences. R1 rank 1890 means a 159-dimensional space of constant-parity mask directions on this finite family (constant determined by mask), not necessarily universal on full input domain; validation of bit0 explicitly shows a training-perfect coordinate need not be universal. Under iid ideal defect rows, union bound for rank failure <2^2049*2^-8192=2^-6143 plus coupling error, so maximum rank is expected in the ideal model. The exact finite witness is meaningful for Krakken, not a 2048-bit security exponent.

### 17.25 — Assurance, artifacts and remaining scope

Primary evaluation: 16,384 training states + 131,072 validation states = 147,456 input trajectories, each 8 rounds, 1,179,648 complete indexed round applications. Validation sample counts include both orientations only via one pair per base, not independent output bits. Independent Clang public prefix API replays 512 full training outputs and 520 validation pairs (1040 full outputs); all match. Separate Python integer recounts all 16 max Walsh witnesses and 32 training differential sums. Both pivot orders confirm ranks. All reference controls are preserved (full-word training streams and packed validation parity bits); these are coupling-backed forward-only controls, not a new lazy mixed oracle. No exhaustive second FWHT implementation, no external independent review. The exact original source files are unchanged. Evidence: KRAKKEN_RESEARCH_17_ITERATION_4_EVIDENCE.zip; DESIGN.md, PRE_RUN.sha256, FREEZE.sha256, raw sample inputs/outputs, results, replay scripts, checksums. The prior ledger’s SHA-256 is preserved. Next ID R17-015. The accumulated R2 transition is supported by several targeted observables, but a global R2 or R8 ideal-permutation equivalence and 128/256-bit attack-work claim remain unproved. Next frontier: boomerang connectivity and chosen-difference nonlinear predictors with fixed held-out validation; consider stronger reference comparisons across inverse queries and conditioned low-activity H159 families.


---

## 17.26 — Iteration 5: conjugated boomerang parity exclusion and a stronger two-round positive control (28 November 2026)

**Completed, source-pinned.** This iteration extends BOOM-LOCAL-001/002 (Research 01) and the conjugated-tail experiments of Research 13. It does not duplicate the latter's conventional fixed-external-output-mask boomerang experiment. It also explicitly replays the existing Research 13 §5 `ROT-DDT-R2-001` result. No new theorem ID is assigned to the inherited rotational construction. The original C/H are unchanged, with hashes as in §17.2. Previous ledger snapshot hash is in PRIOR_LEDGER.sha256. Protocol and input hashes were frozen before the main C evaluation. OS randomness is used under the stated model. No external peer review has occurred.

**Important correction to the interpretation of the round margin:** several tested R1 relations disappear at R2, but Research 13 already establishes a useful exact R2 related-input distinguisher, with public preprocessing and a final-tail inverse. Our earlier cumulative summaries must not be read as saying R2 is generally indistinguishable from random. The new replay confirms this fact and supports a transition at R3 for this particular test. The earlier R3 rebound partial matches are a different observation and do not prove a successful general R3 attack. No new eight-round distinguisher is found in this iteration.

| ID | Result | Evidence class |
|---|---|---|
| R17-BOOM-TAIL-015 | Perfect R1 nondegenerate closure for a fixed conjugated boomerang; 0/2304 closures at each later depth; matched lazy reference | Inherited analytic R1 theorem; fresh actual/reference experiment |
| R17-BOOM-AFF-016 | All nonzero 2048-bit constant defect parities excluded at R2–R8 for the specified alpha/beta | Exact finite-witness theorem |
| R17-ROT-DDT-REPLAY-017 | Existing exact R2 support distinguisher reproduced; all 1024 pairs succeed at R2, none at R3–R8 | Fresh replay and comparison, not a new attack theorem |

### 17.27 — Fixed conjugated boomerang geometry

Let L be the original linear prefix Theta/MDS/Rho/Pi, C the serial Chi map, and T_i the original round-i tail Butterfly/Pressure/constant/Ink, all bijections. For the full indexed prefix P_r define Q_r=T_(r-1)^(-1) o P_r. In particular Q_1=C o L. The output modification in ordinary P_r coordinates is T_(r-1)(T_(r-1)^(-1)(y) XOR beta), a state-dependent public bijection, not a fixed ordinary output XOR. Composition with a fixed tail bijection preserves the law of an ideal random permutation, so comparing Q_r with an ideal permutation is valid. The query costs include the fixed public pre/postprocessing; the test is unrestricted and does not imply H159 reachability.

Choose diagonal input difference delta with word 0 byte 0 and word 4 byte 4 both 0x01; alpha=L^(-1)(delta). Choose beta with word 0 byte 0 equal to 0x05, all others zero. The local effective Chi coordinates obey (a,b)->(S(a XOR b), S(b XOR S(a XOR b))). BOOM-LOCAL-001 proves that diagonal input translation and first-branch output translation give a perfect boomerang for every base, as the two initial first outputs agree and the inverse second-output preimages differ by the same diagonal difference. The first output modification is nonzero and cannot swap the original two outputs, so four distinct states occur. Other cells are unchanged.

For base x, let y=Q_r(x), z=Q_r(x XOR alpha), u=Q_r^(-1)(y XOR beta), v=Q_r^(-1)(z XOR beta). Measure D=u XOR v XOR alpha. Count nondegenerate closures (D=0 with four distinct states) and swaps separately. A swap occurs exactly when y XOR z=beta; with nonzero beta these are the only possible degeneracies. Every actual inverse target is checked by a fresh original forward evaluation and inverse-tail composition. There are 2304 random bases; the actual input pairs are all distinct (checked). Same bases at each depth. Each depth uses 4608 forward queries and 4608 inverse queries, plus 4608 forward validation evaluations. Total 36,864 inverse target checks and 36,864 primary forward queries, plus 36,864 verification forward evaluations (excluding the separate rotational test).

### 17.28 — Ideal null and results

M=2^2048. For a fixed distinct input pair, y,z under a uniform random permutation are uniform distinct outputs. Swap probability =1/(M-1). Conditional on no swap, both perturbed outputs are new distinct targets relative to the two forward queries. Their inverse images u,v are uniform distinct states excluding the two original inputs. Since alpha maps the original pair to itself, for any allowed u, u XOR alpha is another allowed state. Thus Pr[nondegenerate closure | no swap]=1/(M-3), and unconditional nondegenerate closure probability is (M-2)/((M-1)(M-3)). This is a per-pair marginal of the ideal permutation, not a Krakken bound. No independence across queries is needed for the union bound over all trials.

A lazy oracle with forward and inverse maps samples uniformly unused words using OS random bytes; every returned mapping is retained in ideal_transcript.bin. The independent transcript parser verifies query order and the two maps, reconstructs all defects, and matches the saved ideal stream. All 2304 base pairs are distinct. For the ideal bit0 null, couple all trial outputs y,z and new inverse images u,v to four independent uniform full words per trial. A failure can only arise when the four output words y,z,y XOR beta,z XOR beta overlap within or across trials, or when inverse candidates overlap with any of the fixed forward inputs or with each other. Apart from the guaranteed distinct pairs of a word and its nonzero beta translation, each possible collision has probability 1/M. Union bounding by 100*2304^2/M per depth is conservative; on no failure this independent candidate process agrees with exact lazy sampling. Thus the bit0 count follows Binomial(2304,1/2) up to this negligible coupling error (less than 2^-2019 per depth). This calibrates the eight two-sided tests at 0.01/8; no independence of actual round depths assumed. The rank is augmented with a constant one. Mean weight descriptive. All counts below exact; floating p=0 at R1 is underflow, exact iid-reference two-sided p=2^-2303.

| Depth | Actual nondegenerate closures | Ideal closures | Actual rank | Ideal rank | Actual bit0 ones | Actual mean weight | Ideal mean weight |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2304 | 0 | 1 | 2049 | 0 | 0.000000 | 1024.936632 |
| 2 | 0 | 0 | 2049 | 2049 | 1165 | 1024.175781 | 1024.244792 |
| 3 | 0 | 0 | 2049 | 2049 | 1162 | 1024.194878 | 1024.464410 |
| 4 | 0 | 0 | 2049 | 2049 | 1172 | 1023.825955 | 1024.115451 |
| 5 | 0 | 0 | 2049 | 2049 | 1169 | 1024.608073 | 1023.591146 |
| 6 | 0 | 0 | 2049 | 2049 | 1156 | 1023.736979 | 1024.831163 |
| 7 | 0 | 0 | 2049 | 2049 | 1196 | 1024.243056 | 1023.993490 |
| 8 | 0 | 0 | 2049 | 2049 | 1160 | 1023.223090 | 1024.445312 |

No swaps in either experiment. All seven later-depth actual bit0 tests nonrejecting (minimum p=0.0698858433), all eight ideal tests nonrejecting (minimum p=0.0353411578). R8 actual p=0.7546683183. No universal probability ceiling is inferred from zero closures: a fixed-geometry random-base sample has limited power and does not establish that no other alpha/beta pair has a high BCT entry.

**R17-BOOM-AFF-016 (deterministic):** For each r=2,...,8 and every nonzero mask m in GF(2)^2048, both values of m·D occur on the unrestricted base domain for this fixed alpha/beta. Proof: the 2304 augmented observations (D,1) span dimension 2049, as confirmed with both low and high pivot elimination. If m·D=c were universal, the nonzero vector (m,c) would annihilate all rows, a contradiction. This excludes all 2^2048-1 nonzero constant-parity mask directions simultaneously at each depth; does not rule out nonlinear or approximate relations, general boomerangs, or a useful probabilistic distinguisher. Under the independent ideal reference model, failure of augmented rank is at most (2^2049-2)*2^-2304 <2^-255 by union bound, plus the lazy coupling term. Full rank is expected in the ideal model, not evidence of superiority to ideal.

### 17.29 — Stronger historical positive control: Research 13 ROT-DDT-R2-001

Reopen Research 13 §5: R rotates all words left by eight bits. L, H=Butterfly o Chi o L, and Ink commute with R. For the selected pre-Pressure Z with 24-bit a,b and c=d=0 per column, Pressure commutes with R because the first additions leave a,b unchanged and the second produce shifted XORs without carry/wrap across the chosen rotation boundary. Construct x=H^(-1)(Z), y=R(x), x!=y. Then P_1(y)=R(P_1(x)) XOR C where C=Ink(K0 XOR R(K0)). For the next linear prefix, let E=L(C). The 128 first-branch Chi input-byte differences of E_a XOR ROL32(E_b) are all nonzero, and each has exactly 127 DDT-supported output differences. This is computed directly from the original S-box. At R2 undo final T_1 and count support memberships of V_a XOR R(U_a) in the prescribed DDT supports. All 128 memberships are necessary for every eligible pair, by the already-established algebra. The first-round post-Chi relation is exactly rotational, hence the tested first-branch difference is zero at R1, which is outside every nonzero input DDT support; this also explains the observed R1 zero counts. No assumption about general unrestricted input bases.

For a pair fixed independently of the ideal oracle, uniform independent full-state outputs yield an iid uniform 128-byte selected rotational difference, so the support probability is (127/256)^128 = 2^(-129.448360...). Exact distinct-output conditioning changes this by at most 1/M (or conservatively 1/(M-1)). For the complete set of 2048 distinct chosen inputs per depth (checked), coupling all ideal output states to independent uniform words costs at most binom(2048,2)/M. Thus iid reference bytes are sufficient for this specific forward-only observable; no inverse oracles are simulated by those bytes. All 1024 constructed input pairs were validated by recomputing H(x)=Z and checking distinctness. Original forward queries at all eight depths: 16,384. The full support predicate is the predeclared test; later-depth mean counts are descriptive and no global bound is inferred.

| Depth | Actual full support successes /1024 | Ideal full support successes /1024 | Actual mean count /128 | Ideal mean count /128 |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0.000000 | 63.458984 |
| 2 | 1024 | 0 | 128.000000 | 63.637695 |
| 3 | 0 | 0 | 63.460938 | 63.330078 |
| 4 | 0 | 0 | 63.301758 | 63.214844 |
| 5 | 0 | 0 | 63.657227 | 63.492188 |
| 6 | 0 | 0 | 63.610352 | 63.303711 |
| 7 | 0 | 0 | 63.718750 | 63.575195 |
| 8 | 0 | 0 | 63.681641 | 63.212891 |

**Conclusion:** the exact two-round distinguisher is confirmed; the full predicate does not survive in these R3–R8 samples. R8 mean support 63.681641 vs theoretical 63.5. This is a fresh source replay, not discovery of the existing theorem. It is stronger calibration than relying only on first-round distinguishers. No claim of general R3 ideality or absence of any R8 attack. The true frontier must consider all attack geometries and preprocessing costs, not merely round counts.

### 17.30 — Evidence and next frontier

Evidence: `KRAKKEN_RESEARCH_17_ITERATION_5_EVIDENCE.zip`. Original sources, protocol/hash freeze, input files, inverse evaluator reused from iteration 3, primary C runner, 18,432 actual defect records, 18,432 ideal records and all 73,728 lazy oracle query mappings, rotational support tables, constructed input pairs, 8192 actual support counts and iid reference bytes, result JSON, replay scripts, source and cross-compiler logs. Independent here means a separate algorithm or compiler within this workspace, not external verification. The Clang subset agrees for 256 complete boomerang defect records and 256 rotational counts, masks and support tables; the exact rank was recomputed with both pivot orders on the same observations. No second independently implemented cryptographic inverse was supplied. Original sources untouched. No generic linear/differential hull bound, sponge concrete security proof, or universal random-permutation equivalence claimed. Next unused R17 ID: 018. Suggested next work: condition on sparse known differential families, then test bidirectional nonlinear structures with held-out calibration, especially those detecting R2 or R3 rather than just R1.


---

## Iteration 6 — adversarial minimum-activity H159 endpoint comparison (28 November 2026)

### 17.31 — Scope and result board

Fresh original-scalar evaluation on one exact minimum-activity family, ID 18, whose entire 159-byte XOR difference is printed in Research 10 §17.1. Research 12 §9 establishes the 21-family population theorem and Research 14 §§14.4–14.5,14.8,14.10 contain previous conditioned-digest experiments. Research 11 records the all-family A2>=5 exclusion and conditional eight-round floor 22. We do not duplicate these historical claims or rerun their campaigns. The other 20 family strings are referenced in external artifact files not supplied in the ledger text; only ID 18 is freshly evaluated here. The earlier tests concentrated on digest projections; the present comparison adds full-state coordinate statistics and full-state affine rank certificates at each depth, on both ordinary and exactly conditioned populations.

| ID | Conclusion | Evidence |
|---|---|---|
| R17-A15-SAMPLER-018 | Exact source-derived uniform sampler for family 18's A1=5 population, mass 2^-35 | Analytic argument and finite rank/root computation; rederivation of historical premise |
| R17-A15-DEPTH-019 | 4096 conditioned pairs: 1073 flagged coordinate differences at R1, zero at each of R2–R8; matched uniform reference | Statistical comparison, fixed difference |
| R17-A15-AFF-020 | All nonzero full-state output masks excluded as universally constant derivative parities on this conditioned population at each R2–R8 | Exact finite-witness theorem |

### 17.32 — Source, sampler and ideal null

Original scalar hashes match §17.2 exactly; `delta.bin` is copied from the explicit hexadecimal string in Research 10, not reconstructed from a family number. Its SHA-256 is a10cf062dad054b255121c56a657fd133119b8ab64ff73e72ee795d5479edf1f. At the pre-Chi prefix, five cells are active. Aligned byte indices (a,b), input byte differences (da,db), and the two first-call roots are:

| a,b | da,db | roots |
|---|---|---|
| 8,44 | 0,64 | 144,208 |
| 9,45 | 210,6 | 84,128 |
| 76,104 | 0,20 | 75,95 |
| 142,170 | 9,128 | 88,209 |
| 201,237 | 20,15 | 44,55 |

For each cell the first call has difference dx=da XOR db !=0; second call inactive iff S(z) XOR S(z XOR dx)=db. There are exactly two roots per cell, verified by exhaustive byte scan. The 40-bit joint first-call input map on the 1272 message bits has rank 40, checked by elimination on the original C linear-prefix columns. Fixed padding contributes a constant. Consequently the 32 allowed root vectors each have 2^1232 preimages and A1=5 has mass 2^-35 and population size 2^1237. For uniform base x and independent uniform allowed root vector t, set x'=x XOR J(f(x) XOR t), with J a linear right inverse of the rank-40 linear part of f. Conditional on t, x' is uniform on its affine fiber because the projection has equal-size preimages. Mixing uniform t gives exact uniform conditioning, under the OS-random-bit assumption. All 4096 projected bases rechecked directly; original C confirms A1=5 for every pair. Ordinary panel has 4096 fresh independent uniform messages. No resampling/rejection of the samples; the generator aborts on overlap. All 16384 queried message states distinct.

Define D_r(m)=P_r(E(m)) XOR P_r(E(m XOR d)), with E the padded H159 embedding. Under an ideal uniformly sampled full-state permutation, outputs at these fixed distinct queries are uniform without replacement. Coupling to 16384 independent uniform words costs at most binom(16384,2)/2^2048 < 2^-2021 per depth; independent XOR differences are uniform 2048-bit words. Thus saved iid random defect words suffice for this observable, with negligible coupling error. They are not a complete ideal oracle. Across all eight depths the sum of coupling errors is <2^-2018. No independence across actual round depths or coordinates required.

For each panel/depth/coordinate test count ones in 4096 defect words and use exact two-sided Binomial(4096,1/2) tail under iid reference. Bonferroni threshold 0.01/32768 = 3.0517578125e-7, separately on actual and control datasets. All choices fixed in DESIGN before source evaluations. No power against tiny biases implied. Rank is computed over GF(2) on (D_r,1), both pivot orders. Hamming weights, prefix counts, activity and mask hits descriptive.

### 17.33 — Round-one positive control and full-state results

In conditioned pairs the complete post-Chi1 difference is fixed: first outputs differ by db and second outputs equal. Apply original Butterfly to that difference. For each of the 16 Pressure word pairs the first sum LSB difference is da XOR dc XOR (dc>>17) at bit zero and the dependent sum LSB is dc XOR dA at bit zero. Rotations and Ink relocate the 32 fixed bits; constants cancel. The precomputed nonzero mask target is stored in mask.bin (32 full-state bits, four digest bits). For ideal full-state difference the probability of this prescribed nonzero pattern is 2^2016/(2^2048-1), essentially 2^-32. This is a conditional chosen-base distinguisher; unconditional uniform-base lower bound 2^-35 alone does NOT exceed the ideal 32-bit-pattern probability. Research 14 has stronger source-derived masks. Here 93 constant coordinates are observed at R1, not all proven universally constant by this experiment; 32 are proved by this argument.

| R | conditioned A min–max | conditioned mean A | fixed mask hits | constant coordinates | flagged coordinates | rank | mean weight | ideal mean weight |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5–5 | 5.000000 | 4096 | 93 | 1073 | 1947 | 947.181152 | 1023.786865 |
| 2 | 250–256 | 254.992432 | 0 | 0 | 0 | 2049 | 1024.118408 | 1024.031738 |
| 3 | 251–256 | 255.000977 | 0 | 0 | 0 | 2049 | 1023.811768 | 1024.207275 |
| 4 | 250–256 | 255.001953 | 0 | 0 | 0 | 2049 | 1024.536377 | 1024.125488 |
| 5 | 249–256 | 255.018799 | 0 | 0 | 0 | 2049 | 1023.220215 | 1023.906494 |
| 6 | 250–256 | 254.977295 | 0 | 0 | 0 | 2049 | 1023.867432 | 1023.930908 |
| 7 | 251–256 | 255.009521 | 0 | 0 | 0 | 2049 | 1023.780029 | 1024.172363 |
| 8 | 251–256 | 255.000244 | 0 | 0 | 0 | 2049 | 1024.517822 | 1024.847412 |

| R | ordinary A min–max | ordinary flags | ordinary rank | ordinary mean weight | ideal mean weight |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8–10 | 1 | 2048 | 1024.400146 | 1024.031738 |
| 2 | 250–256 | 0 | 2049 | 1024.210205 | 1024.197754 |
| 3 | 250–256 | 0 | 2049 | 1024.037109 | 1023.260986 |
| 4 | 250–256 | 0 | 2049 | 1024.030762 | 1024.245117 |
| 5 | 250–256 | 0 | 2049 | 1023.427490 | 1023.868408 |
| 6 | 250–256 | 0 | 2049 | 1024.506592 | 1023.747314 |
| 7 | 250–256 | 0 | 2049 | 1024.435547 | 1023.911133 |
| 8 | 251–256 | 0 | 2049 | 1023.983398 | 1023.398193 |

Both ideal panels have rank 2049, zero flags, zero constant coordinates and zero mask hits at all eight depths. Both actual panels have zero flags at R2–R8 and all 4096 first-64-bit defect prefixes distinct at every R2–R8 depth; conditioned R1 has 4089 distinct prefixes, ordinary R1 has 4096. This is finite census, not a universal collision or DP bound. R1 conditioned rank 1947 indicates a sample affine constraint space of dimension 102; ordinary rank 2048 indicates dimension one. Rank deficiency on samples does not prove universal constraints. Sampled activity minimum 250 at R2 is not a global lower bound; the historical universal conditional floor A2>=5 remains unchanged. R8 conditional maximum absolute coordinate probability deviation is 0.028076171875, reference 0.028564453125.

### 17.34 — Deterministic theorem and interpretation

R17-A15-AFF-020: for the exact family-18 difference d, for each r=2,...,8, every nonzero 2048-bit mask b takes both values on b·D_r(m) as m ranges over H159 bases with A1=5. Proof: the observed augmented rows (D_r(m),1) have rank 2049 by opposite-pivot elimination. Any constant parity would give a nonzero vector (b,c) annihilating the rows, contradiction. This simultaneously excludes 2^2048-1 nonzero constant output masks, even in this rare conditional population; it also implies the same exclusion on all H159 bases for the same d. Exact finite-witness argument does not depend on the random sampling model. Approximate and nonlinear relations and other deltas remain open.

This iteration deliberately challenged a valid-message differential with provably minimal first-round activity. Strong R1 structure is visible and the second-round sample activity jumps from 5 to roughly 255 of 256 calls. Later-depth comparisons are nonrejecting under the specified observations, not a proof of general ideality. The earlier exact two-round ROT-DDT distinguisher in §17.29 remains valid and is not contradicted. The observed round margin is family-specific, not certified security bits.

### 17.35 — Reproduction and checkpoint

Evidence archive: KRAKKEN_RESEARCH_17_ITERATION_6_EVIDENCE.zip. 8192 pairs, 16384 distinct actual input trajectories, 131072 primary complete round applications, 65536 actual full-state difference records and activity counts, 65536 independent reference words; 32768 coordinate tests per actual/reference dataset. Both opposite-pivot rank calculations agree. 512 full-state defect/active-call records replay under Clang; independent public reduced-round API replay of 512 defects (1024 calls) agrees, plus four public hash checks. Source files unchanged. Raw draws, conditioned messages, exact delta, source-derived mask, binary results, JSON, scripts, protocol and hashes included. The test uses one family only; other delta files and all historical proofs were not reconstructed. No external review. No generic DP or linear hull ceiling or concrete sponge security claim. Next unused result ID 021. Iteration 7: higher-order derivatives, preferably calibrated with a known reduced-round structure and an independently sampled ideal null. Planned remaining iterations: 8 nonlinear/algebraic; 9 round constants/symmetry/slide; 10 sponge-specific; 11 adversarial search; 12 final synthesis. Preserve all prior versions and resume from this checkpoint if the conversation ends.

---

## Iteration 7 — targeted higher-order H159 derivative comparison (28 November 2026)

### 17.37 — Scope, prior-work screen and result board

Original scalar C/H fingerprints unchanged (4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6 / 83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c). Prior Research 13 §3 EXCH-H159-001 proves the four-message complementary-support exchange square and its 32 carry-free output checks at R1. Research 02 contains byte-cube all-mask integral exclusions, Research 15/16 contain common-grid higher-order exclusions. Research 17 iteration 2 tested a different 12-dimensional coordinate cube. The new work extends the exchange construction to fixed third- and fourth-order derivatives and provides a complete classification of universal affine output relations for all three fixed geometries at each depth, using new witnesses. Not a re-audit of prior certificates or a general higher-order attack bound.

| ID | Conclusion | Evidence |
|---|---|---|
| R17-HOD-CONTROL-021 | 32 exact zero R1 parity coordinates for fixed orders 2,3,4 on H159; extension of EXCH-H159-001 | Analytic proof plus source support checks |
| R17-HOD-AFF-022 | Those 32 coordinates generate the entire space of universal constant parity masks at R1; at every R2–R8 the space is zero, for each specified geometry | Exact finite-witness rank certificate |
| R17-HOD-NULL-023 | Fresh comparison of all 2048 coordinate parities and a four-bit joint predicate at each order/depth; all later-round tests nonrejecting | Statistical comparison, explicit iid-output coupling |

### 17.38 — Geometry and positive control

Let E(m) embed a 159-byte message with byte 159=0x86 and remaining 96 bytes zero. P_r is the original indexed r-round prefix, F_r=P_r o E. L is Pi o Rho o MDS o Theta. As in Research 13, partition the 16 whole Chi word-pair cells (8*p+y,8*p+y+4), k=4*p+y, into even and odd k. Compute all 1272 linear prefix columns directly using the original C, then construct kernels for the two complementary support restrictions. Both ranks 768, both kernel dimensions 504. Sample fixed A,B from those respective kernels, with A supported after L on even cells and B on odd cells. Choose C,D independently from OS bytes; verify A,B,C,D independent by checking all 16 subset XORs distinct. Directions and coefficient draws retained. These are whole-cell supports, not counts of byte S-box calls. Each order uses a fixed direction set, respectively (A,B), (A,B,C), (A,B,C,D). Define

`Q_{r,k}(m) = XOR_{u in span(A,B[,C,D])} F_r(m XOR u)`.

For every base m, the four A/B vertices have zero XOR after Chi: each cell sees at most one of the two directions, so its outputs cancel in equal pairs. Butterfly is linear. The 32 low-bit Pressure equations in Research 13 are linear (no incoming carry), and fixed round-constant translations cancel on an even number of vertices; final rotations/Ink only relocate these bits. Thus all 32 specified coordinate parities of Q_{1,2} vanish identically. Partition any higher-order cube into A/B squares, one for each remaining subset of directions; XOR the square sums to obtain the same vanishing for k=3,4. No assumption of independent Chi transitions or carries. The direction support constraints were verified through original C. Coordinates LSB-first:

`11,94,139,210,267,350,395,466,523,606,651,722,779,862,907,978,1035,1118,1163,1234,1291,1374,1419,1490,1547,1630,1675,1746,1803,1886,1931,2002`.

Only 11,94,139,210 are in the 256-bit digest. For a cube specified independently of the ideal oracle, iid uniform outputs yield uniform XOR, hence full 32-bit predicate probability 2^-32 and four-bit predicate probability 1/16. For a uniform random permutation these differ by at most binom(2^k,2)/2^2048 via distinct-output coupling. The actual R1 success probability is one for every m, so the reduced-round four/eight/sixteen-query full-state test has advantage at least 1-2^-32-binom(2^k,2)/2^2048. This extends a historical R1 result, not a new stronger-round distinguisher.

### 17.39 — Prospective design, ideal reference and statistics

Protocol, generator, original sources, input draws and reference stream fixed and hashed before round-output evaluation (PRE_RUN.sha256). 2304 independent OS-random message bases per order, 6912 total cubes, 64512 distinct H159 vertices across all three panels (explicitly checked); 516096 primary complete indexed round applications. Every cube retained. Reference draws are iid uniform 2048-bit XOR sums, not full ideal oracle transcripts. For each depth a random permutation on q=64512 distinct inputs is coupled to iid uniform outputs with mismatch at most binom(q,2)/2^2048. Because the cubes are disjoint, under iid outputs all cube sums are independent uniform words at that depth. Across all eight independent ideal-reference permutations, total coupling error is <2^-2014 by union bound. No independence between actual round depths assumed. OS random bytes modeled as uniform; no mathematical proof of physical randomness. The null concerns an ideal permutation sampled independently of the input design; not ordinary PRP security of a fixed public map.

For each order and depth test each of 2048 bit counts against Binomial(2304,1/2), and count four-bit joint-zero predicates against Binomial(2304,1/16). Use conservative doubled smaller inclusive tail, clipped to one, and Bonferroni threshold 0.01/(3*8*2049)=0.000000203351... . Exact binomial distribution evaluated numerically by SciPy; p-values may underflow for extreme R1 results. Primary actual panel: 49176 tests. The separate matched reference panel has the same number and threshold, descriptive control, not pooled into the primary family. Full 32-bit successes, Hamming weights, zero full sums and affine ranks are separate descriptive or deterministic outputs, not extra primary statistical tests. No rejection for any of 43029 R2–R8 tests; minimum later-round raw p=3.350011460227024e-5. Actual R1 has 1079 flagged coordinate tests and three joint-predicate rejections. Ideal panel zero flags. The lack of rejections does not establish zero bias. On the actual fixed function, independent uniform base sampling could support confidence intervals for each fixed predicate; this study uses the above ideal null test and does not assert cryptographic-scale bias bounds.

| Order | Depth | Actual augmented rank | Flagged coordinates | Actual 32-bit hits | Actual 4-bit hits | Ideal 4-bit hits | Actual mean weight | Ideal mean weight |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 2017 | 1015 | 2304 | 2304 | 151 | 919.841146 | 1024.824219 |
| 2 | 2 | 2049 | 0 | 0 | 167 | 149 | 1023.856337 | 1023.900174 |
| 2 | 3 | 2049 | 0 | 0 | 134 | 147 | 1023.532986 | 1024.233941 |
| 2 | 4 | 2049 | 0 | 0 | 134 | 138 | 1023.698351 | 1024.349392 |
| 2 | 5 | 2049 | 0 | 0 | 128 | 155 | 1023.901042 | 1023.582465 |
| 2 | 6 | 2049 | 0 | 0 | 137 | 137 | 1023.826389 | 1024.226562 |
| 2 | 7 | 2049 | 0 | 0 | 133 | 150 | 1024.124132 | 1023.598524 |
| 2 | 8 | 2049 | 0 | 0 | 138 | 144 | 1023.759115 | 1023.171007 |
| 3 | 1 | 2017 | 32 | 2304 | 2304 | 135 | 996.700521 | 1023.914062 |
| 3 | 2 | 2049 | 0 | 0 | 138 | 144 | 1023.276042 | 1023.842014 |
| 3 | 3 | 2049 | 0 | 0 | 145 | 123 | 1025.375868 | 1024.492622 |
| 3 | 4 | 2049 | 0 | 0 | 163 | 141 | 1024.872396 | 1024.133681 |
| 3 | 5 | 2049 | 0 | 0 | 128 | 134 | 1024.421007 | 1023.812934 |
| 3 | 6 | 2049 | 0 | 0 | 170 | 133 | 1024.531684 | 1023.625868 |
| 3 | 7 | 2049 | 0 | 0 | 140 | 128 | 1024.217448 | 1024.445312 |
| 3 | 8 | 2049 | 0 | 0 | 145 | 124 | 1023.430122 | 1024.208767 |
| 4 | 1 | 2017 | 32 | 2304 | 2304 | 156 | 1007.501736 | 1023.997396 |
| 4 | 2 | 2049 | 0 | 0 | 141 | 138 | 1023.460069 | 1023.247396 |
| 4 | 3 | 2049 | 0 | 0 | 151 | 134 | 1024.378472 | 1024.203993 |
| 4 | 4 | 2049 | 0 | 0 | 170 | 143 | 1023.682292 | 1024.111979 |
| 4 | 5 | 2049 | 0 | 0 | 139 | 162 | 1024.529948 | 1024.058594 |
| 4 | 6 | 2049 | 0 | 0 | 153 | 129 | 1023.681858 | 1023.217014 |
| 4 | 7 | 2049 | 0 | 0 | 130 | 126 | 1023.538628 | 1024.144965 |
| 4 | 8 | 2049 | 0 | 0 | 132 | 144 | 1024.434028 | 1024.502604 |

All 24 reference ranks 2049. All 24 actual/reference cells have zero occurrences of a completely zero 2048-bit sum (even at R1, where only certain parities are guaranteed). At R8, the respective maximum observed absolute coordinate correlations are 0.0729167, 0.0729167, 0.0737847 (ideal 0.0668403, 0.0685764, 0.0737847). These maxima are selected over 2048 coordinates; not global correlation bounds. Four-bit joint null mean is 144 hits per 2304 cubes.

### 17.40 — Exact affine classification (R17-HOD-AFF-022)

For each order k and depth r, form the 2304 x 2049 binary matrix with rows `(Q_{r,k}(m),1)`. Two opposite-pivot eliminations give rank 2017 at R1 and 2049 at every depth R2–R8 for every order. At R1 the nullspace has dimension 32. The 32 distinct coordinate vectors with constant term zero are proven universally annihilating by §17.38, and independent. Thus they span the entire sample nullspace, which also equals the universal nullspace: any universal relation must annihilate all sample rows, while every element of this span is universal. In particular no additional mixed mask, or constant-one relation, can be universal at R1 for these fixed directions. At R2–R8 full rank excludes any universal equation `beta dot Q_{r,k}(m)=c` for any nonzero beta and either c on the entire H159 base domain, separately for each fixed geometry. This is a deterministic theorem conditional on exact source evaluations and rank calculation; no statistical assumption is required. Includes digest masks by zero extension. All 2^2048-1 nonzero masks are excluded at each of the 21 later order/depth settings. Does not exclude occasional zero sums, nonconstant biased parities, nonlinear relations, other cube geometries, or higher-order attacks generally. This adds all-mask classification to Research 13's coordinate observations. Not a new global degree or security-bit lower bound.

Under the iid reference model, failure of full augmented rank for a single panel is at most (2^2049-2)*2^-2304 <2^-255 by union bound over nonzero beta and either constant, with ideal-permutation coupling error as above. Full rank is a property expected of these random samples, not evidence of exceeding ideal security.

### 17.41 — Reproduction, limitations and checkpoint

Evidence `KRAKKEN_RESEARCH_17_ITERATION_7_EVIDENCE.zip`: original C/H, design, source producer, raw direction draws, exact directions, bases, ideal and actual 2048-bit XOR sums, all per-bit counts and result JSON, analysis code, rank checks, audit scripts and hashes. Public prefix API independently replays two complete cubes per order at all depths (448 prefix evaluations, 48 full cube sums, 56 production-hash comparisons) and verifies all 64512 distinct vertices and support constraints. Clang recomputed the first two cubes per panel, all 48 sums agree with GCC. These are separate implementation checks of orchestration/rank and cross-compiler replay, not independent cryptographic implementation or external verification. Original production source not modified. All three geometries share A/B; the samples are disjoint but the actual tests are related, so do not multiply security assurances. No inverse cubes or general differential/linear hull bound this iteration. Prior ledger preserved byte-for-byte as a prefix; prior digest retained. No claim of ideal-permutation equivalence or concrete 128/256-bit security.

Checkpoint: iteration 7 of planned 12 complete. Next unused R17 ID 024. Iteration 8 nonlinear/algebraic distinguishers (prefer a new nonlinear observable, not merely another affine rank); 9 round constants/symmetry/slide; 10 sponge-specific; 11 adversarial full-round search; 12 final synthesis. Maintain the same ledger and per-iteration evidence archives. If the chat ends, resume from this ledger and original C/H, with earlier evidence archives for audit.

---

## Iteration 8 — mixed nonlinear algebraic windows and ideal comparison (28 November 2026)

### 17.42 — Scope and result board

Original scalar fingerprints match the historical source (C 4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6; H 83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c). No source edits. Research 01 ALG-REL-001 already classifies arbitrary mixed functions on matching eight-coordinate low-two-bit Pressure windows, and PARTITION-001 classifies separable labels on 16-bit windows. Research 14 §14.4 excludes quadratic equations on paired digest prefixes, a different geometry. This iteration strengthens the matching-chain mixed-window results to arbitrary functions on 12 coordinates and all degree<=3 mixed equations on 16 coordinates, separately for each chain and each cumulative depth. The prior-work screen is targeted, not a full audit. The input checkpoint is fixed at the first round; it is publicly computable for actual Krakken, not a hidden-state oracle for the reference.

| ID | Result | Evidence class |
|---|---|---|
| R17-MIXED-GRAPH-024 | Exact 16-bit R1 support graph and complete degree<=3 vanishing-space dimension 241 on each matching chain | Analytic necessity and finite reachability/rank |
| R17-CUBIC-RANK-025 | All 697 columns independent at R2–R8 in every matching 16-bit window, plus all independent three-parity patterns reachable | Exact finite-witness theorem |
| R17-MIXED-SUPPORT12-026 | All 4096 assignments reachable at every R2–R8 in every matching 12-bit window; all nonzero Boolean equations excluded there | Exact finite-witness theorem |
| R17-NONLINEAR-NULL-027 | Four-bit modular residual and conditional quadratic carry tests against matched ideal projections; no later-depth rejection | Statistical comparison |

### 17.43 — Definitions and exact positive control

E(m) is H159 padding. Z(m) is the first Pressure input after Theta, MDS, Rho, Pi, Chi and Butterfly. For chain j=0..15 put h=j mod 2, i=4 floor(j/2)+h, k=i+2. Let a=Z[i] mod16, c=Z[k] mod16; X=a+16c. For each depth r, take the actual complete P_r(E(m)), undo final Ink and the indexed round constant and, on odd chains, the output rotations 7 (A) and 19 (C). Write A,C for the resulting word low nibbles and Y_r=A+16C. Let z=X+256Y_r; bit order (a0..a3,c0..c3,A0..A3,C0..C3). The X checkpoint never changes with depth. These are matching chains only; no joint 256-bit window theorem. This is a public-source structural diagnostic, not ordinary keyed PRP indistinguishability.

At R1, the second Pressure addition is C_full=c_full+(A_full XOR (A_full<<31)) modulo 2^64. Hence C=(c+A) mod16 identically. This includes e0=C0 XOR c0 XOR A0=0, the genuine quadratic e1=C1 XOR c1 XOR A1 XOR c0*A0=0, and the cubic e2=C2 XOR c2 XOR A2 XOR c1*A1 XOR (c1 XOR A1)*c0*A0=0. There are exactly 16^3=4096 possible profiles in this graph, since a,c,A freely label its candidate points. Necessity follows from arithmetic; attainability of every candidate is established by the actual census below, not assumed. With 65536 distinct valid messages, each of the 16 R1 supports contains all 4096 candidates. The projection to low three bits of each word likewise has exactly 512 profiles.

The 16-bit Boolean ring uses square-free monomials; the degree<=3 subspace has 1+16+120+560=697 dimensions. Exhausting the 4096 theoretical graph points gives evaluation rank 456, hence nullity 241. Actual first 4096 witnesses give the same rank independently for each chain. Exact rank agrees between Python column elimination (both pivot orders) and a separately written C++ monomial-mask row elimination. Thus the universal R1 degree<=3 vanishing space is exactly the graph's degree<=3 vanishing space, dimension 241, containing 2^241-1 nonzero polynomials. No assumptions about independent Pressure carries. This does not imply 241 independent state constraints.

### 17.44 — Frozen design and ideal calibration

DESIGN.md, original C/H, generator, producer, all 65536 OS-random 159-byte messages and all ideal projection bytes were hashed before evaluating actual outputs; PRE_RUN.sha256 verified after execution. Duplicate message check passes. Actual evaluations retain X and all eight Y byte vectors per message (9*16 bytes). Reference uses same X and 16 fresh independently uniform Y bytes at each depth/message, not the actual full reference oracle transcript. For a random 2048-bit permutation independent of the input design, the outputs on these distinct messages are uniform distinct full words. Couple to iid full words before extracting the 16 disjoint byte windows (fixed rotations, relocation and translations preserve uniformity); total coupling error across eight independent ideal permutations is at most 8*binom(65536,2)/2^2048 < 2^-2014. No across-depth independence for actual Krakken. OS bytes assumed iid uniform. Conditioning on the fixed input list and X is valid for the reference. Reference is not a 16-bit permutation: it is a projection of a 2048-bit one.

Let t=(C-c-A) mod16. For each chain and depth under the iid ideal model, t is uniform on 0..15, conditional on X and A. First test: count t=0 versus Binomial(65536,1/16). Second test: conditional on nlow observations with t even (e0=0), count t divisible by four (e1=0) versus Binomial(nlow,1/2). This explicitly tests the nonlinear carry after satisfying the affine relation. Use conservative two-sided doubled smaller inclusive binomial tail clipped to one (SciPy), and threshold 0.01/256=0.0000390625 for 16*8*2 tests. Reference panel separate, same threshold. R1 p-values underflow to zero in JSON; true probabilities are positive. Test design fixed before seeing actual outputs; all counts retained. Rank and support are deterministic witness claims; probabilities are statistical. For a single message and matching chain, the R1 four-bit predicate succeeds certainly, and ideal success is exactly 1/16 (uniform single output), giving advantage 15/16 in this structural game. A single-chain quadratic bit test conditioned on the affine bit has ideal success 1/2, not zero.

### 17.45 — Results and exact theorems

Every entry below is a range over the 16 separately assessed chains, or a total across their 32 primary tests. N=65536 per chain.

| R | Actual cubic rank | Actual 12-bit support | Actual residual-zero count range | Ideal residual-zero count range | Actual flags |
|---:|---:|---:|---:|---:|---:|
| 1 | 456 | 512 | 65536–65536 | 3937–4248 | 32 |
| 2 | 697 | 4096 | 3973–4212 | 4047–4208 | 0 |
| 3 | 697 | 4096 | 3877–4189 | 4016–4139 | 0 |
| 4 | 697 | 4096 | 4014–4176 | 3956–4220 | 0 |
| 5 | 697 | 4096 | 3971–4190 | 3970–4226 | 0 |
| 6 | 697 | 4096 | 4058–4214 | 3958–4221 | 0 |
| 7 | 697 | 4096 | 3938–4169 | 4029–4188 | 0 |
| 8 | 697 | 4096 | 3969–4197 | 3960–4167 | 0 |

All reference ranks 697, all reference 12-bit supports 4096, zero reference flags. Expected residual-zero count 4096. Lowest later actual p-value 0.00038000709667104673 (R3), above the threshold; lowest R8 p-value 0.004193592357498004. R8 conditional quadratic success ranges 0.4929706882–0.5079128371 across actual chains and 0.4944485115–0.5025992294 across reference chains. R8 16-bit support census 41353–41566 actual, 41273–41497 reference; neither is full 65536. Full support at 12 bits does not imply uniform frequencies. No claimed full 16-bit support at later depths or exclusion of all higher-degree equations there.

**R17-CUBIC-RANK-025.** At each r=2,...,8 and chain j, the matrix of degree<=3 monomial values on the first 4096 actual H159 messages has full column rank 697. Any nonzero polynomial in this space that vanished on the full valid-message population would give a nonzero null vector, impossible. This excludes all 2^697-1 nonzero polynomials separately in each of 112 windows (and also any nonconstant polynomial being universally one, by adding the constant). In particular any fixed three independent linear forms on the 16 bits attain all eight assignments: the indicator product of the three requested affine parities is a nonzero polynomial of degree<=3 because independence guarantees an ambient solution. Vanishing of that indicator on all witnesses is impossible by rank. The same implication holds for one or two independent forms. This is a deterministic reachability result, not a probability ceiling or a claim about mixed relations across chains. The complete R1 classification follows from §17.43.

**R17-MIXED-SUPPORT12-026.** In each of the same 112 later windows, dropping the high nibble bit of each of a,c,A,C yields all 4096 distinct 12-bit assignments among 65536 actual witnesses. Any nonzero Boolean function on these coordinates is nonzero at some observed point; hence no universal vanishing equation of any degree, including up to degree 12. Witnesses may differ by window or assignment. This expands ALG-REL-001's matching eight-coordinate support result. Neither result establishes absence of approximate nonlinear predictors, arbitrary other observables, or global eight-round distinguishers.

### 17.46 — Reproduction, assurance and checkpoint

Evidence `KRAKKEN_RESEARCH_17_ITERATION_8_EVIDENCE.zip`: original sources, fixed protocol and input hashes, raw messages, actual 9*16-byte profiles, ideal 8*16-byte streams, complete results JSON, producer, analysis, separate C++ row audit, verification and commands. 65536 primary trajectories, 524288 primary complete indexed round applications, 8388608 actual mixed 16-bit profiles and same number of reference profiles. Public permutation API checks 32 first messages at every depth (256 prefix calls) and production hash checks 32; separate Python bit-extraction checks 32 evenly spaced inputs at all depths (256 additional public prefix calls). Clang 256-message replay matches all 36864 profile bytes; C++ row ranks agree on all 256 actual/reference matrices and graph rank with both Python pivot orders. These are implementation checks on the actual source, not external independent reproduction. Prior ledger preserved verbatim as prefix, prior hash recorded. No original code edits, no new differential/linear-hull ceiling or concrete sponge security bits. Later-round nonrejection is confined to the tested nonlinear predicates and windows, not all ideal-permutation observables. The historical two-round ROT-DDT result remains a counterexample to a universal round-two transition.

Checkpoint: iteration 8 of planned 12 complete; next unused R17 ID 028. Iteration 9 round constants/symmetry/slide (explicitly consider Research 01 cyclic-schedule conjugacy rather than assuming absence); 10 sponge-specific; 11 adversarial full-round search; 12 final synthesis. Keep same ledger plus distinct evidence ZIPs. If chat ends, resume from this ledger, original C/H and relevant earlier evidence.

---

## Iteration 9 — fixed-schedule commutators and cyclic-schedule conjugacy (28 November 2026)

### 17.47 — Scope and relation to earlier work

Original C/H fingerprints match the existing pins (C `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6`; H `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c`). No edits to the original sources. Research 01 SCHEDULE-AFF-001 already excludes universal paired-output affine equations on H159 for all 28 pairs of cyclic schedules at lengths 2–8, but proves a nonlinear cyclic conjugacy at length 8. Its reachability corollary constrains valid-message companions and leaves their existence open. This iteration studies a different fixed-production-schedule observable, not a new proof of the historical identity. Targeted prior-work screen, not exhaustive novelty review.

| ID | Result | Evidence class |
|---|---|---|
| R17-SCHEDULE-REPLAY-028 | Exact historical ordered-composition identity replay, and distinction from production-schedule closure | Inherited analytic identity, fresh checks |
| R17-COMM-AFF-029 | All nontrivial constant parity masks of fixed-schedule single-round commutation defects excluded for 63 of 64 panels | Exact finite-witness theorem |
| R17-COMM-NULL-030 | Matched ideal-permutation commutator comparison, no rejection outside elementary self-commutation control | Statistical comparison |

### 17.48 — Definitions, inherited positive result and ideal baseline

Let R_s be one original complete round at constant index s (indices modulo 8). F_(s,r)=R_(s+r-1)∘...∘R_s and P_r=F_(0,r). The ordered-composition identity F_(s+1,r)∘R_s=R_(s+r)∘F_(s,r) holds by associativity. For r=8 it gives F_(s+1,8)=R_s∘F_(s,8)∘R_s^-1. Fresh original-C evaluations check 32 unrestricted bases per s at every r (2048 identities); all pass. It is an exact relation between different schedules, not a new attack on the fixed production P_8. Against two independent ideal phase oracles, a single such related-phase equality test has ideal probability 2^-2048, but those two oracles are not the production interface. Related schedules defined via conjugation would of course share this identity. The fixed-phase distinction must not be omitted.

The actual observable is D_(s,r)(x)=P_r(R_s(x)) XOR R_s(P_r(x)), i.e. the commutation defect of the unchanged production prefix with the specified one-round map. For r=1,s=0, D=0 identically since P_1=R_0. This is an elementary positive control, not a newly discovered attack. For s=0 the inherited identity yields D_(0,r)(x)=F_(0,r)(R_0(x)) XOR F_(1,r)(R_0(x)) XOR q_r XOR q_0, where q_i is the Ink-shuffled round constant. Since R_0 is bijective and the inherited SCHEDULE-AFF-001 excludes constant parities of the paired-output XOR even on H159, the s=0,r>=2 constant-parity exclusion is already an analytic corollary of that theorem. The new finite-witness census covers all other s at all depths as well. No claim of novelty for the inherited s=0 conclusion.

For a uniform ideal permutation J_r and distinct queried x,R_s(x), the two outputs U,V are a uniform ordered pair of distinct 2048-bit words. D=V XOR R_s(U). Closure has probability (M-fix(R_s))/(M*(M-1)), where M=2^2048, thus <=1/(M-1). Here fix counts fixed points of R_s. In an iid-output approximation D is uniform because R_s is bijective and V is independent uniform. For each depth draw a separate reference table for all 36864 distinct queries; compare after verifying input uniqueness across all eight s panels and reference output uniqueness at each depth. Conditional on the realized input list, uniform distinct output assignments give the correct ideal forward transcript; no inverse queries needed. Coupling error between iid and without-replacement output tables is at most 8*C(36864,2)/2^2048 < 2^-2015. Assumes OS draw bytes iid uniform, and uses independent ideal references for different depths, not a joint ideal round-composition model. These are structural diagnostics for a public fixed map, not keyed PRP games.

### 17.49 — Frozen design, results and statistical tests

2304 independently drawn 2048-bit unrestricted bases per s. DESIGN.md, producer, generator and raw input/reference draws frozen before actual evaluation. Two trajectories per base, with cumulative original indexed rounds. One extra R_s call on each production output at each depth. Raw actual and ideal defects, complete reference output pairs and actual input pairs preserved. All 36864 input states are distinct; all reference output words per depth are distinct. Each of 64 panels tests all 2048 coordinate one-counts and total Hamming weight, with two-sided doubled inclusive smaller Binomial tails (clipped at 1), null p=1/2, familywise threshold 0.01/(64*2049) = 7.62567e-8 approximately, separately for actual and reference. The total-weight test uses the iid ideal joint bit null, not a claim of independent actual coordinates. This is an ideal-observable comparison, not a confidence bound for arbitrary actual correlations. The ideal coupling error applies to the whole collection. Actual base draws iid before any uniqueness checks. No adaptive mask search. The exact ranks do not depend on distributional assumptions. R1 s=0 p-values underflow to zero; exact probabilities positive.

| Depth | Actual rank range | Actual closures (all 18432 bases) | Actual flags | Actual mean weight range | Ideal mean weight range |
|---:|---:|---:|---:|---:|---:|
| 1 | 1–2049 | 2304 | 2049 | 0–1024.6081 | 1023.3286–1024.6736 |
| 2 | 2049 | 0 | 0 | 1023.5911–1024.4266 | 1023.0139–1024.6272 |
| 3 | 2049 | 0 | 0 | 1023.6085–1024.8294 | 1022.9926–1024.6306 |
| 4 | 2049 | 0 | 0 | 1023.6211–1024.8003 | 1022.9240–1025.1745 |
| 5 | 2049 | 0 | 0 | 1023.6549–1025.0916 | 1023.1276–1024.7600 |
| 6 | 2049 | 0 | 0 | 1023.2426–1025.2266 | 1023.0291–1024.3963 |
| 7 | 2049 | 0 | 0 | 1023.5603–1024.6141 | 1023.2409–1024.4271 |
| 8 | 2049 | 0 | 0 | 1023.4644–1024.4596 | 1023.3919–1025.0525 |

All 64 ideal panels rank 2049, zero closures, zero flags. All seven R1 non-control panels also rank 2049 and have zero flags. Exactly 131136 tests per actual/reference set, 114744 later-depth tests per set. No significant deviations outside the intentional positive control. At R8 minimum actual raw p-value across these tests is 6.853739129164287e-5; ideal 4.807696571458643e-5. Smallest actual p-value outside the control across all panels is 3.330571924272739e-6. Statistical nonrejection is not equivalence. Zero observed closures is not proof of universal nonclosure or an upper bound near 2^-2048; this is a limited sample.

### 17.50 — Exact fixed-schedule affine exclusion

For each s,r, the 2304 rows (D_(s,r)(x),1) have rank 2049 except the elementary R1 s=0 control, rank 1. Independent highest-bit Python elimination and lowest-bit C++ elimination agree on all 128 actual/reference panels. Any equation beta·D_(s,r)(x)=c holding for every unrestricted x must give a null vector of the actual augmented matrix. Full column rank makes (beta,c)=(0,0) the only possibility. Therefore for all eight s at each r=2..8, and s=1..7 at r=1, every nonzero beta attains both parity values for some x. In particular, no universal translated commutation relation P_r∘R_s = T_d∘R_s∘P_r holds for any fixed d (T_d(x)=x XOR d). Equivalently none of the eight particular round maps is in the centralizer of P_8, even up to a fixed output translation in the stated sense. This proof excludes all 2^2048-1 nonzero parity masks separately per panel, not every slide geometry, conjugator, related schedule, invariant partition, or rare/probabilistic commutation event. In the ideal iid model the probability of nonfull augmented rank is <=(2^2049-2)*2^-2304 <2^-255 per panel by union bound, plus the coupling error for actual ideal transcripts. Full rank is expected under the reference, not super-ideal security.

### 17.51 — Reproduction, assurance and checkpoint

Evidence archive `KRAKKEN_RESEARCH_17_ITERATION_9_EVIDENCE.zip`: original sources, frozen design and source/draw hashes, complete raw input pairs and ideal forward output transcript, raw actual and reference defects, counts and JSON, independent rank code and results, Clang replay outputs, verification scripts and reproduction commands. 18432 base states, 36864 primary production trajectories, 294912 production-prefix round applications, 147456 actual and 147456 reference commutation defects; 147456 extra R_s calls on each panel's output side plus 18432 R_s input transforms. 2048 historical identity checks; 512 original public prefix API comparisons (both sides for 4 bases per phase and 8 depths). GCC/Clang match 512 defect records per panel and 128 input states. No separate independent permutation implementation or external reproduction. No source modifications. Prior ledger preserved verbatim as prefix and SHA256 recorded. These are finite tests and exact exclusions for the specified maps, not a global proof of pseudorandomness or concrete collision/preimage work. The earlier related-schedule conjugacy remains true; general slide resistance remains open. The elementary R1 positive control is deliberately weaker than previously known two-round structural distinguishers. No new claim about strongest attack depth or security bits.

Checkpoint: iteration 9 of planned 12 complete, next unused R17 ID 031. Iteration 10 sponge-specific capacity, collision and preimage investigations; 11 adversarial full-round distinguisher search; 12 final mathematical synthesis. Preserve same ledger and separate evidence ZIPs. Resume with latest ledger and original C/H if chat ends.

---

## Iteration 10 — adaptive rate cancellation, capacity propagation and sponge boundary checks (28 November 2026)

### 17.52 — Scope and relation to earlier work

Original source fingerprints match the previous ledger pins. Research 02 WORK-SPONGE-INJECTIVITY-021 establishes one-block full-state injectivity and the exact ideal one-block projection match probability; Research 05 documents conditional ideal-sponge benchmarks and previous statistical experiments. This iteration targets a multi-block adaptive message strategy, not a new proof of ideal-sponge indifferentiability or a full collision/preimage attack search. Targeted prior-work screen only. All previous ledger bytes preserved. No source edits.

| ID | Result | Evidence class |
|---|---|---|
| R17-CAP-BRIDGE-031 | Exact equivalence of capacity equality and two-block merge for rate-cancelling messages | Analytic consequence of bijectivity and absorption |
| R17-CAP-RANK-032 | Full augmented rank of all tested stage differences and joint first/second capacity differences at every depth | Exact finite-witness exclusion |
| R17-SPONGE-NULL-033 | Adaptive three-absorption ideal comparison, truncated collision/target counts, and padding/squeeze replay | Statistical comparison and source checks |

### 17.53 — Construction and exact merging criterion

For each original indexed prefix P_r, let B be an arbitrary 160-byte first block. Set S(B)=P_r(B||0^768), R(B)=rate(S(B)), C(B)=cap(S(B)). Construct the 320-byte message M(B)=B||R(B). After the second absorb the state is T(B)=P_r(0^1280||C(B)); after the mandatory additional full padding block the state is U(B)=P_r(T(B) XOR pad), with pad=06||0^158 bytes||80||0^96 bytes. All calls restart the indexed schedule at zero. For r=8 this is the original hash on M(B), with digest the first 32 bytes of U. The construction uses the public permutation to compute the adaptive second block; no hidden-state access assumption is needed. Different depth/reference maps select different messages from the same B. The reference uses a single consistent ideal permutation per depth for every call, rather than independently resampling at each stage.

**R17-CAP-BRIDGE-031.** For any two distinct B,B', equality of C(B) and C(B') is necessary and sufficient for equality of T(B),T(B') and for equality of U(B),U(B'). Proof: the map from capacity to T is injective by P_r bijectivity; adding a fixed pad by XOR and applying P_r are bijective as well. Distinct B produce distinct M(B). Moreover, given two distinct first blocks, second blocks yielding a full-state merge exist if and only if their first-absorption capacities are equal: XOR absorption never changes capacity, and a shared target rate can always be chosen by XORing each first-state rate with that target. A merge persists for identical later absorbed blocks and identical subsequent squeezing. This is a full-state collision mechanism, not a requirement for all possible digest collisions. Pigeonhole guarantees existence of some capacity collision among 2^1280 first blocks into 2^768 capacity values; this provides no efficient method for finding it. In the uniform ideal model for distinct first inputs, the exact capacity equality probability is (2^1280-1)/(2^2048-1), approximately 2^-768. A forward birthday search on such projected outputs has the usual generic scale 2^384, not a lower bound on every capacity collision strategy or the digest collision complexity. For 256-bit digest collision and single-target preimage targets the familiar generic scales are 2^128 and 2^256 respectively under ideal-model assumptions. The exact merge criterion is a direct construction-level consequence, not a claim of novel sponge theory.

### 17.54 — Frozen experimental design and null

2304 pairs of independently OS-random 160-byte B, all 4608 distinct. Freeze input bytes, original C/H, protocol and producer/generator/reference code before actual output generation. Use same B across all eight depths. Save S,T,U for every branch. Ideal oracle per depth maintains forward assignments and unused-output set; sample 256-byte OS draws and reject already assigned outputs. The stored ideal output transcript plus initial B reconstructs all adaptive query inputs. Reconstruct both forward/inverse dictionaries for each actual and reference depth and check consistency/injectivity: all 13824 queries per depth are distinct in every transcript. Reference is exact under iid uniform OS bytes assumption. No across-depth independence claimed for actual outputs. For statistical calibration, couple to fresh iid full words until a query repeats or output repeats. If all sampled capacities are distinct and nonzero, all input queries are distinct: initial inputs have zero capacity, the next two stages inherit distinct capacity fields from prior outputs. A union bound per depth for any zero/equal capacity among q=13824 fresh outputs is q(q+1)/2^769; this also subsumes full-output repeats. Across eight depths error <2^-737. Thus the iid null is suitable for the individual observable tests to that error. This is not a bound for fixed Krakken.

At each stage and depth test 2048 coordinate XOR one-counts, total differential weight, and first-byte equality within pair (p=1/256). At final U test first-byte zero target across all 4608 branches (p=1/256). Doubled smaller inclusive binomial tails, clipped at 1; threshold 0.01/49208 = 2.03218988782e-07 approximately, separately for actual/reference. Total weight uses iid ideal joint bit null. Count birthday collision pairs among all 4608 final digests at 16,32,256 bits descriptively, not as additional tests. Full-capacity collisions per stage and full-state pair closures also descriptive. Predeclared exact augmented ranks at each stage plus concatenated 768-bit capacity differences from S and T. No reduced-round statistical positive control in this geometry; exact duplicate-branch and rate cancellation control plus production API tests. This makes the experiment less sensitive to structural weaknesses than the prior calibrated tests. No claim of independence across actual stages or tests.

### 17.55 — Results

| r | Actual mean differential weight S/T/U | Actual joint capacity rank | Actual final 16-bit collision pairs | Ideal final 16-bit collision pairs | Actual final target8 count | Ideal final target8 count |
|---:|---|---:|---:|---:|---:|---:|
| 1 | 1023.943 / 1024.170 / 1024.368 | 1537 | 151 | 152 | 15 | 24 |
| 2 | 1023.732 / 1024.224 / 1023.625 | 1537 | 147 | 182 | 27 | 20 |
| 3 | 1024.134 / 1023.282 / 1024.342 | 1537 | 166 | 173 | 14 | 11 |
| 4 | 1024.908 / 1023.202 / 1024.345 | 1537 | 157 | 153 | 23 | 22 |
| 5 | 1024.613 / 1023.383 / 1024.008 | 1537 | 170 | 154 | 14 | 18 |
| 6 | 1023.971 / 1023.365 / 1024.393 | 1537 | 182 | 164 | 23 | 17 |
| 7 | 1023.371 / 1024.365 / 1024.368 | 1537 | 157 | 174 | 21 | 26 |
| 8 | 1024.305 / 1023.294 / 1024.543 | 1537 | 191 | 174 | 20 | 22 |

All 24 actual and 24 ideal stage ranks are 2049. All eight actual and eight ideal joint capacity ranks 1537. Zero significant flags in each of 49208 actual and 49208 ideal primary tests. No zero full-state pair differences, no within-stage full-capacity collisions, no 32- or 256-bit final digest collision pairs at any depth in either panel. R8 paired first-byte equality counts S/T/U actual 2/12/10, ideal 3/7/9; expectation 9 per stage. R8 ideal mean weights S/T/U 1024.143/1023.613/1024.027. Expected final target8 count 18; iid expected 16-bit birthday collision count C(4608,2)/65536=161.96484375; 32-bit expected ~0.00247; 256-bit expected ~9.17e-71. Zero full digest collisions at this scale is essentially inevitable under the ideal null and not substantive evidence of 128-bit collision resistance. Target8 is only a truncated target-frequency diagnostic, not a preimage work-factor experiment. Collision counts are descriptive; no post hoc significance assigned. See complete per-coordinate counts and all p-values in results.json (coordinate p-values reproducible from counts). No statistical rejection even at R1, so no round-margin inference from this study.

**R17-CAP-RANK-032.** For each r and each stage W=S,T,U, rows (W(B) XOR W(B'),1) achieve full augmented rank 2049. Thus for any nonzero 2048-bit mask beta, beta·(W(B) XOR W(B')) takes both values over distinct first block pairs in this adaptive family. Likewise, concatenate capacity differences from S and T, obtain 1536-bit V; augmented rank 1537 excludes any nonzero joint capacity mask universally constant over distinct B,B'. Proof: a universal constant-parity equation gives a nonzero null vector of the observed augmented matrix, impossible. This applies separately at each depth including R8, excludes 2^1536-1 nonzero joint mask directions, and is independent of randomness assumptions. Not an exclusion of nonlinear or probabilistic relations, other adaptive strategies, or capacity collision existence. Full rank at R1 shows limited specificity.

### 17.56 — Reproduction, assurance and checkpoint

110592 primary permutation calls, 497664 complete indexed round applications, 110592 reference oracle queries, 55296 full-state pair differences per model, 49208 predefined statistical tests per model. Actual and ideal raw 8*4608*3*256 bytes each, stored. Independent C++ low-pivot row elimination agrees with Python high-pivot integer elimination on all 64 ranks. Clang replay agrees byte-for-byte on 1536 full states (32 pairs per depth). Primary GCC validates 64 adaptive R8 messages against production 321-byte output (including both extra squeezes); Clang repeats same check. Independent manual padding/squeezing wrapper using unchanged P_8 matches original hash API on 105 length/output combinations including 159/160,319/320,479/480 and 159/160/161/320/321 output boundaries. Exact rate cancellation and duplicate-branch control pass. Transcript consistency checked for all actual and reference query/output mappings. Source pins and frozen design hashes checked. Original source unchanged. No separate independent permutation implementation or external peer review. Evidence archive includes full reference and actual transcripts, code, source, analysis logs, ranks, verification and prior ledger hash. No concrete collision/preimage security bound or global equivalence established.

Checkpoint: iteration 10 of planned 12 complete; next ID 034. Iteration 11 adversarial full-round distinguisher search (predefine search and held-out confirmation, account for selection); 12 final synthesis including caveats, reduced-round frontier, exact scope of every theorem, and conditional ideal-sponge benchmark. Preserve same living ledger and separate evidence ZIPs. If chat ends, resume with latest ledger, original C/H, and relevant evidence archives.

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


---

## Iteration 12 — Final synthesis, evidence audit and conditional sponge assessment (28 November 2026)

### 17.60 — Scope and final result board

This completes the planned twelve-iteration Krakken Ideal-Permutation Comparative Study (KIPCS). Iterations 1–11 contain the experiments; this final iteration is an evidence-integrity audit, mathematical synthesis and reviewer handoff, not another full cryptanalytic campaign. The original scalar C/H, earlier 16 ledgers and all previous Research 17 entries are unchanged. The exact source identity is the SHA-256 pair in §17.2. The fixed production permutation is the eight indexed rounds beginning at constant index zero. H159 is the exactly 159-byte message domain with delimiter 0x86 and initial zero capacity; arbitrary-state results are not automatically hash attack results. All concrete source measurements concern the original little-endian scalar implementation, not every optimized implementation or deployment.

| ID | Final result | Evidence class |
|---|---|---|
| R17-SYNTHESIS-037 | Reconciled observed round frontier and scope of exact exclusions; no significant fixed-production R8 deviation in the investigated comparative tests | Synthesis of recorded results, not a new global theorem |
| R17-SPONGE-TARGET-038 | Conditional generic 128-bit collision and 256-bit single-target preimage benchmarks; 384-bit capacity birthday scale | Ideal-model mathematics, not a concrete Krakken lower bound |
| R17-ARCHIVE-AUDIT-039 | All eleven earlier evidence ZIPs, 344 manifest entries, original-source copies, 16 historical ledger fingerprints and nine prior-ledger prefix commitments checked | Fresh integrity verification; not independent cryptanalytic reproduction |

**Final assessment:** the evidence supports the working hypothesis that the original eight-round permutation behaves comparably to an ideal random permutation under the specific investigated cryptanalytic observations. It supplies credible, test-specific reasons for the ideal-permutation design assumption. It does not prove the assumption against arbitrary attacks, establish a concrete security-bit lower bound, or justify equating Krakken's assurance with a standardized, extensively externally reviewed hash.

### 17.61 — Consolidated comparative evidence

| Iteration / result IDs | Observation and scope | Full R8 result and assurance boundary |
|---|---|---|
| 1 / 001–005 | Exact projected DDT comparison on fixed 17D and 22D H159 cubes; 32 and one fresh reference tables | R8 extrema and TV comparable; 2,147,475,200 reference DDT cells. Krakken data inherited from Research 02, not rerun. R1 also typical, so this is not a sensitive round-count test. |
| 2 / 006–008 | Three integral masks on 32 H159 12D cubes; one rotational predicate on 16,384 unrestricted pairs | R1 positives; none of 28 later-depth primary tests rejected; individual coordinate nonconstancy only in this iteration. |
| 3 / 009–011 | Fixed unrestricted post-Chi exchange, four inverse queries and forward bridge | R1 closes 4160/4160; zero observed R8 closures; joint rank 4097/4097. Full ideal mapping transcript not retained. D=0 iff E=0; do not assume independence of actual defects. |
| 4 / 012–014 | Restricted 14D Walsh spectra, held-out differential-linear predictor, one fixed difference | R8 largest absolute restricted coefficient 668 vs 680 reference; all later held-out tests nonrejecting; augmented rank 2049. Not unrestricted LAT or linear-hull bound. |
| 5 / 015–017 | Fixed tail-conjugated boomerang geometry; historical carry-controlled rotational/DDT control | R8 boomerang rank 2049, zero closures; full R2 predicate succeeds 1024/1024, none at R3–R8 in fresh cohort. Full ideal boomerang transcript retained. |
| 6 / 018–020 | Exact conditional H159 family-18 sampler, ordinary vs A1=5 population | All 4096 conditioned pairs A1=5; sampled R2 active calls 250–256, mean 254.9924. R8 rank 2049 in both populations. Not fresh coverage of all 21 classified differences, nor universal A2>=250. |
| 7 / 021–023 | Three fixed higher-order H159 geometries, orders 2,3,4 | R1 rank 2017 and exact 32-dimensional constant parity space; R2–R8 rank 2049 in each geometry. No later significant flags. Not every higher-order direction. |
| 8 / 024–027 | Sixteen specified mixed input-checkpoint/output windows | R8 rank 697/697 for all degree<=3 monomials on each 16-bit window; all 4096 assignments in each 12-bit subwindow. Not arbitrary full-state polynomial relations. |
| 9 / 028–030 | Eight single-round commutators with indexed production prefixes; shifted-schedule identity replay | All R8 commutators rank 2049; no sampled closures; exact related-schedule conjugacy survives R8 and is not a fixed-schedule slide attack. |
| 10 / 031–033 | Adaptive two-block rate cancellation plus padding, joint capacity differences, implementation boundaries | R8 full-stage rank 2049 and joint capacity rank 1537; no significant flags; 105/105 padding/squeeze checks. R1 also typical, so not a sensitive round-margin diagnostic. |
| 11 / 034–036 | 24 directions; byte-local parity and balanced classifiers, independently frozen winners | 12,533,760 parity candidates and 49,152 fitted tables (actual model); R8 held-out 8195/16384 and 8146/16384, respectively. All fourteen later-depth primary tests nonrejecting. Restricted search, not all nonlinear predictors. |

Each observation retains its own domain, sample size, comparator and multiplicity rule. The number of coefficients, masks excluded, or rows evaluated is not the number of independently tested attacks. Cross-depth and cross-test dependence is substantial. No combined p-value, omnibus confidence in security, or percentage of ideality is assigned. No rejected null implies that all attacks fail. Full-rank or reachability theorems are categorical within their stated quantifiers; a nonrejecting statistical test is not a theorem of equal distributions.

### 17.62 — Exact exclusion logic and reference resolution

The general rank argument used repeatedly here is simple and strong: for a specified actual observation V(x) in GF(2)^m, if retained rows (V(x_i),1) have rank m+1, every universal identity a·V(x)=c would annihilate the matrix, contradicting full column rank unless a=c=0. It excludes exactly the nonzero universal constant parity masks of that observation. It neither bounds the probability of an approximate relation nor implies a uniform distribution. A distribution supported on only m+1 affinely independent points could pass the rank criterion. Similarly, evaluating all degree<=3 square-free monomials on a fixed 16-variable window gives 697 columns; full rank excludes every nonzero polynomial of degree<=3 on that window. Attaining every 12-bit assignment excludes every nonzero Boolean vanishing equation on that window, but says nothing about other variables. The R1 rank deficiencies in iterations 7 and 8 are complete classifications only within their respective fixed geometries/windows.

For n iid uniform m-bit observations the augmented rank failure probability is bounded by (2^(m+1)-2)*2^-n, by a union bound over nonzero a and both constants. Examples: m=2048,n=2304 gives <2^-255; m=4096,n=4160 gives <2^-63; m=2048,n=4096 gives <2^-2047. Add the experiment's stated ideal-oracle coupling error where needed. Full rank is expected under the ideal reference. These tiny reference failure probabilities are not concrete Krakken security exponents.

For a fixed predicate and independent uniform bases, zero successes in n trials has one-sided 95% exact binomial upper limit 1-0.05^(1/n). Examples: n=1024 gives 0.00292124, n=2304 gives 0.00129939, n=4096 gives 0.00073111, n=4160 gives 0.00071987. These are illustrative per-predicate limits under iid sampling, not simultaneous bounds or guarantees for adversarially chosen bases; disjointness-conditioned sampling needs its own sampling-law correction. In particular a zero sampled count cannot prove a success probability comparable to 2^-129.448 or 2^-2048. The strongest R8 selected byte parity in iteration 11 has an individual 95% exact interval [0.4924970,0.5078691], while its selected balanced-table classifier has [0.4895069,0.5048788]. These intervals do not cover every candidate. Cryptographically small biases and rare subsets remain beyond this resolution.

The iid projected references have explicit birthday coupling to the ideal full-state oracle on distinct forward inputs, with error at most q(q-1)/2^2049. The actual lazy-sampled forward/inverse experiments maintain mappings. Conditional uniform source bits are a model assumption; OS randomness is a practical implementation choice. Neither a fixed known public permutation nor a finite list of statistical tests constitutes a keyed PRP security game. A known-input evaluator trivially identifies the published map. The design-relevant question is whether structural attacks outperform the applicable ideal generic baseline after accounting for preprocessing, query, time and memory costs.

### 17.63 — Reduced-round frontier and margin

The archive contains genuine weaknesses at reduced depths. Numerous R1 controls are exact, including exchange, integral, carry and local Chi structures. The strongest confirmed complete fixed-production structural distinguisher identified by the targeted historical screen is Research 13 ROT-DDT-R2-001, reproduced in §17.29. For eligible constructed input pairs all 128 prescribed DDT support conditions hold at R2. The iid ideal acceptance is (127/256)^128 = 2^-129.448360..., with negligible distinct-output conditioning correction. This is a structural distinguisher with a public constructor and two forward oracle evaluations after preprocessing; it is not a 129-bit attack-work result or a hash collision/preimage attack. Its complete predicate had 0/1024 successes at every depth R3–R8 in the replay.

Research 11 REB-001-R3 records two partial consecutive weak byte matches through R3. The R3 one-byte frequency 1032/262144 is close to the generic 1/256 benchmark; no useful three-round rebound advantage was established. REB-001-R4 records 1000 endpoint matches and three R3/R4 matches, but neither tracked R1–R3 consecutive chain persists to R4. These facts prevent treating R3 as an established universal barrier or claiming a proven absence of R4 partial structure. Research 01's related-schedule cyclic conjugacy, freshly replayed in iteration 9, survives all eight rounds, but compares different schedules; the production map's commutators with the eight individual rounds are not universally constant, as shown in §17.50. No global slide-attack theorem follows.

There are six rounds beyond the confirmed R2 complete distinguisher and five rounds beyond the R3 partial-match frontier used as a conservative planning reference. The latter is the researcher's approximately five-round **observed depth separation**, not a proven security margin or statement that no stronger distinguisher exists. R1/R2 is an important transition for many tests, while the stronger R2 control loses observed effectiveness at R3. None of this establishes that R2 or R3 is sufficient for deployment. Retain all eight rounds; no round reduction is recommended.

### 17.64 — Historical mathematical context (inherited, not re-proved)

Research 01–16 supply the basis for the newer observations. Research 05 records invertibility and the ideal sponge rationale. Research 11/12 and Research 16 §16.1 record the cumulative S-box activity floors 16 unrestricted, 20 for H159, and 22 for H159 conditional on A1=5; these are lower bounds, not attained minima, and cannot be multiplied into a global differential hull ceiling without a valid dependency argument. Research 12 classifies 21 minimum-activity differences with conditional mass 2^-35 for each. Research 16 records exact one-round unrestricted vectorial degree 1443, R8 all-coordinate degree >=23 and all-nonzero-parity degree >=21 (inherited earlier bounds), a nonzero degree-27 witness at every depth on the specified H159 cube, and inverse single-round degree bounds 573..882. High degree is not automatically a security level, and degrees need not be monotone under composition. Research 14–16 record additional finite-grid and conditional endpoint properties; the population bounds have their own confidence and restrictions. The historical evidence ZIPs for these results were not supplied in this study; the final integrity audit checks ledger texts, not their entire supporting proof archives. Research 06's statistical test record is not official NIST certification.

### 17.65 — Conditional sponge mathematics and intended security targets

The original byte-string sponge has b=2048, r=1280, c=768, n=256 and eight rounds. The delimiter padding (0x06 and final 0x80, combined as 0x86 at remainder 159) is injective for byte strings: remove final high bit, trailing zero padding and delimiter, recovering the message. Every padded message ends in a nonzero block; exact multiples receive an additional block. The construction restarts the schedule at zero for each absorption/squeeze call. The rate is 160 bytes; digest 32 bytes. This is not SHA3-256, notwithstanding the similar padding rule.

For a uniform ideal permutation substituted for the actual core, the standard single-stage generic sponge bound is no greater than the corresponding random-oracle attack probability plus N^2/2^(c-1), using the conservative flat sponge expression published by the Keccak team. N counts underlying primitive work (including calls needed for sponge queries, and inverse queries where allowed), not merely the number of distinct external messages. Reference: https://keccak.team/sponge_duplex.html and Bertoni et al., *On the Indifferentiability of the Sponge Construction*, https://keccak.team/files/SpongeIndifferentiability.pdf. The bound concerns a specified ideal model and attack setting, not a reduction proving concrete Krakken security.

| Primitive query scale N | Conservative additional ideal-sponge term N^2/2^767 |
|---|---|
| 2^64 | 2^-639 |
| 2^128 | 2^-511 |
| 2^192 | 2^-383 |
| 2^256 | 2^-255 |

Generic classical 256-bit random-oracle collision work is of order 2^128, and single-target preimage work of order 2^256, subject to query-cost conventions and sufficient message domain. The ideal sponge capacity birthday scale is 2^384. For the two-block rate-cancelling construction of §17.53, distinct first blocks merge exactly iff their capacities after first absorption match. The ideal pair-match probability is (2^1280-1)/(2^2048-1), approximately 2^-768. This mechanism is not a universal lower bound on state merging; digest collisions do not require internal-state collisions. These benchmarks are classical, not quantum, multi-target, keyed-mode, implementation-side-channel or protocol-level claims. No practical cost estimate at such exponents is inferred from the empirical sample counts.

**Suggested formal security claim:** Krakken-256 is designed to target 128-bit classical collision resistance and 256-bit classical single-target preimage resistance using its original eight-round 2048-bit permutation and 768-bit capacity. The corresponding ideal-permutation sponge has generic security benchmarks consistent with those targets. Research 01–17 supply mathematical and comparative evidence in the stated domains supporting the design rationale. Concrete security of the fixed permutation at those work factors remains unproven. No significant fixed-production eight-round deviation has been identified in the comparative experiments of Research 17; that result is not a claim of absence of all deviations or attacks.

### 17.66 — Fresh archive audit and reproducibility boundary

All eleven previous Research 17 evidence ZIPs were opened and every entry read to check ZIP CRC; every listed SHA-256 manifest entry was recalculated from its archived bytes: 344/344 matched. Original C/H copies in iterations 2–11 match the exact source pins in §17.2. Research 01–16 match all 16 initial `LEDGER_INPUTS.sha256` values. Nine prior-ledger commitments (iterations 3–11) match exact line-boundary prefixes of the present cumulative ledger. Iterations 1–2 do not include a `PRIOR_LEDGER.sha256` commitment; no independent prefix-chain check is claimed for that transition. The final append preserves the iteration-11 ledger bytes exactly; the prefix hash and size are retained. These checks establish consistency and integrity against supplied manifests, not authenticity against a malicious producer or correctness of every experiment. This is not a full rerun of any previous large campaign or independent third-party review. The iteration-11 parity-analysis bug was corrected before final reporting; erroneous intermediate script and results are retained and explicitly invalid (§17.59). No source modifications were made. The final ZIP is a compact synthesis/reviewer handoff and integrity audit; it does not duplicate the eleven separately supplied, checksum-pinned evidence ZIPs. Keep those separately for reproduction.

### 17.67 — Remaining questions and reviewer handoff

Highest-priority open work: (1) unrestricted and H159 full-round differential and linear hull bounds without unjustified trail independence; (2) structural attacks on adaptive rare input classes, more complex conjugators, rebound and meet-in-the-middle strategies, with explicit resource accounting; (3) independent reproduction of historical activity, degree and other finite certificates; (4) independently designed cryptanalysis beyond the families selected here, including concrete collision/preimage and sponge attacks; (5) review of optimized implementations and deployment-specific threat models, which are outside this study. The existing H159 [6,2] and [7,1] activity frontier is not closed here. Independent public expert review remains an important prerequisite for high-assurance use; this study is not standardization or a recommendation to replace established hashes in sensitive systems.

Recommended reviewer order: read §17.65 for the precise target, §17.63 for the strongest actual reduced-round positives, §17.61 for scope, §17.62 for evidence strength, then reproduce iteration 5, 8 and 11 from their saved archives before selecting new adversarial directions. Audit the production source and all inputs; reproduce the most relevant exact rank certificates and conditional sampler. Seek falsifying examples, not only favorable confirmation. The final evidence `AUDIT.json` records each ZIP hash, manifest count, source pins and earlier prefix commitments. `audit.py` independently recalculates those values from the retained original archives; `REVIEWER_HANDOFF.md` is a compact restart guide.

**Final checkpoint:** 12/12 planned iterations complete. Research 17 closes as a comparative study, not as a proof of concrete security. Next unused result ID is R17-040 if a subsequent separately authorized extension is needed. No background research is running. The full cumulative ledger and all eleven earlier evidence archives are sufficient to resume this study's recorded methods, subject to the documented missing historical supporting archives and original randomness transcripts. Original source and older research remain unchanged.
