# Research 20 · Final mathematical assessment of scalar Krakken-2048

**Krakken Global Mathematical Assurance Study · 12 iterations · 53 permanent findings**

## Decision

The original parameters are adequate for the intended classical generic benchmarks **under the ideal public-permutation sponge model**. The fixed eight-round permutation has verified algebraic, distributional and finite-domain properties. Some properties impose substantial constraints on exact relations. Others quantify the behavior of narrowly specified experiments. No result in the cumulative record establishes a practical compromise of the complete original eight-round hash. **The record also does not prove 128-bit collision resistance, 256-bit preimage resistance or a general adaptive security bound for fixed Krakken.**

The two assessments answer different questions. A successful structural test at reduced depth is evidence about those rounds. An absence of detected deviations at eight rounds gives no lower bound on the resources of all possible strategies.

### Basis of assessment

Research 01–19 supplies the established historical baseline. The owner confirms availability and repeated prior verification of its certificates. Statements in earlier KGMAS documents about unavailable material refer to local workspace access at that time. KGMAS adds analytical deductions, limited independent reconstructions, new finite computations and counterexamples. Historical tests retain their original sampling assumptions. Internal verification, including new code using the same specification, carries no claim of independent external peer review.

The [53-entry comparison](HISTORICAL_COMPARISON.md) provides historical locators and numerical comparisons. The [verification register](VERIFICATION_REGISTER.md) separates evidence methods. The [ledger](RESEARCH_LEDGER.md) indexes the individual proofs. Findings may share an experiment or a premise. Counts measure documentation, not the amount of security.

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
|Strengthened historical results|Support, H159 first-Chi bound, selected Fourier envelope, graph witnesses, masked degrees and quadratic windows|The [comparison table](HISTORICAL_COMPARISON.md#strongest-changes-and-retained-benchmarks) distinguishes tighter numbers from expanded domains.|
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
