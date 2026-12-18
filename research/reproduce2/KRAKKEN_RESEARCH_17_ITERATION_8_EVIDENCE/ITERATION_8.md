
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
