# KGMAS 05 | Conditional continuation and differential closeout

## Executive assessment

The checkpoint bound survives review. A new rank certificate describes the bases that remain after conditioning on the first Chi difference. For each single-byte H159 direction every attainable checkpoint has at least 2^358 bases. Even this many distinct continuing states could give one endpoint difference. The missing object is a bound on the fraction of those bases compatible with the same prescribed endpoint, aggregated across checkpoints.

Use V=GF(2)^1272, the 159-byte messages padded with 86 hex and zero capacity from the zero IV. H denotes the original eight-round 256-bit digest, S8 its untruncated state, and P the unrestricted eight-round permutation. D_a f(x)=f(x) XOR f(x XOR a). Fix a nonzero admissible XOR before drawing a uniform base on the indicated space. Z denotes the entire post-first-Chi XOR. This internal variable precedes Butterfly and Pressure. A hit on a full-state XOR implies a hit on its prefix. The reverse implication generally fails.

## Audit of Iteration 04

The [previous proofs](ITERATION_04.md) were reviewed with the scalar prefix, the selection programs and the [new Clang replay](../evidence/05-replay.txt). No prior finding requires correction.

|Finding|What survives and why|Boundary|
|---|---|---|
|G04-01|For disjoint histories p(b)=sum_z p_z q_z(b) with p_z=Pr[Z=z], q_z(b)=Pr[D_a f=b given Z=z] on positive rows. Prescribed trace events lie in every required cut event.|For uniform unrestricted X every bijective intermediate base is uniform before conditioning. After conditioning its law changes. The minimum cut cap applies to a specified trace.|
|G04-02|Byte table maximum count four for nonzero input. Independent uniform aligned cell inputs give sharp maximum 1/64. For uniform unrestricted X the sharp post-Chi maximum over 65280 single-byte directions and all targets is 2^-322. Replay attains the exponent at byte 72 XOR 08 hex.|The maximum is over the class. Individual directions can have smaller maxima. Research 19 K01-03 and Research 08 NOTE-002 are locally confirmed.|
|G04-03|Both ordered scalar digest commitments and both complete representative counts match Research 16 and the GCC run. The W subset also verifies Research 15 §15.13.|Exact grid conclusions only. The all-F 2^-11 bound is an implication with unknown sharpness.|
|G04-04|The activity inequalities imply ≥16 unrestricted, ≥20 H159 and ≥22 H159 given A1=5. At total 20 the enumeration gives four [6,2] openings and one [7,1] opening counted with continuations.|The exclusions from Research 01,02,07,11,12,16 are inherited. Abstract sequences need not occur. The [6,1] inventory correction stands.|
|G04-05|Exact rational arithmetic again gives false-report bounds below 0.008984 and 0.0078 for Research 15 §§9,12. The common-coset argument gives k<511/31 for k≥2 and hence k≤16 at threshold 1/16.|Four-wise independent bases within each of eight independent maps for §9, independent uniform anchors for §12 and fixed all-pass rules are essential. Historical pass events remain unverified.|
|G04-06|All 40545 nonzero single-byte H159 directions, every prescribed Z, probability ≤2^-315. The accelerated replay covers 34483 directions by independent selections and 6062 by weighted ranks.|Sharpness unknown. The 2^-310 historical ceiling is improved in this experiment only. The endpoint is a different event.|

The replay uses the prior checker logic with a new compiler for the C stages. It is replication within KGMAS, not a second independent implementation of every checker. Historical seeds, exclusions, rank archives and ordinary sample logs are unavailable except for what was reconstructed locally.

## Why the weighted affine comparison works

Let L be Theta through Pi. In each aligned 16-bit cell let the entering bytes be a,b, differences h,k, and x=a XOR b. Call the S-box S and its difference table D. For independent uniform a,b the pair (x,b XOR S(x)) is uniform by triangular inversion. Fix first and second output differences u,v. The joint count is

    D[h XOR k,u] · D[k XOR u,v].

The second input difference depends on the specified first output. Thus the count factors in these coordinates without requiring independent activity flags. Under unrestricted uniform input all aligned cells have independent uniform bases by invertibility of L. Under uniform H159 one must prove the distribution of the coordinates used.

Let I be the cells with nonzero input difference. For J contained in I observe x_i for i in I and b_j for j in J. These are affine in the message bits. If their total width is m and linear rank r, each attainable tuple has 2^(1272−r) preimages. Relative to independent uniform m bits the density is 2^(m−r) on the image and zero elsewhere. Under that reference the projected event factors across cells. Each unpaired first call costs at least six exponent bits if h differs from k and zero otherwise. Each selected complete cell costs its exact local maximum exponent. Subtract m−r once from their sum. This proves a bound on the full event by containment. The rank defect concerns these raw affine coordinates, before any nonlinear transformation.

In the G04-06 checker all 1024 x forms have full rank. A selected companion adding t independent bits subtracts 8−t from the incremental exponent. Rejected rows are discarded via a copied pivot table. The chosen coordinate sets depend only on the direction and fixed linear maps. The maximum over valid exponents therefore applies to every target in that row. The adaptive numerical stopping threshold only decreases across the enumeration. No empirical probability enters this argument.

## G05-01 | A reference law for continuation

Let μ be the true law and ν a reference on a finite space with μ≤Lν pointwise. For any shared stochastic transition Q, including a deterministic continuation of both executions, summing the inequality against Q gives μQ≤LνQ. Iterating the same dynamics costs no further factor. Normalizing on an event E of positive true mass gives

    μ(B given E) ≤ min(1, L ν(E) ν(B given E) / μ(E)).

If μ is ν conditioned on membership in an affine image A then the exact conditional density ratio on A intersect E is 1/ν(A given E). The original factor survives as an upper bound when ν(A given E)≥ν(A), or when an independent argument establishes the required new domination. For example let ν be uniform on four bits, A the first bit zero, E consist of all eight points outside A and one inside. The factor rises from 2 to 9. For B that inside point the true conditional probability is one. Thus neither the original factor nor the unconditioned reference probability can be reused blindly.

**Exact lift for G04-06.** Complete the raw selected affine map T of rank r by 1272−r binary linear coordinates W independent of its row space, so M ↦ (T,W) is one-to-one onto A × GF(2)^(1272−r). Conditional on T=t in A, W is uniform. Extend the inverse arbitrarily off A. Under a uniform reference on all m tuple bits and the extra bits, that same decoder followed by both actual evaluations gives a valid comparison with factor 2^(m−r). Equivalently, for a full endpoint b and an event e determined by T,

    Pr[e and endpoint b] = 2^(-r) sum_{t in A satisfying e} q_t(b),

where q_t is the fraction of completions W giving b. A projected first-Chi test can serve as e. If the continuation is bounded by β on every such compatible tuple, the joint event costs at most β times the projected cap. Covering all Z still requires summing disjoint populations or bounding the omitted mass. The reference cannot supply β by itself. An arbitrary decoder off A might even increase reference endpoint mass.

Uniform selected coordinates alone say nothing about a hidden coordinate. Let a visible fair bit T have hidden copy W=T in the true law, while both are independent under a proposed reference. T has density ratio one, yet T XOR W equals zero with probabilities one and one half. The full-state map (T,W) ↦ (T,T XOR W) is bijective. The missing premise is the shared conditional law of W or a bound on its density ratio. Also, equal conditional masses on average need not hold on each history. For example a uniform bit used as both history and endpoint gives conditional point mass one with a uniform endpoint. G04-01's involution gives the opposite phenomenon of many histories and a single endpoint.

## G05-02 | Exact dimension remaining in first-Chi fibers

For fixed single-byte H159 difference a let T_a(M) retain **both raw input bytes** of every cell in I after L. Write r_a for its binary rank on the 1272 variable bits. Unlike a partial coordinate selection, this tuple determines Z completely, since every omitted cell has equal inputs in the two executions. The [rank certificate](../evidence/05-cover.txt) gives

    max_a r_a = 915,    min_a (1272−r_a) = 357.

The maximum occurs at zero-based message byte 129 with XOR 49 decimal (31 hex), with 68 affected cells. The classification found 20996 distinct supports among 40545 directions, with 31 to 68 cells. The numbers concern occupied cells, not active byte-call counts.

**Verification.** For each message byte evaluate the supports of its eight bit directions. By linearity every XOR within that byte has support contained in their union. Thus the rank of the rows for both bytes of each union cell upper-bounds all 255 ranks there. Exact elimination gives maximum union rank 915 across 159 positions. One actual support attains 915, proving sharpness of the rank statement. The code obtains L from the scalar basis columns and transposes just the first 1272 variable columns. It also checks that paired byte indices partition all 256 bytes. The result is insensitive to the fixed padding translation.

Every nonempty raw tuple fiber is an affine space with ≥2^357 messages. Translation by a changes T_a by a fixed nonzero vector since L is invertible and all affected bytes are retained. It therefore exchanges distinct fibers, preserving Z. Consequently for each attainable z there is an integer j_z≥1 with

    |{M:Z=z}| = 2 j_z · 2^(1272−r_a),
    2^-914 ≤ 2^(1−r_a) ≤ Pr[Z=z] ≤ 2^-315.

In particular the mass is an integer multiple of 2^(1−r_a). The number of attainable z lies between 2^315 and 2^(r_a−1). The rank maximum is sharp. No equality claim is made for either probability envelope. Even knowing the entire vector of first-Chi differences for all offsets in a fixed byte leaves ≥357 free bits, by the union rank. The extra factor two was shown only for the single specified direction.

For uniform unrestricted X the same enumeration gives at most 68 cells among all 65280 single-byte differences. In an active cell a positive DDT entry has at least two roots by XOR pairing, including the zero-input case where it has 256. The product formula therefore gives at least four cell bases per feasible target. Inactive cells allow all bases. Independence before Chi gives Pr[Z=z]≥2^(-14·68)=2^-952 for every attainable unrestricted z, and G04-02 gives ≤2^-322. The lower bound need not be sharp.

## G05-03 | What survives arbitrary bijective continuation

Conditional on any attainable z, the first branch is uniform on the corresponding set of bases, since the original law is uniform. Every intermediate or final **full state** obtained by an injective map of the base is therefore uniform on an image of the same cardinality. The same holds for the partner and the ordered pair. Thus for fixed single-byte directions and any such later state B,

|Population|Minimum number of bases at fixed z|Maximum point mass of B given z|
|---|---:|---:|
|Uniform H159|2^358|≤2^-358|
|Uniform unrestricted state|2^1096|≤2^-1096|

These bounds also apply to the match probability of two independent conditional draws of B. A prescribed list of L states has conditional probability at most L times the respective ceiling capped at one. A projection with largest preimage size m incurs the same factor m. For the 256-bit digest the ambient factor 2^1792 makes the bound vacuous. The ordered pair can be spread while its XOR is constant.

More precisely let U be the first branch immediately after Chi and G the suffix including any desired output projection. On Z=z the partner is U XOR z. Write N_z for the size of the attainable U set B_z, and n_z(b) for the number of its elements satisfying D_z G(U)=b. Then

    q_z(b)=n_z(b)/N_z,
    p(b)=sum_z n_z(b)/|domain|.

Any certificate n_z(b)≤m_z(b) gives a cap min(1,m_z(b)/N_z) on the conditional term. A bound on unrestricted suffix counts also applies by containment but may be loose. The lower bounds on N_z now quantify how small m_z must be for a useful row cap. The sets B_z are generally not affine after Chi. Bounds assuming uniform U on all states require a change of measure. For unrestricted bases the density cost against uniform U is exactly 1/Pr[Z=z]. For H159 it is 2^776/Pr[Z=z]. This cancels the apparent checkpoint gain on multiplication by Pr[Z=z].

A sharp logical check uses the same actual first Chi prefix E=Chi ∘ L with an abstract suffix E⁻¹. All reported first-cut ranks, counts and affine comparisons survive, yet the output XOR is a with certainty (or its padded embedding). This is a completion counterexample only. It replaces the actual remaining layers. It proves that an argument using only that checkpoint and suffix bijectivity cannot establish any nontrivial universal endpoint cap. Neither the identity nor any concrete weakness is asserted for P.

## G05-04 | Restricted endpoint optimality under further selection

For a finite affine space A of size N and a nonzero direction in its translation space, XOR translation partitions A into N/2 unordered pairs. The derivative is equal on the two orientations, forcing maximum mass ≥2/N. Equality holds exactly when distinct pairs have distinct derivative values. It does not by itself exclude zero. If equality holds then under any base law μ on A the peak is exactly

    max over pairs {x,x XOR a} of μ(x)+μ(x XOR a).

This follows by identifying the preimage of every attainable target with one pair. For uniform selection on a nonempty subset B the peak is 2/|B| if it contains both members of some pair, otherwise 1/|B|. In particular conditioning on any nonempty orientation-invariant history, including a fixed realized sequence of XOR differences, gives 2/|B|. This is a conditional result about the restricted population. It allows certainty if one pair remains. More generally a prefix census with multiplicity ≤m gives a bound by the sum of the m largest base weights. These are dependence-aware consequences of enumerated preimages.

### Eight-round register

The G04-03 grids use W generated by bit j of byte p_j for j=0,…,7, p=(0,19,39,59,79,99,119,158). Extend W by byte 70 and the two low bits of byte 71 to F of dimension 18. J and W11 use respectively the first six and three extra bits. Other message bits vanish. The [replay](../evidence/05-replay.txt) confirms the exact prefix observations from the unchanged public scalar API.

|Evidence class|Strongest relevant eight-round statements by scope|Limits|
|---|---|---|
|Locally replayed exact census, Research 15–16|Uniform J, all 16383 nonzero directions, maximum 2^-13. Uniform F, all 2047 nonzero W11 directions, maximum 2^-17. In each case zero is absent and G05-04 applies to the 64-bit prefix, H and S8.|134209536 and 268304384 pair representatives checked respectively. Overlapping grids, no assertion of uniqueness across directions.|
|Analytical consequence of the replay|For all nonzero directions in F, ≤2^-11 on uniform F. For d outside W11 a repeated derivative within a W11 coset would by commuting derivatives contradict pair uniqueness for some nonzero w in W11. Thus at most 128 bases hit one target.|Sharpness unknown. On all V this supplies at most 1−(2^18−128)/2^1272 by counting forced misses for these directions, with 2 replacing 128 for W11.|
|Historical finite certificate dependent on missing evidence|Research 15 §10 reports maximum 2^-20 and zero absent for each of eight offsets on its own 21-dimensional space. Each space adds that offset to the 20-bit grid on bytes 40,80 and low nibble 120.|Conditional on the reported 2^20 distinct nonzero representative prefixes. One direction per space. No replay here. Research 02 projected and Research 08 smaller-family results have different target widths or domains.|
|Full H159 statistical conclusions|Research 15 §9 eight fixed directions (unit byte 0 or 79 value 01, byte 158 value 80, both endpoints 01, byte 0 FF, first eight bytes FF, all FF, all AA, in hex). Point <2^-16.5, zero <2^-17.5, independent matching derivatives <2^-32 at joint coverage >99.1016%. §12 nonzero W gives <2^-13, <2^-13.5, <2^-25.5 respectively at >99.22%. Research 08 STAT-001 covers all 1272 unit bits at ≤2^-13 with ≥99% coverage.|Separate fixed protocols under their sampling assumptions. G04-05 checks §9 and §12 arithmetic, not original observations. Research 14's conditional five-call panels cannot be combined with unrelated offsets. No adaptive guarantee.|
|Conditional and averaged results|Under §12's prefix premise Research 16 bounds directions reaching maximum ≥1/16 by 16 per W coset. Research 15's <2^-36 digest XOR ceiling at reported >99.188% coverage concerns independent uniform messages. Research 14 gives a deterministic ≤1/(2^1272−1) for a fixed S8 target averaged over independent uniform nonzero direction and uniform base by unique partner.|The packing result permits exceptional directions. A uniform independent pair includes zero direction. An average over directions cannot bound their maximum by the same value.|
|Unrestricted permutation and global status|Research 08 NOTE-007 reports ≤2^-288 for a specified round-seven difference together with a specified nonzero Γ column at round eight, under uniform unrestricted bases. A fixed nonzero direction cannot yield zero full-state difference by bijectivity. For uniform nonzero direction and base the unrestricted full-state output XOR is uniform over nonzero differences by permutation counting.|The joint column result relies on missing finite evidence. No useful universal fixed-direction eight-round peak bound was established for unrestricted P or for H on V. The digest can hide full-state separation.|

Research 01–03 and 08 complete one- and two-round results do not carry over by iteration. Research 04–06 supply collision, implementation and sampling context. Research 07 and 09–12 give activity and selected conditioned structures. Research 13 and 17 test specified observables. Research 18–19 establish or report local cells, framing, graph exclusions and single-state capacity laws. Their respective missing dependencies and quantifiers remain those in the [differential audit](ITERATION_04.md) and [map](../RESEARCH_MAP.md). No product across rounds or ideal-permutation assumption was introduced.

## Verification and disposition

Run from the project root with assertions enabled on little-endian x86-64. Each command emits its corresponding record.

|Command|Method and record|
|---|---|
|bash experiments/05.sh|Clang build of previous grid and prefix harnesses, previous arithmetic and accelerated rank checks. [Replay](../evidence/05-replay.txt)|
|bash experiments/05-fibers.sh|Distinct supports ordered by size, low-pivot rank, pruning once remaining row counts cannot exceed the verified maximum. [Direct certificate](../evidence/05-fibers.txt)|
|bash experiments/05-cover.sh|Byte-union rank bound, high-pivot witness check and unrestricted support count. [Cover certificate](../evidence/05-cover.txt)|

Both rank procedures share the supplied scalar prefix and byte alignment, and return the same maximum and witness. The recorded hashes identify the common basis data. This is internal verification. See the [classified obligations and six-objective assessment](../PROOF_OBLIGATIONS.md) and [linear readiness register](../RESEARCH_MAP.md). The dedicated differential phase should provisionally close. The next justified priority is a dedicated linear assurance audit after authorization. No linear investigation or subsequent iteration has begun.
