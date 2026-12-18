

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
