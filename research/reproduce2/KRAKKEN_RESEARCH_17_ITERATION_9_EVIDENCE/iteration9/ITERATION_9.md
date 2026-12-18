
---

## Iteration 9 — fixed-schedule commutators and cyclic-schedule conjugacy (28 November 2026)

### 17.47 — Scope and relation to earlier work

Original C/H fingerprints match the existing pins (C `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6`; H `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c`). No edits to the original sources. Research 01 SCHEDULE-AFF-001 already excludes universal paired-output affine equations on H159 for all 28 pairs of cyclic schedules at lengths 2–8, but proves a nonlinear cyclic conjugacy at length 8. Its reachability corollary constrains valid-message companions and leaves their existence open. This iteration studies a different fixed-production-schedule observable, not a new proof of the historical identity. Targeted prior-work screen, not exhaustive novelty review.

| ID | Result | Evidence class |
|---|---|---|
| R17-SCHEDULE-REPLAY-028 | Exact historical ordered-composition identity replay, and distinction from production-schedule closure | Inherited analytic identity, fresh checks |
| R17-COMM-AFF-029 | All nontrivial constant parity masks of fixed-schedule single-round commutation defects excluded for 63 of 64 panels | Exact finite-witness theorem |
| R17-COMM-NULL-030 | Matched ideal-permutation commutator comparison, no rejection outside elementary self-commutation control | Statistical comparison |

### 17.48 — Definitions, inherited positive result and ideal baseline

Let R_s be one original complete round at constant index s (indices modulo 8). F_(s,r)=R_(s+r-1)∘...∘R_s and P_r=F_(0,r). The ordered-composition identity F_(s+1,r)∘R_s=R_(s+r)∘F_(s,r) holds by associativity. For r=8 it gives F_(s+1,8)=R_s∘F_(s,8)∘R_s^-1. Fresh original-C evaluations check 32 unrestricted bases per s at every r (2048 identities); all pass. It is an exact relation between different schedules, not a new attack on the fixed production P_8. Against two independent ideal phase oracles, a single such related-phase equality test has ideal probability 2^-2048, but those two oracles are not the production interface. Related schedules defined via conjugation would of course share this identity. The fixed-phase distinction must not be omitted.

The actual observable is D_(s,r)(x)=P_r(R_s(x)) XOR R_s(P_r(x)), i.e. the commutation defect of the unchanged production prefix with the specified one-round map. For r=1,s=0, D=0 identically since P_1=R_0. This is an elementary positive control, not a newly discovered attack. For s=0 the inherited identity yields D_(0,r)(x)=F_(0,r)(R_0(x)) XOR F_(1,r)(R_0(x)) XOR q_r XOR q_0, where q_i is the Ink-shuffled round constant. Since R_0 is bijective and the inherited SCHEDULE-AFF-001 excludes constant parities of the paired-output XOR even on H159, the s=0,r>=2 constant-parity exclusion is already an analytic corollary of that theorem. The new finite-witness census covers all other s at all depths as well. No claim of novelty for the inherited s=0 conclusion.

For a uniform ideal permutation J_r and distinct queried x,R_s(x), the two outputs U,V are a uniform ordered pair of distinct 2048-bit words. D=V XOR R_s(U). Closure has probability (M-fix(R_s))/(M*(M-1)), where M=2^2048, thus <=1/(M-1). Here fix counts fixed points of R_s. In an iid-output approximation D is uniform because R_s is bijective and V is independent uniform. For each depth draw a separate reference table for all 36864 distinct queries; compare after verifying input uniqueness across all eight s panels and reference output uniqueness at each depth. Conditional on the realized input list, uniform distinct output assignments give the correct ideal forward transcript; no inverse queries needed. Coupling error between iid and without-replacement output tables is at most 8*C(36864,2)/2^2048 < 2^-2015. Assumes OS draw bytes iid uniform, and uses independent ideal references for different depths, not a joint ideal round-composition model. These are structural diagnostics for a public fixed map, not keyed PRP games.

### 17.49 — Frozen design, results and statistical tests

2304 independently drawn 2048-bit unrestricted bases per s. DESIGN.md, producer, generator and raw input/reference draws frozen before actual evaluation. Two trajectories per base, with cumulative original indexed rounds. One extra R_s call on each production output at each depth. Raw actual and ideal defects, complete reference output pairs and actual input pairs preserved. All 36864 input states are distinct; all reference output words per depth are distinct. Each of 64 panels tests all 2048 coordinate one-counts and total Hamming weight, with two-sided doubled inclusive smaller Binomial tails (clipped at 1), null p=1/2, familywise threshold 0.01/(64*2049) = 7.62567e-8 approximately, separately for actual and reference. The total-weight test uses the iid ideal joint bit null, not a claim of independent actual coordinates. This is an ideal-observable comparison, not a confidence bound for arbitrary actual correlations. The ideal coupling error applies to the whole collection. Actual base draws iid before any uniqueness checks. No adaptive mask search. The exact ranks do not depend on distributional assumptions. R1 s=0 p-values underflow to zero; exact probabilities positive.

| Depth | Actual rank range | Actual closures (all 18432 bases) | Actual flags | Actual mean weight range | Ideal mean weight range |
|---:|---:|---:|---:|---:|---:|
| 1 | 1–2049 | 2304 | 2049 | 0–1024.6081 | 1023.3286–1024.6736 |
| 2 | 2049 | 0 | 0 | 1023.5911–1024.4266 | 1023.0139–1024.6272 |
| 3 | 2049 | 0 | 0 | 1023.6085–1024.8294 | 1022.9926–1024.6306 |
| 4 | 2049 | 0 | 0 | 1023.6211–1024.8003 | 1022.9240–1025.1745 |
| 5 | 2049 | 0 | 0 | 1023.6549–1025.0916 | 1023.1276–1024.7600 |
| 6 | 2049 | 0 | 0 | 1023.2426–1025.2266 | 1023.0291–1024.3963 |
| 7 | 2049 | 0 | 0 | 1023.5603–1024.6141 | 1023.2409–1024.4271 |
| 8 | 2049 | 0 | 0 | 1023.4644–1024.4596 | 1023.3919–1025.0525 |

All 64 ideal panels rank 2049, zero closures, zero flags. All seven R1 non-control panels also rank 2049 and have zero flags. Exactly 131136 tests per actual/reference set, 114744 later-depth tests per set. No significant deviations outside the intentional positive control. At R8 minimum actual raw p-value across these tests is 6.853739129164287e-5; ideal 4.807696571458643e-5. Smallest actual p-value outside the control across all panels is 3.330571924272739e-6. Statistical nonrejection is not equivalence. Zero observed closures is not proof of universal nonclosure or an upper bound near 2^-2048; this is a limited sample.

### 17.50 — Exact fixed-schedule affine exclusion

For each s,r, the 2304 rows (D_(s,r)(x),1) have rank 2049 except the elementary R1 s=0 control, rank 1. Independent highest-bit Python elimination and lowest-bit C++ elimination agree on all 128 actual/reference panels. Any equation beta·D_(s,r)(x)=c holding for every unrestricted x must give a null vector of the actual augmented matrix. Full column rank makes (beta,c)=(0,0) the only possibility. Therefore for all eight s at each r=2..8, and s=1..7 at r=1, every nonzero beta attains both parity values for some x. In particular, no universal translated commutation relation P_r∘R_s = T_d∘R_s∘P_r holds for any fixed d (T_d(x)=x XOR d). Equivalently none of the eight particular round maps is in the centralizer of P_8, even up to a fixed output translation in the stated sense. This proof excludes all 2^2048-1 nonzero parity masks separately per panel, not every slide geometry, conjugator, related schedule, invariant partition, or rare/probabilistic commutation event. In the ideal iid model the probability of nonfull augmented rank is <=(2^2049-2)*2^-2304 <2^-255 per panel by union bound, plus the coupling error for actual ideal transcripts. Full rank is expected under the reference, not super-ideal security.

### 17.51 — Reproduction, assurance and checkpoint

Evidence archive `KRAKKEN_RESEARCH_17_ITERATION_9_EVIDENCE.zip`: original sources, frozen design and source/draw hashes, complete raw input pairs and ideal forward output transcript, raw actual and reference defects, counts and JSON, independent rank code and results, Clang replay outputs, verification scripts and reproduction commands. 18432 base states, 36864 primary production trajectories, 294912 production-prefix round applications, 147456 actual and 147456 reference commutation defects; 147456 extra R_s calls on each panel's output side plus 18432 R_s input transforms. 2048 historical identity checks; 512 original public prefix API comparisons (both sides for 4 bases per phase and 8 depths). GCC/Clang match 512 defect records per panel and 128 input states. No separate independent permutation implementation or external reproduction. No source modifications. Prior ledger preserved verbatim as prefix and SHA256 recorded. These are finite tests and exact exclusions for the specified maps, not a global proof of pseudorandomness or concrete collision/preimage work. The earlier related-schedule conjugacy remains true; general slide resistance remains open. The elementary R1 positive control is deliberately weaker than previously known two-round structural distinguishers. No new claim about strongest attack depth or security bits.

Checkpoint: iteration 9 of planned 12 complete, next unused R17 ID 031. Iteration 10 sponge-specific capacity, collision and preimage investigations; 11 adversarial full-round distinguisher search; 12 final mathematical synthesis. Preserve same ledger and separate evidence ZIPs. Resume with latest ledger and original C/H if chat ends.
