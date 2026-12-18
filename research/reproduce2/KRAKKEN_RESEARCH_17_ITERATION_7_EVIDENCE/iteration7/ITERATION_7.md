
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
