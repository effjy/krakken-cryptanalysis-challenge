# KRAKKEN RESEARCH 22
## Spectral gaps and quantitative mixing: a mathematically specified research program

**Project:** Krakken-2048  
**Researcher:** Jean-François Lachance-Caumartin  
**Date initiated:** 2026-12-25  
**Status:** Preliminary mathematical framework; implementation-specific results pending.  
**Source:** Anthropic crypto-notes, note 000115, *Random reversible circuits have spectral gap Θ(1/n)*, attributed to Claude.  
**Scope:** Mathematical analysis of the unchanged reference permutation and explicitly defined stochastic processes derived from it. No change to the production algorithm is proposed.

## 1. Source and provenance

Primary source: https://github.com/anthropics/crypto-notes/tree/main/notes/000115-reversible-circuits-spectral-gap

Source files inspected: `README.md`, `tex/intro.tex`, `tex/ring.tex`, `tex/layouts.tex`, and `lean/README.md`. The source reports a Lean 4.34.1/Mathlib formalization. No independent Lean compilation, complete proof audit, or local Krakken source replay has yet been performed for this ledger. The underlying repository commit must be recorded from the preserved local clone before reproducibility claims are made.

Related literature:

- Caprace and Kassabov, *Tame automorphism groups of polynomial rings with property (T) and infinitely many alternating group quotients*, https://arxiv.org/abs/2210.00730.
- Chen et al., *Incompressibility and spectral gaps of random circuits*, https://arxiv.org/abs/2406.07478.

## 2. Summary of note 000115

Let V = F₂ⁿ and let Ωₜ be the set of ordered t-tuples of distinct elements of V. A stochastic gate chooses three distinct wires uniformly and applies an independent, uniformly random permutation of their eight possible configurations. The same sampled gate acts on every member of the tuple. The transition operator is an average of orthogonal projections and is positive semidefinite. On the zero-mean subspace, its spectral gap γ is one minus its operator norm.

The note claims that for n ≥ 14 and 2 ≤ t ≤ 2ⁿ − 2,

    1/(4n + 128) ≤ γ ≤ 3/n.

The gap is uniform in t. The paper claims that Θ(n(nt+s)) independent gates are necessary and sufficient for pointwise relative error 2⁻ˢ. It also treats restricted gate sets and a randomized three-layer brickwork circuit. These are statements about ensembles of independent random transformations, not arbitrary fixed reversible circuits.

### 2.1 Local-to-global proof architecture

For a finite subgroup Xᵢ of permutations, let Pᵢ be the averaging projection and hᵢ = I − Pᵢ. Set H = Σᵢ hᵢ. The proof constructs groups of block-to-block affine moves, with a special quadratic move. Non-neighboring moves commute. Neighboring pairs have smallest positive eigenvalue at least 3/4 for hᵢ+hᵢ₊₁, equivalent to a nontrivial principal-angle cosine at most 1/4. Expanding H² therefore yields H² ≥ H/2. The generated group is the alternating group; its action on Ωₜ is transitive in the claimed range, so the common fixed space contains only constants there. A comparison of Dirichlet forms transfers the lower bound to the actual random gate walk.

For n = 2048, the note's random-gate bounds are 1/8320 ≤ γ ≤ 3/2048. This substitution is illustrative only and says nothing about the gap of a Krakken round.

## 3. R22-001 — Deterministic-permutation obstruction (mathematical observation)

Let F be any bijection on a finite state space V and let U_F act on probability densities by (U_F f)(y) = f(F⁻¹(y)). It permutes the coordinates of f. Consequently U_F is orthogonal, fixes the uniform density, and preserves the zero-mean subspace. For any integer k ≥ 0,

    ||U_Fᵏ f||₂ = ||f||₂.

The total variation distance to uniform is also preserved. Thus the norm-based contraction gap of a fixed permutation, or a fixed composition of bijections, is zero. This is not a cryptographic flaw: it holds even for a single fixed realization of a uniformly random permutation. The gap of a random ensemble is a different object. Neither high algebraic degree, high branch number, nor absence of linear symmetries alters this obstruction.

This observation is independent of any particular Krakken implementation; applying it to Krakken requires its previously established bijectivity to be preserved in the source under review.

## 4. R22-002 — Exact stochastic absorption operator (proposed Krakken model)

Assume the documented normal sponge profile: b = 2048, r = 1280, c = 768. Let V = R × C, with R = F₂ʳ and C = F₂ᶜ. Let F be the fixed complete Krakken permutation. Model independent uniformly random full-rate blocks Mₖ ∈ R, with no final padding or squeeze step:

    Xₖ₊₁ = F(Xₖ ⊕ (Mₖ, 0)).

This is an explicitly specified probabilistic input model; it is not a statement about chosen, fixed or correlated messages. The uniform state distribution is stationary because every sampled transition is a bijection.

Use the Euclidean inner product with a common normalization. Define the absorption averaging projection A by

    (Af)(a,z) = 2⁻ʳ Σ_{m∈R} f(a⊕m,z).

A is an orthogonal projection onto functions depending only on capacity. With density convention U = U_F, the transition operator is T = U A. Since nonconstant capacity-dependent functions exist, ||T|| on the zero-mean space equals 1. In particular, one absorption-permutation step has no strict worst-case L₂ contraction.

### 4.1 Exact capacity reduction

Define B on the capacity space by

    B[z',z] = 2⁻ʳ #{a∈R : cap(F(a,z)) = z'}.

Each column sums to one. Bijectivity gives each row sum one as well: exactly 2ʳ full-state outputs have a specified capacity. Hence B is doubly stochastic.

Let J embed capacity functions isometrically into full-state functions (with normalized counting inner products), by repeating their values across R. Then A = JJ* and B = J* U J. The capacity marginal evolves under B, because every new independent rate block uniformly randomizes the rate conditional on capacity.

For each integer k ≥ 1,

    Tᵏ = U J Bᵏ⁻¹ J*.

This follows by multiplication and J*UJ = B. Since J and UJ are isometries, restricting to mean-zero subspaces yields the exact identity

    ||Tᵏ||₀ = ||Bᵏ⁻¹||₀.

Here ||·||₀ denotes the induced Euclidean operator norm on zero-mean densities. In particular, ||T²||₀ = ||B||₀. B need not be symmetric. Use singular values, not an unjustified eigenvalue-gap formula. If σ = ||B||₀ < 1, then

    ||Tᵏ f||₂ ≤ σᵏ⁻¹ ||f||₂    (k ≥ 1, f mean-zero).

The condition σ < 1 is an open implementation-specific question, not an established Krakken result. The matrix still has 2⁷⁶⁸ rows and columns; the reduction is conceptual, not a claim of computational tractability.

### 4.2 Multiplicative reversibilization

B*B is self-adjoint, positive semidefinite and doubly stochastic. Its norm on zero-mean functions is σ². A Poincaré inequality

    ⟨g,(I − B*B)g⟩ ≥ δ ||g||₂²

for all zero-mean capacity functions would establish σ ≤ √(1−δ). Whether such an explicit δ > 0 can be proved from Krakken's structure is the primary research question. If one-step capacity contraction fails, longer powers Bᵏ may still contract; they must be analyzed separately.

The quadratic form is nonnegative and can be written as the average conditional variance of the capacity observable of the output, given the input capacity. A useful equivalent qualitative criterion for σ < 1 is connectivity of the bipartite support graph of B, with one copy of C for inputs and one for outputs. Equality in the conditional-variance inequality requires an output observable constant across all outputs accessible from each fixed input capacity; connectivity forces that observable to be constant everywhere. Connectivity alone provides no useful numerical lower bound on δ.

## 5. Research plan and evidence standards

| Phase | Objective | Acceptance criterion |
|---|---|---|
| 22-A | Pin the source, preserve the paper, formalization and local reference code | Commit hashes, SHA-256 manifest, exact files and toolchain |
| 22-B | Verify the absorption model and operator conventions | Reference-code review and exact algebraic derivations; no production changes |
| 22-C | Audit the projection, principal-angle and comparison method from 000115 | Check formal definitions and local-to-global hypotheses; record build result or blocker |
| 22-D | Examine whether the real absorption process admits a tractable comparison inequality | Explicit operators and justified comparison constants; label auxiliary models separately |
| 22-E | Validate operator identities on small explicitly labeled examples | Exact enumeration agrees with direct transition matrices; no extrapolation to 2048 bits |
| 22-F | Seek an implementation-specific bound on B or a power Bᵏ | Rigorous inequality with scope, constants and proof, or documented unresolved status |
| 22-G | Cross-reference Research 01–21 and the blind corpus | Identify overlap and avoid duplicating claims; preserve earlier ledgers byte-for-byte |

Research questions: What is the common fixed space of the relevant averaging operators? Can structural properties yield a Poincaré inequality for the actual absorption process? Can the local-to-global projection method be adapted without introducing unjustified random gates or independent round keys? Are earlier sponge reachability and mutual-information results compatible with the precise proposed model?

## 6. Claim boundaries

- A gap for a randomized surrogate is a result about that surrogate only. A separate comparison theorem is required to transfer anything to the actual stochastic absorption process.
- A fixed public permutation is not an ensemble of independent random reversible gates.
- Full-state marginal mixing with independent random input blocks does not establish multi-input independence, collision resistance, indifferentiability, encryption security, or security for fixed or chosen messages.
- Uniform stationary marginals do not imply independence of consecutive states or output blocks.
- Finite experiments and low-dimensional projections cannot certify a global lower spectral-gap bound without a mathematical lifting argument.
- Do not assign security bits or an eight-round margin from the 000115 theorem.
- Prior findings are contextual only until the actual source ledgers and reference implementation are reviewed and fingerprinted.

## 7. Reproducibility setup (suggested)

From the local workspace, preserve the original Research 21 and its evidence. Record the local clone's `git rev-parse HEAD`, `git status --short`, and SHA-256 of the relevant source documents and reference implementation. The 000115 Lean README describes a shared proof checker in note 000017; keep the complete Anthropic repository available for dependencies. The verification command documented by the upstream authors, from their shared Lean folder, is `python3 check.py reversible-circuits-spectral-gap`. Inspect and run third-party build scripts in an isolated nonprivileged environment; do not treat the presence of Lean source as a successful proof check.

## 8. Initial status

R22-001 is a general mathematical observation. R22-002 gives exact operator identities conditional on the stated bijection and independent full-rate absorption model. Neither constitutes a new verified implementation-specific mixing result. No positive numerical gap for Krakken is claimed. Research 22 remains open.

## 9. Phase 22-A — Workspace initialization and provenance (2026-12-25)

**Status: partial completion; exact upstream source archives pending local acquisition.**

The working tree is `~/research22/`. This ledger is cumulative and `reproduce7/` is its evidence package. Each checkpoint is a complete archive with top-level directory `research22/`; manifests cover the ledger and all regular files except the manifest itself. The initial ledger is retained verbatim in [INITIAL_LEDGER.md](reproduce7/references/INITIAL_LEDGER.md).

Public repository metadata was obtained through the GitHub connector. Anthropic's main branch was pinned at `a9d52cd52f439085d5bcb306a8c318cd258878e9` (2026-12-22 18:49:43 UTC). Krakken's public challenge main branch was pinned at `a15757470e42b65d0ff269b5561eb3eead22ed78` (2026-12-24 18:10:11 UTC). Selected Git object identities are in [SOURCE_PINS.tsv](reproduce7/references/SOURCE_PINS.tsv). The inspected Anthropic material describes random gates, orthogonal group-average projections, a neighboring-angle inequality, alternating-group generation, gate comparison and formalization. These remain attributed upstream claims pending an independent build/audit.

Direct Git access from this container failed DNS resolution. Consequently, neither the full paper archive nor the full scalar source has been acquired as bytes here. A local-clone [preservation script](reproduce7/checks/preserve_sources.sh) checks the pinned Git objects and creates SHA-256-identified source archives without running any third-party code. Run it with the Anthropic and Krakken local Git clones as its two arguments. It intentionally fails rather than silently using a different commit. The environment and blocker are recorded in [PHASE_22_A_ENVIRONMENT.txt](reproduce7/logs/PHASE_22_A_ENVIRONMENT.txt). The upstream Lean checker has not run.

No local source replay, numerical Krakken mixing experiment, or implementation-specific lower bound is claimed in Phase 22-A. Subsequent algebra may proceed independently of this outstanding acquisition step, with its assumptions explicitly retained.

## 10. Phase 22-B — Exact absorption model and operator verification (2026-12-25)

**Status: model and general identities established; reference-source inspection completed at the specified public commit, but local source acquisition and replay remain pending.**

### 10.1 Source correspondence

The pinned public `krakken.c` has an eight-round scalar permutation, a 256-byte state and a loop XORing each full 160-byte message block into the first 160 bytes immediately before the complete permutation. This matches the rate/capacity split and transition of §4 when those full input blocks are independently uniform. The final padded block and squeeze are outside the process. See [PHASE_22_B_SOURCE_REVIEW.md](reproduce7/evidence/PHASE_22_B_SOURCE_REVIEW.md) for the pinned source identity and inspection record. No production code is changed. Full implementation bijectivity remains a hypothesis of the following general statements until prior evidence is cross-checked.

### 10.2 R22-003 — Exact capacity compression and power law

**Classification:** general theorem, conditional only on a finite bijection and independent uniform full-rate XOR absorption; source correspondence as above.

Use real functions on R×C and on C with inner products normalized by |R||C| and |C| respectively. Jg(a,z)=g(z); its adjoint J*g(z)=|R|⁻¹Σₐg(a,z). Therefore J*J=I and A=JJ*. Since F is a bijection, U is an isometry, and uniformity is preserved. The matrix B=J*UJ has entry B[y,z]=|R|⁻¹#{a:cap F(a,z)=y}, so its row and column sums are one. Multiplying T=UJJ* repeatedly gives Tᵏ=UJ Bᵏ⁻¹J*. All maps preserve constants and map the relevant zero-mean subspaces into one another. Both UJ and J are isometries there, J* has norm one, and J*J=I. The upper bound ||Tᵏ||₀≤||Bᵏ⁻¹||₀ follows by composition. For the reverse bound choose any unit zero-mean g and apply Tᵏ to Jg; the resulting norm equals ||Bᵏ⁻¹g||. Taking suprema proves equality. In particular, the contraction for one full-state step is exactly one when |C|>1; any strict uniform L₂ contraction first becomes possible at two steps.

### 10.3 R22-004 — Correct orientation of conditional variance

**Classification:** general theorem for doubly stochastic B. This clarifies the conditional-variance sentence in §4.2 without rewriting the historical initial text.

For uniform input capacity Z and output capacity Y sampled according to B[y,z], both marginals are uniform. With the column-density convention B, (Bg)(y)=E[g(Z)|Y=y] and (B*g)(z)=E[g(Y)|Z=z]. For any real capacity function g,

    <g,(I−B*B)g> = E[Var(g(Z)|Y)],
    <g,(I−BB*)g> = E[Var(g(Y)|Z)].

Proof: subtract the squared conditional mean from the conditional second moment and average. The two expressions have the same minimum Rayleigh quotient on the zero-mean subspace, namely 1−||B||₀², although their matrices need not agree. This distinction prevents silently interchanging input and output observables in later comparisons.

### 10.4 R22-005 — Qualitative projection-angle formulation

**Classification:** exact general reformulation, not a positive Krakken-specific gap.

On the zero-mean full-state space, put P=A and Q=UAU*. Their ranges are J(C₀) and UJ(C₀), where C₀ is the zero-mean capacity space. The maximum absolute inner product of unit vectors from these two subspaces is ||J*UJ||₀=||B||₀. Thus the absorption problem can be stated as an angle problem between two explicitly defined capacity subspaces, making a precise connection with note 000115's use of projections. In finite dimension the maximum equals one exactly when the ranges share a nonzero vector. Equivalently, the bipartite support graph of B is disconnected: equality in conditional Jensen forces g(Z) to be constant on all input neighbors of each output vertex, and the values propagate across each connected component. If disconnected, distinct components permit a nonconstant zero-mean g that attains equality. This reasoning proves only the equivalence, not connectivity for Krakken.

### 10.5 Evidence and acceptance limits

A standard-library Python check enumerates all 24 permutations of four states and evaluates 64 deterministic-seed synthetic permutations of eight states using exact rational matrices. It verifies the capacity reduction, both orientations of conditional variance and the power identity for k=1 through 4. See [check_absorption_identities.py](reproduce7/checks/check_absorption_identities.py) and [PHASE_22_B_EXACT_CHECKS.txt](reproduce7/logs/PHASE_22_B_EXACT_CHECKS.txt). The symbolic derivations establish the identities generally; these finite checks are independent sanity checks only, not evidence of a numerical bound for Krakken.

The source review and Phase B math are complete within this restricted scope. Phase A still lacks locally preserved upstream bytes. Phase C must separately check the original random-circuit theorem and its formalization. No positive Krakken gap, no eight-round mixing guarantee and no implication for collision resistance or cryptographic security are established here.

## 11. Phase 22-A provenance correction (2026-12-25, Toronto)

The user's local acquisition attempt stopped at `tex/layouts.tex` because the distributed `SOURCE_PINS.tsv` contained a truncated object ID (`c834d158120d203763863229c03d1d422114f`, 37 hexadecimal characters). The GitHub connector returned the same corrected 40-character object ID, `c834d158120d203763863229c03d1d21d422114f`, from both the file metadata and its parent directory listing at the already pinned Anthropic commit `a9d52cd52f439085d5bcb306a8c318cd258878e9`. No commit pin changed. The source pin was corrected and the preservation script now checks expected ID syntax and prints expected and actual IDs on a mismatch. The remaining pins passed the 40-character format check (not a fresh remote identity audit). See [correction record](reproduce7/logs/PHASE_22_A_PIN_CORRECTION.txt). The previous ledger was retained byte-for-byte as a prefix. Phase A acquisition remains pending successful local replay and transfer of the preserved archives; no mathematical conclusions of Phase B change.

## 12. Phase 22-A closure — preserved source receipt (2026-12-25 Toronto / 2026-12-26 UTC)

**Status: complete for the scoped source-preservation task.** The user successfully ran the corrected preservation script against both local clones and supplied `anthropic-notes.tar.gz`, `krakken-scalar.tar.gz` and `SHA256SUMS`. The original uploaded bytes are retained in [references/preserved/](reproduce7/references/preserved/). Both SHA-256 values matched. The archive PAX commit comments matched the pinned commits. We additionally recomputed the Git blob IDs of all six selected pinned files and reconstructed the complete `lean/ReversibleCircuits` tree ID from the archived file contents and modes. All selected identities matched. The full upstream root trees cannot be independently reconstructed from these scoped archives; their IDs remain metadata checked on the user's clone. See the independent [verification script](reproduce7/checks/verify_preserved_sources.py) and [receipt log](reproduce7/logs/PHASE_22_A_RECEIVED_SOURCES.txt). The second execution of the Phase B exact check also passed; see [replay log](reproduce7/logs/PHASE_22_B_REPLAY_AFTER_RECEIPT.txt). Earlier pending-acquisition statements remain historical and are superseded by this section.

## 13. Phase 22-C — projection-method proof audit

**Status: mathematical core reviewed, exact abstract identities established; independent Lean kernel verification pending due to missing toolchain.** Sources are the archived Anthropic note 000115, specifically the TeX proof and the Lean definition, statement and proof entry files. The [proof audit and crosswalk](reproduce7/evidence/PHASE_22_C_PROOF_AUDIT.md) records the reviewed components and limitations. The note studies a distribution of independently drawn gates on ordered distinct tuples; neither the probability law nor the tuple problem is the actual deterministic Krakken permutation.

### 13.1 Projection averages and the paper's gap convention

For a finite group G acting by orthogonal operators U_g on a finite-dimensional real Hilbert space, P_G = |G|⁻¹ Σ_g U_g is an orthogonal projection: inversion shows P_G*=P_G, and multiplication shows P_G²=P_G. Its range is the fixed subspace of G. Writing h_G=I−P_G gives <f,h_G f>=||h_G f||². For a probability mixture of these group averages M, the operator is self-adjoint and positive semidefinite, with I−M equal to the corresponding mixture of complementary projections. On a common invariant zero-mean space its contraction gap is the infimum of this quadratic form over unit vectors. This relies on positive semidefiniteness; a general nonsymmetric Markov operator does not admit the same eigenvalue interpretation. The paper handles brickwork via a norm of a product of projections.

### 13.2 R22-006 — Abstract local-to-global projection inequality

**Classification: general mathematical lemma, independently derived from the method in note 000115 (not a novel attribution or implementation-specific result).** Let h_i be orthogonal projections indexed by the vertices of a finite simple undirected graph, and assume that nonadjacent projections commute. For each edge {i,j}, suppose `(h_i+h_j)^2 >= (1−κ_ij)(h_i+h_j)` in the positive-semidefinite order, with κ_ij≥0. Define H=Σ_i h_i and η=max_i Σ_{j adjacent i} κ_ij. Then H²≥(1−η)H. Proof: expand H² into diagonal terms h_i²=h_i and unordered pair anticommutators. For nonedges the product h_i h_j is a projection, hence the anticommutator is nonnegative. For edges, expanding the assumed pair inequality yields h_i h_j+h_j h_i ≥ −κ_ij(h_i+h_j). Summing bounds the loss by ηH. If η<1, the spectral theorem implies that every positive eigenvalue of H is at least 1−η. Its kernel equals ∩_i ker h_i by <f,Hf>=Σ_i||h_i f||². On the orthogonal complement of that kernel, <f,Hf>≥(1−η)||f||². This does not remove the kernel automatically.

The paper's ring is a special case with η≤2κ=1/2. Its two required ingredients are a uniform neighboring-pair estimate and separate exclusion of surviving nonconstant invariant functions. Its particular affine and quadratic moves, Fourier orbit analysis and generation of the alternating group establish those ingredients in the upstream model, as claimed by the paper. We did not independently kernel-check that complete proof.

### 13.3 Exact orbit calculation

Suppose one projection P is multiplication by the indicator of a passing subset S of an orbit O, and Q averages over O. Let p=|S|/|O|. For 0<p<1, the constant vector and the indicator of S span a two-dimensional invariant plane. In that plane the projections have rank one and their range-angle cosine is √p. The eigenvalues of 2I−P−Q are 1−√p and 1+√p. Outside that plane, vectors supported on S with zero sum have eigenvalue 1, and vectors supported on its complement with zero sum have eigenvalue 2. At p=0 or 1 the projections commute. The [exact synthetic check](reproduce7/checks/check_projection_orbit.py) verifies the plane polynomial and remaining directions for six small orbits using rational arithmetic; [results](reproduce7/logs/PHASE_22_C_EXACT_PROJECTIONS.txt). In particular p=1/16 gives local minimum 3/4. This checks the linear algebra, not the upstream Fourier proof that actual orbits have p≤1/16 or p=1. The probability bound uses the paper's particular independently randomized affine/quadratic move family; it cannot be assumed for Krakken.

### 13.4 R22-007 — Exact two-projection coercivity in the absorption model

**Classification: general theorem for the Phase B model, not a numerical Krakken bound.** Let P=A=JJ* and Q=UAU*, restricted to the zero-mean full-state subspace, with capacity dimension at least two. Put H_abs=(I−P)+(I−Q). Then

    inf_{||f||=1, mean(f)=0} <f,H_abs f> = 1−||B||₀.

Proof: let E=ran P and D=ran Q in the zero-mean space, and let L:E⊕D→H₀ be addition, L(u,v)=u+v. Its adjoint maps f to (Pf,Qf), and LL*=P+Q. The operator L*L has identity diagonal blocks and off-diagonal cross-projection maps with norm σ=||B||₀ by R22-005. For u∈E,v∈D, ||u+v||²≤||u||²+||v||²+2σ||u||||v||≤(1+σ)(||u||²+||v||²). Equality is attained for a pair of unit vectors attaining the maximal inner product σ (choose the sign of one vector as necessary) and scaling by 1/√2. Hence ||L||²=1+σ and the largest eigenvalue of P+Q is 1+σ. Subtracting from 2 proves the identity. It includes the case σ=1, when coercivity vanishes and a nonconstant common fixed vector survives. A gap above the kernel is insufficient in that case.

This gives an exact target for future comparison work, rather than equating the random-gate theorem with the implemented permutation. No lower bound on this coercivity for the actual 2048-bit Krakken instance is established. No security claim for chosen or fixed messages or any hash output follows from these general identities.

### 13.5 Formalization review and remaining blocker

The preserved note's Lean definitions explicitly implement independent draws (`inSequence`, `circuit`) and a norm restricted to the distinct-tuple bias space (`transition`, `spectralGap`). The statement and named theorem entry points agree with the advertised constants. The local static inventory examined 23 note-specific Lean files and found no raw `sorry`, `admit` or `axiom` tokens. No Lean, Lake or Elan executable was found. The pinned toolchain is Lean 4.34.1. See [static inventory script](reproduce7/checks/audit_lean_sources.py), [log](reproduce7/logs/PHASE_22_C_LEAN_STATIC.txt) and [audit crosswalk](reproduce7/evidence/PHASE_22_C_PROOF_AUDIT.md). A textual scan is not proof verification, does not inspect all transitive axioms, and cannot establish correctness of imported dependencies or adequacy of formal specifications. The upstream Lean build is explicitly pending. Phase 22-D has not begun; the quantitative Krakken-specific problem remains open.

## 14. Phase 22-C closure — independent Lean replay receipt (2026-12-25 Toronto)

**Status: complete for the scoped mathematical review and independent replay on the researcher's computer.** The researcher reports executing the upstream `check.py reversible-circuits-spectral-gap` procedure with `JOBS=1` and a local Mathlib checkout, using the preserved Anthropic sources. The complete received [replay transcript](reproduce7/logs/LEAN_REPLAY_000115.log) and [original SHA-256 file](reproduce7/logs/LEAN_REPLAY_000115.sha256) are retained verbatim; the uploaded log's transport filename was normalized to its original name. Its SHA-256 is `bff4ccf4ddc4718e444788cc39c6fed9d85659506e0cbb0aed54ca40bba43833`. The checksum matched independently in this container.

The transcript reports 89/89 initial compilation modules and 4/4 independent compilation modules, 14 distinct principal PASS entries, 51 PROOF-ONLY entries, a sum of 1341 reported declaration replay counts (not asserted to be a unique-declaration count), and 925 seconds of summed reported module-build durations (not wall-clock duration). The axiom inventory is `propext Classical.choice Quot.sound`. The main group `dbab197d47a4ec3f` passed, `DONE bad=0` was reported, all three negative controls rejected invalid material, and `LEAN_REPLAY_EXIT_CODE=0` concludes the transcript. The full log lists every principal theorem and supporting entry. PROOF-ONLY entries are not counted as independently matched principal statements.

The [transcript checker](reproduce7/checks/verify_lean_replay_log.py) verifies the checksum and expected report markers, and its [receipt log](reproduce7/logs/PHASE_22_C_LEAN_RECEIPT.txt) records the results. These checks do not rerun Lean, authenticate the provenance of a user-supplied log beyond the supplied checksum, or independently establish the exact Mathlib checkout or execution environment. The actual kernel replay was performed on the researcher's computer, not in this container. Earlier pending-replay statements are retained for historical provenance and superseded by this record.

The result supports the upstream formal statements for their specified random reversible circuit model, subject to the trusted definitions and reported standard axioms. It does not prove the adequacy of those specifications for Krakken, formally verify R22-001 through R22-007, or establish a numerical Krakken contraction gap. Phase 22-D remains unstarted in this checkpoint.

## 15. Phase 22-D — Local-to-global comparison inequalities (2026-12-26)

**Status:** completed at the level of general comparison theorems and source-matched operator definitions; an unconditional strictly positive Krakken-specific contraction bound remains open. This phase neither executes nor alters the production permutation. The previous Phase C ledger is preserved byte-for-byte. The original researcher-supplied checkpoint `research22-c.tar.gz` passed every internal manifest check and was used as the authoritative baseline. The upstream Lean replay in §14 verifies note 000115 under its own stochastic model; it does not verify the derivations below.

### 15.1 R22-008 — Rate-word projection comparison

**Classification:** general theorem, specialized to the actual rate split of the pinned scalar implementation; no assumption of a random gate ensemble.

For R = R₁ × ... × Rₘ, let Pᵢ average over the i-th rate coordinate and leave all other coordinates unchanged. These orthogonal projections commute within their family. Let Qᵢ = U Pᵢ U*, where U is the orthogonal density action of the fixed bijection F; the Qᵢ commute within their family too. The full absorption projection A is the product of all Pᵢ, and UAU* is the product of all Qᵢ. Define

    H_loc = Σᵢ (I−Pᵢ) + Σᵢ (I−Qᵢ),
    H_abs = (I−A) + (I−UAU*).

Then in positive-semidefinite order,

    H_loc/m ≤ H_abs ≤ H_loc,
    ker H_loc = ker H_abs.

Proof: commuting orthogonal projections are simultaneously diagonalizable. At a joint eigenvector each Pᵢ has eigenvalue 0 or 1. If k of the eigenvalues are zero, Σᵢ(I−Pᵢ) has eigenvalue k and I−∏ᵢPᵢ has eigenvalue 1_{k>0}. For 0≤k≤m, k/m≤1_{k>0}≤k. Apply the same argument to the conjugate family and add. The two inequalities imply equality of kernels. The proof does not assume that Pᵢ commutes with Qⱼ.

The pinned scalar source `krakken.c` (Git blob `b53a61bdfb74b2a9b46dac1af0d78795a6f0f5f7`, commit `a15757470e42b65d0ff269b5561eb3eead22ed78`) declares 32 64-bit words and 256 bytes at lines 328–331; it XORs the first 160 bytes of each full message block at lines 337–340, before invoking the full eight-round permutation (lines 9 and 289–314). Thus we can choose m=20 groups of eight consecutive rate bytes, matching the 20 rate words. The complementary 96 bytes form the capacity. This is a mathematical decomposition of the same uniform block law, not a change to production absorption, a new gate distribution, or a claim about padding.

Combining with R22-007 yields the following exact conditional certificate. Construct an interaction graph on the 40 complementary projections such that nonadjacent pairs commute. If pair estimates and the weighted row-sum constant η satisfy R22-006 with η<1, AND the joint fixed subspace consists only of constants, then

    1−||B||₀ ≥ (1−η)/20,
    ||Tᵏ||₀ ≤ [1−(1−η)/20]^(k−1),  k≥1.

Without the kernel condition the conclusion holds only on the appropriate complement for H_abs, and no global mixing guarantee follows. Without the pair estimates the bound is not available. Both remain unproved for Krakken. The within-family commutations give 2×C(20,2)=380 commuting pairs. There are 20×20=400 possible cross-family pairs; no claim is made here about their commutation or angles. In particular the ring's degree-two interaction graph and κ=1/4 cannot simply be imported into this word model. All 40 operators still act on the full state, and the term "local" refers to the rate partition, not a proven bounded-size representation of conjugated operators. Reducing their analysis to tractable small spaces would be a separate mathematical result.

### 15.2 R22-009 — Weighted bipartite component bound

**Classification:** general theorem for any finite bijection with uniform full-rate absorption; an explicit conditional numerical specialization and a componentwise spectral separation, not an unconditional global Krakken gap.

Write d=|R| and N=|C|, with B in the Phase B column-density convention. Its entries are nonnegative integer multiples of 1/d and both row and column sums are 1. On two copies of C, define the symmetric doubly stochastic block operator

    K = [[0, B*], [B, 0]],
    L = I−K.

The graph of K has an edge from input z to output y when B[y,z]>0, of weight B[y,z]. Every vertex has weighted degree one. Each connected component has equally many vertices in the two parts: summing the incident edge weights separately on each side gives the respective numbers of vertices, hence they agree. Let a component have v vertices, diameter D (ordinary unweighted shortest-path diameter, D≥1), and let f be any real function supported there with component mean zero. Using the unnormalized Euclidean inner product,

    <f,L f> = Σ_{unordered edges e={u,w}} K[u,w](f(u)−f(w))².

Let m_f and M_f be the minimum and maximum values on the component. The inequality (M_f−f(u))(f(u)−m_f)≥0, summed and simplified using mean zero, gives (1/v)Σ f(u)²≤−M_f m_f≤(M_f−m_f)²/4. Along a shortest path between a minimum and maximum, Cauchy–Schwarz gives (M_f−m_f)²≤D Σ_path(f(u)−f(w))². All positive edge weights are at least 1/d. Combining yields

    <f,L f> ≥ 4/(d v D) ||f||² ≥ 4/[d v(v−1)] ||f||².

For any singular value s of B with 0≤s<1, a corresponding nonzero eigenvector of K with eigenvalue s exists (by the singular value decomposition; for s=0 use a null vector). It is orthogonal to the eigenvalue-one space of K, which consists of component constants. Therefore, whether or not the graph is connected, every subunit singular value satisfies

    1−s ≥ min_components 4/(d v D) ≥ 4/[d (2N)(2N−1)].

If there are no subunit singular values this statement is vacuous. The multiplicity of singular value one equals the number of connected components: the positive eigenvalue-one space of K is exactly the component-constant space and is in one-to-one correspondence with the singular-value-one vectors of B. In particular when the graph is disconnected, ||B||₀=1. When connected, the singular value on constants is the unique unit singular value; the displayed bound then applies to ||B||₀. Negative eigenvalues of K, including −1 due to bipartiteness, are not contraction estimates for K itself. The use of the positive eigenvalues of K is specifically to control the singular values of B.

For the Krakken profile d=2^1280, N=2^768, the universal component separation is

    4/[2^1280 × 2^769 × (2^769−1)] > 2^−2816.

The exponent follows from 1280+2×769−2=2816. Thus **if** the capacity support graph of the actual bijective permutation is connected, then 1−||B||₀>2^−2816, and for k≥2 we have ||Tᵏ||₀≤(1−2^−2816)^(k−1). If it is disconnected, the one-step capacity contraction gap is zero, even though subunit singular values are separated from one. This conditional bound is intentionally extremely conservative, not a practical security or mixing estimate. No connectivity proof is supplied. The only unconditional spectral conclusion given bijectivity is separation of singular values strictly below one from one; it cannot exclude nonconstant unit singular vectors. Neither the exact value of σ nor a useful numerical rate has been computed.

### 15.3 R22-010 — Explicit path comparison certificate

**Classification:** general weighted comparison lemma, suggested by the comparison architecture in note 000115. No Krakken-specific routing certificate yet established.

On a connected component of the support graph, let W be any symmetric stochastic reference matrix on the same vertices. For each unordered pair {x,y} with W[x,y]>0 and x≠y, select a finite simple support path p_xy joining the endpoints; let ℓ_xy be its length. Define for each support edge e the weighted load

    load(e) = Σ_{{x,y}: e∈p_xy} W[x,y] ℓ_xy,
    ρ = max_{support edges e} load(e)/K[e].

Here K[e] denotes the positive edge weight. By Cauchy–Schwarz along each path, multiply the squared endpoint difference by W[x,y], then sum over the reference edges and regroup by support edge. This gives

    <f,(I−W)f> ≤ ρ <f,(I−K)f>.

Consequently, if the reference Dirichlet form has coercivity λ>0 on mean-zero functions and ρ>0, then the actual component Dirichlet form has coercivity at least λ/ρ. For W equal to uniform resampling on the component, λ=1. A reference graph with a provable gap and an explicit bounded-congestion routing could improve the conservative diameter estimate. The paths and maximum weighted load must be justified over the entire specified graph; sampling some edges or some states cannot supply this uniform certificate. This is a mathematical comparison criterion, not a completed path construction or a numerical result for Krakken. If using the full graph to certify global contraction, connectivity must also be proved.

### 15.4 R22-011 — One-step noncontraction does not imply persistent noncontraction

**Classification:** exact synthetic counterexample illustrating the limits of one-step criteria; not a Krakken instance.

Take r=1, c=2 and state index x=a+2z. The explicit permutation of the eight states is F=(0,2,4,6,1,3,5,7), in input index order. The capacity transition is

    B = (1/2) [[1,0,1,0],
               [1,0,1,0],
               [0,1,0,1],
               [0,1,0,1]].

Its bipartite support graph has two components; therefore ||B||₀=1. Direct matrix multiplication gives B² with every entry equal to 1/4. By R22-003, ||T²||₀=1 but ||T³||₀=0. Hence the independent absorption process reaches uniform after three full-state steps in this toy example, even though it admits no strict worst-case contraction after two. Conversely, B=I in a capacity-preserving bijection has ||Bᵏ||₀=1 for every k. The example establishes that failure of a one-step capacity certificate, even if proved, would not settle the longer-horizon mixing question. A future study may consider Bᵏ explicitly, without assuming its norm equals ||B||₀ᵏ (submultiplicativity gives only an upper bound).

### 15.5 Exact verification, provenance and limitations

The new [standard-library exact check](reproduce7/checks/check_phase22d_comparisons.py) uses Python `Fraction`, exact Gaussian elimination and a symmetric positive-semidefinite test by successive positive-pivot Schur complements; if all diagonal entries are zero, PSD is equivalent to the whole residual matrix vanishing. It verifies the two operator order inequalities, the bipartite component diameter bounds, uniform-reference path comparison using deterministic shortest paths, and unit-singular multiplicity by the nullity of I−B*B. The experiment enumerates all 24 permutations on four states, samples 32 permutations on eight states with two rate bits, 64 with one rate bit, and 24 on sixteen states with two rate bits, with PRNG seed 22004. The 144 initial examples include connected and disconnected supports. The explicit separate eight-state example verifies the one-step versus two-step distinction. All checks passed. See the complete [execution log](reproduce7/logs/PHASE_22_D_EXACT_COMPARISONS.txt). These small finite checks validate the tested identities and inequalities in those cases; the proofs above, not the tests, justify the general statements. Neither the original 2048-bit permutation nor a reduced-round Krakken instance was executed in this phase. Implementation bijectivity is assumed as in Phase B; no independent source-level proof is added here.

The [source and checkpoint record](reproduce7/evidence/PHASE_22_D_SOURCE_AND_SCOPE.md) records exact source correspondence and the unfulfilled obligations. The prior baseline ledger SHA-256, byte count, and prefix comparison are in [PHASE_22_D_LEDGER_PREFIX.txt](reproduce7/logs/PHASE_22_D_LEDGER_PREFIX.txt). Phase D concludes with a rigorous bridge to the actual rate split, quantitative conditional and componentwise inequalities, and concrete proof obligations. Phase E can extend exact validation, without extrapolating toy results to Krakken. Phase F's principal obligation remains to establish connectivity or a longer-horizon equivalent and/or obtain a nontrivial, useful uniform comparison constant for the actual permutation; the task may remain unresolved. Nothing in this phase demonstrates a collision-resistance, preimage-resistance, chosen-message, or other operational cryptographic security guarantee.

## 16. Phase 22-E — Extended exact computational validation (2026-12-26)

**Status: complete within the finite-model scope.** The Phase D cumulative checkpoint was verified before any additions. This phase studies abstract finite doubly stochastic capacity matrices and their powers. It does not execute the 2048-bit Krakken permutation, modify the source, or claim an implementation-specific contraction rate. The new mathematical entries below are derived directly from the Phase B and D definitions; the experiments are independent finite consistency checks, not a substitute for the proofs.

### 16.1 R22-012 — Nested norm-preserving spaces and finite stabilization

**Classification:** general theorem for finite doubly stochastic matrices.

Let B be an N×N real doubly stochastic matrix, with N≥2, acting on column densities. Use the Euclidean inner product. Define E₀=ℝᴺ and, for k≥1,

    E_k = ker(I − (Bᵏ)* Bᵏ).

Since B is an L² contraction by Jensen's inequality (the rows sum to one and the column sums preserve the sum of squares), I−(Bᵏ)*Bᵏ is positive semidefinite. Consequently E_k consists exactly of the vectors f for which ||Bᵏ f||₂=||f||₂. Each intermediate norm in this sequence must then equal the initial norm. In particular

    E_(k+1) = E₁ ∩ B⁻¹(E_k),
    E₀ ⊇ E₁ ⊇ E₂ ⊇ ... ⊇ span{1},

where B⁻¹(E_k) is a preimage of a subspace, not an inverse matrix. These identities follow by factoring the equality of norms through the first application of B. If E_k=E_(k+1), the recurrence implies E_(k+1)=E_(k+2) and hence equality at every subsequent index. This also applies at k=0 when E₁=E₀. Each strict decrease lowers dimension by at least one, and constants remain. Thus E_(N−1) is already the eventual space (if there are N−1 strict decreases it is one-dimensional; otherwise equality has already occurred).

On the zero-mean subspace, finite-dimensional compactness of the unit sphere yields the equivalence

    ||Bᵏ||₀ < 1   iff   E_k = span{1}.

The first strict contraction, if it exists, must occur at an index k≤N−1. This is a qualitative upper bound on the first occurrence, not a bound on its magnitude. For the full-state absorption operator T, R22-003 transfers this to T^(k+1); the first strict full-state contraction therefore occurs at most at step N, provided that some finite power contracts. For Krakken's normal profile the conditional horizon is N=2^768, so this universal theorem by itself is not a practical mixing-time bound. It does not prove that E_(N−1) is constant for Krakken.

### 16.2 R22-013 — Graph characterization of eventual strict contraction

**Classification:** general characterization in the specified stochastic model; not a connectivity or period calculation for the actual permutation.

For k≥1, let Π_k be the partition of the input-side capacity labels induced by the bipartite support of Bᵏ: two input labels are equivalent if they are connected by a chain of input labels that share a positive output row. Let Π₀ be the singleton partition. The Jensen equality condition proves that E_k consists of precisely the functions constant on each class of Π_k. Indeed, equality of (Σ_j Bᵏ[i,j] f(j))² with Σ_j Bᵏ[i,j] f(j)² holds exactly when f is constant on the support of row i. Summing over i, the column sums give equality of global norms iff every row has equality. Thus dim E_k = |Π_k|, and Π_(k+1) coarsens Π_k. Once a partition is unchanged it stays unchanged by R22-012. These partitions can be computed from Boolean support alone; numerical positive weights influence contraction strength but not the occurrence of norm-one vectors at a fixed horizon.

Construct the directed graph D on capacity labels with an arc j→i iff B[i,j]>0. An irreducible graph is strongly connected; its period is the greatest common divisor of all directed closed-walk lengths. We prove

    ∃ k≥1: ||Bᵏ||₀ < 1   iff   D is strongly connected and has period 1.

First, if D is not strongly connected, a source strongly connected component in the condensation DAG has no incoming weight. For any vertex subset S, summing row and column masses over S shows that total incoming weight equals total outgoing weight. Hence such a component has no outgoing weight either. Its indicator, centered by subtracting |S|/N, is a nonzero fixed zero-mean vector (if more than one component exists). No strict contraction is possible. If D is strongly connected with period h>1, its cyclic partition into h classes follows by labeling each vertex by the length modulo h of a path from a fixed root. This is well-defined because two such paths can be closed by the same return path, and their lengths differ by a multiple of h. Every arc advances one residue; strong connectivity and a closed walk show that every residue occurs. Row supports lie in the previous class, and balance forces the sizes of successive classes equal. The class-constant subspace is permuted isometrically by B, so no power strictly contracts.

For the converse, let E be the stabilized space of R22-012 with partition Π having m classes. B maps E into E by the recurrence, and acts there isometrically, hence bijectively. Since E⊆E₁, every row of B draws from just one class of Π, so B maps class-constant functions to class-constant functions by assigning each output class the value of one input class. The assignment must be a permutation: otherwise the linear map on the m class values would not be invertible. Consequently every arc of D advances along this permutation of classes. If D is strongly connected, the class permutation has one cycle. Every directed closed walk then has length divisible by m; if the graph has period 1, m=1. This proves strict contraction at some k≤N−1. In fact in the strongly connected case m equals h: m divides h by the class cycle and m≥h because the h-dimensional space of cyclic-class constants is isometric under every power. This also yields the stronger statement that stabilized dimension equals the sum of the periods of all strongly connected components in a reducible doubly stochastic matrix. To see this, repeatedly remove the isolated source components as above, decomposing B into stochastic blocks; E is the direct sum of their stabilized spaces.

This criterion concerns the directed graph on a single set of capacity labels, not the one-step bipartite graph on two copies from Phase D. Strong connectivity alone does not suffice; the period matters. Conversely the first bipartite graph may be disconnected although the directed graph is irreducible and aperiodic, as illustrated by R22-011. The proof is elementary and uses no assumptions of independent random round keys or random gates.

### 16.3 R22-014 — Sharpness of the finite stabilization horizon

**Classification:** explicit abstract family, with a reversible realization at rate alphabet size two; not a reduced-round Krakken model.

For every N≥2, let P be the cyclic-shift permutation matrix, P e_j=e_((j+1) mod N). Let A be the orthogonal projection averaging coordinates 0 and 1 and leaving the other coordinates unchanged. Set B=P A. This is doubly stochastic, with entries in {0,1/2,1}. On E₁, Af=f, so Bf=Pf. Inductively E_k consists of vectors such that Pⁱ f has its coordinates 0 and 1 equal for i=0,...,k−1. For 1≤k≤N−1, these are equality constraints along k consecutive edges of the cycle on the N coordinate labels. The edges form a path with k+1 vertices; hence dim E_k=N−k. At k=N−1 only the constants remain. Therefore

    ||Bᵏ||₀ = 1 for 0≤k<N−1,
    ||B^(N−1)||₀ < 1.

The horizon in R22-012 is sharp over finite doubly stochastic matrices. For N=2 the averaging projection is already uniform and the conclusion holds at k=1. These matrices are realizable as capacity transitions of finite bijections: for any nonnegative integer matrix C=dB with row and column sums d, assign the d input states over each capacity j to output capacities i with multiplicity C[i,j]. Each output capacity receives exactly d inputs, which can be assigned bijectively to its d output rate labels. This constructs a bijection on dN states and establishes that the family falls within the abstract absorption model. N need not be a power of two for the abstract theorem; N=2,4,8 are binary examples. This is a sharpness demonstration of a general dimensional bound, not a statement about the actual 2048-bit implementation.

### 16.4 R22-015 — Conditional finite-power gap and scope of numerical separation

**Classification:** general consequence of R22-009 and R22-012/013; conditional for Krakken.

When entries of B are integer multiples of 1/d, entries of Bᵏ are integer multiples of 1/dᵏ, with row and column sums still one. Apply the Phase D bipartite component inequality to Bᵏ. If its input-side partition has a single class, then

    1−||Bᵏ||₀ ≥ 4/[dᵏ (2N)(2N−1)].

If the directed graph is irreducible and aperiodic, at least one k≤N−1 meets that condition. Writing q=||Bᵏ||₀<1, submultiplicativity gives ||Bʲ||₀≤q^floor(j/k), hence ||T^ℓ||₀≤q^floor((ℓ−1)/k) for ℓ≥1. This bound does not require normality of B. With Krakken's d=2^1280 and N=2^768, the conditional gap at such k is strictly greater than 2^{−(1280k+1536)}. The exponent and the maximum possible horizon are deliberately recorded as mathematical bounds only; they are far too weak to support a practical rate estimate. Neither the hypotheses on Krakken's directed graph nor any particular such k have been verified. A universal finite-state theorem cannot replace an implementation-specific proof.

### 16.5 Exact enumeration and independent checks

The [Phase E script](reproduce7/checks/check_phase22e_multistep.py) uses the Python standard library, integer matrix powers, independent support-component and directed-period algorithms, and exact rational Gaussian elimination/positive-semidefinite checks. The matrix enumeration exhausts all nonnegative integer N×N matrices with row and column sums d, by enumerating row compositions and checking remaining column totals. For d=2 it independently compares the generated set with the set of sums of two permutation matrices. No random sampling is used. For every matrix, it verifies the nesting of partitions, equality of their class counts to the nullity of I−(Bᵏ)*Bᵏ, stabilization, positivity, and the equivalence of finite strict contraction with strong connectivity and period one. It also checks the equality of stabilized dimension and period for strongly connected examples. The sharp family is checked at all N=2,...,10.

| N | d | Exhaustive matrices | Never contracts | First at 1 | First at 2 | First at 3 |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 3 | 2 | 1 | 0 | 0 |
| 3 | 2 | 21 | 9 | 6 | 6 | 0 |
| 4 | 2 | 282 | 102 | 72 | 84 | 24 |
| 3 | 4 | 120 | 15 | 87 | 18 | 0 |
| Total | | 426 | 128 | 166 | 108 | 24 |

Thus 298 of these 426 enumerated matrices admit some strict contraction, of which 132 require more than one power. The counts are descriptive of this chosen finite collection, not a probability model for Krakken. There are also nine sharp-family cases, counted separately because some coincide with exhaustive examples. All assertions passed. See [execution log](reproduce7/logs/PHASE_22_E_EXACT_MULTISTEP.txt). The earlier phase scripts are preserved and replayed; see [regression log](reproduce7/logs/PHASE_22_E_REGRESSION.txt). The [scope record](reproduce7/evidence/PHASE_22_E_SCOPE.md) and [prefix integrity record](reproduce7/logs/PHASE_22_E_LEDGER_PREFIX.txt) record provenance and remaining limitations.

### 16.6 Phase E conclusion and remaining work

The finite validation program establishes the internal consistency of the longer-horizon framework across exhaustive small examples, with a general proof of the finite horizon and a sharpness family. It does not establish a positive gap for Krakken. The next phase can investigate whether the actual capacity process satisfies the required graph or projection conditions and whether a nonvacuous numerical contraction estimate can be justified. If no rigorous implementation-specific certificate is feasible, the correct outcome is an explicitly unresolved result. The external Lean replay concerns Anthropic's original theorems; these new results are mathematical derivations and exact finite checks, not independently kernel-checked Lean proofs. No cryptographic security conclusion follows from these marginal stochastic results alone.

## 17. Phase 22-F — Implementation-specific finite witness certificates and restricted contraction bounds

**Status:** Partial implementation-specific objective achieved for each prefix from one through eight rounds. The global worst-case contraction question remains unresolved. These results are mathematical consequences of exact finite certificates executed against the original pinned scalar implementation, not extrapolations from a statistical sample. They are not independent Lean formalizations and are not practical cryptographic security estimates.

### 17.1 Notation, source correspondence and bijectivity

Let F_r denote exactly the first r rounds of `krakken_permute_scalar_rounds`, r=1,...,8, using the original round constants and fixed transformations. Let d=2^1280, N=2^768, and B_r be its capacity transition in the column-density convention of §4. We use the normalized counting inner product on capacity functions: ||f||²=(1/N)Σ_z |f(z)|². This choice does not change operator norms. The model uses independently uniform complete 160-byte input blocks, excludes final padding and squeezing, and is not an ensemble of randomly selected rounds. The first 160 bytes are rate and the remaining 96 are capacity, as in the pinned scalar absorption loop. The experiments run on a little-endian host. No change to the production permutation is made.

The following layerwise argument verifies the bijectivity assumption for the pinned design on this representation. Theta is an involution: XORing the same quantity into four words preserves their XOR parity, so the second application restores all words. The MDS operation is an 8×8 circulant matrix over GF(256) with modulus 0x11D, independently on each byte position in each row. The auxiliary initializer computes an inverse by exact field elimination and verifies both matrix products against the identity. Rho is a rotation and pi is a coordinate permutation. Chi applies two sequential reversible substitutions to a pair: if a'=S(a XOR rot(b,32)), b'=S(b XOR rot(a',32)), first recover b from b' and a', then recover a. The initializer verifies that the specified byte S-box is a permutation of 256 values. The parallel-byte substitution in the reference uses the equality mask for each byte independently. Each butterfly pair is two reversible XOR updates, with the second depending on the updated first word; undoing in reverse order is an inverse. Each pressure-ARX pair consists of two reversible modular additions (second depends on updated first) and fixed rotations; these can be undone by inverse rotations and modular subtraction. Beta-iota is fixed XOR and ink-cloud is a coordinate permutation (7 is invertible modulo 32) with word rotations. Their composition is bijective for every prefix, so B_r is doubly stochastic. The source-level argument does not depend on sampling. The research-only inverse in [phase22f_inverse.c](reproduce7/checks/phase22f_inverse.c) implements the inverse layers; it is not constant-time or intended for production. Each reverse-generated witness is checked by the original forward routine against the entire 256-byte prescribed target.

### 17.2 R22-016 — Exact bidirectional affine spanning witnesses for all eight prefixes

**Classification:** implementation-specific finite certificate with mathematical consequences. Not a rank calculation for the entire transition matrix.

For each r, fix the incoming capacity z=0, generate 4096 distinct rate strings (the first eight bytes encode the distinct counter, the remaining 152 are deterministically generated using SHAKE256 and a fixed domain tag), and evaluate the original F_r. The generation is just a deterministic choice of witnesses: the proof does not assume any pseudorandomness or use confidence intervals. Divide the resulting output capacities into four consecutive groups of 1024. Compute the rank of the differences from the first vector in each group by exact XOR elimination over F₂. Repeat in the reverse orientation, fixing outgoing capacity to zero and generating distinct outgoing rates by the same rule, checking every inverse-generated input by the original forward routine.

In each of the eight round counts, and separately for each orientation, all 4096 capacity labels are distinct and each of the four group ranks is exactly 768. Thus every nonzero capacity mask u ∈ F₂^768 has both values of u·z on each group. If it were constant, u would annihilate all differences of a full-rank group, implying u=0. This proves the statement for all 2^768−1 nonzero masks simultaneously. It also proves that each of the two particular zero-fiber support sets is not contained in any proper affine subspace. It does not say all input fibers have full affine span, that a fiber has all possible capacity values, or that a non-affine invariant partition is impossible. All conclusions are for the specified fixed capacity and the pinned source, not independent random rounds. The forward and reverse data are preserved as [forward certificates](reproduce7/evidence/PHASE_22_F_FIBER_CERTIFICATES.tsv) and [reverse certificates](reproduce7/evidence/PHASE_22_F_REVERSE_CERTIFICATES.tsv); exact regeneration scripts and logs are linked in §17.7.

### 17.3 R22-017 — Unconditional restricted L₂ contraction for every individual nonzero capacity parity

**Classification:** exact implementation-specific bound for an observable class, in the independent uniform full-rate absorption model. No claim about arbitrary combinations of Walsh characters.

For an observable f on the output capacity, double stochasticity gives

    ||f||² − ||B_r* f||² = (1/N) Σ_z Var[f(Y) | Z=z],

where Z is uniform input capacity and Y conditional on Z=z follows column z of B_r. Each distinct forward rate witness has probability 1/d when Z=0. Let f=χ_u(z)=(-1)^(u·z), u≠0. Its mean under uniform capacity is zero and its norm is one. Write μ=E[f(Y)|Z=0]. In each group of R22-016 there is at least one value +1 and one value −1, each produced by a distinct rate witness. These witnesses contribute at least

    [(1−μ)² + (−1−μ)²]/d ≥ 2/d

to the conditional variance. The four disjoint groups contribute at least 8/d in total. All other conditional variances are nonnegative, hence

    1 − ||B_r* χ_u||² ≥ 8/(Nd) = 2^−2045.

Apply the same argument to B_r with the reverse witnesses, using row zero as the conditional distribution of incoming capacity given outgoing capacity zero when the full incoming state is uniform. B_r is doubly stochastic, and every distinct prescribed output-rate witness has probability 1/d in that conditional distribution by bijectivity and uniformity. Therefore for every r=1,...,8 and every u≠0,

    ||B_r χ_u||² ≤ 1 − 2^−2045,
    ||B_r* χ_u||² ≤ 1 − 2^−2045.

In particular no individual nonconstant Walsh character belongs to either norm-preserving space; neither direction can map such a parity to another parity up to sign. Submultiplicativity implies the same single loss bound for any positive number of absorption powers of B_r or B_r*, but not exponential decay with this factor: the observable class need not be invariant. This is NOT a bound on ||B_r||₀. Knowing a bound separately on all basis vectors does not bound the operator norm by that same constant. A linear combination can be norm-preserving even when each individual vector is strictly contracted. The numerical constant is deliberately tiny, reflects only finite witnessed events, and provides no meaningful security-level estimate.

### 17.4 R22-018 — Arbitrary single-byte observables contract in both orientations

**Classification:** exact implementation-specific bound on each of the 96 individual byte-observable subspaces.

For each round count and orientation, count the occurrences of all 256 byte values at each of the 96 capacity byte positions within the 4096 witnessed capacity labels. All positions have complete coverage. The exact global minimum multiplicities m_r (minimum over positions and byte values) are:

| r | Forward m_r | Reverse m_r |
|---:|---:|---:|
| 1 | 3 | 4 |
| 2 | 3 | 3 |
| 3 | 3 | 3 |
| 4 | 3 | 3 |
| 5 | 2 | 2 |
| 6 | 4 | 3 |
| 7 | 2 | 2 |
| 8 | 2 | 3 |

The certificates also preserve each of the 96 individual position minima; these can sharpen the corresponding bound. Let f(z)=g(z_j) for any real function g of one capacity byte j, with Σ_{v=0}^{255}g(v)=0. Then ||f||²=(1/256)Σ_v g(v)². In the forward zero-capacity fiber, for every byte value there are at least m_r distinct rate witnesses. If μ is the true conditional mean, their contribution to variance is at least

    (m_r/d) Σ_v (g(v)−μ)² ≥ (m_r/d) Σ_v g(v)².

The inequality holds because Σ_v g(v)=0. Thus the normalized squared-norm loss is at least (256 m_r)/(Nd) times ||f||². The same reasoning holds in reverse, with its own m_r. In particular, uniformly across all 8 prefixes, both orientations and all 96 byte positions,

    ||B_r f||² ≤ (1 − 2^−2039)||f||²,
    ||B_r* f||² ≤ (1 − 2^−2039)||f||².

Here the worst verified m_r=2 gives 256×2/(Nd)=2^−2039. The r- and position-specific versions follow directly from the evidence. This statement holds for arbitrary nonlinear real byte functions, not only bit parities, and for the entire 255-dimensional mean-zero subspace of each individual byte. It does not extend automatically to sums of functions of different bytes or functions of several bytes. As above, the single loss remains valid for positive powers but cannot be iterated without an additional invariant-subspace argument. These are operator inequalities on restricted domains and do not assert uniformity of bytes or provide a practical numerical convergence rate.

### 17.5 R22-019 — Witness-supported contraction subspaces and singular-value multiplicity bounds

**Classification:** exact implementation-specific finite-dimensional restricted contraction; not a lower bound on the worst-case global gap.

Let S be the 4096 distinct output capacity labels in the forward certificate for a specified prefix. Define W_S to be real functions supported on S whose sum over S is zero. Its dimension is 4095. For any f∈W_S, conditional variance in column zero is at least

    (1/d) Σ_{y∈S}(f(y)−μ)² ≥ (1/d) Σ_{y∈S} f(y)²,

since the witness-supported function has zero sum and μ is the true conditional mean. Dividing by N gives

    ||B_r* f||² ≤ (1−2^−1280)||f||², f∈W_S.

The reverse certificate similarly gives a 4095-dimensional subspace on which B_r satisfies the same inequality. By the finite-dimensional min-max principle for the positive semidefinite loss operator, at least 4095 of the N−1 nonconstant singular values (counted with multiplicity) obey s²≤1−2^−1280. The two orientations refer to the same singular spectrum and their counts cannot be added. Also, the unit-singular multiplicity on the full space is at most N−4095: equivalently dim E₁≤N−4095, including the constant direction. The same multiplicity bound follows by noting that all 4096 witnessed vertices on one side of the bipartite capacity support graph lie in one component, because they share the zero vertex on the other side. These are genuine bounds for all eight prefixes. They do not show that the other N−4096 nonconstant singular directions are strictly contracted. No claim is made that W_S is invariant under the transition, or that the gap on this subspace can be applied iteratively.

### 17.6 R22-020 — Scope obstruction: even full affine span and complete byte coverage do not imply a global gap

**Classification:** exact abstract counterexample at the same alphabet sizes; not a claim of an invariant for Krakken.

Choose a nonzero capacity point p with at least two set bits and let S=C\{p}. It contains zero and every coordinate basis vector, so it has full affine span, and since c=768>8 every byte value appears at every byte position. Since d=2^1280>|S|, construct an integer nonnegative matrix A on C by A[i,j]=1+(d−|S|)1_(i=j) for i,j∈S, A[p,p]=d and other entries zero. Every row and column sum is d. Thus B=A/d is doubly stochastic, with denominator d, and is realizable as a capacity transition of some bijection by the construction of R22-014. Both the input-zero and output-zero support sets equal S; indeed they cover all but one capacity point. Nevertheless p is isolated, and 1_{p}−1/N is a nonconstant fixed vector. Thus ||B||₀=1, and even eventual global contraction fails. This counterexample explains why finite affine-spanning and byte-coverage certificates cannot prove the desired full spectral gap without additional structural information. The bound checker also verifies a small 4-bit-capacity analogue with complete 2-bit-block coverage and a fixed nonconstant observable. It is not a model of the actual permutation.

### 17.7 Reproducibility, replay and status

The [forward checker](reproduce7/checks/check_phase22f_fibers.py) extracts and verifies the two pinned source files in a temporary directory, compiles the untouched scalar code with `cc -std=c11 -O2 -fPIC -shared -pthread`, then regenerates 4096 distinct rate witnesses per round count. The [reverse checker](reproduce7/checks/check_phase22f_reverse.py) builds the separate research-only inverse against the same verified sources and replays each inverse result through the actual forward permutation. Both compute exact XOR ranks, integer byte counts and ordered-capacity SHA-256 digests. By default, the checkers require the freshly generated TSV to equal the stored evidence. No external Python packages are needed. The [bound checker](reproduce7/checks/check_phase22f_bounds.py) checks the exact rational arithmetic, all certificate summary fields and a small countermodel. It does not replace the two source replays. Logs: [forward](reproduce7/logs/PHASE_22_F_FIBER_CHECKS.txt), [reverse](reproduce7/logs/PHASE_22_F_REVERSE_CHECKS.txt), [bounds](reproduce7/logs/PHASE_22_F_BOUNDS.txt). [Scope record](reproduce7/evidence/PHASE_22_F_SCOPE.md). The full list of 65,536 directed witness records is deterministically regenerated from the scripts, original source and domain tag; ordered digest and summary are preserved instead of duplicating the raw arrays. Historical checks are rerun, and the previous ledger remains an exact byte prefix.

**Phase F outcome:** R22-016 through R22-020 establish exact bidirectional finite spanning and byte-coverage certificates, explicit parity and single-byte norm-loss bounds, and a bound on the number of contracting singular directions for the actual F_1 through F_8. These answer a restricted version of the reduced-round and full-round question without assuming independently randomized deterministic rounds. They do not prove global support connectivity, exclude all nonlinear norm-preserving observables, or establish a positive worst-case global spectral gap. The practical value of the numerical constants is limited by the very small probability of individual witnessed events. The remaining global question must stay open; no extrapolation from these finite certificates is justified. Phase G may consolidate these results with the previous historical research and should explicitly distinguish the actual source certificates from prior synthetic theorems. No production algorithm modification is made.


## 18. Phase 22-G — Historical consolidation, final scope and closure (2026-12-26)

**Final status: Research 22 scoped investigation complete.** The global worst-case positive spectral gap and certified practical convergence time for the actual permutation remain open. The historical cross-reference is targeted, not exhaustive. Sections 1–17 are retained verbatim and earlier provisional status statements are superseded by this closure. The Phase F baseline consists of 70,788 bytes with SHA-256 `976e6276f2b2b48b46456e1801834123786adad968317320dc67e0c5ad93160a`; the archived prior manifest is [PHASE_22_F_SNAPSHOT.sha256](reproduce7/references/PHASE_22_F_SNAPSHOT.sha256), an historical record, not the current manifest. No production source modification or remote publication was made.

### 18.1 Prior research reconciliation

At the pinned public Krakken revision `a15757470e42b65d0ff269b5561eb3eead22ed78`, the research directory contains 20 historical ledgers, not Research 21. The published research index, mathematical compendium and selected source passages from Research 18 and 20 were inspected through the repository connector. The [historical crosswalk](reproduce7/evidence/PHASE_22_G_HISTORICAL_CROSSWALK.md) gives exact locators, scope and attribution. The [historical inventory](reproduce7/references/PHASE_22_G_HISTORICAL_PINS.tsv) records returned Git metadata for Research 01–20 and the two index documents. The complete local Research 01–21 byte corpus, Research 21/reproduce6 and original blind campaign evidence were not independently accessed or replayed in Phase G. No exhaustive novelty classification is justified. Research 21 reconciliation and a full artifact-level historical comparison can be appended later when those files are available.

The capacity kernel was already established in Research 18 §11. Its row-convention K and this ledger's column-density B satisfy B=Kᵀ. R22-002 is a reconstruction of that model; R22-003 adds the explicit full-state power-norm compression in this treatment. Research 20 G01-04 and G02-02 anticipate the Jensen and overlap-based contraction criteria. R22-012 and R22-014 give a finite stabilization horizon and sharp example; R22-009 and R22-015 give explicit graph-dependent separation constants. The projection framework is inspired by Anthropic note 000115, not a claim of mathematical priority.

The historical G01-02 result reports at least 65,536 distinct nonzero forward successors of capacity zero, and at least 81 witnesses of each parity sign. Thus the historical forward full-round result has a stronger witness count than Phase F. Compendium 13.08 records its corresponding loss lower bound: [1−(1−162/d)^2]/N = (324−26244/d)/(Nd), greater than 8/(Nd) for d=2^1280 and N=2^768. The historical G02-04 forward 12-bit-window loss 4096/(Nd) also covers centered aligned single-byte functions and exceeds Phase F's uniform single-byte loss 512/(Nd). These historical comparisons are conditional on the earlier reported certificates; we did not replay them in Phase G. R22-016/017/018 contribute the specific all-prefix and two-orientation coverage, not a universal improvement in constants. R22-019 supplies the witness-subspace and singular-value formulation. R22-020 complements the prior G02-05 insufficiency results. Do not combine overlapping bounds as independent gains.

### 18.2 Final mathematical claim and proof boundaries

The [theorem/evidence index](reproduce7/evidence/PHASE_22_G_THEOREM_INDEX.md) covers R22-001 through R22-020. They are twenty numbered findings, including general identities, conditional criteria, counterexamples and implementation-specific results. They are not twenty independent claims of novelty. The following conclusions are supported by the source certificates and the mathematical arguments in §§10, 13, 15–17, in the independent uniform full-rate absorption model of the unchanged scalar reference:

- Each fixed deterministic permutation prefix is an isometry on the full-state density space. One full absorption step has worst-case centered norm one. Strict contraction for later steps is exactly reduced to powers of B by R22-003.
- For each of the eight prefixes, both specified zero-capacity fiber orientations have 4096 distinct labels, and four disjoint groups each span the full 768-bit affine space. Each of the 96 capacity byte positions in both orientations exhibits all 256 values.
- Every individual nonzero capacity character has squared-norm loss at least 2^(-2045) under B_r and B_r*. Every centered observable of an individual byte has relative squared-norm loss at least 2^(-2039). These are uniform but conservative finite-witness constants. They do not certify a norm on the sum of these subspaces or give a repeated per-step loss unless invariance is proved.
- Each direction has a 4095-dimensional witness-supported contracting subspace, with squared-norm loss at least 2^(-1280). Equivalently at least 4095 nonconstant singular values satisfy s²≤1−2^(-1280). The two orientations do not give an additive multiplicity bound. Other singular directions may be norm-preserving.
- Any subunit singular value is separated from one as in R22-009. Global strict contraction requires the separate support-connectivity or equivalent coercivity condition. Eventual strict contraction requires irreducibility and aperiodicity. Neither property is established for the actual full capacity graph. The exact finite horizon N−1 is conditional on eventual contraction, not a certified mixing time. The abstract counterexamples explain why the witnessed ranks and coverage cannot close this gap.

The numerical losses above are extremely small and establish no practical security-bit level, hash collision bound, indifferentiability claim, adaptive-message guarantee, or independence of consecutive outputs. Final padding, squeezing and arbitrary message laws are outside the model. The prior proof-orientation ambiguity in §4.2 is superseded by R22-004: I−B*B corresponds to averaging Var(g(Z)|Y), while I−BB* corresponds to averaging Var(g(Y)|Z). Note 000115 concerns a random-gate ensemble; the upstream Lean result does not formalize the new Research 22 derivations or transfer its gap directly to a deterministic permutation.

### 18.3 Verification and archival closure

The researcher independently replayed the three Phase F checkers and reported matching results in the conversation; see [owner replay receipt](reproduce7/evidence/PHASE_22_G_OWNER_REPLAY_RECEIPT.md). This is a recorded report, not a separately supplied authenticated transcript. The independently supplied Phase C Lean log was preserved and its checksum and markers were verified again. The assistant reran ten existing checkers, including the actual scalar forward and reverse certificate regenerations (both TSVs identical), exact Phase D/E checks and bound arithmetic. All returned exit code zero; see the [fresh regression transcript](reproduce7/logs/PHASE_22_G_REGRESSION.txt). The historical Phase F logs are preserved; fresh forward and reverse runs add a TSV-comparison success line while all ordered-certificate lines match. The [closure checker](reproduce7/checks/check_phase22g_closure.py) checks the historical prefix, retained scientific files, source inventory, theorem index, exact comparison arithmetic and replay markers. It does not download historical sources or rerun their proofs.

The scientific manifest covers the ledger and reproduce7 files and excludes itself and the private continuity handoff files `RESTORE.md` and `RESTORE.md.sha256`. The private working archive contains both handoff files at the workspace root, separately checksummed. They must be excluded from any public release. An optional scientific-only archive omits them. Redistribution of preserved third-party material and historical references requires the applicable license and release-scope review; no remote repository was changed.

| Phase | Final status |
|---|---|
| A | Source preservation and selected object identity verification complete |
| B | Mathematical absorption framework complete |
| C | Scoped source/proof audit complete; upstream Lean replay reported successful and transcript verified |
| D | General comparison framework complete; actual local-angle and global kernel conditions remain unproved |
| E | Exact finite validation complete (426 matrices and nine sharpness examples) |
| F | Restricted implementation-specific results obtained and independently reproduced |
| G | Targeted historical consolidation and closure complete; exhaustive historical comparison deferred |

### 18.4 Next research and outstanding questions

The remaining global mixing question may be reopened if new structural information becomes available. Do not describe the completed phases as solving it. Preserve the distinction between a fixed-permutation result and an ideal-permutation theorem, and between an exact finite certificate and a global security claim. The next planned separate ledger is Research 23, inspired by Anthropic note 000094 on quantum indifferentiability of sponge constructions. Its assumptions, formalization, literature and query conventions need a separate independent review. Research 23 has not begun; it requires the owner's authorization, a fresh workspace and reproduce8. No theorem about the actual fixed Krakken sponge follows merely from choosing the same ideal-model capacity.

**END OF RESEARCH 22 — scoped closure; unrestricted spectral gap remains an open problem.**


## 19. Phase 22-G supplement — Reconciliation with the ongoing Research 21 (2026-12-26)

The owner supplied the current Research 21 ledger through §15 (SHA-256 `703317312cbcc7a5f4bb05d67253d83eb370c6c986358a48a862700aaf74a04f`, 56,406 bytes) and clarified that Research 21 remains ongoing. Section 18's statement of missing Research 21 access describes the original closure stage; this supplement supersedes that particular limitation. The original 80,332-byte Phase G ledger is preserved exactly (SHA-256 `b371d53282589bba4ea236391f4be29543615f3c88870f3060632aa20db9c472`).

Both scalar-source SHA-256 commitments in Research 21 match the actual preserved Research 22 scalar files. See the [documentary reconciliation](reproduce7/evidence/PHASE_22_G_RESEARCH21_RECONCILIATION.md) for exact fingerprints, locators and evidence classifications.

Research 21 §13.4 establishes the reproduced exact individual indexed-round maximum vectorial algebraic degree 1443, while §15 records the historical certificate replays at their stated scopes. Its cumulative degree saturation conjecture remains open, and §16 is its next unused section. That investigation concerns unrestricted permutation degree, not the independent uniform full-rate absorption model. Its degree statements neither imply a global positive capacity gap nor follow from the R22 finite-witness contraction bounds. The common source bijectivity premise is consistent. No contradiction requiring a change to R22-001–020 was found. No new mathematical entry, security claim or proof replay is made by this supplement.

Research 21 is a separate active track in the owner's `~/research/` workspace; Research 22 remains closed within its scope and Research 23 is a proposed separate track. The supplied unpublished Research 21 snapshot is retained in the private checkpoint only; reproduce6 and the original blind archive were not supplied or independently replayed in this supplement. The [supplement checker](reproduce7/checks/check_phase22g_research21.py) verifies the earlier Phase G ledger prefix, retained evidence, source hashes and, when present, the private snapshot. The original Phase G crosswalk and theorem index remain intact as historical records.

**END OF RESEARCH 22 — scoped closure; unrestricted spectral gap remains an open problem.**
