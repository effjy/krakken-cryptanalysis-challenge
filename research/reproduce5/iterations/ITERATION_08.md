# KGMAS 08 | Collision resistance foundations

## Decision

The intended classical 128-bit collision benchmark is **not established for the fixed scalar hash**. There is an exact random-function experiment, a conditional ideal-public-permutation guarantee, and a set of more restricted fixed-function results. Their probability spaces differ. This investigation covers mathematical assurance and the required resource model, with no claim of a practical compromise.

## G08-01 | Scalar framing and collision events

The authoritative files are krakken.c (especially lines 9, 289–364) and krakken.h. The state is 32 words of 64 bits. The first 160 bytes absorb by XOR, giving rate 1280 and capacity 768. The scalar function accepts a requested output length. Here H always requests **32 bytes**. The initial state is zero. Each permutation call runs indices 0 through 7 in order, restarting each time. All statements about byte coordinates use the little-endian scalar build. Assume valid buffers and lengths supported by the API.

Every full block is followed by P. The tail of length j<160 is followed by hex 06, zeros and a final high bit, merged as 86 for j=159. Even j=0 consumes a final block. Clearing the last high bit exposes 06 as the last nonzero byte. Removing it and the subsequent zeros recovers the original bytes, proving injectivity and a nonzero final block. For L input bytes and d>0 output bytes, the call count is floor(L/160)+ceil(d/160). There is no extra squeeze call for 32 bytes. The [source controls](../evidence/08-scalar.txt) compare the API to explicit steps with independent padding and scheduling for one deterministic message at each length 0–639. The proof for arbitrary lengths uses the loops, not extrapolation of those tests.

Let B=2^2048, R=2^1280, C=2^768, K=2^256 and s=B/K. G01-01 established scalar bijectivity. A common entering state and distinct blocks give distinct full outputs. Any fixed continuation on the **padded schedule** is a composition of bijections. This proves full-state separation for one varied block, for all lengths 0–159 collectively and for distinct final tails after a common aligned prefix. Equal full states after a common continuation imply equal states before it. Given two entering states (u,v),(u',v') and last blocks b,b', equality after that call is equivalent to v=v' and u XOR u'=b XOR b'. If tails have fixed positions the difference must respect them. These rederive Research 02 WORK 021, 18 iterations 9–11 and the compensation principle in 19 K09-06.

Truncation partitions all states into K buckets of s states. Even a permutation can map all the 2^1272 padded H159 states into one such bucket because s=2^1792. Extend any injection into that bucket by matching remaining slots. This example uses another permutation. It demonstrates precisely what separation alone cannot prove. Conversely any message set larger than K has a digest collision by counting, and at a fixed byte length above 256 even full states must collide. Existence is distinct from finding a witness within a budget.

## Resource-bounded experiment

Fix a message set D before execution, for example V=all 159-byte strings, or all byte strings up to a public L_max. Distinguish canonical strings by length and bytes. A challenger accepts a single pair only if both messages belong to D, differ, and their recomputed 32-byte digests agree. Reject invalid or incomplete outputs. The challenger verifies even unqueried guesses. If |D|<2 success is impossible. A finite D can run out before the birthday regime.

For a declared classical experiment specify an algorithm class and a cost vector. A suitable template is a fixed machine or circuit cost convention with public source, code and advice size, preprocessing cost T_pre, online work T_on, retained bits S, peak working memory M, number of processors and total work versus elapsed depth, randomness, input/output traffic, numbers and lengths of queries, and verification cost. State whether preprocessing is reusable and how many instances share it. Count local reimplementations, partial rounds, tables, sorting and memory accesses under the chosen convention. Charge writing both messages and running verification. A conservative primitive budget charges both verifications in full even if cached. Hash evaluations and primitive calls should be reported separately. Define Adv(D,budget) as the supremum of acceptance probability over the declared admissible algorithms, with worst-case cost caps on each run. Expected costs need a separate stopping rule and tail statement.

* **Fixed H.** H and P are deterministic public code. Randomness comes from the strategy or any explicitly declared input experiment. A deterministic pair has success zero or one. A supremum over algorithms allowed to contain arbitrary instance-specific constants includes a program printing a colliding pair on any domain larger than K. For H159 the messages themselves require just 2544 bits. Even a description-length allowance that fits those constants can be enough. Merely calling a program uniform or charging for two online evaluations does not exclude that program. Recording memory alone does not account for how its contents were obtained.
* **Ideal digest.** Draw one random function on D with independent uniform K-valued outputs, consistently reused. Condition on any independent strategy randomness. Pre-instance code and advice must be independent of the draw. Include all instance-dependent preprocessing queries. Strategy choices may depend on prior answers.
* **Ideal public permutation.** Sample one uniform bijection on B states, consistently reused with both forward and inverse oracle access. The hash interface executes the actual framing with that draw. Allow adaptive messages and internal oracle calls. Charge all calls induced by the interface and verification plus direct calls. The oracle model gives no uncharged description of the sampled table.
* **Independent-message test.** Fix a source distribution and sample messages independently. This measures output mass for a source. It does not maximize over strategies. Drawing without replacement changes the probability.
* **Quantum resources.** No coherent-query, gate, qubit or depth bound is derived. A quantum experiment must specify reversible access, storage and the measurement producing classical witnesses. The classical transcript proofs below cannot simply be reused.

A meaningful fixed-instance claim must specify how instance-dependent preparation, including code provenance, is bounded or choose a narrower declared strategy class. A randomized family with a challenge sampled after commitment is another well-defined game but requires a separate justification for the particular fixed member. No intrinsic unqualified work factor follows from the template alone.

## G08-02 | Exact classical ideal-digest benchmark

Let q be a cap on **distinct** queried messages including any candidates tested during verification, with q≤|D|. On the collision-free history the next fresh value avoids i occupied buckets with conditional probability 1−i/K. This remains true for adaptive choices because an unseen coordinate of a random function is independent of the transcript. Duplicates give no new draw. Extend early-stopping runs with fresh queries for an upper bound. Thus the exact probability of at least one match in q distinct evaluations is

    p_K(q) = 1 − product_{i=0}^{q−1} (1−i/K)     for 0≤q≤K,
    p_K(q) = 1                                    for q>K.

This bounds acceptance. Equality is attainable in the evaluation experiment when sufficient resources permit detecting and returning a matching pair. If q counts only prior queries, allow up to two additional distinct verified guesses subject to domain size. Do not add them a second time when already counted. A table of outputs and identifiers permits detection using O(q) entries with lookup costs governed by the memory model. The evaluation statement is independent of such implementation costs.

With λ=q(q−1)/(2K), 1−exp(−λ)≤p_K(q)≤min(1,λ), using 1−u≤exp(−u) and the pair union bound. For q=o(K^(2/3)), log survival is −λ+O(q³/K²). For q≈t√K the limiting success is 1−exp(−t²/2). A fixed target success γ in (0,1) has threshold asymptotic to sqrt(2 ln(1/(1−γ))) √K. At q=2^128 the exact probability lies strictly between 0.3934693402 and 0.3934693403. The **least q for at least one half** is

    400651869298001176472314306405665023048.

This is about 1.17741 times 2^128. With at least K+1 distinct candidates, the expected index T of the first repeat equals sum from q=0 through K of 1−p_K(q), asymptotic to sqrt(πK/2), about 1.25331 times 2^128. This follows from the tail sum, the scaled survival limit and the Gaussian upper bound on survival controlling the tail. On a smaller domain use a censored stopping time and report the chance of no hit. Expected work, a median and a success upper bound at a fixed budget are different statements.

The [exact checker](../experiments/08-math.py) brackets −ln(1−p_K(q)) between A/K+D₂/(2K²) and that quantity plus A²/[3K²(K−q+1)], where A=sum i and D₂=sum i² over the product indices. This follows by bounding the remaining log series geometrically and using sum i³=A². Rational bounds for ln 2 from 2 atanh(1/3) certify the two adjacent integers. Alternating exponential sums at the two bounds certify the decimal interval. No enumeration near 2^128 was attempted.

## G08-03 | Ideal permutation, exact restricted law and direct collision bound

For q predetermined distinct one-block messages (including H159), the q distinct initial inputs yield ordered sampling without replacement from B states. After i distinct digests, (K−i)s unused states have fresh prefixes. Thus for q≤K

    Pr[no digest collision] = product_{i=0}^{q−1} (B−is)/(B−i).

For q>K it is zero. For two distinct messages the collision probability is (s−1)/(B−1). This rederives Research 18. It extends to adaptive fresh one-block inputs selected using only prior such outputs and independent randomness, with no other primitive information. This formula is not a public-inverse-access bound.

**Direct public-permutation argument.** The following independent counting proof treats classical adaptive forward and inverse access, arbitrary valid message lengths, and a total cap N<B on primitive calls, including preprocessing and verification. Assume no instance information except the permitted transcript. Expand the hash calls to their primitive steps, disclosing more of the transcript if needed. Repeated edges, including reverse lookups, add no information to the full lazy-sampling table. Number newly assigned edges from i=0. Record which direction first assigned each edge. On a fresh forward query, sample an unused output uniformly among B−i. On a fresh inverse query, sample an unused input uniformly among B−i. Expose a bad event in any of the following cases.

1. A fresh forward output capacity is zero, matches an earlier forward output capacity, or matches an earlier inverse-assigned input capacity.
2. A fresh inverse-assigned input capacity is zero or matches an earlier forward output capacity.
3. A fresh forward output digest prefix matches that of an earlier forward output.

On a good transcript no path from the zero state can traverse an inverse-assigned edge. Its input capacity would be zero or an output capacity of a forward edge, forbidden in either order of assignment. This induction uses the fact that absorption changes only rate. Among forward edges every output capacity is distinct and nonzero. A final capacity therefore uniquely identifies the last edge. Its input capacity identifies the preceding edge or the initial state. Recursing on an actual finite path identifies the whole edge sequence, and the entering rate and edge input recover each block. A digest match on two valid paths forces the same final edge by condition 3, then identical padded blocks and identical messages. This proof includes messages selected after direct inverse queries. It does not assume that unobserved states of the fixed scalar map are random.

At assignment i at most i+1 forbidden capacities each cost at most R states. In case 3 at most i old prefixes each have at most s−1 unused outputs. Consequently with h_i=min(1,[(i+1)R+i(s−1)]/(B−i)),

    Pr[accept] ≤ 1−product_{i=0}^{N−1}(1−h_i)
               ≤ min(1,[R N(N+1)+(s−1)N(N−1)]/[2(B−N+1)]).

This is an upper bound, not an exact optimal success probability. The product follows by conditional survival and remains valid for fewer assignments. The cap is conservative for long messages and direct primitive calls. For N much smaller than B its two union terms have scales N²/(2C) and N²/(2K). The digest term becomes substantial first. The proof is independent of the literature comparison below.

### Literature comparison and accounting

I checked [Bertoni, Daemen, Peeters and Van Assche, On the Indifferentiability of the Sponge Construction, §§3.3–3.5, Algorithm 3, equation (5) and Theorem 2](https://keccak.team/files/SpongeIndifferentiability.pdf) against Research 18. The source takes an injective nonempty block encoding whose last block is nonzero. For its simple bit padding convention, take a Krakken padded string, serialize bits least significant first within each byte, and delete the final one bit. This is an injective preprocessing because appending that bit and decoding recovers the message. The paper's one-bit delimiter and zero fill restore exactly the original blocks. Input length after preprocessing is r times the block count minus one. The resulting call count is unchanged. A random oracle restricted to these distinct encodings is still random on byte strings.

The paper's classical single-stage comparison uses the padded sponge and a uniformly drawn permutation with both directions, versus a random output stream per input and a simulated primitive with oracle access. Use its cost N, N<2^c, and time conditions (arbitrary distinguisher time with simulator time O(N²) in that model). Equation (5) and Theorem 2 give the limiting distinguishing cap

    f_P(N) = 1−product_{i=0}^{N−1} [(1−(i+1)/C)/(1−i/B)]
           ≤ min(1,N(N+1)/(2C)).

The theorem permits every error above f_P. The inequality follows by dropping the denominator within each factor and union bounding. A capacity scale √C=2^384 concerns this comparison error. It is neither the fixed hash's collision exponent nor a competing success guarantee for a 256-bit digest.

To transfer a collision event, include the final verification in the distinguisher. Count every distinct stream input that the algorithm, verifier **or simulator** touches. In Algorithm 3 only a newly assigned rooted forward step can request a stream value, for at most one input per direct primitive call. Inverse steps do not query the stream. Even requesting a later block can be upper-bounded by exposing the entire independent stream at its first touch. Thus a cap Q on distinct stream inputs can conservatively be taken as the number of positive-output hash calls including verification plus direct forward calls, hence ≤N. Ignore zero-output requests since they reveal no values. Use a worst-case cap fixed before the experiment. An accepted distinct pair implies a first-256-bit collision within those streams, including any simulator-only inputs. The inspected theorem therefore gives the conditional ideal-public-permutation bound

    min(1,p_K(Q)+f_P(N)).

One may take the smaller of this and the direct bound when both sets of premises hold. It would be unjustified to add a term based only on visible construction queries while allowing uncounted simulator access. Indifferentiability bounds a game difference. It supplies neither the ideal event probability by itself nor an indistinguishability guarantee for a particular public implementation. No claim is made for multiple separated stages carrying unmodeled advice, multiple independent draws substituted for one permutation, or quantum queries.

## G08-04 | Collision mass, distinctness and entropy

For two independent messages with the same law μ let p be the pushforward under H. Write J(p)=sum_y p_y², a=max p_y. All entropy logs are base two. Independence gives digest equality probability J(p). Identical messages contribute J(μ) exactly, hence

    Pr[distinct and equal digest] = J(p)−J(μ),
    Pr[equal digest given distinct] = (J(p)−J(μ))/(1−J(μ))

when the denominator is positive. For q independent draws, a union bound for at least one valid pair is choose(q,2) times the first expression, capped at one. No independence of pair indicators is required. For different independent laws use the corresponding inner products. For dependent pairs even matching marginals do not determine collision probability. For example H(x,b)=x on an extra bit b has uniform output under uniform input. Pairing (x,b) with (x,1−b) preserves both marginals and gives a distinct collision always. This toy example also separates ideal-looking output balance from computational hardness.

For uniform H159 let D=2^1272 and m_y be bucket counts. The distinct-pair probability is sum m_y(m_y−1)/(D(D−1)), at least (D/K−1)/(D−1) since balanced counts minimize the convex sum and K divides D. This is a **lower** bound. Average occupancy D/K=2^1016 includes empty buckets. For an XOR-uniform nonzero offset independent of the base, the same probability equals the mean of Pr[D_a H=0] over all nonzero a, by the bijective change of variables between ordered distinct pairs and (base,offset). No worst-offset ceiling follows. A uniform draw of q different messages without replacement gives the same distinct-pair law for each pair and hence the corresponding union bound.

For output support size m, Shannon entropy H₁, collision entropy H₂=−log J and min-entropy H∞=−log a,

    1/m ≤ J,     a² ≤ J ≤ a,
    H∞ ≤ H₂ ≤ min(2H∞,H₁),     H₁ ≤ log m.

Cauchy–Schwarz, retaining the largest square, and p_y²≤a p_y give the mass bounds. Jensen applied to −log p_Y gives H₁≥H₂. Uniformity on the support maximizes Shannon entropy. A law of mass 1−ε on one atom and ε spread over the other m−1 has full support and entropy approaching zero at fixed m.

For U uniform on K outputs and d=TV(p,U), J=1/K+||p−U||₂². Cauchy–Schwarz gives d≤½ sqrt(KJ−1). The positive and negative deviations each sum in magnitude to d, so J≤1/K+2d² and a≤1/K+d. A ceiling far above 1/K can give only a vacuous TV bound. For H159, Parseval also gives J=K⁻¹ sum_b C_H(0,b)² over all digest masks including zero. The global affine exclusions do not give sufficiently small aggregate energy.

G01–03 give a different law. With a fresh independent uniform full data block and entering capacity law ν, the full output mass at P(w,v) is ν(v)/R. Thus J(next)=J(ν)/R, H₂(next)=1280+H₂(ν) and H₁(next)−H₁(current)=1280−H₁(rate given capacity). A fixed final padded tail permutes states. Projecting to the digest merges masses and can only increase J, with the crude upper bound min(1,s J(full)) by Cauchy–Schwarz. The ≥2^1296 reachable states at depth ≥2, stationarity and entropy monotonicity do not imply uniformity or security. None describes arbitrary chosen messages. Conditioning on side information Z also changes the experiment. Independent draws given the same Z have average collision mass E J(p given Z), at least J(p) by convexity. With correlated selection even this formula need not apply.

## G08-05 | Historical H159 statistical certificate

Research 04 reports no repeated 64-bit prefix among 262144 independent H159 draws at R1–R8 and a joint 99% ceiling 2^-29. Research 14 §2 sharpened the same evidence to <2^-30.5 at over 99% using Poissonization, with the threshold derived after observation. Research 15 §§1–3 reports the strongest reviewed R8 whole-H159 independent-message ceiling. The following checks its mathematics without assuming access to the missing seed.

Each map uses 41 independent uniform 1272-bit coefficient vectors and feature rows (1,x,x³) expanded over GF(2^20). The checker verifies the 1048575 distinct nonzero powers modulo X^20+X³+1, so every nonzero residue is a unit. Odd subsets cannot sum to zero, two rows differ, and four distinct rows summing to zero in the linear coordinate would have cubic sum (a+b)(a+c)(b+c)≠0. Hence up to four evaluations are independent uniform messages under the coefficient assumption. Deterministic hashing and prefixing preserve this independence. Repeated inputs are possible and fail the test.

For one map of n=2^20 indices let c be the 64-bit prefix collision mass, t its third power sum and A=choose(n,2). The number Z of equal-prefix unordered index pairs has mean Ac and variance A(c−c²)+n(n−1)(n−2)(t−c²). Disjoint pairs are independent and the second term counts ordered overlaps. Since t≤c^(3/2), Cantelli bounds the probability Z=0 by V/(V+A²c²) for V=Ac+n(n−1)(n−2)c^(3/2). This decreases with c. If c≥2^-36, the eighth power at threshold bounds false passage of eight independent maps by <0.006171.

If a prefix has mass ≥2^-18.5, fix such a prefix before sampling. Its count has mean m≥sqrt(8) and variance ≤m. No repeats requires count ≤1. The eighth power of m/(m+(m−1)²) at the conservative lower m=2.8284 is <0.001947. Neither calculation assumes all within-map draws independent. There is no cross-map uniqueness requirement.

Research 15's union bound <0.008117280 is valid. A tighter joint statement follows for the specified **single all-pass rule**. If either population assertion is false, fix one false assertion under that population. The same event of passing all maps must occur to issue the conjunction. Its false-report probability is bounded by the larger of the two caps, <0.006171. This gives joint frequentist coverage **above 99.3829%** for that fixed procedure. This refinement is an analysis of the stated rule, not a new experiment or a simultaneous confidence claim across other panels.

Refinement to full digests cannot increase either mass. Conditional on the reported pass and sampling protocol, the two ceilings imply H₂>36 and H∞>18.5 for uniform H159. The valid independent-pair event has the corresponding ceiling 2^-36−2^-1272 and distinct conditioning divides it by 1−2^-1272. The seed, original generated streams and logs are unavailable. The assumed uniform entropy source, independent maps and compliance with the fixed rule cannot be authenticated. This confidence assessment is not a posterior probability about Krakken or a collision-search work bound.

## G08-06 | Fixed-domain verification and transfer limit

The [short-message census](../evidence/08-short.txt) confirms Research 19 K10-05's two-byte digest injectivity and extends the checked domain to the union of lengths 0,1,2. All 65793 first-six-byte prefixes are distinct. The [scalar grid census](../evidence/08-scalar.txt) gives 262144 distinct first-six-byte prefixes on the full G04-03 18-dimensional grid F. Its low eight index bits j set bit j of bytes (0,19,39,59,79,99,119,158) respectively. The next eight set byte 70 and final two set bits 0,1 of byte 71. All other H159 message bits vanish. The ordered digest commitment matches Research 16 and G04. Unlike an inference from the earlier W11 direction panel, the direct set comparison checks uniqueness across the whole grid. In particular the previously open zero target for other nonzero F directions is now excluded **on F**. This says nothing further about nonzero derivative multiplicities. Cross-family distinctness was not checked.

On each verified set separately even an adaptive strategy restricted to that set cannot return a valid pair. On uniform F, J=2^-18 exactly because only repeats of the same input match. These conclusions use exact byte comparison, not a hash of the dataset as a proxy for uniqueness.

**Limit of sampled witnesses.** Even retaining a finite set W of tested one-block permutation pairs and the real first round leaves many possible abstract suffixes. For |W|<s and at least two untested padded inputs, reserve distinct unused output states with one common digest for those inputs (choose an empty bucket when |W|<K, or use the many free slots by counting). Extend the partial injection to a permutation and compose with the inverse first round to define a replacement suffix. This preserves the frozen evaluations and the first-round certificates, while allowing a predesignated collision in the abstract completion. It need not preserve actual internal rounds or arbitrary other global properties. It neither constructs nor suggests a collision for the real P.

## Fixed-function proof gap and handoff

For any proposed resource-preserving reduction, a sufficient premise would be that every admissible fixed-instance strategy A has an ideal-permutation strategy A' with explicitly bounded overhead and success at least success(A)−δ(budget). The ideal bounds above would then apply with the enlarged budget and additional δ. No such small residual has been established. Direct indistinguishability of the published H from an independent random function fails as a general premise. Comparing a query against a known computed value has distinguishing gap 1−1/K. A direct computational lower bound for a properly delimited class could instead suffice. Neither a failed transfer argument nor a missing proof demonstrates a practical break.

The [evidence register](../RESEARCH_MAP.md) and [classified obligations](../PROOF_OBLIGATIONS.md) complete this assessment. The preimage phase is ready for separate game definitions if authorized. It must distinguish a uniform independent target, a generated target and any promised-image distribution. This iteration does not investigate those games.

## Reproduction

Run from the project root with assertions enabled on little-endian x86-64. The commands write their results to standard output.

|Command|Record|
|---|---|
|bash experiments/08.sh|[Explicit framing and F](../evidence/08-scalar.txt)|
|bash experiments/08-short.sh|[All lengths through two bytes](../evidence/08-short.txt)|
|python3 experiments/08-math.py|[Field cycle, exact confidence arithmetic and ideal birthday thresholds](../evidence/08-math.txt)|

Temporary streams are regenerated by the programs. The direct public-permutation bound is analytical. Source checks are internal. Neither an external review nor any actual collision-search work guarantee is claimed.
