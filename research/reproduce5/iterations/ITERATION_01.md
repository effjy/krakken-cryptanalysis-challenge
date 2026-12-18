# KGMAS 01 | Capacity after full data blocks

## Scope and audit

[Inventory](../RESEARCH_MAP.md) and [obligations](../PROOF_OBLIGATIONS.md) are part of this report. This is a targeted review across all nineteen texts, not a line-by-line proof audit or archive replay. Research 18 iteration 11 and Research 19 K10-04/K11-04 overlap on the kernel. Their counting arguments hold. We replace the reliance on projected affine span for a support floor with direct enumeration on a different domain. No historical priority claim is necessary.

Use native little-endian scalar words, valid API arguments, 32-byte digest, P the entire eight-round map, R=2^1280 rates and C=2^768 capacities. Write π for capacity projection. In krakken.c:289–365 each call restarts indexing at zero. The zero IV precedes data blocks. Final padding always adds a call, with 06 and terminal 80 or a merged 86 for remainder 159. The last nonzero byte distinguishes the merged case, otherwise removing 80 exposes the last nonzero 06. Thus tails from a common aligned prefix inject into final states, as does varying one full block with fixed padded continuation by bijectivity. This need not survive truncation. In particular the first P on 160 bytes is intermediate.

## G01-01 | Scalar foundation rechecked

The masked addition in custom_sbox8_64 cannot carry across bytes (maximum 254). Its complemented high bit after OR with diff detects equality, and multiplication distributes the selected byte into disjoint slots. The table exhausts the byte alphabet once (checker assertion). Recover b by inverse substitution of bp XOR rotated ap (apply inverse first), then a analogously using recovered b. Theta preserves column parities by fourfold cancellation and is involutive. MDS is binary linear by the shift, disjoint reduction bytes and XOR formulas. For the test we select words 0,4,...,28, one complete y slice. Its rank is 512 and the four disjoint slices have identical action. Pi translates columns, Rho rotates, Butterfly reverses by undoing the second XOR first, Pressure reverses rotations then subtracts the last two updates before the first two modulo 2^64. Constants translate and 7 is odd modulo 32. Thus P is bijective. The independent byte census also gives maximum nonzero-input DDT count 4. These checks establish no implementation side-channel property.

## Fixed kernel and entropy

Let X_t=(u,v) be the state after t full data blocks, V_t its capacity. Given the entire past, a fresh independent uniform block makes w=u XOR block uniform. Hence

    K(v,d) = #{w : πP(w,v)=d}/R
    Pr[X_(t+1)=P(w,v)] = μ_t(v)/R,    μ_(t+1)=μ_t K.

The second line uses bijectivity and μ_t=law(V_t). Rows sum to one by enumeration and columns by exactly R preimages per output capacity. Uniform U is stationary. Reverse under U uses P inverse with uniform rate, with kernel K transpose, not necessarily K. For the capacity Markov law it suffices that the conditional projected output given capacity history has row K(V_t,·). Fresh uniformity is sufficient, not necessary. Independence only of the current state can justify a marginal update without proving the history assertion. For a bit swap and zero blocks capacity follows the old rate and then repeats its own previous value. From independent uniform starting bits the second capacity depends on the initial one even given the first. Padding, selected messages and squeezing do not automatically follow K.

With base-two entropy H and collision mass J(p)=sum p_i²,

    H(X_(t+1)) = 1280 + H(μ_t)
    H(X_(t+1)) − H(X_t) = 1280 − H(rate_t | V_t)
    J(X_(t+1)) = J(μ_t)/R
    |supp X_(t+1)| = R |supp μ_t|.

These follow by splitting every mass into R equal parts. Fixed padding preserves these full-state metrics. For two independent message histories J counts full-state matches, giving only a lower bound on digest matches. Separately, two consecutive squeezed rates from uniform full state each have entropy 1280 by bijectivity and jointly at most 2048, proving K11-04's mutual information floor 512. This is a different experiment.

## G01-02 | Explicit support and parity witnesses

From capacity zero take rates with word zero equal to i=0,...,65535 and all other words zero. All 65536 output capacities are distinct and nonzero. For j=0,...,80 the 800 rows starting at i=800j, each augmented by a constant one, have binary rank 769. Hence no nonzero parity is constant on any such group (otherwise a nonzero augmented mask annihilates it). Under a uniform first block each value of every nonzero capacity parity has probability at least 81/R. Thus each corresponding absolute bias in sign expectation is at most 1−162/R. No proper affine flat contains the successors of zero. This excludes deterministic evolution of any nontrivial linear capacity quotient valid on all inputs, even with a nonlinear quotient update.

## G01-03 | Consequences for all positive data depths

Put m=65536. A row with m distinct witnesses has maximum at most p=1−(m−1)/R. Its mass vector is majorized by (p,1/R repeated m−1 times,zeros), since after the largest k<m entries at least m−k witnesses' worth of mass remains. Each column average under K cannot increase the maximum. More generally the largest k output masses sum to a weighted sum of incoming masses with weights at most one totaling k, bounded by the previous top k sum. Thus support never shrinks. Column Jensen for −x log x and x² gives increasing (weakly) entropy and decreasing collision mass. From zero for all t≥1,

    |supp μ_t| ≥ m,   max μ_t ≤ p,
    H(μ_t) ≥ −p log₂ p + (m−1)1280/R,
    J(μ_t) ≤ p² + (m−1)/R².

The extremal vector follows also by moving surplus to the largest entry until only witness minima remain, which decreases entropy and increases J. At every t≥2 at least 2^1296 full states occur, including after a fixed final tail. These probability improvements over a point mass are tiny. Parity spread was certified only at step one.

## G01-04 | Return structure and limits

In a finite doubly stochastic graph every cut has equal total flow in both directions. A source component in the acyclic condensation therefore has no outgoing edges either. Removing it and repeating shows all communicating classes are closed. Thus every witnessed successor can return to zero by some positive-probability path, and the zero class has at least 65537 vertices. This concerns unrestricted finite paths in the mathematical block process, potentially beyond API length limits. Its period h is the gcd of positive return lengths. Label each vertex by path length from zero modulo h (well defined by appending a return path). Every edge advances one class, so uniform stationary mass forces equal class sizes. One class contains all m successors, hence h ≤ C/m = 2^752. Neither h=1 nor global connectivity follows.

For a row law μ the exact squared norm loss is

    J(μ)−J(μK) = (1/2) sum_d sum_(v,w) K(v,d)K(w,d)(μ(v)−μ(w))².

Expand using both normalizations. Entropy equality has the same condition by strict concavity. Loss vanishes exactly for laws constant on components of the graph joining rows sharing an output. Thus the largest singular value on zero-sum vectors is <1 exactly when that graph is connected (compact unit sphere, or center a nonconstant component indicator). Apply also to K^s. If its restricted norm is σ<1 then from any start TV at t is ≤ min(1, sqrt(C−1) σ^floor(t/s)/2) by Cauchy–Schwarz and nonexpansion. Equivalently a uniform lower bound on the displayed loss relative to J−1/C yields a rate. Entropy needs an analogous fractional contraction of 768−H. Monotonicity supplies neither.

Irreducibility and period one together imply eventual positivity. At a vertex finitely many return lengths already have gcd one. Nonnegative sums realize every residue modulo one such length (a generating submonoid of a finite cyclic group is a subgroup), hence all sufficiently large lengths. Prepend and append fixed paths and maximize thresholds over pairs. Positive powers give connected overlap and convergence. Conversely separate closed classes or cyclic classes obstruct convergence from zero to global uniform. Eigenvalues alone without control of nonnormal powers need not give a one-step norm estimate.

Every integer count matrix with row and column sums R is realizable by a permutation by assigning each input fiber's R slots to destinations by counts then matching incoming slots bijectively to output rates. Consequently these examples test the actual implication from bijectivity.

* Identity gives stationary point masses, period one and reducibility. A single capacity cycle gives irreducibility and no convergence. Swapping equal-width rate and capacity gives immediate uniformity.
* Two states with off-diagonal probabilities 1/R and diagonal 1−1/R have full support but TV from a point is (1−2/R)^t/2.
* On two capacity bits shift (a,b) to (b,fresh bit). Save a in the outgoing rate. One-step row overlap disconnects by b, yet K² is uniform. A one-step singular gap is unnecessary.
* Even full affine span can coexist with closure. On three bits let {000,100,010,001} mix uniformly internally and fix the complement (R divisible by four). More generally at actual widths preserve a proper set containing zero and all witnessed successors. Complete the specified zero-row slots inside it and match remaining slots arbitrarily within each side. Thus even the exact partial row evidence cannot prove irreducibility from permutation counting alone.

## Verification and next priority

Run bash experiments/run.sh from root and compare evidence/check.txt. The program includes the original C, emits basis images then capacities in order. Python uses exact integer elimination by highest pivot and set equality, with raw stream SHA-256 as a replay check. Two compilers share the implementation and checker. This is internal verification only. See the map for missing archives. Prioritize a structural certificate for overlap of powers or bounds on exceptional cuts in Iteration 02. Further isolated samples cannot certify a worst cut. No subsequent iteration begun.

## G01-05 | A bound on an entire family of eight-round linear hulls

The mixing criterion motivates examining the capacity-to-capacity Walsh submatrix. For a nonzero capacity mask b write f_b(d)=(−1)^(b·d), g=K f_b. For uniform unrestricted X the correlation between any input capacity parity a and output capacity parity b equals

    W(a,b) = E_v f_a(v) g(v).

This sums the actual complete permutation without independence hypotheses. Orthogonality (pair terms along a differing bit) yields

    sum_a W(a,b)^2 = E_v g(v)^2 ≤ 1 − [1−(1−162/R)^2]/C,
    |W(a,b)| ≤ E_v |g(v)| ≤ 1−162/(RC).

Only row zero uses G01-02. The remaining rows use |g|≤1. Thus each column loses some squared mass to input masks involving rate, by full Parseval. The numerical loss is extremely small. The column bound does not control arbitrary combinations at norm below one. For example the closed proper set example has an invariant centered indicator. This is a bridge to the hull question, with no claim of competitive individual bounds or of priority over degree-based exclusions. Neither a fixed IV nor the final padded hash uses the unrestricted average.
