# KGMAS permanent ledger

Iteration 01 closed. All entries refer to the corresponding sections of [the report](iterations/ITERATION_01.md). Numbers are local finding identifiers. Verification is internal.

|ID|Conclusion|Basis|
|---|---|---|
|G01-01|Eight-round scalar bijection and byte DDT maximum four|Historical result rederived with finite rank and table checks|
|G01-02|Zero-row support ≥65536 and both parity fibers ≥81 rates each for every nonzero mask|Direct enumeration and 81 augmented rank certificates|
|G01-03|At least 2^1296 states at each data depth ≥2 from zero, plus entropy and collision inequalities|Majorization under fresh uniform full blocks|
|G01-04|Zero class size ≥65537 and period ≤2^752, with an exact criterion for strict squared norm loss|Flow and common successors|
|G01-05|Strict squared mass deficit for each capacity Walsh column restricted to capacity inputs|Zero-row parity witnesses and orthogonality|

[Execution](evidence/check.txt) uses [driver](experiments/run.sh), [scalar harness](experiments/check.c) and [checker](experiments/check.py). Reproduce with bash experiments/run.sh. Integrity records in logs/start and logs/end use sha256sum -c SOURCE_MANIFEST.sha256 -c HISTORICAL_MANIFEST.sha256. The MDS test initially used contiguous words, which did not test an entire slice. Only the corrected strided run supports G01-01.

## Iteration 02 | Closed

See [derivations](iterations/ITERATION_02.md), [rank and window records](evidence/02-final.txt) and [color consistency](evidence/02-colour.txt). G01-01 through G01-05 retained after review.

|ID|Conclusion|Basis|
|---|---|---|
|G02-01|Closed capacity sets lift to rate-saturated invariant sets. Group orbits give classes and edge phases characterize peripheral eigenfunctions.|Universal finite proof|
|G02-02|Connected overlap for some power characterizes uniform convergence, strict centered contraction and strict entropy loss for that power.|Universal proof with conditional bounds|
|G02-03|Zero orbit rank 2048, graph affine dimensions 4096 and 1536 for full and capacity graphs respectively. Forward degree floor 20 would exclude quotient partitions through codimension 20.|Scalar rank replay and separate conditional argument|
|G02-04|Strict operator bound on all centered observables of any one contiguous 12-bit window.|Exact histograms and variance proof|
|G02-05|The tested transitions and reviewed algebraic properties permit reducible, irreducible periodic and mixing abstract completions.|Exact partial coloring and constructive existence proof|

## Iteration 03 | Closed

[Proofs and audit](iterations/ITERATION_03.md) · [Rank certificate](evidence/03-ranks.txt) · [Independent coloring check](evidence/03-review.txt)

|ID|Conclusion|Evidence|
|---|---|---|
|G03-01|Fixed-capacity first Chi gives uniform projections on every three complete word pairs, exactly four deficient quartets with explicit 64-bit syndromes, and a bijective ten-pair rate coordinate.|Scalar binary rank certificate and pair inversion|
|G03-02|Final Pressure admits a 1280-bit complement to capacity. Two specified last Chi pairs are jointly uniform conditional on any output capacity under uniform full state.|Analytical inversion and Butterfly rank 1792|
|G03-03|Conditional expectation on the free first-boundary coordinate bounds the remaining capacity gain. Full column rank of the resulting counts would suffice for strict contraction.|Conditional theorem, rank premise open|

The G02-05 review confirmed the claimed abstract scope. No change to earlier permanent entries.

## Iteration 04 | Differential assurance audit closed

[Report and proofs](iterations/ITERATION_04.md) · [Scalar grid replay](evidence/04-grid.txt) · [Rank evidence](evidence/04-weighted.txt) · [Arithmetic](evidence/04-audit.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G04-01|Endpoint mass is a weighted conditional sum. A specified trace inherits the minimum valid cut bound. Permutation examples attain complete recombination.|Universal deduction and counterexample|
|G04-02|Serial cell maximum 1/64 and sharp first-Chi maximum 2^-322 across unrestricted single-byte directions.|Independent local and scalar-prefix replay|
|G04-03|R8 grid endpoint maxima 2^-13 on J, 2^-17 on F for W11, ≤2^-11 for every nonzero F direction, with a weak full-domain corollary.|Exact scalar census and analytic extension|
|G04-04|Inherited exclusions imply activity floors 16/20/22. Exactly five abstract H159 sequences remain at total 20.|Conditional theorem and exact integer census|
|G04-05|Research 15 §§9,12 confidence arithmetic and Research 16 §8 packing implication checked. Original sample passes unverified.|Conditional statistical and analytical deductions|
|G04-06|Uniform H159, any single-byte direction, any prescribed first post-Chi target ≤2^-315.|Affine rank bound and exhaustive direction certificate|

Earlier entries stand. Capacity remains provisionally closed with the outstanding obligations preserved.

## Iteration 05 | Differential phase provisionally closed

[Report](iterations/ITERATION_05.md) · [Clang replay](evidence/05-replay.txt) · [Support ranks](evidence/05-fibers.txt) · [Byte-union verification](evidence/05-cover.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G05-01|Pointwise reference domination passes through shared continuations. Conditioning renormalizes the factor. Completing affine coordinates supplies an exact conditional model for G04-06.|Analytical theorem with explicit premises|
|G05-02|Maximum H159 active-cell input rank 915 for single-byte directions. At least 357 free bits per raw fiber and at least 2^358 bases per attainable first-Chi XOR. Unrestricted single-byte cuts retain at least 2^1096 bases.|Exact scalar rank and support certificates plus counting|
|G05-03|Conditional full-state point ceilings persist through injective continuation. Endpoint XOR control requires additional compatible-pair counts.|Construction-specific consequence and counterexample to stronger transfer|
|G05-04|On a grid attaining the pair-count minimum DP, arbitrary reweighting has peak equal to the largest total weight of a translated pair.|Universal theorem applied to verified R8 grids|

The prior nineteen findings are retained. No concrete security level or global convergence guarantee follows.

## Iteration 06 | Linear foundations and audit closed

[Proofs](iterations/ITERATION_06.md) · [Per-mask data](evidence/06-caps.txt) · [Exact sums](evidence/06-sum.txt) · [Graph checks](evidence/06-graph.txt) · [Restricted spectra](evidence/06-grid.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G06-01|Normalized byte and cell maxima 1/8. Sharp unrestricted one-round maximum 2^-360 across 32 individual coordinates, attained at bits 395 and 907.|Analytical factorization and finite reconstruction|
|G06-02|Affine-frequency bounds verified for bits 11,139, their XOR and all 15 nonzero parities of bits 11–14 at one round.|Scalar ranks and exact spectra|
|G06-03|One-round unrestricted selected-family squared cap sums <2^-586 and <2^-446 for V8 and V10 respectively. Ten-dimensional threshold strengthened.|Constructive Fourier and clique certificate|
|G06-04|For the full eight-round permutation, partial sums selecting these first-round output masks are below 2^-293 and 2^-223 in absolute value. Complement uncontrolled.|Analytical deduction and counterexamples|
|G06-05|Four disjoint full-rank graph batches in each domain give absolute correlation ≤1−8/2^n for nontrivial joint masks on uniform n-bit inputs, n=2048 or 1272.|Exact finite witnesses|
|G06-06|Complete eight-round correlation extrema on the 14-dimensional H159 grid are 704/16384 for the first digest byte and 756/16384 for internal V10.|Exhaustive restricted transforms|

Earlier 23 findings preserved. The complete eight-round small-correlation problem remains open.

**G06-07.** Exact finite verification of all H159 first-Chi projections onto up to four aligned byte pairs. The sharp maximum absolute checkpoint correlation at exactly t active cells is 2^(-3t) for t=1,…,4. [Rank record](evidence/06-four.txt).

## Iteration 07 | Linear phase provisionally closed

[Proofs and audit](iterations/ITERATION_07.md) · [Replay](evidence/07-replay.txt) · [Distance check](evidence/07-distance.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G07-01|The omitted matrix has squared Frobenius norm D−s and operator norm one for any proper selection on the centered unrestricted space. V10 leaves more than 1−2^-446 energy per nonzero row.|Universal projection identity and actual certified consequence|
|G07-02|An exact interval for residual alignment characterizes a complete endpoint cap. Parallel and cancelling examples delimit what magnitude data can imply.|Analytical equivalence and conditional criteria|
|G07-03|H159 first-nibble formal partial sum <2^-428. For nonzero input parity its conditional expectation on that nibble has norm <2^-428 under the actual message law.|Analytical deduction from G06-02|
|G07-04|Every nontrivial graph parity has ≥20 witnesses of each sign, yielding absolute C ≤1−40/2^n with n=2048 or 1272 on the respective uniform populations.|Exact parity-check computation and counting|
|G07-05|The frozen G06 graph and grid outputs and actual first round admit abstract completions with matched-mask correlations at least 1−4·46784/2^n.|Constructive counterexample to sufficiency|

The earlier 30 findings remain intact. Small complete eight-round correlations have not been proved globally.

## Iteration 08 | Collision foundations

[Report](iterations/ITERATION_08.md) · [Mathematical checks](evidence/08-math.txt) · [Scalar checks](evidence/08-scalar.txt) · [Short census](evidence/08-short.txt)

|ID|Finding|Basis|
|---|---|---|
|G08-01|Verified scalar framing, call accounting, separation and the limits of truncation.|Source proof and 640 length controls|
|G08-02|Exact classical ideal-digest success curve and verified 50% threshold 400651869298001176472314306405665023048 distinct evaluations.|Universal counting and rational inequalities|
|G08-03|Ideal-permutation restricted law and direct adaptive collision bound including inverse calls, with separate indifferentiability accounting.|Conditional ideal-model proofs|
|G08-04|Distinct-pair correction, entropy and TV inequalities, and the distinction between conditional and independent collisions.|Analytical deductions|
|G08-05|Research 15 joint all-pass coverage exceeds 99.3829% under its stated model. Original sample pass unverified.|Conditional statistical deduction and exact arithmetic|
|G08-06|First 48 bits injective separately on the 65793 messages through length two and on the 262144-message F grid. Zero derivative target excluded within F.|Exhaustive scalar certificates|

All prior entries remain. The 128-bit collision target is unproved for the fixed hash.

## Iteration 09 — Preimage assurance

[Proofs, experiments and qualifications](iterations/ITERATION_09.md)

* G09-01. Exact classical fresh independent ideal-target law, finite exhaustion and certified integer median. Analytical with rational check.
* G09-02. Optimal ideal generated-target success 1−(1−1/K)^q(1−w(q)) for top-q source mass w, with distinct joint-conditioned and image-uniform laws. Analytical.
* G09-03. Conditional public random permutation transfer with simulator and challenge costs, plus exact one-block digest-only sampling laws. No fixed-P transfer.
* G09-04. Fixed-map blind target laws and exact full-state total variation transport through fresh uniform absorption and fixed suffix, giving a conditional target comparison. Analytical.
* G09-05. Exact scalar first-48-bit injectivity across the union of F and lengths 0–2, 327,937 messages. Finite computational certificate only.

## Iteration 10 — Adaptive-input assurance

[Proofs and scope](iterations/ITERATION_10.md)

* G10-01 — Universal transcript transfer by posterior domination and joint TV. At most L leaves multiply average optimal guessing by at most L, with no equivalent worst-leaf claim.
* G10-02 — Construction-specific one-round H159 nibble and residual message parity bounds on every consistent interleaved affine/nibble transcript. Error parameter 53·2^(d−432) for total affine codimension d.
* G10-03 — Exact R8 posterior pair optimum for adaptive direction and target guesses on J and F/W11. Sharp average bound min(1,2L/N) for uniform hidden grid bases with arbitrary L-leaf observations.
* G10-04 — Conditional R14 selector audit. Joint all-pass false-report cap <2.288·10^-6 in §14.11 and verified §14.6 numerical implications. Historical pass data unavailable.

## Iteration 11 — Critical assurance audit

[Report](iterations/ITERATION_11.md) and [incoming verification register](VERIFICATION_REGISTER.md). All 50 earlier IDs retained. The three entries below are new exact computational certificates with analytical deductions.

* G11-01 — On the H159 padded state and on unrestricted P, every nonzero full-state output parity has degree ≥20, including all nonzero H159 digest parities. New 5985×2048 rank certificate. This supplies the missing forward premise for G02-03 through codimension 20.
* G11-02 — Every nonzero parity of the full unrestricted eight-round inverse has degree ≥16 by a new 4845×2048 rank certificate.
* G11-03 — On unrestricted and H159 full-state graphs, no universal nontrivial binary equation using arbitrary affine terms and all square-free pair products within the first 72 variable input and first 72 output bits. New ranks 14393 and 13617.

These entries strengthen or reconstruct historical conclusions. No exact global degree, absence of arbitrary nonlinear relations or computational security claim follows. The temporary conditional status in earlier reports records the evidence available then.

## Iteration 12 · Research 20 closure and historical status clarification

The research owner confirms that the Research 01–19 certificates exist, are available and were verified repeatedly in the historical investigations. They constitute the established mathematical baseline within their original domains and assumptions. Earlier references to missing, unavailable or unreplayed historical artifacts describe **local KGMAS workspace access and additional reproduction only**. Earlier archive lists are retained as dated provenance records. They are superseded as requests or outstanding mathematical obligations. The historical results are not reopened on that account. Statistical coverage remains tied to the stated sampling designs. Owner confirmation and internal reconstruction are distinct from external peer review.

See the [53-finding comparison](HISTORICAL_COMPARISON.md), [final assessment](FINAL_MATHEMATICAL_ASSESSMENT.md) and [closing report](iterations/ITERATION_12.md). The comparative A–G labels are separate from prior verification codes.

**Final count.** 12 completed iterations, 53 permanent findings through G11-03. Iteration 12 synthesizes existing results. Primary totals are A 8, B 14, C 7, D 8, E 11, F 2 and G 3. No additional identifier or future iteration is authorized by this record.
