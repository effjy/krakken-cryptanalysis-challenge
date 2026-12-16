# KGMAS permanent ledger

Iteration 01 closed. All entries refer to the corresponding sections of [the report](reproduce5/iterations/ITERATION_01.md). Numbers are local finding identifiers. Verification is internal.

|ID|Conclusion|Basis|
|---|---|---|
|G01-01|Eight-round scalar bijection and byte DDT maximum four|Historical result rederived with finite rank and table checks|
|G01-02|Zero-row support ≥65536 and both parity fibers ≥81 rates each for every nonzero mask|Direct enumeration and 81 augmented rank certificates|
|G01-03|At least 2^1296 states at each data depth ≥2 from zero, plus entropy and collision inequalities|Majorization under fresh uniform full blocks|
|G01-04|Zero class size ≥65537 and period ≤2^752, with an exact criterion for strict squared norm loss|Flow and common successors|
|G01-05|Strict squared mass deficit for each capacity Walsh column restricted to capacity inputs|Zero-row parity witnesses and orthogonality|

[Execution](reproduce5/evidence/check.txt) uses [driver](reproduce5/experiments/run.sh), [scalar harness](reproduce5/experiments/check.c) and [checker](reproduce5/experiments/check.py). Reproduce with bash experiments/run.sh. Integrity records in logs/start and logs/end use sha256sum -c SOURCE_MANIFEST.sha256 -c HISTORICAL_MANIFEST.sha256. The MDS test initially used contiguous words, which did not test an entire slice. Only the corrected strided run supports G01-01.

## Iteration 02 | Closed

See [derivations](reproduce5/iterations/ITERATION_02.md), [rank and window records](reproduce5/evidence/02-final.txt) and [color consistency](reproduce5/evidence/02-colour.txt). G01-01 through G01-05 retained after review.

|ID|Conclusion|Basis|
|---|---|---|
|G02-01|Closed capacity sets lift to rate-saturated invariant sets. Group orbits give classes and edge phases characterize peripheral eigenfunctions.|Universal finite proof|
|G02-02|Connected overlap for some power characterizes uniform convergence, strict centered contraction and strict entropy loss for that power.|Universal proof with conditional bounds|
|G02-03|Zero orbit rank 2048, graph affine dimensions 4096 and 1536 for full and capacity graphs respectively. Forward degree floor 20 would exclude quotient partitions through codimension 20.|Scalar rank replay and separate conditional argument|
|G02-04|Strict operator bound on all centered observables of any one contiguous 12-bit window.|Exact histograms and variance proof|
|G02-05|The tested transitions and reviewed algebraic properties permit reducible, irreducible periodic and mixing abstract completions.|Exact partial coloring and constructive existence proof|

## Iteration 03 | Closed

[Proofs and audit](reproduce5/iterations/ITERATION_03.md) · [Rank certificate](reproduce5/evidence/03-ranks.txt) · [Independent coloring check](reproduce5/evidence/03-review.txt)

|ID|Conclusion|Evidence|
|---|---|---|
|G03-01|Fixed-capacity first Chi gives uniform projections on every three complete word pairs, exactly four deficient quartets with explicit 64-bit syndromes, and a bijective ten-pair rate coordinate.|Scalar binary rank certificate and pair inversion|
|G03-02|Final Pressure admits a 1280-bit complement to capacity. Two specified last Chi pairs are jointly uniform conditional on any output capacity under uniform full state.|Analytical inversion and Butterfly rank 1792|
|G03-03|Conditional expectation on the free first-boundary coordinate bounds the remaining capacity gain. Full column rank of the resulting counts would suffice for strict contraction.|Conditional theorem, rank premise open|

The G02-05 review confirmed the claimed abstract scope. No change to earlier permanent entries.

## Iteration 04 | Differential assurance audit closed

[Report and proofs](reproduce5/iterations/ITERATION_04.md) · [Scalar grid replay](reproduce5/evidence/04-grid.txt) · [Rank evidence](reproduce5/evidence/04-weighted.txt) · [Arithmetic](reproduce5/evidence/04-audit.txt)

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

[Report](reproduce5/iterations/ITERATION_05.md) · [Clang replay](reproduce5/evidence/05-replay.txt) · [Support ranks](reproduce5/evidence/05-fibers.txt) · [Byte-union verification](reproduce5/evidence/05-cover.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G05-01|Pointwise reference domination passes through shared continuations. Conditioning renormalizes the factor. Completing affine coordinates supplies an exact conditional model for G04-06.|Analytical theorem with explicit premises|
|G05-02|Maximum H159 active-cell input rank 915 for single-byte directions. At least 357 free bits per raw fiber and at least 2^358 bases per attainable first-Chi XOR. Unrestricted single-byte cuts retain at least 2^1096 bases.|Exact scalar rank and support certificates plus counting|
|G05-03|Conditional full-state point ceilings persist through injective continuation. Endpoint XOR control requires additional compatible-pair counts.|Construction-specific consequence and counterexample to stronger transfer|
|G05-04|On a grid attaining the pair-count minimum DP, arbitrary reweighting has peak equal to the largest total weight of a translated pair.|Universal theorem applied to verified R8 grids|

The prior nineteen findings are retained. No concrete security level or global convergence guarantee follows.

## Iteration 06 | Linear foundations and audit closed

[Proofs](reproduce5/iterations/ITERATION_06.md) · [Per-mask data](reproduce5/evidence/06-caps.txt) · [Exact sums](reproduce5/evidence/06-sum.txt) · [Graph checks](reproduce5/evidence/06-graph.txt) · [Restricted spectra](reproduce5/evidence/06-grid.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G06-01|Normalized byte and cell maxima 1/8. Sharp unrestricted one-round maximum 2^-360 across 32 individual coordinates, attained at bits 395 and 907.|Analytical factorization and finite reconstruction|
|G06-02|Affine-frequency bounds verified for bits 11,139, their XOR and all 15 nonzero parities of bits 11–14 at one round.|Scalar ranks and exact spectra|
|G06-03|One-round unrestricted selected-family squared cap sums <2^-586 and <2^-446 for V8 and V10 respectively. Ten-dimensional threshold strengthened.|Constructive Fourier and clique certificate|
|G06-04|For the full eight-round permutation, partial sums selecting these first-round output masks are below 2^-293 and 2^-223 in absolute value. Complement uncontrolled.|Analytical deduction and counterexamples|
|G06-05|Four disjoint full-rank graph batches in each domain give absolute correlation ≤1−8/2^n for nontrivial joint masks on uniform n-bit inputs, n=2048 or 1272.|Exact finite witnesses|
|G06-06|Complete eight-round correlation extrema on the 14-dimensional H159 grid are 704/16384 for the first digest byte and 756/16384 for internal V10.|Exhaustive restricted transforms|

Earlier 23 findings preserved. The complete eight-round small-correlation problem remains open.

**G06-07.** Exact finite verification of all H159 first-Chi projections onto up to four aligned byte pairs. The sharp maximum absolute checkpoint correlation at exactly t active cells is 2^(-3t) for t=1,…,4. [Rank record](reproduce5/evidence/06-four.txt).

## Iteration 07 | Linear phase provisionally closed

[Proofs and audit](reproduce5/iterations/ITERATION_07.md) · [Replay](reproduce5/evidence/07-replay.txt) · [Distance check](reproduce5/evidence/07-distance.txt)

|ID|Conclusion|Classification|
|---|---|---|
|G07-01|The omitted matrix has squared Frobenius norm D−s and operator norm one for any proper selection on the centered unrestricted space. V10 leaves more than 1−2^-446 energy per nonzero row.|Universal projection identity and actual certified consequence|
|G07-02|An exact interval for residual alignment characterizes a complete endpoint cap. Parallel and cancelling examples delimit what magnitude data can imply.|Analytical equivalence and conditional criteria|
|G07-03|H159 first-nibble formal partial sum <2^-428. For nonzero input parity its conditional expectation on that nibble has norm <2^-428 under the actual message law.|Analytical deduction from G06-02|
|G07-04|Every nontrivial graph parity has ≥20 witnesses of each sign, yielding absolute C ≤1−40/2^n with n=2048 or 1272 on the respective uniform populations.|Exact parity-check computation and counting|
|G07-05|The frozen G06 graph and grid outputs and actual first round admit abstract completions with matched-mask correlations at least 1−4·46784/2^n.|Constructive counterexample to sufficiency|

The earlier 30 findings remain intact. Small complete eight-round correlations have not been proved globally.

## Iteration 08 | Collision foundations

[Report](reproduce5/iterations/ITERATION_08.md) · [Mathematical checks](reproduce5/evidence/08-math.txt) · [Scalar checks](reproduce5/evidence/08-scalar.txt) · [Short census](reproduce5/evidence/08-short.txt)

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

[Proofs, experiments and qualifications](reproduce5/iterations/ITERATION_09.md)

* G09-01. Exact classical fresh independent ideal-target law, finite exhaustion and certified integer median. Analytical with rational check.
* G09-02. Optimal ideal generated-target success 1−(1−1/K)^q(1−w(q)) for top-q source mass w, with distinct joint-conditioned and image-uniform laws. Analytical.
* G09-03. Conditional public random permutation transfer with simulator and challenge costs, plus exact one-block digest-only sampling laws. No fixed-P transfer.
* G09-04. Fixed-map blind target laws and exact full-state total variation transport through fresh uniform absorption and fixed suffix, giving a conditional target comparison. Analytical.
* G09-05. Exact scalar first-48-bit injectivity across the union of F and lengths 0–2, 327,937 messages. Finite computational certificate only.

## Iteration 10 — Adaptive-input assurance

[Proofs and scope](reproduce5/iterations/ITERATION_10.md)

* G10-01 — Universal transcript transfer by posterior domination and joint TV. At most L leaves multiply average optimal guessing by at most L, with no equivalent worst-leaf claim.
* G10-02 — Construction-specific one-round H159 nibble and residual message parity bounds on every consistent interleaved affine/nibble transcript. Error parameter 53·2^(d−432) for total affine codimension d.
* G10-03 — Exact R8 posterior pair optimum for adaptive direction and target guesses on J and F/W11. Sharp average bound min(1,2L/N) for uniform hidden grid bases with arbitrary L-leaf observations.
* G10-04 — Conditional R14 selector audit. Joint all-pass false-report cap <2.288·10^-6 in §14.11 and verified §14.6 numerical implications. Historical pass data unavailable.

## Iteration 11 — Critical assurance audit

[Report](reproduce5/iterations/ITERATION_11.md) and [incoming verification register](reproduce5/VERIFICATION_REGISTER.md). All 50 earlier IDs retained. The three entries below are new exact computational certificates with analytical deductions.

* G11-01 — On the H159 padded state and on unrestricted P, every nonzero full-state output parity has degree ≥20, including all nonzero H159 digest parities. New 5985×2048 rank certificate. This supplies the missing forward premise for G02-03 through codimension 20.
* G11-02 — Every nonzero parity of the full unrestricted eight-round inverse has degree ≥16 by a new 4845×2048 rank certificate.
* G11-03 — On unrestricted and H159 full-state graphs, no universal nontrivial binary equation using arbitrary affine terms and all square-free pair products within the first 72 variable input and first 72 output bits. New ranks 14393 and 13617.

These entries strengthen or reconstruct historical conclusions. No exact global degree, absence of arbitrary nonlinear relations or computational security claim follows. The temporary conditional status in earlier reports records the evidence available then.

## Iteration 12 · Research 20 closure and historical status clarification

The research owner confirms that the Research 01–19 certificates exist, are available and were verified repeatedly in the historical investigations. They constitute the established mathematical baseline within their original domains and assumptions. Earlier references to missing, unavailable or unreplayed historical artifacts describe **local KGMAS workspace access and additional reproduction only**. Earlier archive lists are retained as dated provenance records. They are superseded as requests or outstanding mathematical obligations. The historical results are not reopened on that account. Statistical coverage remains tied to the stated sampling designs. Owner confirmation and internal reconstruction are distinct from external peer review.

See the [53-finding comparison](reproduce5/HISTORICAL_COMPARISON.md), [final assessment](reproduce5/FINAL_MATHEMATICAL_ASSESSMENT.md) and [closing report](reproduce5/iterations/ITERATION_12.md). The comparative A–G labels are separate from prior verification codes.

**Final count.** 12 completed iterations, 53 permanent findings through G11-03. Iteration 12 synthesizes existing results. Primary totals are A 8, B 14, C 7, D 8, E 11, F 2 and G 3. No additional identifier or future iteration is authorized by this record.


---

## Research 20 reproduction archive

The archive includes the scalar sources, all twelve reports, the 53-finding ledger, proof obligations, verification register, evidence, programs and logs. The original integrity manifests also cover the pinned Research 01–19 snapshots included in the archive. Historical citations refer to those snapshots. Some links in the historical snapshots point to earlier reproduction packages or other assets outside the KGMAS workspace. Those links retain their historical paths and require the original historical collection to resolve. Recorded runs and toolchain details are in the archived iteration reports and logs. [Research map](reproduce5/RESEARCH_MAP.md) · [Final package manifest](reproduce5/FINAL_MANIFEST.sha256)

---

# Research 20 · Final mathematical assessment of scalar Krakken-2048

**Krakken Global Mathematical Assurance Study · 12 iterations · 53 permanent findings**

## Decision

The original parameters are adequate for the intended classical generic benchmarks **under the ideal public-permutation sponge model**. The fixed eight-round permutation has verified algebraic, distributional and finite-domain properties. Some properties impose substantial constraints on exact relations. Others quantify the behavior of narrowly specified experiments. No result in the cumulative record establishes a practical compromise of the complete original eight-round hash. **The record also does not prove 128-bit collision resistance, 256-bit preimage resistance or a general adaptive security bound for fixed Krakken.**

The two assessments answer different questions. A successful structural test at reduced depth is evidence about those rounds. An absence of detected deviations at eight rounds gives no lower bound on the resources of all possible strategies.

### Basis of assessment

Research 01–19 supplies the established historical baseline. The owner confirms availability and repeated prior verification of its certificates. Statements in earlier KGMAS documents about unavailable material refer to local workspace access at that time. KGMAS adds analytical deductions, limited independent reconstructions, new finite computations and counterexamples. Historical tests retain their original sampling assumptions. Internal verification, including new code using the same specification, carries no claim of independent external peer review.

The [53-entry comparison](reproduce5/HISTORICAL_COMPARISON.md) provides historical locators and numerical comparisons. The [verification register](reproduce5/VERIFICATION_REGISTER.md) separates evidence methods. The [ledger](reproduce5/RESEARCH_LEDGER.md) indexes the individual proofs. Findings may share an experiment or a premise. Counts measure documentation, not the amount of security.

## Construction and ideal comparison

Each primitive call uses eight indexed rounds starting at index zero on a 2048-bit state. The byte interface starts at zero, XORs 160-byte rate blocks, leaves 96 capacity bytes untouched by injection, and pads with 06 and a terminal high bit (86 when merged). A full last data block requires an extra padding block. The 256-bit digest is the first 32 output bytes. The implementation studies use little-endian scalar serialization. Input length l and positive output length d in bytes cost floor(l/160)+ceil(d/160) primitive calls. One-block messages of lengths 0–159 enter different full states. A fixed common continuation preserves full-state separation. Truncation discards that implication.

### Which observations bear on ideal behavior?

|Evidence|What it establishes|What it cannot establish|
|---|---|---|
|Universal permutation facts|Uniform full input gives uniform full output. Equal-size rate fibers make the fresh-block capacity kernel doubly stochastic. Normalized Walsh composition is orthogonal.|Convergence from zero, independent successive states or small individual correlations. Identity meets the universal conditions.|
|Construction-specific R8 structure|Spanning zero orbit, trivial binary linear centralizer, full graph affine dimensions, strengthened degree floors, restricted quadratic exclusions and even permutation sign.|A uniform draw from all permutations. Sign is a deterministic global distinction. Fewer than B−1 exposed entries of a B-point ideal permutation leave opposite-sign completions by swapping unused images.|
|Exact finite R8 behavior|Uniform-grid derivative optimality and short-prefix uniqueness in the documented populations, plus exact selected spectra. These outcomes are compatible with well-dispersed outputs.|A census on a subspace says nothing quantitative about worst-case choices elsewhere without a transfer theorem.|
|Statistical R8 behavior|R15 collision and heavy-atom ceilings under controlled sampling. R17's rate-cancellation comparison reported no significant flags in 49208 predefined tests per model. Corrected R8 validation counts for frozen classifiers were 8195 and 8146 of 16384.|Equality to the ideal law, independent tests, universal power against alternatives, or safe extrapolation to rare chosen inputs.|
|Reduced rounds and altered schedules|R01 local exchange, carry and integral effects. R13 ROT-DDT-R2-001, reproduced in R17, forces 128 support checks for eligible pairs after two rounds versus IID reference acceptance (127/256)^128. R11 recorded partial deeper matches. Related-schedule identities have their own model.|The two-round test is not a demonstrated R8 compromise. The six further rounds are a depth difference, not a proved security margin.|

A simple scale check illustrates the limited diagnostic value of uniqueness. For 327937 predetermined one-block inputs and an ideal permutation, two distinct states share their first 48 bits with probability (2^(2048−48)−1)/(2^2048−1). A union bound gives probability below 0.000192 of any repeat. Thus the exact observed distinctness is useful for those inputs and quite ordinary under this comparator. This calculation is illustrative for a fixed population, not a retrospective significance test.

### What the three generic scales mean

Let D=2^256, C=2^768 and B=2^2048. For a classical ideal random function, q distinct names, sufficient domain and charged verification, collision probability is 1−Π_{i=0}^{q−1}(1−i/D) up to q=D and one thereafter. At q=2^128 this is about 39.35%. For an independent target the probability is 1−(1−1/D)^q, about 63.21% at q=D. These formulas allow adaptive fresh names because unrevealed entries remain independent. The source-generated challenge instead gives optimal 1−(1−1/D)^q(1−w_q), where w_q is the sum of the q largest source atoms under G09-02's hidden independent source assumptions. A promise of existence needs its own sampler.

Under the [Bertoni–Daemen–Peeters–Van Assche sponge theorem, equation (5), Algorithm 3 and Theorem 2](https://keccak.team/files/SpongeIndifferentiability.pdf), as checked in Iterations 08–11, the single-stage classical comparison uses one uniformly sampled permutation reused in both directions, with a simulated primitive and consistent independent streams on the ideal side. Removing the terminal one from each serialized padded input and restoring the theorem's delimiter preserves the injective block encoding. For arbitrary distinguisher time, simulator time O(N²) in the paper's model and worst-case N<C, the limiting additive comparison term is

    f(N) = 1−Π_{i=0}^{N−1} [(1−(i+1)/C)/(1−i/B)]
         ≤ min(1,N(N+1)/(2C)).

Charge preprocessing, direct forward and inverse queries, absorption, squeezing, challenge creation and verification. Count simulator-accessed streams when bounding ideal success. Only a private challenge call itself is excluded from candidate testing. A verifier can use the ideal bound for its precise game plus f, clipped at one. Conditioning on existence may require a separate denominator. For example at N=2^256 the displayed union term is 2^-257(1+2^-256). Candidate counts and total calls can differ substantially.

The capacity comparison becomes substantial near √C=2^384 calls. This scale exceeds both digest benchmarks. It describes the comparison error, not a security level for the hash. The ideal theorem does not choose or justify eight rounds. The actual primitive is a single publicly computable function, so a comparison against a fresh random oracle can be distinguished by public recomputation. The missing fixed-world implication is objective-specific.

## Six-objective assessment

### 1. Dependence-aware global differentials

**Before.** R01–03, R07–08, R11–12 and R16 established local difference tables, activity exclusions and restricted trace or endpoint results. Eight-round active byte-substitution floors are 16 unrestricted, 20 on H159 and 22 on the five-first-call H159 population. These historical results stand. The earlier KGMAS uncertainty about [6,1] was corrected. Local cell maximum 1/64 and unrestricted single-byte first-Chi maximum 2^-322 are sharp.

**Advance.** G04-06 lowered the uniform H159 single-byte first-Chi point ceiling from 2^-310 to 2^-315. Rank 915 leaves at least 357 free bits per raw fiber. Translation by the difference pairs distinct fibers, giving ≥2^358 bases at any attainable checkpoint XOR. The unrestricted analogue is ≥2^1096. Injective state evolution preserves the corresponding conditional point ceilings. KGMAS reconstructed R8 derivative maxima 2^-13 on J and 2^-17 on F for W11, with ≤2^-11 for all F directions, and characterized arbitrary reweighting on the pair-optimal cases.

**Boundary.** A specified history must pass each required checkpoint. An endpoint receives the sum of disjoint history masses times conditional continuation probabilities. Even a bijective suffix can recombine all the differences. A useful bound needs control of compatible continuations across histories for the actual suffix, separately for unrestricted P and the padded truncated digest. Multiplying activity counts by local exponents cannot supply it.

### 2. Complete linear correlations

**Before.** The historical record includes byte and cell maxima 1/8, the sharp unrestricted one-round 2^-360 maximum among 32 selected coordinates, and R08 selected-mask partial hulls. R02 WORK 046's sparse individual trail ceilings concern the corresponding trail resolutions. They do not cap the signed sum.

**Advance.** The V10 squared envelope is <2^-446. This gives <2^-223 both for the selected one-round correlations and for the corresponding R8 first-cut contribution. V8 stays <2^-293. For a rank-256 input observation with the ten selected one-round bits the unrestricted joint TV bound improves to <2^-96. H159 actual nibble conditioning and formal partial sums are controlled separately below 2^-428 in G07-03. The J grid yields exact R8 spectra. For uniform input width n=2048 or 1272, every nontrivial joint graph parity takes each sign at least 20 times, giving |correlation|≤1−40/2^n.

**Boundary.** The last bound excludes perfection and remains close to one. The V10 complement retains more than 1−2^-446 squared energy per nonzero unrestricted input row. Its alignment with the actual suffix needs control. On H159 each message frequency combines 2^776 physical frequencies with translation signs. A global quantitative theorem must address both the omitted signed sum and any domain restriction used.

### 3. Capacity and multiblock mixing

**Before.** R18–19 established exact fresh-block transition counts, stationarity, entropy and collision recurrences, ≥769·2^1280 reachable states after two blocks and dependence between successive squeeze observations. For instance two 1280-bit rate observations from a uniform 2048-bit state have mutual information ≥512 bits by the joint entropy ceiling.

**Advance.** With independent uniform full data blocks from zero, ≥2^1296 states occur at every depth ≥2. The zero class has ≥65537 members and period ≤2^752. Every centered function of one fixed contiguous 12-bit capacity window has squared gain ≤1−4096/2^2048. Independent first and last boundary coordinates constrain possible invariants. G02–03 characterize convergence by overlap under powers and give a sufficient auxiliary rank condition. Whole binary coset partitions through codimension 20 are excluded. The forward premise was already available historically and was rebuilt in G11.

**Boundary.** The kernel is a counting law for fresh conditional uniform rates. Arbitrary adaptive block choices can invalidate it. With capacity law μ, next-state entropy is 1280+H(μ), not the log of the observed support floor. To prove convergence from every initial capacity, exclude proper rate-saturated invariant sets and nontrivial cyclic labels for actual P. Quantitative mixing also needs an explicit contraction or comparable bound. The abstract completions demonstrate that selected ranks, edges and boundary information alone cannot decide these questions.

### 4. Concrete collision and preimage resistance

**Before.** Framing, full-state separation, one-block ideal projection laws, output-mass estimates and the generic scales were established in R02, R04, R14–15 and R17–19. For H159 the average number of messages per digest over all labels is 2^1016, including empty fibers. The full-state inverse does not solve the truncated membership problem.

**Advance.** G08–09 distinguish digest queries from total primitive calls, supply a separate direct adaptive public-permutation collision bound and separate independent, generated, promised-image, external and second-preimage games. The first 48 digest bits are injective jointly across all 65793 strings of lengths zero through two and the 262144-message grid F. Within this union every generated target has one witness, whereas an independent uniform target has a witness with probability 327937/2^256. These statements are exact. R02's distinct 22-dimensional prefix experiment remains a separate established result.

**Boundary.** The fixed-world question requires a direct success bound or an objective-specific reduction with explicit resources and loss. Count preprocessing, computation inlined from published code, description length and advice provenance, storage, online work, costs of verification, domain limits and target timing. Balance, high degree and a large state do not imply costly inversion. Classical formulas do not settle quantum resource games.

### 5. Adaptive inputs

**Before.** R01 parity decision trees, R14 branch, nibble and split predictors, R15 list bounds, R16 coset packing and R17 rate cancellation each specify different information. In R17 choosing the next block to cancel the rate makes equality of first capacities equivalent to a full-state merge in that family. Existence by counting supplies no efficient search method.

**Advance.** On a hidden uniform H159 message, allow adaptive affine tests and questions about bits 11–14 after the first indexed round. At total affine codimension d write e=53·2^(d−432). Before filtering by the nibble, every value occurs if d≤426. After a consistent nibble filter, a parity nonconstant on the underlying affine leaf has absolute conditional sign mean ≤e/(1−e), nontrivial through d=425. On the certified R8 grids above, direction and target may depend on a view. Optimal success is the heaviest posterior allowed translated pair. With L observation leaves and N uniform bases, the sharp arbitrary-partition bound is min(1,2L/N).

**Boundary.** These are different hidden-base experiments. An algorithm choosing its own message may have point-mass posterior. General adaptive security needs an objective, a leakage model and a bound on the complete joint transcript or resource-bounded strategies. Conditional uniformity at one cut supplies none of these automatically.

### 6. Verification and reproducibility

**Before.** R01–19 supplied previously verified mathematical certificates and statistical experiments. The baseline includes R16's exact single indexed round vectorial degree 1443 and inverse single-round lower bound 573. These are different quantities from minimum masked degree after eight rounds.

**Advance.** Iteration 11 reviewed all 50 then-existing findings, with shared-dependency computational replication on 31 and separately implemented computational components on six overlapping entries. The three added certificates give forward degree ≥20 for all nonzero H159 full-state parities including digest parities, unrestricted forward ≥20, unrestricted inverse ≥16, and larger quadratic exclusions. The latter cover arbitrary affine terms and 10296 pair products within the first 72 input and 72 output coordinates. The full and H159 graph matrices have ranks 14393 and 13617. These results strengthen explicit R02/R19 statements and independently support their conclusions. The inversion and rank computations are internal and share the scalar specification.

**Boundary.** Evidence provenance and unsolved mathematics are distinct. No historical result is downgraded because an archive was outside this workspace. Independent external scientific assessment would add scrutiny of specifications, numerical proofs, sampling designs and reduction hypotheses. KGMAS does not claim it occurred.

## Assurance inventory and interpretation

|Evidence type|Strongest representative conclusions|Interpretation|
|---|---|---|
|Analytical theorems|Bijective layers, framing, balanced flows, exact conditioning, signed composition and quotient-degree deduction|Apply with the specified domain and distribution.|
|Full eight-round computational structure|Orbit span 2048, graph affine dimensions 4096 and 3320 on unrestricted and padded full-state graphs, degree and quadratic certificates|No proper invariant binary linear subspace. Every commuting binary linear endomorphism fixes the spanning orbit. No extension to all nonlinear labels.|
|Strengthened historical results|Support, H159 first-Chi bound, selected Fourier envelope, graph witnesses, masked degrees and quadratic windows|The [comparison table](reproduce5/HISTORICAL_COMPARISON.md#strongest-changes-and-retained-benchmarks) distinguishes tighter numbers from expanded domains.|
|Exact restricted probabilities|Pair-optimal grid derivatives, prefix uniqueness, posterior pair mass and one-round affine leaves|Complete within the certified populations or information classes.|
|Statistical confidence|R15 uniform H159 collision mass <2^-36 and largest atom <2^-18.5, joint coverage >99.3829% under the fixed four-wise design. R14 §11 selected ID 15 uniform branches, four-bit target <10% and full difference target <1/4096, joint false-issuance cap <2.288·10^-6 under the specified maps.|These refinements bound erroneous issuance under repeated sampling. They are neither probabilities of security nor claims for arbitrary chosen bases.|
|Conditional ideal guarantees|Exact classical random-digest games, public ideal permutation comparison, explicit cost and simulator accounting|Parameter benchmarks have a mathematical model. Fixed implementation transfer is separate.|
|Negative results|Abstract completions with different periods, inverse suffix recombination, omitted operator norm one, rare posterior certainty|Each refutes a proposed inference at the premises preserved by that example. None is a counterexample using all actual scalar rounds.|
|Open questions|Full dependent endpoints, complete signed hulls, nonlinear capacity cuts and quantitative mixing, fixed computational reductions and general adaptive advantage|Require new proofs beyond the existing local, finite and ideal evidence.|

## Future research priorities

|Priority|Scientific question|Meaningful progress criterion|
|---|---|---|
|1|Can one bound actual suffix recombination after conditioning? This separates local spreading from global endpoint concentration.|A uniform compatible-pair count or conditional continuation inequality surviving summation over all histories for a stated domain.|
|2|What controls the omitted signed spectrum? Selected energy leaves nearly the entire orthogonal complement.|A nontrivial residual alignment or cancellation theorem for actual indexed rounds, with a separate affine alias argument for H159.|
|3|Can nonlinear capacity labels survive the middle rounds? Exact cuts govern convergence.|Prove transitivity and eliminate periodic phases, or exhibit a genuine invariant. For a rate, certify a spectral, conductance or power-contraction bound.|
|4|Which fixed-function security claims admit defensible resource quantifiers? Evaluation counts alone permit uncharged computation.|An objective-specific direct theorem or reduction with explicit overhead, advice, target, leakage and success parameters. Separate classical and quantum definitions.|
|5|Can hidden-base results extend to broader adaptive observations? Unconditional laws do not control every posterior.|A joint-law domination or computational simulation guarantee for a larger explicitly costed transcript class.|
|6|How robust are the claims under independent scrutiny?|External mathematical and implementation review of the strongest conclusions with shared assumptions identified and disagreements documented.|

**Final judgment.** The accumulated record supports exact claims about the original construction and conditional claims about its generic design targets. The strongest full-depth advances concern algebraic exclusions, support and restricted behavior. Quantitative global differential, linear, mixing and computational guarantees remain open. No reduction in rounds, deployment certification or fixed security exponent follows from this study. These directions are proposals only. KGMAS closes at Iteration 12.


---

# Research 20 · KGMAS compared with Research 01–19

## Reading the comparison

The owner confirms that historical certificates exist and were previously verified. Historical results are accepted at their recorded scope, including corrections, model assumptions and statistical qualifications. A KGMAS reproduction is an additional check. “New” below means relative to the reviewed Research 01–19 record only. A related reference gives the closest prior question, even when it supplies no matching theorem. No worldwide priority claim is intended.

Each row has one primary class. A dash means no secondary class assigned. A identifies historical reconstruction, B a strengthened historical result, C a complementary construction-specific result, D a mathematical conclusion new relative to the record, E a general theorem or assurance framework, F verification or clarification, and G a counterexample or impossibility of an inference. C emphasizes additional measured or structural properties of this construction. D emphasizes a new deduction or exact characterization. Secondary codes indicate overlap. A includes reconstruction during earlier KGMAS iterations. See the [register](reproduce5/VERIFICATION_REGISTER.md) for method independence. Its audit codes have a different purpose.

Rnn denotes research ledger nn, not round count. P is the original eight-round permutation. H159 uses uniform 159-byte messages unless reweighted, zero IV and production padding. H is its first 256 output bits. A full-state observation need not be available through H. R=2^1280, C=2^768, B=RC. K is the capacity transition for fresh independent uniform full data blocks. Walsh correlations are normalized sign expectations. J and F are the nested 14- and 18-dimensional H159 grids and W11 the 11-dimensional translation subspace in Iteration 05. V8 and V10 are the selected first-round output-mask spaces in Iteration 06. Each ID locates the exact proof in its numbered iteration. Historical locators refer to KRAKKEN_RESEARCH_NN.md.

## Finding-by-finding crosswalk

|ID|Primary|Secondary|Historical reference and prior result|KGMAS result, domain and assurance significance|
|---|---|---|---|---|
|G01-01|A|F|R01, R02, R18–19 established bijectivity and local tables.|Layer inverses, strided binary rank and nonzero byte differential count maximum four reconstructed. Supports counting on P.|
|G01-02|B|C|R19 K10-04 obtained ≥769 capacity values by affine span.|Zero capacity gives 65536 distinct nonzero successors. Every nonzero capacity parity has ≥81 rate witnesses per sign. Improves support and quantitative variation.|
|G01-03|B|E|R18 §11 and R19 K10-04/K11-04 gave entropy recurrence and ≥769R states after two blocks.|At every data depth ≥2 from zero support ≥65536R. Majorization also gives entropy and collision inequalities, with no uniformity assumption on reached capacities.|
|G01-04|D|E|R18 §11 gave stationarity and raised convergence.|Balanced cuts imply a zero class ≥65537 and period ≤2^752. Common successors characterize squared-norm equality. These do not prove a single class.|
|G01-05|C|D|R19 K12-03 graph ranks excluded perfect affine relations.|For each nonzero capacity output mask under uniform full state, capacity-input squared column mass ≤1−[1−(1−162/R)^2]/C. Quantifies projection loss.|
|G02-01|E|D|R18–19 capacity counts and invariant-space questions.|Closed sets lift exactly to invariant rate-saturated sets. Projected group orbits and edge phases characterize classes and peripheral functions. Reduces the nonlinear obstruction to a precise test.|
|G02-02|E|F|R18 §11 distinguished stationarity from convergence.|For finite doubly stochastic K, connected overlap for some power, strict centered contraction for a power, strict entropy gain for every nonuniform law at a common power and uniform convergence are equivalent. Supplies conditional rate tools.|
|G02-03|A|F|R19 K09/K12-03 orbit span and graph dimensions, R02 WORK 033 degree 20, R19 K12-01 partition exclusion through 15.|Rebuilt ranks 2048,4096,1536. Balanced quotient argument links forward degree 20 to whole partition exclusion through 20. Local degree premise later supplied by G11-01.|
|G02-04|C|D|R18 kernel and R19 affine tests did not give this window norm.|For centered functions of any one nonwrapping 12-bit capacity window, squared gain ≤1−4096/B. Controls combinations within that window.|
|G02-05|G|D|R02/R19 ranks, degree, orbit and sign constrain candidate permutations.|Abstract completions preserve listed constraints and sampled transitions while permitting reducibility, period two or mixing. Actual intervening rounds are not preserved.|
|G03-01|C|D|R18 first-cut byte projections and R19 cell classifications addressed other observation units.|Every fixed capacity with uniform rate gives joint uniformity through three complete first-Chi word pairs, four deficient quartets of rank 448 and a bijective ten-pair coordinate. Identifies exactly what the tested projections reveal.|
|G03-02|C|D|R18–19 inversion and boundary analyses.|A 1280-bit final complement is explicit. Two specified last-Chi word pairs are uniform given any output capacity under uniform full state by rank 1792. Gives a reverse boundary constraint.|
|G03-03|D|G|R18 §11 left global mixing open.|Orthogonal projections give ‖Kf‖²+‖Tf‖²≤‖f‖² for centered f. Positive auxiliary gain suffices but is unnecessary. Boundary-preserving examples separate mixing from stasis.|
|G04-01|E|G|R03 and R08 separated specified traces from endpoints.|The disjoint history sum and involution example explain complete recombination. A cut bound controls a required trace, not automatically a hull.|
|G04-02|A|F|R08 NOTE-002, R19 K01-03 local and unrestricted single-byte results.|Reconstructed serial-cell peak 1/64 and sharp unrestricted first-Chi peak 2^-322 across 65280 single-byte directions.|
|G04-03|A|F|R15 §§13–14, R16 §§4,13–14 established restricted derivative results.|Replayed R8 peaks 2^-13 on J and 2^-17 on F for W11. Commuting translations recover ≤2^-11 on all F directions. Only those populations.|
|G04-04|F|A|R01–02, R07, R11–12, R16 established activity exclusions including [6,1].|Corrected the early KGMAS inventory. Recount gives ≥16 unrestricted, ≥20 H159, ≥22 when first count five. Five abstract sequences at 20 need not occur.|
|G04-05|F|A|R15 §§9,12 panel confidence and R16 §8 direction packing.|Verified false-pass caps .008984 and .0078 and ≤16 directions reaching peak 1/16 per stated W coset under the statistical premise. No worst-direction bound.|
|G04-06|B|C|R08 NOTE-003 gave ≤2^-310 for prescribed first post-Chi XOR.|Weighted rank comparison gives ≤2^-315 for every one of 40545 H159 single-byte directions. Sharpness unknown.|
|G05-01|E|G|R08 affine comparison and R15 §4 subset conditioning.|Domination passes through a shared kernel and rescales by reference/actual branch mass. Affine completion gives the needed joint model. Marginal comparison alone fails.|
|G05-02|C|D|R08 single-byte first-cut support and probability analysis.|Maximum H159 active-cell rank 915. Each attainable first-Chi XOR leaves ≥2^358 bases, unrestricted ≥2^1096. Gives lower population bounds at fixed directions.|
|G05-03|D|G|R18–19 full-state injectivity and R08 checkpoint probabilities.|Under the same uniform conditional laws every later injective state has atom ≤2^-358 or ≤2^-1096 respectively. An inverse suffix defeats XOR transfer.|
|G05-04|D|E|R15–16 uniform pair-optimal grids and R14 §8 reweighting of a different injective grid.|For any base law on a pair-optimal grid, derivative peak equals the heaviest translated pair mass. Quantifies filtering exactly.|
|G06-01|A|F|R02 WORK 034, R08 and R18 byte, cell and carry-free coordinate results.|Normalized byte and cell maxima 1/8. Sharp one-indexed-round peak 2^-360 among 32 individual coordinates, attained at 395 and 907.|
|G06-02|A|F|R01 LIN-RATE-005 and R03 NOTE-014 selected H159 correlations.|Rebuilt all-input-frequency one-round caps for bits 11,139, their XOR and bits 11–14 nibble parities. Supplies quantitative affine restrictions.|
|G06-03|B|C|R08 NOTE-012 V8 and V10 squared sums <2^-586 and <2^-440.|Unrestricted one-round V8 threshold retained. V10 <2^-446 via clique certificates. Improves joint observation bounds.|
|G06-04|B|E|R08 NOTE-012 selected first-cut R8 hull bounds <2^-293 and <2^-220.|V8 unchanged and V10 <2^-223 for every unrestricted mask pair. All suffix masks summed, first-cut complement omitted.|
|G06-05|B|C|R19 K12-03 full affine dimension excludes perfect relations.|Four disjoint full-rank batches give absolute correlation ≤1−8/2^n on uniform n=2048 or 1272 input domains. Later strengthened by G07-04.|
|G06-06|C|F|R16 §13 studied J derivatives and degrees, R08 selected masks in another experiment.|Exact R8 maxima on J over input characters are 704/16384 for nonzero first-byte masks and 756/16384 for internal V10. Restricted spectra only.|
|G06-07|A|F|R01 LIN-CHI and R18 small aligned-cell projections.|Exhaustive H159 rank 16t through t=4, sharp checkpoint peak 2^(-3t) for exactly t active cells. Compression cannot create rank.|
|G07-01|G|E|R08 restricted hull through selected first-cut masks.|For a proper centered selection the omitted operator has norm one. V10 leaves >1−2^-446 row energy. Small selected energy is insufficient.|
|G07-02|E|G|R08 signed sum limitations.|Exact residual alignment interval needed for a given complete cap. Constructive and cancelling sums separate magnitudes from signs.|
|G07-03|D|C|R01 nibble coefficients and R08 unrestricted selected sums.|H159 formal nibble partial sum <2^-428 and actual conditional projection norm <2^-428 for nonzero input parity. Uses the actual nibble Gram matrix.|
|G07-04|B|C|R19 K12-03 ruled out perfect relations. G06-05 supplied four witnesses per sign.|Parity-check distance gives ≥20 per sign, absolute ceiling 1−40/2^n on both uniform domains. Weak but simultaneous.|
|G07-05|G|D|R19 graph exclusions and R16 finite grids.|Freeze the campaign graph and grid images and actual first round. A replacement suffix still permits matched correlations ≥1−4·46784/2^n. Shows finite evidence cannot close the hull.|
|G08-01|A|F|R02 WORK 021, R18 and R19 framing, full-state separation and API counts.|Rechecked zero IV, padding, indexed schedule and positive-output cost floor(l/160)+ceil(d/160) for byte lengths. Truncation limits separation.|
|G08-02|E|F|R17 §65 and R18 §§9–10 random-stream birthday law.|Exact classical ideal collision curve and certified first integer reaching one half. Clarifies the benchmark and success threshold.|
|G08-03|D|E|R18 ideal one-block law and sponge comparison.|Additional direct lazy-permutation collision bound with adaptive forward and inverse access. Separate simulator accounting for the published comparison.|
|G08-04|E|F|R14–15 output mass and R18 multiplicity identities.|Distinct-pair correction, entropy and TV comparisons distinguish IID from dependent draws. No work lower bound.|
|G08-05|B|F|R15 §§1–3 joint coverage >99.188% for H159 collision and peak ceilings.|One all-pass decision gives >99.3829% coverage under the same four-wise design. No change to observed sample or thresholds.|
|G08-06|B|C|R19 K10-05 two-byte digest injectivity and R16 restricted differential tests.|First 48 bits injective separately on lengths 0–2 and F. Excludes zero digest derivative within F even outside W11.|
|G09-01|E|F|R18 random-stream target law.|Classical fresh-name geometric law, finite exhaustion, conditional mean and exact integer median distinguish existence from waiting time.|
|G09-02|E|G|R18 independent fixed and alternative targets.|Optimal hidden generated-target law includes top-q source mass. Joint conditioning and table-first image sampling yield different laws.|
|G09-03|D|E|R18 public sponge and ideal restricted sampling.|Charged simulator transfer for several challenge laws and one-block reserved-state formulas. Existence conditioning can amplify error.|
|G09-04|E|C|R15 mass estimates and R18 fresh-rate reset.|Generated blind mean equals positive support. Capacity TV is preserved in full state by fresh absorption and fixed suffix and bounds digest TV.|
|G09-05|C|B|R19 two-byte domain and R16 F were separate populations.|Cross-family check establishes first-48-bit injectivity on 327937 inputs jointly. Unique generated witness and no second preimage within this union.|
|G10-01|E|G|R14–15 restricted selectors and subset conditioning.|Posterior TV and likelihood transfer, L-leaf average guessing factor L. Rare branches can still reveal everything.|
|G10-02|B|D|R01 parity-query leaves and R14 §11 different restricted adaptive games.|One-round H159 interleaved message parities and nibble questions. Residual parity control through codimension 425 and coverage before nibble filtering through 426. Extends R01 access model.|
|G10-03|D|C|R15–16 uniform derivative certificates.|Exact posterior optimum over allowed directions and targets on J or F/W11. Sharp average min(1,2L/N) for arbitrary L-leaf partitions of a uniform hidden base.|
|G10-04|B|F|R14 §§6,11 confidence arithmetic and joint branch reporting.|Verified binomial reasoning. Single all-pass rule for §11 gives error <2.288·10^-6. No change to branch thresholds.|
|G11-01|B|A|R02 WORK 031/033 degree floors 19 digest and 20 unrestricted, R19 K12-01 quotient through 15.|Different padded cube proves ≥20 for every H159 full-state parity and recovers unrestricted ≥20. Quotient through 20 follows already from R02's forward premise.|
|G11-02|B|A|R19 K12-01 unrestricted eight-round inverse parity degree ≥15.|New 20-variable restriction gives rank 2048 at degree 16. Strengthens every nonzero inverse output parity floor.|
|G11-03|B|A|R19 K12-02 quadratic windows 64+64, arbitrary affine terms for full and message-to-rate graphs.|72+72 windows and full-state affine outputs for both domains. Wider exact equation exclusion, no bias estimate.|

## Primary totals

|A reconstruction|B strengthened|C complementary|D new relative result|E general|F clarification|G negative|Total|
|---:|---:|---:|---:|---:|---:|---:|---:|
|8|14|7|8|11|2|3|53|

Each primary is counted once. For example G06-03 improves a one-round certificate and G06-04 propagates it to a partial sum. The two entries share evidence. Neither the counts nor numeric factors represent independent security gains.

## Strongest changes and retained benchmarks

Ratios compare displayed bounds on the same quantity. A factor describes a better certificate, without claiming that an underlying probability changed. A dash in the comparison column indicates that division is inappropriate.

|Quantity and common scope|Research 01–19 baseline|Research 20 conclusion|Comparison|
|---|---|---|---|
|Full-state support from zero, two fresh full blocks|≥769·2^1280|≥65536·2^1280=2^1296, also all later data depths|65536/769 ≈85.22 times the floor at depth two|
|Zero capacity class and period|Stationary kernel, ≥769 successors|≥65537 communicating capacities, period ≤2^752|New count and phase consequences|
|Capacity convergence|Stationarity, entropy recurrence|Exact power/overlap equivalence, strict gain loss for one window, conditional auxiliary rank test|No established global rate|
|First-Chi prescribed difference, uniform H159 single-byte offset|≤2^-310|≤2^-315|32-fold lower ceiling|
|Same cut, unrestricted single-byte offset|Sharp 2^-322|Sharp 2^-322|Unchanged, different domain from H159|
|Condition on an attainable single-byte first-Chi XOR|Local count and affine support methods|≥2^358 H159 or ≥2^1096 unrestricted bases. At least 358 or 1096 bits of conditional min-entropy for a subsequent injective full state under those uniform laws|New floor, no digest entropy implication|
|V10 one-round squared envelope, unrestricted|<2^-440|<2^-446|64-fold|
|V10 one-round absolute correlation and first-cut R8 partial contribution|<2^-220|<2^-223|8-fold for each, no residual claim|
|TV of rank-256 input observation and selected ten one-round bits versus independent uniform, unrestricted|<2^-93|<2^-96|8-fold. V8 stays <2^-166|
|R8 uniform J, F/W11 and F/all derivative peaks|2^-13, 2^-17, ≤2^-11|Same. Exact posterior pair formula on first two families and zero excluded on all F|Reproduction plus enlarged selection scope|
|Nontrivial joint graph parities, n=2048 or 1272|No perfect parity, hence at least one witness per sign|≥20 per sign and absolute correlation ≤1−40/2^n|20 times the elementary one-witness deficit from one, not a factor on correlation|
|R8 forward minimum masked degree|Unrestricted ≥20, H159 digest ≥19|Unrestricted ≥20, H159 full state and digest ≥20|Digest floor +1, wider output domain|
|R8 inverse minimum masked degree|≥15|≥16|+1 degree|
|Quadratic features, first input/output window|64+64, 8128 products|72+72, 10296 products, full H159 state affine terms|2168 additional products|
|Whole binary coset partitions|R19 explicit through 15. R02 degree already sufficient through 20|Explicit deduction and new local certificate through 20|+5 versus explicit R19 range, no gain over combined logical consequence|
|Finite injectivity|R19 all 65536 two-byte messages, first 256 bits|First 48 bits suffice on all lengths 0–2 and F together, 327937 messages|Strict extension of that domain. R02's separate 2^22-point 64-bit family remains larger and incomparable|
|Adaptive observations|R01 parity-only tree, R14 special branches|Interleaved nibble questions and parities, and separately sharp grid leaf bound|Different observations and objectives|
|R15 joint all-pass coverage|>99.188%|>99.3829%|Displayed floor +0.1949 percentage points|
|R14 §11 joint false-issuance cap|<2.38·10^-6|<2.288·10^-6|Displayed ceiling lower by 9.2·10^-8|

For V10 the observation inequality is TV ≤½√((2^256−1)Σκ²), so the squared improvement yields exactly the stated change in the power-of-two threshold. For H159 conditional entropy the random variable is the full state of one branch, not the XOR after continuation. For the graph test the earlier exclusion alone yields |correlation|≤1−2/2^n by counting. The table does not claim that this was the strongest possible inference from every other historical property.

# Independent Historical Comparative Assessment — SOL

## Scope and decision rule

I accept the verified R01–19 certificates at their recorded scope, including subsequent corrections. The Iteration 12 owner clarification stands. Local replay availability has no bearing on this baseline. This is a document and evidence comparison. No certificate or experiment was run. I used a full-text index of the twenty ledgers and the six companion documents and twelve iteration reports, with targeted reading of mathematical passages and evidence. This was not a line-by-line manual review of the entire corpus. Novelty below is relative to that corpus only.

The comparison unit is a proposition with its sampling law, quantifiers, boundary and observable. I count a stronger bound or a strict extension preserving the old case as B, a different observable or complementary deduction as C, and a distinct theorem without a matching predecessor as D. A rebuilds the result, E checks an existing claim, F requires a live conflict and G requires insufficient evidence to decide. For mixed findings the main mathematical conclusion decides. A new certificate alone earns no stronger bound. General theorems and negative results are identified separately.

I retain the crosswalk's notation. Rnn always denotes a ledger. P includes all eight indexed rounds. The unrestricted law is uniform on 2048 bits. H159 fixes the IV at zero and uses production padding on 1272 uniform message bits. H observes 256 bits. K uses fresh independent uniform 1280-bit data blocks, never squeeze steps. R, C and B denote rate, capacity and state cardinalities. J ⊂ F and W11 have the definitions in [Iteration 05](reproduce5/iterations/ITERATION_05.md). See the [map](reproduce5/RESEARCH_MAP.md), [obligations](reproduce5/PROOF_OBLIGATIONS.md) and [verification register](reproduce5/VERIFICATION_REGISTER.md). Each row points by ID to its numbered iteration. The two class columns preserve Astra's original letter and give one SOL primary.

## Individual comparisons

### Capacity and boundaries

|Finding|Astra|SOL|Strongest relevant precedent and independent judgment|
|---|---|---|---|
|G01-01|A|A|R01–02 layer inverses and R19 K01-03 already give bijection and byte DDT maximum four for nonzero differences. Correct strided ranks rebuild the counting premise for P without estimating diffusion.|
|G01-02|B|B|R19 K10-04 gives affine span and ≥769 zero-row successors. Enumeration gives ≥65536 nonzero successors and ≥81 rate witnesses of each sign for every nonzero capacity mask. These are counts in one row, insufficient for balance.|
|G01-03|B|B|R18 §11 and R19 K10-04/K11-04 give the exact entropy and collision recurrence and ≥769R states at depth two. Majorization carries ≥65536R from zero to every depth ≥2. Support alone gives no comparable min-entropy floor.|
|G01-04|D|D|R18 §11 gives stationarity and collision monotonicity. Balanced cuts put all observed successors in zero's class, giving size ≥65537. Equal phase sizes give period ≤2^752. Common successors characterize squared-norm equality. Other classes remain possible.|
|G01-05|C|C|R19 K12-03 excludes constant graph parities. For each nonzero capacity character, capacity-input Walsh energy is ≤1−[1−(1−162/R)^2]/C by zero-row variance. This quantifies projection loss for a column, without controlling arbitrary combinations.|
|G02-01|E|C|R18 §11 counts transitions. A closed capacity set now corresponds exactly to a P-invariant union of complete rate fibers. Group orbits give classes and edge phases describe peripheral modes. This general structural reformulation leaves the actual orbit count open.|
|G02-02|E|C|R18 §11 separates stationarity from mixing. For finite doubly stochastic K, convergence to uniform from every law is equivalent to connected overlap for some power, strict centered contraction for a power and strict entropy gain for all nonuniform laws at a common power. A general criterion with no certified exponent here.|
|G02-03|A|A|R19 K09/K12-03 supplies orbit span 2048 and graph dimensions 4096 and 1536. R02 WORK 033 already supplies degree ≥20. Replay and the balanced quotient deduction recover their joint consequences, beyond R19 K12-01's explicit 15.|
|G02-04|C|C|R19 graph rank addresses exact parities. For any single nonwrapping 12-bit capacity window all centered functions have squared gain ≤1−4096/B. A subspace estimate adds joint control within a window only.|
|G02-05|G|D|R02 degree and R19 orbit, sign and rank constraints are positive tests. Abstract completions preserving the specified observations admit reducibility, period two or mixing. This new insufficiency theorem settles an implication, leaving P undecided.|
|G03-01|C|C|R18 projection results and R19 cell tests concern smaller units. At each fixed capacity uniform rate gives uniform first-Chi triples of word pairs, exactly four deficient quartets of rank 448 before Chi and a bijective ten-pair coordinate. The 64-bit syndromes delimit independence. H159 fixes another byte.|
|G03-02|C|C|R18–19 inversion gives full-state recovery. A 1280-bit complement and joint rank 1792 show last-Chi pairs 13 and 15 jointly uniform given any output capacity under the unrestricted law. This reverse conditional law need not hold on padded inputs.|
|G03-03|D|D|R18 §11 supplies K. Orthogonal input projections now give ‖Kf‖²+‖Tf‖²≤‖f‖² for centered f, with T conditioning on the free first-boundary coordinate. Injectivity there suffices for strict contraction, is unnecessary and remains unproved.|

### Differences and conditional populations

|Finding|Astra|SOL|Strongest relevant precedent and independent judgment|
|---|---|---|---|
|G04-01|E|C|R03 and R08 distinguish traces from endpoints. Disjoint histories sum with conditional weights, so a required trace inherits any applicable cut cap. Complete recombination examples explain why the endpoint can escape it. General limitation.|
|G04-02|A|A|R08 NOTE-002 and R19 K01-03 already give the uniform serial cell maximum 1/64 and sharp unrestricted first-Chi peak 2^-322 over 65280 single-byte directions. Independent reconstruction stops at that checkpoint.|
|G04-03|A|A|R15 §§13–14 and R16 §§4,13–14 already give uniform H derivative peaks 2^-13 on J and 2^-17 on F for W11, plus ≤2^-11 for all nonzero F directions. Recovered maxima and commuting-translation bound stay grid-specific.|
|G04-04|F|E|R01–02, R07 and R11–12 activity exclusions including [6,1], with R16, imply floors 16 unrestricted, 20 H159 and 22 when the first count is five. Five abstract H159 patterns survive at 20. The correction concerns the early inventory. Feasibility remains open.|
|G04-05|F|E|R15 §§9,12 and R16 §8 give false-pass caps .008984 and .0078 and at most 16 directions of peak ≥1/16 per stated W coset under the panel premise. Arithmetic and packing corroborated. An isolated high peak remains possible.|
|G04-06|B|B|R08 NOTE-003 bounds each prescribed first post-Chi XOR by 2^-310. Weighted affine rank gives ≤2^-315 over uniform H159 for all 40545 single-byte directions. Neither sharpness nor endpoint transfer follows.|
|G05-01|E|C|R08 affine comparison and R15 §4 subset conditioning are special settings. Shared continuation preserves a pointwise domination factor and conditioning multiplies it by reference/actual branch mass. Affine completion supplies the joint law. Marginals alone fail.|
|G05-02|C|C|R08 gives upper probabilities. Maximum active rank 915 leaves ≥357 free bits on H159 and translation doubles the raw fiber count. Every attainable single-byte first-Chi XOR retains ≥2^358 bases, or ≥2^1096 unrestricted. This is a lower count on nonempty fibers.|
|G05-03|D|C|R18 §11 already preserves distinct states through a fixed bijective suffix. Applying injectivity to G05-02 gives later single-branch conditional atom caps 2^-358 and 2^-1096 for the two uniform laws. The new numbers come from the fiber count. An inverse suffix can still concentrate XORs.|
|G05-04|D|B|R14 §8 reweights another grid. R15–16 certify the uniform pair minimum on J and F/W11. For these same directions each target corresponds to at most one unordered pair, hence peak equals maximum pair mass for every base law. Uniform weights recover the old equality. This strictly extends its quantifier.|

### Linear observations

|Finding|Astra|SOL|Strongest relevant precedent and independent judgment|
|---|---|---|---|
|G06-01|A|A|R02 WORK 034, R08 and R18 already establish normalized byte and cell maxima 1/8 and sharp one-round unrestricted peak 2^-360 among 32 individual bits, attained at 395 and 907. Reconstruction gives no arbitrary-mask maximum.|
|G06-02|A|A|R01 LIN-RATE-005 and R03 NOTE-014 give all-input-frequency H159 one-round bounds for 11, 139, their XOR and the bits 11–14 nibble. Rebuilt nibble caps L_s·2^-432 with L_s≤5 support affine conditioning only within its error budget.|
|G06-03|B|B|R08 NOTE-012 gives squared envelope sums below 2^-586 and 2^-440. Revised unrestricted one-round certificates preserve the V8 integer exponent and reach 446 for V10. The tighter sum bounds each selected coefficient, without measuring its true maximum.|
|G06-04|B|B|R08 NOTE-012 gives absolute partial P sums below 2^-293 and 2^-220 for every mask pair. The V10 threshold becomes 2^-223 by Cauchy–Schwarz. All suffix masks are included, only selected first-cut masks enter.|
|G06-05|B|B|R19 K12-03 excludes perfect graph relations. Four disjoint spanning batches certify ≥4 witnesses per sign for every nontrivial joint parity on each uniform graph, giving ≤1−8/2^n in absolute value. Superseded by G07-04.|
|G06-06|C|C|R16 §13 studies J derivatives, R08 unrestricted selected masks. Exact P spectra on J maximize over input characters at 704/16384 for first-byte nonzero masks and 756/16384 for internal V10. Neither population nor outputs allow a global extrapolation.|
|G06-07|A|A|R01 LIN-CHI-002 and adjoining rank argument already cover four aligned cells and their subsets. H159 rank 16t gives sharp 2^(-3t) for exactly t active cells, 1≤t≤4, before Pressure. R10's complete-round observations are separate.|
|G07-01|G|C|R08 NOTE-012 leaves the complement open. Orthogonality makes the omitted centered operator norm one for a proper selection. V10 omits more than 1−2^-446 of each nonzero row's energy. This general limitation complements the bound without forcing large individual entries.|
|G07-02|E|C|R08 signed hull accounting leaves cancellation uncontrolled. For selected contribution s and cap h the residual must lie in [−h−s,h−s]. Opposite alignments explain why magnitude data cannot certify this general condition.|
|G07-03|D|D|R01 LIN-RATE-005 gives separate coefficients and squared constant sum 209. Both the formal H159 nibble partial contribution and the actual conditional projection norm for nonzero input parity are below 2^-428. The latter handles the nonuniform Gram matrix, a distinct projection theorem. No complete hull follows.|
|G07-04|B|B|R19 K12-03 gives both signs. Parity-check distance now guarantees ≥20 of each for every nontrivial joint graph parity, absolute correlation ≤1−40/2^n for n=2048 or 1272. Stronger than four, still close to one.|
|G07-05|G|D|R19 graph and R16 grid evidence constrain finite images. Keeping the specified G06 samples and actual first round still allows replacement suffixes with matched correlations ≥1−4·46784/2^n. New countermodel to sufficiency, no such measured correlation for P.|

### Hash observations and inference

Write D=2^256, s=B/D. Counts include charged verification where applicable.

|Finding|Astra|SOL|Strongest relevant precedent and independent judgment|
|---|---|---|---|
|G08-01|A|A|R02 WORK 021 and R18–19 framing already give zero IV, reversible padding, separation at full state for a varied block with common suffix, and floor(m/160)+ceil(d/160) calls for m input and d>0 output bytes. Rebuilt accounting gives no truncated injectivity.|
|G08-02|E|A|R17 §65 and R18 §§9–10 already give the ideal fresh-name birthday product. Its complement first reaches half at 400651869298001176472314306405665023048 evaluations. The certified integer refines evaluation of the same law, assuming enough names.|
|G08-03|D|D|R18 samples one-block states without replacement. For N<B lazy assignments the direct ideal adaptive collision ceiling is min(1,[RN(N+1)+(s−1)N(N−1)]/[2(B−N+1)]), including inverse access under [Iteration 08](reproduce5/iterations/ITERATION_08.md). This distinct general bound is separate from simulator transfer and fixed-P cost.|
|G08-04|E|C|R14–15 output masses and R18 multiplicities give IID collision c. On a uniform M-point domain distinct-pair collision is (Mc−1)/(M−1) for M>1. Entropy and TV comparisons clarify sampling dependence, without bounding search work.|
|G08-05|B|B|R15 §§1–3 gives joint coverage >99.188%. The single all-pass rule gives >99.3829% for the same H159 thresholds and four-wise design. A false joint claim requires passing a false component. Separate selective reporting lacks this protection.|
|G08-06|B|B|R19 K10-05 separates two-byte messages at 256 bits. First 48 bits now suffice separately for lengths 0–2 together and F. This also excludes zero H derivative for all nonzero F directions beyond R16's peak bounds. Separate tests leave cross-pairs open.|
|G09-01|E|A|R18's independent ideal target has fresh-name miss (1−1/D)^q. Geometric median ceil(log 2/−log(1−1/D)), finite exhaustion and conditional waiting time evaluate that same law. A finite domain can miss entirely.|
|G09-02|E|D|R18 independent targets lack a hidden generating name. Ideal success becomes 1−(1−1/D)^q(1−w_q) with top-q source mass w_q for the independent hidden source. This general optimality result changes the game. Image-uniform and existence-conditioned sampling differ.|
|G09-03|D|D|R18 gives ideal one-block sampling and public sponge comparison. Independent one-block target miss is Π over i<q of (B−s−i)/(B−i) until exhaustion. Reserving a generating state changes counts. Challenge-specific simulator charges and conditioning losses extend the general analysis only in the ideal model.|
|G09-04|E|C|R15 masses and R18 §11 fresh-rate reset imply blind IID mean guesses equal positive support for a target from the same law. Capacity TV becomes exactly full-state TV after fresh absorption and a fixed suffix, bounding digest TV. Neither gives an adaptive work floor.|
|G09-05|C|B|R19 K10-05's two-byte population is a strict subset. Joint 48-bit separation on 65793 short messages plus 262144 F messages also resolves every cross-pair left by G08-06. Each generated target has a unique witness within the union only.|
|G10-01|E|C|R14 selectors and R15 subset conditioning concern specified events. General posterior likelihood and joint TV transfer give at most L times prior optimal guessing on average for L leaves. A rare leaf can disclose everything.|
|G10-02|B|B|R01 parity trees and LIN-RATE-005 extend to interleaved affine message queries and arbitrary questions on first-round bits 11–14. Error parameter 53·2^(d−432) gives residual nonconstant parity control through total codimension 425 and prefilter coverage through 426. No arbitrary leakage.|
|G10-03|D|B|R15–16 uniform pair minima are the one-leaf case. On J or F/W11 maximize posterior pair mass over allowed directions and targets. Uniform N-point bases with arbitrary L-leaf observations have sharp average optimum min(1,2L/N). This extends the same guessing guarantee, excluding unrestricted F directions.|
|G10-04|B|B|R14 §§6,11 gives joint §11 error <2.38·10^-6. The largest component cap <2.288·10^-6 suffices for a single all-pass decision. Same branch thresholds and sampling premises. No improvement for independently issued claims.|

### Algebraic structure

|Finding|Astra|SOL|Strongest relevant precedent and independent judgment|
|---|---|---|---|
|G11-01|B|A|[R02 WORK 033](KRAKKEN_RESEARCH_02.md) explicitly supersedes WORK 031 for H159. Its 5985 by 2048 degree-20 matrix has full column rank on valid padded inputs. A different cube proves the same ≥20 for all nonzero H159 state parities, hence also digest and unrestricted P. No exact global degree.|
|G11-02|B|B|R19 K12-01 gives ≥15 for every nonzero inverse output parity. A 20-variable restriction of unrestricted P inverse has rank 2048 at degree 16, raising that floor by one. This says nothing about inverting a digest.|
|G11-03|B|B|R19 K12-02 excludes affine terms plus products in the first 64+64 variables of the unrestricted and H159-to-rate graphs. Rank now excludes equations in 72+72 windows with arbitrary full-state affine outputs on both graphs. Products outside the windows and approximate bias remain open.|

## Classification and reconciliation

|SOL primary|Count|Percent|Astra origins|
|---|---:|---:|---|
|A equivalent derivation|11|20.75%|8 A, 2 E, 1 B|
|B strengthening|16|30.19%|13 B, 2 D, 1 C|
|C complementary|16|30.19%|6 C, 8 E, 1 D, 1 G|
|D new relative theorem|8|15.09%|5 D, 1 E, 2 G|
|E corroboration|2|3.77%|2 F|
|F unresolved discrepancy|0|0.00%|none|
|G inconclusive|0|0.00%|none|
|Total|53|100%|percentages rounded separately|

Astra's A–D map closely enough for direct comparison. Of those 37 findings, 32 retain their primary and five change. G05-04 and G10-03 contain the uniform theorem as a special case. G09-05 strictly extends both domain and prefix guarantee. G05-03 transports an independently counted population by a known bijection. G11-01 changes the proof. The remaining 16 letter changes reflect different definitions. Astra's eleven E entries are general mathematics, classified here by relationship to prior work. Both F checks become E. All three G limitations are decisive negative conclusions, two new countermodels and one complementary projection identity. Thus 21 letter changes do not mean 21 mathematical disputes. I find no incompatible mathematical certificates.

### Correction to the forward baseline

[R02 WORK 033 and 047](KRAKKEN_RESEARCH_02.md) and the [R14 degree table](KRAKKEN_RESEARCH_14.md) resolve the apparent discrepancy in Astra's improvement table. WORK 033 fixes byte 159 to 0x86 and capacity to zero. Its cube lies entirely in H159. Full column rank means no nonzero mask annihilates all degree-20 coefficients there. Affine restriction cannot raise degree. This proves the full H159 statement directly, independently of the explicit digest corollary. WORK 047 has 2325 coefficient vectors of degree ≥21 spanning 2048 dimensions on an unrestricted affine cube. Its coordinate floor 23 cannot replace the all-mask floor 21. Conversely its domain does not justify 21 on H159.

If P maps a whole codimension-k partition onto another, a nonzero output quotient character pulls back to a balanced function of k binary input coordinates. For k≥2 its weight 2^(k−1) is even, so its top ANF coefficient vanishes and its degree is ≤k−1. For k=1 the degree is one. WORK 047 therefore already excludes every k from 1 to 21, in either direction by reversing the partition mapping. This is a consequence of the historical theorem, distinct from R19's explicit range and from a claim about an isolated flat.

## Strongest comparable guarantees

|Object|Prior → Research 20|Interpretation|
|---|---|---|
|Zero-row support and full states after two fresh blocks|769 → 65536 successors guaranteed, 769R → 2^1296 states|≥ floors increase by 65536/769 ≈85.22 times. Both propagate by doubly stochasticity.|
|Capacity transition|R18 §11 exact kernel, stationarity and collision recurrence → majorization, equality and overlap tests|No new global rate. The old 769 successors already imply class size ≥769 and period ≤floor(C/769) by equal phase sizes. New size ≥65537 and period ≤2^752 tighten these floors and ceilings by about 85.22 times each.|
|Capacity observables|R19 affine exclusions → ≥81 witnesses per sign in zero row, individual energy deficit G01-05 and window deficit 4096/B|From one witness per sign the same variance argument gives [1−(1−2/R)^2]/C. The certified single-column deficit increases by 81(R−81)/(R−1). No comparison of unlike operator norms.|
|First Chi, uniform single-byte offset experiments with direction fixed|H159 2^-310 → 2^-315, unrestricted sharp 2^-322 unchanged|32 times tighter H159 ceiling.|
|Attainable first-Chi conditioning|R08 point ceilings → ≥2^358 or ≥2^1096 compatible bases|H159 and unrestricted respectively. At least 358 and 1096 bits of conditional min-entropy for one continued full state. An upper probability alone supplies no such lower count.|
|Unrestricted V10 squared sum, individual absolute envelope via root and partial P hull|2^-440 → 2^-446, 2^-220 → 2^-223 for both root applications|64 and 8 times tighter displayed thresholds. R02 WORK 046 bounds individual trails, a different object.|
|Rank-256 input observation with V10 one-round output versus independent uniform|TV <2^-93 → <2^-96|8 times tighter threshold from half the square root of (2^256−1) times the squared sum. V8 stays below 2^-166.|
|Joint graph parity on both uniform domains|R19 qualitative exclusion → 4 then 20 witnesses per sign|20 times the elementary one-witness deficit from one. For P, balanced marginals already force even counts for joint nonzero masks, so versus that two-witness implication the factor is 10. R02 WORK 043 measures cube XORs on digest masks.|
|Restricted eight-round derivative peaks|J 2^-13, F/W11 2^-17, F/all ≤2^-11 retained|Posterior extension on first two. Zero target excluded on F. No peak factor.|
|Forward and inverse eight-round all-mask degrees|H159 ≥20 → ≥20, unrestricted ≥21 retained despite replay at 20, inverse ≥15 → ≥16|Only inverse gains one degree. R16's two-round 26 concerns another depth.|
|Quadratic graph exclusions|64+64 → 72+72, 8128 → 10296 square-free products|2168 additional products, about 26.67% more, plus 768 more H159 affine output coordinates.|
|Whole partition exclusion|Historical implication through 21, explicit R19 through 15 → explicit through 20|No cumulative gain.|
|Restricted injectivity|65536 two-byte names at 256 bits → 327937 names at 48 bits|5.004 times as many names and 208 fewer observed bits. R02 WORK 032 separates 2^22 other inputs at 64 bits and remains larger.|
|Adaptive observations|R01 affine leaves → interleaving at d≤425 for residual control. Uniform pair guessing 2/N → min(1,2L/N)|New access model and sharp leakage cost up to L times. No gain in adversarial security implied.|
|Joint statistical decisions|R15 >99.188% → >99.3829%. R14 §11 error <2.38·10^-6 → <2.288·10^-6|+0.1949 percentage points and a ceiling lower by 9.2·10^-8, respectively. Displayed error caps shrink by factors about 1.316 and 1.040.|

The powers of two hide small differences. R08 NOTE-012 reports approximate negative log₂ aggregate roots 293.0422535 and 220.0919947. The [new sums](reproduce5/evidence/06-sum.txt) give 293.0815406 and 223.0919870. Thus the root envelopes improve by approximately 1.0276 and 7.99996 times, and squared sums by about 1.056 and 63.9993 times. These are certificate comparisons. Neither the largest actual coefficient nor security scales by these factors.

## Independent scientific judgment

The strongest distinct construction-specific contributions are the zero-class and phase restrictions, the boundary projection criterion and the actual H159 nibble projection (G01-04, G03-03, G07-03). The complementary window contraction, word-pair ranks, conditional fiber counts and J spectra add concrete information on different observations. The strongest extensions of existing guarantees are the support count, weighted first-cut bound, V10 envelope, simultaneous graph witnesses, inverse degree and wider quadratic exclusion. The joint short-message and grid certificate resolves a finite cross-population question. The A rows independently reconstruct established mathematics, including forward degree. The two E rows corroborate prior activity and statistical reasoning.

The ideal-game results G08-03, G09-02 and G09-03 are general contributions. Together with posterior transfer, collision identities and finite-chain criteria they clarify which assumptions carry an inference. G02-05 and G07-05 give negative results about the sufficiency of constraints. G07-01 measures exactly why a selected sum can leave a large residual. Neither a replacement permutation nor a recombining example is evidence of the same behavior in P.

For the complete permutation, the algebraic and graph exclusions are universal within their specified mask and feature classes. The kernel uses entire calls under a fresh-block law. Grid, short-input and prefix findings use all eight rounds on restricted populations. First-Chi, reverse-boundary and one-round results describe internal observations. A selected partial sum uses all rounds but omits paths. These scopes explain why stronger local bounds coexist with open global questions.

The 768-bit capacity is adequate for the stated 256-bit digest objectives in the ideal sponge comparison under its query assumptions. The fixed construction has known structure, including even sign and reduced-round effects. R13's two-round support phenomenon and R17's replay caution against extrapolation across depths. At eight rounds the R15 sampling results and R17's 49208 predefined rate-cancellation tests per model without significant flags support consistency with ideal behavior in the investigated observations. Uniqueness on 327937 names is weak evidence for randomness because even a union bound under ideal one-block sampling gives repeat probability below 0.000192. The design hypothesis remains plausible in these domains. Neither empirical agreement nor parameter adequacy establishes computational security of this fixed permutation.

Open questions include actual irreducibility, period and quantitative mixing from zero, worst-direction complete differential probabilities on unrestricted states and H159, signed residuals and complete linear correlations, exact global masked degrees, broader nonlinear invariants and arbitrary adaptive observations. Fixed-instance collision and target-search work bounds would need explicit resource, preparation, access and challenge models. No numerical fixed-instance security level follows.

## Integrity record

The original 55853-byte ledger has SHA-256 `aac6ed8b99b8a3045d90799cb2faf9db624a74dc38c4ea2557ee0a0afa0557c3`. Its bytes precede this append unchanged. The historical fingerprints below are the pre-edit comparison values. Source, historical and final manifests under [reproduce5](reproduce5/FINAL_MANIFEST.sha256) cover 2, 19 and 195 records respectively. All passed before editing, as did the root source files and the existing archive checksum. The pre-edit SHA-256 of the sorted SHA-256 listing of every other regular file under the workspace root, including paths, is `4f9631bd7f315027bad8e19f72f14813189bd3cdc3b9fa2f6ef2b6789126808c`.

```text
9c975990dde7899883d19825494509c1238227b0e0c35995e155ed9c808aeddc  KRAKKEN_RESEARCH_01.md
348f6976a4daaf3bf0c85600ceb8f88888902e4ab7f333bb842ef32529ebd152  KRAKKEN_RESEARCH_02.md
75ee82f4a0f8258ab783d67f304ad5421f8b575f7da4b2476081f254319b7312  KRAKKEN_RESEARCH_03.md
ec460efbfba14d7294d12799227dd032b3aa8e4e84a7b5e8fb6dd930c492aed8  KRAKKEN_RESEARCH_04.md
624d6f8c63176f634ec4b74e427438caf34ad739be639719c0f0905de40d0600  KRAKKEN_RESEARCH_05.md
e876bf713abb27c56cc674e8ff5b5dbf685da4bafe4a46c34cde8c768e7c4f5d  KRAKKEN_RESEARCH_06.md
266da2eb395d72a3b284ed9d5b10be0fe30bd2b87ef246311ffa041a24d31e86  KRAKKEN_RESEARCH_07.md
3c40806e238636cbd31154c69ec6901411f6f611ed7acff315a927769dd13131  KRAKKEN_RESEARCH_08.md
0fe9d19c3b547165f8f72a31a91534d7f5c490e7b692cf7f0cac7481bb0af1d5  KRAKKEN_RESEARCH_09.md
b225bd2073f53cd5ccfbdcaebfa6754de091cf561e5c1ccf5da876160ea72e2a  KRAKKEN_RESEARCH_10.md
d6daaec6ecf7f52e236862469603295954aa1819a21c542d33ccddbeca7c366b  KRAKKEN_RESEARCH_11.md
fc989c4c54de306a56be4e88e95f03c53cddde06c7a0dd8e46ebe6803872c11d  KRAKKEN_RESEARCH_12.md
5fa0dff2a0fe7e70e9b49c0f3508664a8cda8f25cb949b19f4306a0eb17ed7ba  KRAKKEN_RESEARCH_13.md
921a279b2e08ea4357070ee8aa084d7b4e45478c7d24a8fe063d17cb6b7d1b57  KRAKKEN_RESEARCH_14.md
158286d1aa42187e721cfb291ac64133a1bd1f85b83643b77864f855a9083ca8  KRAKKEN_RESEARCH_15.md
bdde6f8897055fcac41de0357b54a80a2558d3443e36ac595b8dde3d9b08a88c  KRAKKEN_RESEARCH_16.md
c57317aff38053d0f0f35d8a88842319893b101a41f351fe6a01b0215c37804f  KRAKKEN_RESEARCH_17.md
d1191dd326b7941de76917cfdb5c338ae7538a76da1fa1b0c89299ca9b53075c  KRAKKEN_RESEARCH_18.md
1e5bee67a08039952808093d72a039ba16724902b7175dcd67f7239bc3db5555  KRAKKEN_RESEARCH_19.md
```

The closing comparison checks the same historical files, manifests, archive and other-file inventory. The final ledger digest is reported externally to avoid self-reference. No historical experiment, GitHub operation or publication formed part of this assessment.

Closing checks passed. All nineteen root historical ledgers match their initial SHA-256 values. The root implementation, all three companion manifests and the compressed archive checksum passed again. The other-file inventory digest matched exactly. Only KRAKKEN_RESEARCH_20.md changed. Its original prefix matches the recorded digest. All 53 distinct IDs match Astra's crosswalk in order with the original classes intact, SOL totals sum to 53 and all relative link targets exist.
