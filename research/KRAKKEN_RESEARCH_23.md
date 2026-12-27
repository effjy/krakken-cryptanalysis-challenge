# KRAKKEN_RESEARCH_23 — Quantum indifferentiability of sponge constructions

**Owner, designer and principal researcher:** Jean-François Lachance-Caumartin (`effjy`).  
**Initialized:** 2026-12-26 (America/Toronto).  
**Status:** Baseline initialized; Phase 23-A not started. No new mathematical finding is asserted.

## 1. Purpose and boundaries

Study note `000094-sponge-quantum-indifferentiable` (attributed to Claude), its mathematical model and formal verification status, and the applicability and limitations of ideal-permutation sponge statements for Krakken-2048. Keep the ideal random permutation distinct from the fixed scalar implementation. Do not infer concrete security, generic collision security, or a global mixing gap from an ideal-model statement. Research 22 remains closed within scope; Research 21 remains active separately. No production changes or remote publication are authorized.

## 2. Baseline provenance

The complete private Research 22 Phase G checkpoint was received and verified against its external checksum (`4cdb3d8962b2224ea024eb0ffbd37f4f9cb07ed623b4dfeebdb61a5fbdc68bf8`). Its 63 scientific manifest entries, private handoff checksum, private reference checksum, preserved source checksums and both Phase G closure checkers passed. The checks are integrity/documentary checks; this initialization did not rerun the ten prior checkers or the upstream Lean kernel. See `reproduce8/logs/BASELINE_RESEARCH22_RECEIPT.txt`.

The exact parent archive is retained in `PRIVATE_REFERENCES/`, with its original external checksum. It contains private Research 21 material and must never be published. Historical Research 22 ledger digest: `8c91846b5705a773f21b2766e316215ee093f036950224c2fe6834f863baebf3`. Historical scientific manifest digest: `9995ccc027d650061b820624e05d8b735e3d9527b07fb243a17f24c692ede0ab`. No historical bytes were edited.

The scalar `krakken.c` and `krakken.h` were extracted from the verified historical source archive and match the pinned Git blob IDs at Krakken commit `a15757470e42b65d0ff269b5561eb3eead22ed78`. Exact SHA-256 values:

- `krakken.c`: `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6`
- `krakken.h`: `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c`

The newly supplied note archive has SHA-256 `94bf74305c0842ac794d6b1be70ae4b1eb53edac24782617224ea299db375f57` and contains 135 regular files, including 105 Lean source files. No independent sender checksum or Git-tree proof was supplied for this new archive; its bytes are preserved and locally fingerprinted, not yet independently tied to the expected Anthropic commit `a9d52cd52f439085d5bcb306a8c318cd258878e9`. Phase 23-A must establish this correspondence or explicitly record any unresolved provenance.

The previous verified `anthropic-notes.tar.gz` is retained unchanged and extracted alongside note 000094, including note 000017 shared Lean infrastructure, historical note 000115 and license files. The combined tree contains 1758 regular files. The historical infrastructure archive SHA-256 is `96b078cb54a06bb4f447b694b29855b40b7a8bcfb5853892b16f1399f5328114`. The root Mathlib manifest specifies `d13f23b723b8a846827a245b89c10fc7d3f11612`; note 000094 and the shared root specify `leanprover/lean4:v4.34.1`. Toolchains and dependency build caches are not bundled. No Lean proof or upstream Python was executed here.

## 3. Source orientation (not a proof audit)

The supplied `lean/README.md` states the bound as `15 q sqrt((q+4)/2^c)` for rate at least 8 and sponge-compliant padding, with three hash queries per simulator call; the note's top README gives the approximate expression `15 sqrt(q^3/2^c)`. These are upstream claims, not established results of Research 23. Exact definitions, quantifiers, cost accounting and padding/output compatibility require review. The supplied `lean/project.json` declares a dependency on `shared` and lists 20 principal theorem declarations. The inherited `lean/projects.json` maps the sponge project to the correct sibling path. Neither registration nor source presence demonstrates successful formal replay.

## 4. Proposed phases (subject to source review)

- 23-A: establish note and dependency provenance, inventory, literature and model scope.
- 23-B: definitions and exact upstream theorem statements.
- 23-C: proof audit and independent Lean replay where feasible.
- 23-D: exact quantitative ideal-model analysis for Krakken's parameters.
- 23-E: scalar construction correspondence, padding, squeezing and model limitations.
- 23-F: independent scoped mathematical research and reproducible checks.
- 23-G: targeted historical comparison, index and final consolidation.

The baseline is deliberately not Phase 23-A. Append further work to this file without altering baseline bytes; record exact prior ledger hashes, and maintain a fresh scientific manifest and private handoff at each completed phase. There are no R23-numbered findings yet.

## 5. Phase 23-A — source provenance and research orientation (2026-12-26)

### 5.1 Continuity and evidence protocol

The owner independently reported all baseline checker lines PASS before authorizing departure. The exact pasted output is preserved as `reproduce8/evidence/PHASE_23_A_OWNER_BASELINE_RECEIPT.md` (reported terminal output, not a signed raw log). The assistant reran the baseline checker with all 1770 manifest entries before appending this section; see `reproduce8/logs/PHASE_23_A_BASELINE_REPLAY.txt`. The baseline ledger is preserved as a 4964-byte exact prefix and the baseline evidence README as a 1460-byte exact prefix. The baseline manifest is retained at `reproduce8/references/BASELINE_SNAPSHOT.sha256` with its original digest from §2 and the baseline handoff. All other 1768 original manifest entries are unchanged. No prior research archive or scalar code has been edited.

### 5.2 Remote provenance resolved for the selected source trees

Read-only GitHub metadata was retrieved at the pinned commits (not mutable main). The Anthropic commit `a9d52cd52f439085d5bcb306a8c318cd258878e9` points to root tree `ae6bdd073d7476939f8c83c6788f947166c2e621`, whose notes tree is `4ecb18cf25e7c2165de5a44781afb575aa3b4a35`. The complete local note and shared-source directory trees were independently reconstructed and matched the corresponding entries of that notes tree:

| Local subtree | Regular files | Matching Git tree ID |
|---|---:|---|
| 000094 — sponge quantum indifferentiability | 135 | `d9fb772824f4e39e567a24e98583d11003e9c4df` |
| 000017 — index and shared infrastructure | 1582 | `e544c73618e0c4c647776569895f1e29f98ccbaf` |
| 000115 — spectral gap note | 39 | `9d8f126aff53cc986560508744a9d2aa2464d585` |

The two upstream license blobs and both scalar Git blobs also match pinned remote objects. Krakken's pinned commit `a15757470e42b65d0ff269b5561eb3eead22ed78` points to root tree `48a6e3e0476f2cb8302c97be268811378ea97b47`. Both commits are reported unsigned. The remote response metadata is transcribed with source URLs in `reproduce8/evidence/PHASE_23_A_REMOTE_RECEIPT.md`, and the offline comparison pins are in `reproduce8/references/PHASE_23_A_GIT_PINS.tsv`.

For reproducibility, the Git blob ID is SHA-1 of the ASCII header `blob <byte length>` followed by a NUL byte and the exact file bytes. A Git tree serializes each entry as mode, space, name, NUL, and the raw 20-byte object ID, ordered by bytewise name with a trailing slash for directory comparison. Recursing over directories yields the tree payload, hashed with header `tree <byte length>` and a NUL byte. Executable mode is included; unexpected file types are rejected. `check_phase23a.py` reconstructs all three subtrees and four individual blobs. These results establish full selected-subtree correspondence to recorded remote pins under Git's content-addressing assumptions, not signed identity, full repository reconstruction, mathematical validity or external dependency installation. SHA-256 integrity is maintained separately. The root README's licensing terms were reviewed; MIT/CC0 dual licensing does not override distinct third-party licenses. No remote writes or publication occurred.

### 5.3 Exact source inventory and preliminary mathematical model

Note 000094, attributed to Claude, has 135 regular files (105 Lean and 19 TeX). Its project configuration registers 20 principal theorem declarations and 60 supporting checks, indexed in `reproduce8/evidence/PHASE_23_A_DECLARATIONS.tsv`. The declared dependency is `shared`; the shared project configuration registers this note. Lean 4.34.1 and Mathlib commit `d13f23b723b8a846827a245b89c10fc7d3f11612` remain the declared pins. No installed Lean, Lake or Elan executable was found on the assistant PATH; no independent proof replay has occurred. Phase 23-C will require the actual replay environment and review of the upstream verifier. No external PDF content or upstream executable was independently analyzed or run in this phase; the preserved PDF bytes are included in the tree match.

The source specifies an ideal random permutation, accessible forward and backward, and a sponge built from that same sampled primitive. The ideal experiment instead offers a random oracle and a stateful simulator. In the note's unpadded TeX theorem, for r≥8, c≥1, q≥1 and its finite nonempty prefix-closed path set, the claimed bounds are

$$|\sqrt{p_{\rm real}}-\sqrt{p_{\rm ideal}}|\le 12\theta(c,q),\qquad |p_{\rm real}-p_{\rm ideal}|\le 15\theta(c,q),\qquad \theta(c,q)=q\sqrt{(q+4)/2^c}.$$

These are source statements, not new proofs. In Lean's `Simulates`, one simulator serves every cost and distinguisher, with each call allowed at most the specified number of hash queries (three for the sponge theorem) and its request cost bounded by t+1 at zero-based call t. Distinguisher cost is the largest total along measurement branches, with direct calls priced at one and construction queries priced by the most costly request in their admitted finite set. It counts primitive evaluations, not simply digest calls, gates or time. The padded theorem quantifies over an arbitrary IV, sponge-compliant padding and finite or unlimited output lengths. Padding compliance includes nonempty paths and excludes distinct messages whose padded paths differ only by appended zero blocks. The Lean statements lack some explicit positive-capacity/nonempty-set hypotheses present in the TeX unpadded theorem and include q=0 through the natural cost quantifier. Phase B must reconcile these literal differences, not assume an error or extension without review.

`reproduce8/evidence/PHASE_23_A_SOURCE_SCOPE.md` records the first-pass model, declarations, proof organization and applicability boundaries. `reproduce8/evidence/PHASE_23_A_LITERATURE.md` records nine targeted literature entries, distinguishing abstract-level external checks from upstream claims about earlier proof limitations. No independent assessment of those proof gaps or worldwide novelty is claimed. In particular, prior Alagic et al. work reports a full quantum indifferentiability bound; 000094 claims a sharper capacity-dependent bound, not the first exploration of the problem. Version-specific comparison is needed before asserting an improvement over any particular external theorem.

### 5.4 Scientific boundary and next phase

Krakken's nominal r=1280, c=768, d=256 meets the stated rate and positive-capacity conditions, but these values do not instantiate the ideal-random-permutation assumption. Padding, squeezing and output mapping remain to be checked in Phase E. Research 22's stochastic absorption operator for a fixed permutation is a different model and cannot establish this theorem. No concrete quantum security level or new generic collision bound is asserted for Krakken. No R23-numbered mathematical result is recorded in Phase A.

**Phase 23-A is complete within its provenance and orientation scope.** Phase 23-B is next: inspect the exact mathematical definitions, quantifiers, query costs, padding and output-lifting statements, and record any paper/formalization distinctions without pretending the Lean kernel has run. The owner-side Phase A replay remains pending at delivery.

## 6. Phase 23-B — mathematical model and statement correspondence (2026-12-26)

### 6.1 Reproducibility and scope

The owner reported independent PASS output for the Phase A baseline and provenance checkers, summarized in `reproduce8/evidence/PHASE_23_B_OWNER_PHASE_A_RECEIPT.md`. The assistant verified the Phase A archive SHA-256 `18e9fd0c7fcf7d40a509dee0bc1e9c34362b474e67d40e3006b15ec0ff115f79`, all 1780 prior scientific manifest entries and both prior checkers before appending. Logs `PHASE_23_B_PHASE_A_BASELINE_REPLAY.txt` and `PHASE_23_B_PHASE_A_REPLAY.txt` record these runs. The previous snapshot is retained as `reproduce8/references/PHASE_23_A_SNAPSHOT.sha256` (SHA-256 `4cf42749b3e1997498bb303b77b8eb9f7511bfadc3029d08838fa35d72fff195`). Ledger and evidence README are exact 12212-byte and 2540-byte prefixes respectively; all other 1778 scientific entries are unchanged. The private parent archive and production sources are unchanged.

This phase reviews the pinned TeX and Lean definitions, not the PDF or the full quantum proof. A detailed 12-topic paper/formalization crosswalk, source locators and boundary cases are in `reproduce8/evidence/PHASE_23_B_MODEL_CROSSWALK.md`. All theorem statements attributed to Claude's note 000094 remain upstream claims until independent replay; no new concrete Krakken security claim, formal verification or global mixing claim follows. The elementary arguments below reproduce definitions and consequences, not novel quantum theorems.

### 6.2 State, path, output and real distribution

Let X = F₂^r × F₂^c, b=r+c, with a fixed IV s_empty in X. For a block m in F₂^r and path p, define

$$s_{p\Vert m}^{\varphi}=\varphi(s_p^{\varphi}\oplus(m,0^c)),\qquad f^{\varphi}(p)=\operatorname{rate}(s_p^{\varphi}).$$

The path model uses all nonempty prefixes of each path in its finite tree. For padding P(M), the j-th rate output (one-based j) is f^φ(P(M) || 0^(j-1)), with 0 denoting a full zero block, not a single bit. The first d bits are exposed for finite d, and all rate blocks for infinite d. `Definitions/Constructions.lean` implements this with `addBlock`, `absorb` (left fold), and `sponge` (output bit i uses i/r zero blocks and coordinate i mod r). The real world draws one uniformly random permutation φ from Sym(X) and uses that same φ for both interfaces during a run. In the shared Quantum namespace, the Boolean direction is false for φ and true for its inverse. The similarly named shared Cryptography definition reverses this convention; source correspondence must use the actual imported namespace.

The ideal world samples independent unbiased bits H(M,i) and supplies them through the hash interface. A stateful simulator answers the primitive interface using its own queries to H, not by watching the distinguisher's hash queries. This distribution differs fundamentally from a single fixed publicly specified permutation. It also differs from Research 22's randomness over input blocks. Even a proof of mixing for the latter would not substitute for the ideal permutation distribution. `Hashing/Transfer.lean: Simulates.map` explicitly requires preservation of the uniform law, answers, exposed hash bits and costs when changing primitive representation.

### 6.3 Quantum query accounting and quantifiers

For each finite allowed request set T, a hash query is an XOR into a response register of maximum requested width, controlled by the request label (M,n). The resulting operator is unitary because for each label the addition is its own inverse. For finite d, the Lean formal response includes zeros at indices i >= d or i >= n; for n=0 all answer bits are zero. No inference about efficiency of evaluating a concrete primitive is implicit in this oracle abstraction.

Write L(M)=|P(M)|. A legal positive request for n output bits costs

$$e(M,n)=L(M)+\lfloor(n-1)/r\rfloor=L(M)+\lceil n/r\rceil-1.$$

The largest index i=n-1 lies in squeeze block floor((n-1)/r), which establishes the equality with the path length. Lean uses saturated natural subtraction, so its e(M,0)=L(M). Even for n>d, the declared cost is based on n, although the exposed bits stop at d. A hash type has cost max_{(M,n)∈T} e(M,n), with empty maximum zero. Direct primitive calls cost 1. A construction query in the finite path theorem can return any specified function of the labels along a path, costed by the longest path it admits. The total bound q is the maximum over measurement branches of summed query costs. It is neither the number of digest requests, average path length, gate count, running time nor an optimal lower bound on primitive calls. In particular a superposed short/long request is charged its longer admitted cost. No concrete scalar padding correspondence has been assumed.

For fixed admissible r,c,IV,P,d, the padded formal proposition has order

$$\exists S:\ [\forall t\ge0,\ \operatorname{queries}_S(t)\le3,\ \operatorname{cost}(\operatorname{requests}_S(t))\le t+1]\ \wedge\ [\forall q\in\mathbb N,\ \forall D,\ \operatorname{cost}(D)\le q\Rightarrow \operatorname{WithinBounds}(c,q,p_R,p_I)].$$

One S must work for every budget and distinguisher, not an S selected in response to them. The ideal hash oracle itself is not a simulator. Unused query slots are allowed. The finite path proposition has three such slots but does not state the padded request-cost restriction. The two probabilities are expectations of squared norms of terminal accepting branches, averaged outside the algorithm over φ or H. The recursive formal algorithm uses complete measurements without renormalizing each branch. Isometric simulator calls and unitary oracle calls preserve total norm. `Sanity.lean` contains statements for these normalization properties and for finite dependence of the infinite-oracle expectation. The source provides proof terms, whose independent kernel replay is still pending.

### 6.4 Padding and output lifting — elementary reconstruction of upstream reasoning

The `SpongeCompliant` property requires P(M) nonempty for all M, and P(M)=P(M')||0^j only if M=M', for every nonnegative integer j. Injectivity and a nonzero final block suffice, but the latter is not individually necessary. For unlimited output the essential condition (given nonempty paths) is exactly injectivity of the index map I(M,j)=P(M)||0^j on messages and j>=0. To see this, suppose I(M,j)=I(M',j') and j<=j'. Cancel the final j zero blocks to give P(M)=P(M')||0^(j'-j). Compliance gives M=M'; equality of lengths then gives j=j'. Conversely, any cross-message zero-extension equality gives equality of two indexed paths. This reconstructs the source `SpongeCompliant.injective` and the proof of the padded theorem, not a new result. For finite output only indices j with jr<d matter; the same compliance suffices but the converse for unrestricted zero-extension need not follow from injectivity on a finite output range.

For the two abstract padding rules 10* and 10*1, append the delimiter(s) and the required zeros to reach a multiple of r>0. Their last blocks are nonzero. Removing complete trailing continuation zero blocks yields the padded message and the squeeze index; for 10* the last one is the delimiter, and for 10*1 the last bit is one and the preceding last one is the initial delimiter. Removing these delimiters and intervening fill recovers the message. This proves injectivity for the abstract rules. It does not establish that Krakken implements either rule. The exact scalar comparison belongs to Phase E.

For finite d, an exposed block at zero-based index j has k(M,j)=min(r,d-jr) bits; for infinite d it has r bits. Since I is injective, fill each exposed label with H(M,j) in those k coordinates and independent uniform bits in the remaining coordinates, and fill every unexposed path label with independent uniform bits. On any finite collection of paths, every full labeling has probability 2^(-r times number of paths), because each output bit is an independent unbiased coordinate. Thus the ideal label marginal is a uniform path function. This is the elementary distributional part of the source's encoding lemma, not a construction of or validation of its quantum simulator. The finite-path and unbounded simulator transfer, coherence, memory and query-resource statements require the upstream proof. Static navigation: `Hashing/SpongeScheme.lean`, `Hashing/Transfer.lean: Scheme.simulates`, `Hashing/Sponge.lean: sponge_is_indifferentiable`.

### 6.5 Boundary cases and both numerical constants

The paper's main theorem assumes r>=8,c>=1,q>=1 and a nonempty finite prefix-closed path set, whereas the padded Lean proposition quantifies c,q over all naturals and its finite path counterpart also permits an empty set. These are literal differences, not contradictions established here. For q=0 in the padded model, direct calls are excluded and nonempty request types cost at least one; a zero-dimensional empty request register has no nonzero branch state. Thus nonzero branches are oracle independent and their acceptance probabilities agree. At c=0 and q>=1 both stated numerical bounds exceed 1 and are vacuous for valid probabilities; an identity simulator using no queries and empty request types meets the separate resource conditions. An empty path set has no inhabited path query domain. These boundary observations do not independently prove the full formal theorem. For small positive rate the separate `EveryRate` statement spends seven capacity bits; the nominal Krakken rate is already above eight, so that adjustment is unnecessary in the ideal profile.

Set θ=q sqrt((q+4)/2^c). The upstream simultaneous bounds are |sqrt(p_R)-sqrt(p_I)|<=12θ and |p_R-p_I|<=15θ. The first alone implies |p_R-p_I|<=24θ by factoring the difference and using sqrt(p_R)+sqrt(p_I)<=2. It does not logically imply 15θ in general: for abstract nonnegative θ=1/96, sqrt(p_R)=1, sqrt(p_I)=7/8, the first is tight while p_R-p_I=15/64 exceeds 15θ=5/32. This is a numerical implication counterexample for a free θ, not an example of a sponge experiment or a claim at any specified c,q. The sharper 15 must be established by the actual source proof. Also sqrt(p_R)<=sqrt(p_I)+12θ, so (a+b)^2<=2a^2+2b^2 gives

$$p_R\le 2p_I+288 q^2(q+4)/2^c.$$

This is the elementary search-game inequality recorded in upstream `SearchGames`, under valid probability premises. It does not by itself establish any concrete search bound for Krakken. Composition is single-stage; gates, memory and queries are distinct resources. The Lean README expressly limits its circuit formalization and describes differences in the game dependence and per-request cost. We do not extrapolate to multi-stage systems or concrete implementation security.

### 6.6 Finite exact validation and disposition

`reproduce8/checks/check_phase23b.py` checks exact historical prefix and manifest preservation, then independently enumerates small abstract padding and path-label instances, prefix accounting (including zero requests and output truncation), a 64-assignment uniform-label completion, and exact rational probability arithmetic. The tests are not execution of upstream Lean or Python and not tests of Krakken. The finite tests support the examples only; the elementary arguments above provide the general identities. See `reproduce8/logs/PHASE_23_B_CHECKS.txt` for actual counts. No R23-numbered novel theorem is asserted in this phase; these are attributed model reconstructions and one elementary numerical implication observation. Phase 23-C is next: static proof/dependency audit and independent Lean replay in a separate reviewed environment; record actual toolchain, Mathlib, axiom inventory and replay output, without treating registration or proof text as kernel acceptance. Phase B is complete within its model and statement correspondence scope. Owner-side Phase B reproduction pending at delivery.

## 7. Phase 23-C — upstream Lean verification and proof-scope audit (2026-12-26)

### 7.1 Independent replay receipt

The owner reported Phase B checks PASS before executing the original upstream verifier on his own machine in a separate Lean workspace. The owner supplied the complete raw transcript and external checksum. Both are retained unchanged at `reproduce8/logs/LEAN_REPLAY_000094.log` and `LEAN_REPLAY_000094.log.sha256`. The log's 17366 bytes hash to `44c3f212fcfbea43502c88b384a4d3e22e21f6b77696c7ecbe2a85760ec1fa99`, exactly matching the supplied checksum. It records start 2026-12-26 08:16:36 -05:00, Lean 4.34.1, Python 3.12.3, pinned Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, empty reported Git status, and the SHA-256 fingerprints of check.py and build.py (both match preserved source bytes). The original verifier target was `sponge-quantum-indifferentiable`. The assistant verified the transcript, source correspondence and dependency structure; it did not execute Lean. Runtime identity and external dependency caches are not independently authenticated. No end timestamp appears in the raw log.

| Observed replay component | Count/result |
|---|---:|
| Full local module build | 212/212 |
| Project / shared modules | 105 / 107 |
| Separate statement dependency build | 12/12 |
| Trusted project / shared library statement files | 5 / 7 |
| Statement-source line counts | 652 / 841 |
| Principal PASS entries | 20/20 |
| PROOF-ONLY supporting entries | 60/60 |
| Printed principal declaration-count sum | 4173 |
| Printed supporting declaration-count sum | 91 |
| Printed total declaration-count sum | 4264 |
| Negative controls rejected | 3/3 |
| Final group | main b9fd09559cb938f6 passed |
| Final result | DONE bad=0; exit 0 |

The axiom inventory reported by the verifier is exactly `propext Classical.choice Quot.sound`. The main `QuantumSponge.sponge_is_indifferentiable : QuantumSponge.SpongeIsIndifferentiable` entry reports 1734 declarations. These counts are not distinct theorem counts, and omit the additional uncounted remaining-project replay. The 29 supporting entries with zero new declarations and 32 supporting annotations about type dependencies outside the trusted modules are consistent with the upstream verifier's semantics, not failures. The independently compiled statement environment and principal proposition correspondence are distinct from PROOF-ONLY supporting checks. All registered names and both exact local module sets and dependency ordering are verified by our checker.

### 7.2 Static proof route and trust boundary

The selected proof and verifier source audit is in `reproduce8/evidence/PHASE_23_C_PROOF_AUDIT.md`. The upstream verifier independently compiles statement sources and uses `tools/Replay.lean` to gather and resubmit dependencies to the Lean kernel, checks principal named proposition types and axiom usage, and performs coverage checks and three negative controls. The loaded external Lean/Mathlib environment remains a trust dependency; our checker verifies recorded pins and the transcript rather than rebuilding it. The group key is a recorded value, not independently recalculated from runtime inputs. The original log's successful replay is owner-side evidence, not an authenticated execution attestation.

The main source proof follows `Hashing/Sponge.lean: sponge_is_indifferentiable` through `spongeSimulator_simulates`, `Scheme.sponge_simulates`, the permutation embedding, `Scheme.simulates` in `Hashing/Transfer.lean`, and `Setting.withinBounds` in `Unpadded.lean`. The latter unfolds `WithinBounds` and invokes the bridge's bounds with matching hypotheses. Both bounds from §6 are therefore part of the successfully replayed formal statement. The 15 constant is not inferred solely from the 12 constant. This is a selected static proof-route audit, not a new proof or a complete line-by-line audit of all upstream mathematics. The formal theorem is about the uniformly random primitive and a compliant construction, with the exact game, quantifier and cost definitions in §6. The source README's limits on circuit uniformity, auxiliary qubits and gate approximation remain. The fixed public Krakken permutation is outside the conclusion. Neither quantum security of Krakken itself nor a numerical security-bit guarantee has been established.

### 7.3 Closure and reproducibility

The Phase B scientific manifest is preserved as `reproduce8/references/PHASE_23_B_SNAPSHOT.sha256`, SHA-256 `5a05b2ded1981720cc566b1679cb0138ba110c27412ff50bc6f8ee144f0e8cb1`. The previous ledger and README are exact 24105- and 3351-byte prefixes; the other 1785 Phase B scientific files are unchanged. `reproduce8/checks/check_phase23c.py` validates the archived original transcript/checksum, reported environment pins, both verifier hashes, both local module closures and topological ordering, statement inventory, exact declaration lists and replay/exit markers. This checker is not a Lean kernel replay; it executes no upstream scripts. Regression logs and the new snapshot cover the cumulative scientific workspace. Phase C closes the upstream formal verification receipt and selected proof-scope audit. No new R23-numbered finding; Research 22 remains closed within its original scope and Research 21 remains active separately. Phase D is next, quantitative ideal-model analysis, subject to owner authorization. The bundled PDF was not independently reviewed in this phase. The prior pending status is superseded; Phase C owner-side offline checker replay is pending at delivery.

## 8. Phase 23-D — exact quantitative ideal-model analysis (2026-12-26)

### 8.1 Scope and reproducibility

The owner independently reported all Phase C offline checks PASS; see `reproduce8/evidence/PHASE_23_D_OWNER_PHASE_C_RECEIPT.md`. The assistant verified the Phase C archive against its external SHA-256, extracted it into a separate staging directory with the Python tar data filter, checked all 1794 scientific entries and private-reference/RESTORE checksums, then reran the four existing checkers. The actual prior regression output is preserved in `reproduce8/logs/PHASE_23_D_PRIOR_REGRESSION.txt`. The Phase C manifest is retained as `reproduce8/references/PHASE_23_C_SNAPSHOT.sha256`, SHA-256 `069b8d7d1b14b5b8b2f1d0ca4a76a5342ab4a0ad43249b9bb693a99a7b9007d1`. Ledger and README preserve the 29676- and 4145-byte historical prefixes, respectively. All other 1792 scientific entries remain unchanged. No production sources were executed or altered for Phase D.

This phase evaluates the two inequalities in the upstream note 000094 formally replayed by the owner in Phase C. In particular the source `Definitions/Model.lean` defines theta and WithinBounds and `Statements.lean` gives the ideal-permutation construction statement and SearchGames. We do not infer uniform randomness from a fixed public permutation, transfer the inequalities to concrete Krakken, estimate concrete security bits, or claim a new quantum theorem. Query cost q has the meaning in §6.3, not digest calls or computational work. Use the nominal capacity 768 for arithmetic illustration; actual padding/output correspondence is deferred to Phase E. No new numbered result is assigned: these elementary derivations are consequences of the upstream result, not claims of worldwide novelty.

### 8.2 Exact dyadic certificates without floating point

Write theta(c,q)=q sqrt((q+4)/2^c), A=12 theta and E=15 theta. Both are nonnegative; in the specified formal model the square-root probability difference is at most A and the absolute acceptance-probability difference at most E. Each difference is also at most 1 since both probabilities lie in [0,1]. Thus the reported upper bounds may be capped by 1. This cap is a trivial normalization bound, not another cryptographic theorem.

Let k be either 12 or 15 and N_k(q)=k^2 q^2(q+4). Then (k theta)^2=N_k(q)/2^c, an exact nonnegative rational. For q>0 and integer s, the following are equivalent by monotonicity of the square on nonnegative reals:

$$k\theta\le 2^{-s}\quad\Longleftrightarrow\quad N_k(q)\le 2^{c-2s}.$$

When the right exponent is negative, the inequality cannot hold for positive integer N_k. Writing L=ceil(log2 N_k(q)), the latter condition is exactly c-2s>=L. Therefore the greatest integer s for the **uncapped** bound is

$$s_k(c,q)=\left\lfloor\frac{c-\lceil\log_2 N_k(q)\rceil}{2}\right\rfloor.$$

This integer can be computed with no numerical logarithms or square roots: for positive integer n, ceil(log2 n) equals the binary bit length of n-1 (with bit_length(0)=0). Its correctness follows immediately from the characterization of bit length by consecutive powers of two. Neighboring exact inequalities establish the optimality of this integer exponent for the given expression, not the tightness of the actual probability difference. At q=0, N=0 and theta=0; all finite exponents satisfy the inequality and there is no greatest finite exponent. Negative reported s means the uncapped expression exceeds one, not an invalid probability.

The square of the bound grows strictly with q>=0 because q²(q+4) is strictly increasing there. Increasing c by 2 divides the uncapped bound by exactly 2 at fixed q. For q>0, doubling the cost budget multiplies the bound by 2 sqrt((2q+4)/(q+4)), which tends to 2 sqrt(2); dropping the +4 without a proved inequality is not justified. A coarse upper envelope for q>=1 follows from q+4<=5q, while q+4>q gives a strict lower bound on the expression itself (not on distinguishing advantage). The checker uses the exact +4 formula throughout.

### 8.3 Illustrative c=768 values

The following entries are exact integer dyadic exponents for the stated uncapped bounds, not claims of security bits. If a row has exponent s>=0, the respective mathematical difference is at most 2^(-s) under the upstream hypotheses.

| log2 q | Probability exponent (15) | Square-root exponent (12) |
|---:|---:|---:|
| 0 | 378 | 379 |
| 16 | 356 | 356 |
| 32 | 332 | 332 |
| 64 | 284 | 284 |
| 85 | 252 | 252 |
| 128 | 188 | 188 |
| 192 | 92 | 92 |
| 224 | 44 | 44 |
| 240 | 20 | 20 |
| 252 | 2 | 2 |
| 253 | 0 | 0 |
| 254 | -1 | -1 |
| 255 | -3 | -3 |
| 256 | -4 | -4 |

For example at q=2^64, N_15=225*2^128*(2^64+4), strictly between 2^199 and 2^200. Thus L=200, s=284, and the probability expression is strictly below 2^-284 (and greater than 2^-285). The rate and nominal digest size do not appear in this arithmetic, but construction and query-cost assumptions still matter. In particular this does not change the output-domain constraints of a 256-bit ideal hash. The disappearance of a useful bound at large costs is not a claim of achievable advantage. The complete 257-row power-budget certificate is `reproduce8/evidence/PHASE_23_D_POWER_BOUNDS.tsv`; it also identifies strict nonvacuity of E (E<1) separately from integer exponent zero, which can be a coarse bound.

### 8.4 Inverse arithmetic and probability envelopes

For a specified positive abstract budget and integer nonnegative target exponent s, the least nonnegative capacity meeting the expression k theta<=2^-s is 2s+ceil(log2 N_k(q)). This is algebraic inversion of the exact integer condition above; it is not a capacity recommendation or an assessment of actual resources. The 28 illustrative parameter pairs in `reproduce8/evidence/PHASE_23_D_CAPACITY_BOUNDS.tsv` include both constants and check that reducing the computed capacity by one violates the requested inequality. They use the uncapped expression, not a guarantee of exact attainment by an experiment. No new implementation parameter is selected.

For probabilities p,p' in [0,1], let a=sqrt(p), b=sqrt(p'), delta=|a-b|. Since max(a,b)<=1, a+b=2 max(a,b)-delta<=2-delta, giving the elementary envelope |p-p'|<=2 delta-delta². On delta in [0,1], that polynomial is monotone (difference for delta2>=delta1 is (delta2-delta1)(2-delta1-delta2)>=0). Thus, with t=min(1,A), both upstream estimates together imply |p-p'|<=min(1,E,2t-t²). This is a probability normalization consequence, not a new quantum theorem or a substitute for the upstream sharper direct inequality. Likewise a<=b+A yields p<=(sqrt(p')+A)^2, capped at 1; using (b+A)^2<=2b²+2A² recovers the upstream SearchGames expression p<=2p'+288q²(q+4)/2^c. None of these estimates establishes p' for an unspecified game. We do not assign a concrete search success or cost model to Krakken.

### 8.5 Evidence and closure

`check_phase23d.py` verifies historical prefixes and other Phase C entries, the exact pinned theta and constants, a finite rational grid (including q=0), the 257 power-budget rows and 28 inverse-capacity rows, plus elementary probability-envelope arithmetic. The latter uses rational a and b in [0,1] and is not a quantum simulation. Tables are reproducible from the checker functions; stored table bytes are checked against recomputed rows and the individual dyadic bounds against exact fractions or integers. The proofs in §§8.2–8.4 justify the general algebra, not the finite examples alone. See `reproduce8/evidence/PHASE_23_D_QUANTITATIVE_SCOPE.md` and the recorded checker log for details and exact test counts.

Phase D closes the planned quantitative ideal-model analysis within this arithmetic scope. The earlier independent Lean replay remains the proof evidence for the upstream theorem; no new Lean run, full literature audit or independent PDF review took place here. Scalar correspondence, the fixed-permutation assumption gap and any additional independent construction research remain distinct open tasks. No remote changes or private publication. Phase E is next upon owner authorization; owner-side Phase D checker replay is pending at delivery.

## 9. Phase 23-E — scalar construction correspondence (2026-12-26)

The owner reported successful independent offline checks through Phase D. The Phase D scientific snapshot is retained in `reproduce8/references/PHASE_23_D_SNAPSHOT.sha256` (SHA-256 b7d3903fa1cfd1af8180714e9d97c3f86308c35294aaddc28f3b39ad903de21f). All 1800 other scientific entries are unchanged, and the 37840-byte ledger and 4804-byte README remain exact prefixes. See the owner receipt and prior regression log. This phase examines only the pinned normal scalar hash wrapper; no optimized path, keyed construction, disk encryption or archive encryption is evaluated.

### 9.1 Encoding and structural correspondence

Define E on a byte string by listing each byte's eight bits from least significant to most significant, preserving byte order. On the state this is a bijection from 256 bytes to Word 2048. On the little-endian host used here, the scalar union's word j represents bytes 8j through 8j+7 with byte 8j least significant. Define F as the scalar permutation under this coordinate encoding. The source at `krakken.c:316–362` initializes all 256 bytes to zero, XORs complete 160-byte blocks into bytes 0..159, and invokes the eight-round scalar permutation. This is `addBlock` and `absorb` in `QuantumSponge/Definitions/Constructions.lean:13–26`, with r=1280, c=768, b=2048 and iv=0. The other 96 bytes are unaffected by the XOR injection itself. The primitive's internal effects on both regions are not constrained by this observation. Round constants are deterministic from fixed source inputs; no uniform permutation is sampled. A big-endian build is not checked here; native union interpretation and constant generation may differ. The byte-coordinate construction can be defined for any deterministic primitive, irrespective of whether it is bijective. The historical bijectivity arguments are not replayed here.

### 9.2 Padding identity and compliance

Let M be a byte message of length l, t=l mod 160. For t<159 the final block is the remainder followed by byte 06, then 158−t zero bytes, then byte 80. For t=159 it is the 159 remaining bytes followed by byte 86. Complete blocks are absorbed before this final block, including when t=0. Thus the number of padded blocks is L=floor(l/160)+1. In the E encoding the source is exactly pad101_1280(E(M) ++ [0,1]) (no initial fixed blocks). Indeed the suffix [0,1] and first delimiter 1 produce the low three bits of 06; the terminal delimiter is the high bit 80 of the final byte. In the t=159 boundary case these are in the same byte, producing 86. Byte alignment guarantees space for the three low bits and terminal delimiter within the one final block. All blocks before the last are unchanged. This is the same suffix pattern as upstream SHA3 mode but with Krakken's own state width and primitive; it is not SHA-3 conformance.

The bit-domain extension P(m)=pad101_1280(m ++ [0,1]) is nonempty for every finite bit string. Its last bit is 1, hence its last block is nonzero. If P(m)=P(m') || 0^j (zero rate blocks), j>0 is impossible from the final bit, so j=0. The final 1 is removed, then trailing zeros up to the preceding 1 (the first delimiter); remove that delimiter and the fixed suffix [0,1] to uniquely recover m. Thus equal padded paths imply equal messages, and P is sponge-compliant in the exact sense of `SpongeCompliant` (Constructions.lean:57–59). The extension is mathematically defined on arbitrary bits; the actual C wrapper accepts bytes only. Restricting the ideal-model experiment to byte-aligned messages does not require claiming a bit-level API exists. This is an elementary construction-level proof, also consistent with upstream `spongeCompliant_pad101`. It is not a new quantum proof or a claim of novel padding.

### 9.3 Output semantics and evaluation count

For n>0 output bytes, after absorption the wrapper copies the first min(n,160) state bytes, invoking F once more only if more output is required. Induction gives the same positive-length byte-aligned prefix as `sponge.hash` in the upstream definition: the additional permutation calls correspond to absorbing zero blocks. The number of scalar permutation calls, excluding deterministic round-constant initialization, is exactly floor(l/160)+1+floor((n−1)/160). In the formal bit query cost, request 8n bits, giving (8n−1)/1280 with natural division, equal to floor((n−1)/160). For n=0 the actual API returns before initializing state and performs zero calls (valid pointers/lengths assumed); the raw formal `evaluations` function uses natural subtraction and gives L, not zero. A zero-width query can be omitted when matching the positive-output construction; do not assert exact cost equality at zero. Actual inputs and output sizes are bounded by C size_t, addressable valid buffers and execution resources. The mathematical stream extension is not a claim about unbounded executable requests. The 32-byte digest is a prefix of the same stream as other output lengths, not independent hash functions. A fixed 256-bit formal output mode describes only that restricted interface; the variable-output idealization uses the same stream, not independent random oracles indexed by output length. Out-of-range zero fill in the formal finite-output model is not a C API feature.

### 9.4 Conditional transfer boundary

Replacing F by a uniformly sampled permutation on Word 2048 in the mathematical construction, with both directions accessible in the real experiment, gives an instance of the upstream SpongeIsIndifferentiable proposition for the compliant extension above, r=1280>=8, c=768, iv=0 and output length d=256 or an unbounded stream as appropriate. A byte-restricted experiment uses the corresponding restricted queries and their cost. This justifies the nominal arithmetic in Phase D as an idealized construction illustration. The actual source uses a fixed deterministic public primitive, not that sampled distribution. No estimate of its concrete quantum distinguishing advantage, collision resistance, or security bits follows. The theorem does not describe this C implementation's side-channel properties or a quantum circuit implementation of it.

### 9.5 Independent conformance checks

`reproduce8/checks/check_phase23e.py` verifies the exact previous snapshot and prefixes; compares two independently expressed padding encoders and decodes the resulting padding on public deterministic messages; builds the unchanged scalar source in a temporary directory; compares its public hash API to a separate Python absorption/squeezing wrapper using the same compiled scalar permutation; verifies prefix consistency, modeled call counts and zero-length sentinel behavior; and compares the output fingerprints to the recorded TSV. The call counts are from the independent wrapper and source-level argument, not instrumented counts of the C hash API. The test checks wrapper correspondence, not the permutation independently. No secret inputs, optimized paths, Lean replay or new formal quantum proof. See the scope file and raw checker log for counts and environment. These tests are finite examples, not exhaustive verification of C behavior or of the mathematical theorem. No production source changes, remote writes or new numbered findings. Phase F next, subject to owner authorization; Phase E owner checker reproduction pending at delivery.

## 10. Phase 23-F — complement-closed probability envelopes (2026-12-26)

### 10.1 Scope, owner reproduction and source closure

The owner independently reported all six Phase E offline checkers PASS. The conversation receipt is `reproduce8/evidence/PHASE_23_F_OWNER_PHASE_E_RECEIPT.md`, not an authenticated raw terminal log. The assistant verified the Phase E external archive digest `3454f43608015b202bc57913750d485ab009991a21e78597c821a63a01cb174d`, safely extracted into a new staging directory, verified all 1810 scientific entries, the private handoff and references, and reran all six prior checkers. Actual regression output is `reproduce8/logs/PHASE_23_F_PRIOR_REGRESSION.txt`. The Phase E manifest is retained in `reproduce8/references/PHASE_23_E_SNAPSHOT.sha256` with digest `5fc83f177df9e5b53ef3e427db253df5746dc0d5386381410da8759339e3c32d`. The exact historical ledger/README prefixes are 45235 and 5522 bytes, respectively; other 1808 entries unchanged. The new work is independent elementary mathematical derivation, not a new quantum theorem or a concrete security assessment. Three new local result identifiers R23-001–003 are assigned to facilitate later historical cross-reference; assignment does not imply worldwide novelty. Earlier phases contain upstream reconstructions and arithmetic without assigned numbers.

Write A=12 theta(c,q), E=15 theta(c,q), with theta defined in §8. Consider a Boolean experiment of cost <=q in the upstream ideal model, with probabilities p (real) and u (ideal). All hypotheses of the upstream `SpongeIsIndifferentiable` statement remain necessary. In particular this is not an assertion about the fixed Krakken permutation. The following argument uses the exact quantifier order in `Definitions/Model.lean` (`Simulates`, `Indifferentiable`): one simulator for every eligible distinguisher at every cost. Replace the Boolean label at every output leaf of the given experiment by its negation. The four constructors (`output`, `measure`, `call`, `hash`) and recursive cost definition establish by structural induction that the cost is unchanged. The recursion `probFrom` shows, also by induction, that the probability of output true in the relabeled tree is precisely the probability of output false in the original tree, with all quantum operations and branch states identical. `Sanity.lean` `real_total` and `ideal_total` give true+false=1 for each oracle realization; `pIdeal_eq_mean` provides finite dependence and integrability. Their corresponding checks were recorded in Phase C. Averaging therefore gives 1-p and 1-u for the complemented experiment. The same simulator is eligible for both experiments. Consequently both of the following square-root inequalities and the direct probability bound hold simultaneously:

$$|\sqrt p-\sqrt u|\le A,\qquad |\sqrt{1-p}-\sqrt{1-u}|\le A,\qquad |p-u|\le E.$$

The direct probability inequality for the complement is identical. This argument is an elementary consequence of the existing theorem and formal model; it has not been newly formalized in Lean. The source correspondence is detailed in `reproduce8/evidence/PHASE_23_F_PROBABILITY_SCOPE.md`.

### 10.2 R23-001 — exact conditional probability interval (elementary corollary)

Let p,u∈[0,1] and A,E≥0. Under the three displayed inequalities, the exact feasible interval for p at fixed u is [L,U], where

$$L=\max\{0,u-E,(\max(0,\sqrt u-A))^2,1-(\sqrt{1-u}+A)^2\},$$

$$U=\min\{1,u+E,(\sqrt u+A)^2,1-(\max(0,\sqrt{1-u}-A))^2\}.$$

Proof: the direct bound gives u-E≤p≤u+E. The first square-root bound is equivalent to max(0,sqrt(u)-A)≤sqrt(p)≤sqrt(u)+A; squaring preserves order since all quantities are nonnegative. The same reasoning for 1-p and reversing the order upon subtraction from 1 gives the last terms in the displayed endpoints. Intersect these intervals with [0,1]. Every step is reversible; hence the conditions are necessary and sufficient. The intersection is nonempty because p=u is feasible. Both endpoints themselves satisfy the inequalities. This is exact in the abstract probability system, not a claim that a particular quantum experiment attains the endpoints. It retains the given ideal probability u rather than eliminating it or treating it as an unspecified success estimate.

### 10.3 R23-002 — sharp complement-closed absolute-difference envelope (elementary corollary)

For t=min(1,A), the greatest possible |p-u| over normalized probability pairs satisfying the three inequalities is

$$D(A,E)=\min\{1,E,t\sqrt{2-t^2}\}.$$

Proof: exchange p and u if necessary and write p=u+δ, 0≤δ≤1, 0≤u≤1-δ. If δ=0 the root gaps vanish. For δ>0 the two gaps are

$$g(u)=\frac{\delta}{\sqrt{u+\delta}+\sqrt u},\quad g(1-u-\delta).$$

The function g is decreasing on the indicated interval since its denominator is increasing and positive. At least one of u and 1-u-δ is no larger than m=(1-δ)/2. Thus max of the two gaps is at least g(m), and equality is achieved at u=m. At δ=1 this reasoning still holds, with m=0. At the midpoint, the squared gap is exactly

$$g(m)^2=1-\sqrt{1-\delta^2}.$$

For 0≤A≤1, the condition g(m)≤A is equivalent to sqrt(1-δ²)≥1-A²≥0, which after squaring becomes δ²≤2A²-A⁴. For A≥1 every normalized pair meets both square-root bounds, and the same expression with t=1 gives the cap 1. Including the direct difference bound E establishes necessity. Conversely every δ≤D(A,E) is feasible at the symmetric probabilities u=(1-δ)/2 and p=(1+δ)/2. In particular equality is possible in the abstract inequality system, so no uniformly smaller bound follows from these three inequalities and normalization alone. This sharpness is not a lower bound or tightness assertion about the upstream cryptographic experiment.

This refines the one-output envelope of §8.4 by additionally using the complemented experiment. For the upstream constants E=5A/4, it is never weaker than min(1,E). For 0<A<1, t sqrt(2-t²)<E exactly when A²>7/16; including the normalization cap, the improvement is strict for sqrt(7)/4<A<1. For A=0 the bound is zero; for A≥1 it is one. For A≤sqrt(7)/4, the direct E bound is at least as strong as the new root expression; thus no improvement to the small-error asymptotics is claimed. This comparison is solely between mathematical expressions; it is not a resource threshold or estimate of actual cryptographic advantage.

### 10.4 R23-003 — finite classical output corollary (same simulator)

Fix any finite experiment tree of the kind described in §10.1, except that the leaves return labels in a finite nonempty set Ω instead of Booleans. Each leaf probability is its squared norm, averaged over the relevant world randomness; the sums are 1 by the same norm-preservation reasoning underlying the Boolean normalization result (induction over the finite tree, using measurement completeness and isometric calls). Let μ,ν denote the resulting classical output probability vectors in the real and ideal worlds with the single simulator already fixed. For each subset C⊆Ω, label a leaf true exactly when its output is in C. The transformed Boolean tree has the original cost and world operations. Its two acceptance probabilities are μ(C),ν(C), by additivity of the probability recursion. Complement relabeling and R23-002 therefore yield |μ(C)-ν(C)|≤D(A,E) for every C, with the same simulator.

For completeness, with x_i=μ_i-ν_i and sum_i x_i=0, let C+ contain precisely the positive x_i. Then sum_{i∈C+} x_i=(1/2)sum_i |x_i|. Every subset sum lies between the sum of negative x_i and the sum of positive x_i; hence the maximum absolute subset difference is exactly half the L1 distance. We conclude

$$\operatorname{TV}(\mu,\nu)=\tfrac12\sum_{i\in\Omega}|\mu_i-\nu_i|\le D(A,E).$$

This is an output-distribution corollary for finite classical labels of one admissible tree; it is not a new formal proof of composability, a statement about quantum trace distance, a uniform circuit implementation, an interactive transcript of unspecified cost, or an independently sampled simulator for each event. The same-simulator premise is essential for the common ideal distribution ν. The finite-output extension here is a paper-level construction reduced to the upstream Boolean model; it is not a separate registered Lean theorem. Binary distributions already show abstract sharpness of the inequality system, but not achievability in any particular cryptographic model.

### 10.5 Exact checks and closure

The checker `reproduce8/checks/check_phase23f.py` verifies historical byte preservation and pinned source markers. For arbitrary rational x,y≥0 it tests |sqrt(x)-sqrt(y)|≤A without square roots by setting v=x+y-A²: the condition is equivalent to v≤0 or v²≤4xy. It compares exact interval membership against these direct comparisons for rational reference roots parametrized on the unit quarter circle, checks both endpoints, verifies the sharp envelope and midpoint feasibility over finite rational grids, and tests three-label total variation and all-event implications. The evidence scope document and checker log preserve test counts. The analytic proofs above, not finite enumeration alone, justify the general claims. No new upstream script, cryptographic primitive computation (apart from prior regression), Lean proof, literature-wide novelty check or PDF review is performed for this phase. Phase F closes three scoped elementary corollaries. Phase G will consolidate the historical and scientific record, preserve source attribution and state the open concrete-model question. Research 21 remains active separately and Research 22 remains closed within scope; its global absorption gap remains open.


## 11. Phase 23-G — targeted historical reconciliation and scoped scientific closure (2026-12-26)

### 11.1 Reproduction and provenance

The owner reported successful independent execution of all seven baseline through Phase F checkers (conversation receipt `reproduce8/evidence/PHASE_23_G_OWNER_PHASE_F_RECEIPT.md`). The assistant verified the Phase F archive SHA-256 `478b7520a5fbc3fc184461855ead3627003589a941a18c53b0d3088147935aef`, extracted it, checked its 1816-entry scientific snapshot and private checksums, and reran all seven checkers; see `reproduce8/logs/PHASE_23_G_PRIOR_REGRESSION.txt`. The archived Phase F manifest `reproduce8/references/PHASE_23_F_SNAPSHOT.sha256` has SHA-256 `d2b0b2d0486d1d17e9a686d83aa7d8f0675ba9bddad61c875472d271e48a948c`. The 54962-byte ledger and 6142-byte evidence README are exact historical prefixes; the other 1814 scientific entries are unchanged. The original raw Lean log and checksum are preserved. The new closure checker is an integrity, index and cross-reference check, not a new proof or kernel replay.

### 11.2 Historical crosswalk

The complete private Research 22 parent checkpoint was extracted separately and its 63 scientific entries checked. The exact Research 22 ledger and private Research 21 snapshot through §15 were verified and selected sections read. The two scalar files in the parent source archive match the current scalar reference exactly. See `reproduce8/evidence/PHASE_23_G_HISTORICAL_CROSSWALK.md` for hashes, sections, evidence classes and explicit limits. R22 §17.1 gives the layerwise bijectivity argument, consistent with the fixed-permutation construction of §9 here. R22 studies a stochastic full-rate absorption process with independent uniform rate blocks, not a uniformly sampled permutation accessible through quantum queries. Its restricted contraction certificates and unresolved global gap are unchanged. R21 §13.4 and §15 record degree-1443 and other historical certificate results with stated scopes; the cumulative degree saturation conjecture remains open. Neither bijectivity, restricted contraction nor algebraic degree supplies the missing ideal-model hypothesis. The parent crosswalk's Research 18/20 references are secondary here; the original artifacts were not freshly audited. The Research 21 snapshot remains private and the research itself active. No historical mathematical certificate was replayed in this phase. No new literature search was performed; Phase A's preliminary nine-work map remains the literature boundary.

### 11.3 Final result and evidence index

The three locally numbered results are indexed in `reproduce8/evidence/PHASE_23_G_THEOREM_INDEX.md`: R23-001 (§10.2), exact conditional probability interval; R23-002 (§10.3), sharp abstract complement-closed probability envelope; R23-003 (§10.4), finite classical output total variation under the same simulator and admissible event relabelings. They are paper-level elementary proofs with finite exact validation, not new Lean theorems, and no claim of worldwide priority or attainment by a concrete quantum experiment is made. Earlier stages supply provenance, upstream reconstructions, the owner-side formal replay, exact arithmetic and scalar wrapper correspondence rather than additional numbered findings.

The upstream formal theorem `QuantumSponge.SpongeIsIndifferentiable` at the preserved revision quantifies over r,c, IV, compliant padding and output length d in extended naturals, assuming 8<=r, and uses both-way random permutation access. It supplies one simulator for all admissible distinguishers and budgets; both constants 12 and 15 are in the formal result. The owner-side replay records 212 initial modules, 12 statement modules, 20 principal and 60 supporting entries, 4264 sum of printed replay counts (not distinct theorems), standard axioms, 3 negative controls and exit zero. Assistant verification of transcript and source correspondence is not a second kernel replay or authentication of runtime dependencies.

The hypothetical uniformly random permutation replacement of the nominal Krakken sponge (r=1280, c=768, zero IV, compliant suffix and padding, byte-aligned queries, finite 256-bit mode or stream as appropriate) is an instance of that model. Its probability difference bound is 15 q sqrt((q+4)/2^768), with q the declared primitive evaluation cost, not arbitrary message count or physical runtime. The actual C wrapper's positive-length evaluation formula and zero-output exception remain as in §9. Phase E's 880 output comparisons share the scalar primitive; they do not establish independent permutation correctness or security. Phase F's complement-derived bound is sharp only in the abstract inequality system; it does not improve small-error asymptotics for the upstream constants and is not a quantum trace-distance result.

### 11.4 Open questions and closure

All planned phases A–G are closed within their documented scopes. The actual deterministic public Krakken permutation is not a uniform random permutation draw. No concrete quantum indifferentiability theorem, collision/preimage security level, encryption guarantee or deployment recommendation follows from the work. The global absorption spectral gap and cumulative algebraic degree saturation remain open in their separate ledgers. No new external formal proof, exhaustive literature audit, complete historical corpus comparison, optimized path, keyed construction, side-channel analysis or independent PDF review has taken place. No production changes or remote writes. The private checkpoint must not be published; scientific-only material also requires licensing and release review before publication.

The next proposed independent ledger, on owner authorization in a fresh conversation, is Research 24, Anthropic note `000113-aes-like-t-wise-independence`. Its exact source and shared proof dependencies must be preserved and checked at the pinned revision before adopting any claims. Randomized AES-like ensembles and the fixed Krakken design must be distinguished. Use `~/research24/`, `KRAKKEN_RESEARCH_24.md`, and `reproduce9/`; do not assume prior local files exist in a fresh container. Research 23 does not need to be restarted unless a specific evidence issue emerges. Owner Phase G reproduction is pending at this delivery.

**END OF RESEARCH 23 — scoped closure; concrete fixed-permutation quantum indifferentiability remains unestablished.**
