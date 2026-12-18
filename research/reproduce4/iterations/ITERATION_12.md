# Iteration 12 | Final mathematical investigation

## Executive assessment

Four entries close the campaign with 60 permanent findings. The final degree lower bound is 15 in both directions. The new graph test excludes a specified space of quadratic relations on both the full permutation and a valid message domain. The final activity calculation closes lengths 65–88 at 21 and 17 calls. These results do not establish a numerical security level.

Throughout, F is the unmodified sequence of eight indexed scalar rounds on 2048 bits. H is the scalar hash with the output width indicated. Bit zero is the low bit of byte zero on the tested little-endian platform. All rank calculations are binary. No sampling distribution is used to infer universal rank conclusions.

## K12-01 | Forward and inverse degree and quotient exclusions

**Exact finite certificates and analytical consequence.** For every nonzero binary output mask a, both a·F and a·F inverse have algebraic degree at least 15 and at most 2047 on the unrestricted state. No partition into cosets of a fixed linear subspace of codimension 1 through 15 can be mapped by F to any other such partition of the same codimension.

For either map restrict to three coordinate cubes. Cube j frees exactly bits 18j through 18j+17 for j=0,1,2 and sets all other bits to zero. Compute all 262144 vector values on each cube, then perform the binary subset transform in descending variable order. Coefficient S is the XOR of values at subsets of S. Its dot product with a is the masked coefficient. Setting other variables to zero simply discards every monomial involving those variables.

| Map | Individual rank at degree ≥14 | Pooled rank at degree ≥15 after each cube |
|---|---|---|
| F | 2048 each | 988, 1976, 2048 |
| F inverse | 2048 each | 988, 1976, 2048 |

Each cube contributes only 988 rows of degree at least 15. Indeed an individual cube admits nonzero masks of degree exactly 14. Pooling tests whether the **same** mask cancels on all cubes. Full column rank leaves only zero. This distinction prevents a false upper bound of 14 on the unrestricted minimum. The upper bound 2047 follows from balanced nonzero output parities under a bijection, whose full monomial coefficient is therefore zero. Exact unrestricted minima remain unknown.

If F carries the cosets of ker Q to those of ker P for surjective linear maps Q,P to k bits, then PF=gQ with g a permutation since F bijects equally sized blocks. Each coordinate of g has degree at most k−1 for k≥2 by even truth-table weight and at most one for k=1. Linear substitution cannot raise degree. Each row of P is nonzero, contradicting the certificate through k=15. This does not exclude larger quotients, partitions with nonparallel blocks or arbitrary nonlinear factors.

experiments/cubes12.py uses the model04 forward and inverse10 reverse implementations. Every 4096th argument on each cube is cross-checked with scalar F, including forward-after-inverse checks. The first forward ANF checksum matches extend11 exactly under a different implementation, transform order and pivot convention. This relies on the reviewed layer equivalences. Sparse cross-checks alone would not certify equivalence. Work is six times 2^18 evaluations plus 18×2^17 vector XORs per cube and elimination. Each raw cube table is 64 MiB excluding runtime overhead. Evidence records all six coefficient hashes and ranks.

## K12-02 | Autonomous question about implicit quadratic relations

Can a quadratic equation involving both sides of the graph survive full affine rank and high output degree? This matters because high degree after substitution does not exclude a low-degree implicit equation. One such equation would give a universal observable bit constraint. A general quadratic search on 4096 variables requires over eight million columns. I chose a tractable explicit class covering an entire input and output word together while retaining every affine term.

**Exact finite exclusion.** Use either (x,y)=(x,F(x)) on all states or (m,H(m,160 bytes)) for every 159-byte message. Let z concatenate the first 64 input bits and first 64 output bits. There is no identically zero polynomial with nonzero coefficients of the form

    c + a·x + b·y + sum_{0≤i<j<128} d_ij z_i z_j.

For the hash, x denotes the unpadded message. Squares are already affine on binary inputs. All input-input, input-output and output-output products within this window are included. For every row concatenate constant one, all individual bits and 8128 products. A universal identity must annihilate every evaluation row, including any selected subset.

| Domain | Columns D | Rows D+32 | Rank at D rows | Final rank |
|---|---:|---:|---:|---:|
| F | 12225 | 12257 | 12224 | 12225 |
| H | 10681 | 10713 | 10680 | 10681 |

The first square systems were deficient by one. The extra rows eliminate each candidate kernel. Treating a sample null vector as a theorem would have failed here. Inputs are SHAKE128 of ASCII K12 and a four-byte little-endian counter from zero, truncated to 256 or 159 bytes. quad12 uses the production scalar, checks the first 32 outputs with model04 and tests its packing against explicit pair enumeration on row zero. The second implementation dual12 evaluates model04 in reverse sample order with independent product packing and low pivots. See the execution audit below. Checks use O(D²) pivot bits and O(D³) worst-case bit operations. Full rank is a finite proof of absence within this space regardless of how the points were selected. No bound follows on bias, higher-degree equations or products outside the specified window. This is an exclusion, with no proposed successful attack.

## K12-03 | Full-depth replay and logical audit

**Exact rank replay with analytical deductions.** replay12 rebuilds the scalar library and reexecutes verify10 and the decoder11 column tests. The zero orbit spans 2048 dimensions by iterate 2050. Its serialized checksum starts 17781579050a and matches K09-02. A linear endomorphism commuting with F fixes zero, so by induction it fixes every orbit vector and a basis. Similarly every invariant binary linear subspace contains that basis. These conclusions include singular linear candidates. An affine symmetry moving zero would carry this orbit elsewhere. An invariant affine flat avoiding zero need not contain it.

The augmented graph on 4200 orbit edges has affine dimension 4096. The corresponding 159-byte graphs have dimensions 3320, 2552 and 5112 for full state, first rate and three rates. Rank of rows (1,x,y) minus one gives affine dimension. Ambient saturation excludes universal affine equations, even if the sampled graph has tiny support relative to ambient cardinality. For quotients of dimension one and two all permutations are affine, since the affine groups have orders two and 24. For larger dimensions graph rank alone is insufficient. K12-01 supplies a separate argument.

Theta is self-inverse because its four identical row corrections leave column parities unchanged. M is invertible by K01-02. Routing permutes bits. In paired chi, undo S on the second aligned output, XOR the first to recover the second input, then undo the first update. Butterfly XORs reverse in reverse order. Undo pressure rotations, subtract the second update before the first modulo 2^64, then undo the remaining routing and translations in reverse layer order. The inverse code starts each reverse round by undoing final routing and constants. Each proper local permutation repeats over an even number of unused-bit assignments. Binary linear elimination uses swaps and shears with 2^2046 transpositions, translations have even sign too. Thus F is even. This sign argument is independent of orbit and graph rank.

The eight constants have rank eight again. Final routing is invertible and linear, so the seven differences from a fixed indexed translation have rank seven. Relative rounds generate 128 translations. No similar cancellation of arbitrary multiround base dependence follows. Neither sign nor centralizer classification settles cycle structure.

## Activity and sponge review

The [cumulative assessment](../CUMULATIVE_ASSESSMENT_01_12.md) gives the consolidated table, the endpoint argument and the exact sponge identities. No previous search was extended into an unsupported equality. K08-07's historical correction for the incoming bit at 71 is retained. K09-01 closes the cell problem only. No new permanent retraction was required. All statements of equal-length completeness for actual operations must distinguish zero initialization from arbitrary common states.

## K12-04 | Completion of the initial-state equal-length operation table

**Exact finite proof.** For every common pre-absorption state the minimum number of active S calls at first chi is 21 at equal lengths 65–72 and 17 at 73–88. This strengthens K11-05 after the initial consolidation. It completes all positive equal single-block lengths from zero. No distinct empty pair exists.

### Common exterior words

Write U for the XOR of the absorbed blocks and T=theta(U). U occupies columns 0,1,2 only, with lane 11 zero. The only possible T columns are 7,0,1,2,3. The exterior words T7 and T3 are respectively parity of U0 and right rotation by one of parity of U2, identical in all four rows. Here a column suffix designates its word in the row being discussed. The post-theta M, rho and pi preserve rows and route distinct byte-offset slices to disjoint bits. The cell masks of slices combine by union, even if the slices touch the same cell. Local S costs need recomputation after combining. For nonzero (p,q) the lower cost is one plus one if p differs from q and the equation S(u) XOR S(u XOR p XOR q)=q is insoluble. This relaxes joint base feasibility and is safe for exclusions.

Suppose at least one exterior word is nonzero. Every row occurs. ends12 enumerates low-cost rows with caps (5,3,5,5). For one byte offset per row use all 40 unit images in columns 7,0,1,2,3. For each cap-sized subset of possible cells find the binary kernel of projection outside it, expand all nonzero elements and deduplicate. Smaller masks extend to the cap. The counts by row are 17292,938,48193,19872. Whole-byte cyclic rotation commutes with the post map and preserves the local cost. Test every ordered shifted mask pair and explicitly exclude triples by testing all possible pairs sharing an offset-zero mask against the union cap. Every larger support would contain such a triple. Recompute costs of all surviving pairs at relative separations 1–4, which suffice by exchange and rotation. Inverting M and routing is checked by forward evaluation on retained values. No additive operation-count assumption across slices is made.

Index each retained row by its pair of exterior words up to a simultaneous whole-byte cyclic rotation. For each key take the minimum local cost per row or cap plus one if absent. All actual rows share a key. Minimizing independently within a key relaxes alignment and interior consistency. Unlisted keys cost at least 22. Of 186 keys, 184 give summed lower bound 21. The other two give 20 at representatives (129,19) and (213,234) in decimal, with respective row bounds (6,4,6,4) and (6,4,4,6).

In each exceptional case residual12 fixes that exterior pair at offset zero. To cost four or less in row one, the slice must fit four cells. For each support solve the affine equation on the 24 interior bits outside the allowed cells by reducing the exterior vector against the interior basis and adding the kernel. Only two images survive per key, with respective costs six and seven. Each other slice has zero exterior, so test all its nonzero interior-only images fitting the cap at every other offset. None can merge into four cells with a retained image. This excludes the exceptional row cost four. An additional row-zero check is recorded. Hence a nonzero exterior forces at least 21 calls.

Through length 72 a nonzero U2 has a single nonzero lane and therefore nonzero parity. If U2 vanishes, the K11-05 two-column lower bound 21 applies to every base. The length-57 full-rank witness extends through 72 for every common state. Its rank 72 permits arbitrary translated targets.

### Zero exterior at 73–88

Now T uses only columns 0,1,2, with zero endpoint parities since theta preserves column parity. K10-02 bounds a nonempty such row by 7,5,7,7 calls respectively. Three or more rows cost at least 19. A sole row would have only middle word nonzero and inverse theta would populate U lane 11. Thus only two active rows need a sharper exclusion.

Let the two T rows y<j have word triples (A,B,C) and (A,R,C), with shared endpoints by parity. Since U=theta(T), U lane 11 being zero implies R=B if j differs from 3 and R=B XOR rotl(C,1) otherwise. This necessary restriction is exact for the missing lane. We may ignore all additional unavailable bytes. At one slice with byte triple a,b,c, the second middle byte is b or b XOR ((2c+h) mod 256), with h the preceding byte's high bit in C. First relax h to either bit when j=3.

unions12 tests all 256³ triples per row pair and allowed h. Ordinary nonempty slices have (a,c) nonzero or h=0. Their single-slice local minimum over the six pairs is 17. A special slice has a=c=0 and h=1. It requires an ordinary predecessor with c≥128. Thus a difference consisting solely of special slices is impossible. triples12 is the preliminary scan excluding zero endpoint bytes, superseded by unions12.

To beat 17 every slice and every pairwise union must fit 16 cells. Pack both rows into a 64-bit mask. The first byte offset occupies the high bit of its mask octet so forward byte displacement i uses packed rotation 8−i. Compare all distinct ordinary masks at distances 1–4. A union fitting 16 is possible only for row pair 01 at adjacent offsets. No three offsets are pairwise adjacent on the cyclic eight offsets. Ordinary with special fits only for row pair 13 at adjacent offsets. In that case only one ordinary slice is possible and it can supply only one special successor. Thus any unexcluded multi-slice candidate consists of exactly two adjacent slices.

finalpair12 enumerates actual values in these two cases with both slices aligned to offsets zero and one. For pair 13 enforce h₀=0, h₁=high(c₀) and high(c₁)=0, since omitted slices vanish. Of 12509 retained single-slice values for 01 exactly one ordered adjacent combination survives the mask filter. Direct recomputation through scalar M, rho and pi gives local cost 28. Of 5456 retained values for 13 no ordered combination survives. Sentinel 999 means an empty set. This exhausts all possibilities below 17.

For attainment take T=U with byte triples (50,100,155) in rows 0 and 1 at offset zero. Column parities vanish. The last active byte is index 72. witness12 obtains 14 raw bytes, 12 cells, 17 operations and rank 56 of 56 for the cancellation targets. The 73-byte unpadded base as a little-endian integer is 0x43eb00ef0004ec4330. The evidence gives its XOR partner by direction. Scalar chi verifies the output byte weight. Full rank persists under extending the prefix, changing the pad and translating by any common state. The attained minimum uses more cells than the 11-cell minimum.

The row searches scale with the number of possible support subsets times binary elimination on at most 40 columns and kernel expansion, followed by mask-pair and surviving triple tests. The two-row scan uses at most 12×256³ trials, quadratic mask tests and at most 12509²+5456² final ordered value checks. All loops terminate by exhaustion. Exact counts and timings are retained. These results concern the first nonlinear layer alone.

## Execution audit and closure

Both alternate eliminations reproduced ranks 12225 and 10681. The direct low-pivot run took 608.334 seconds. An eight-bit grouped elimination took 74.686 seconds with identical output. The original high-pivot run took 35.152 seconds. The rank replay took 7.426 seconds and the pooled cube calculation 43.134 seconds. Seven selected early programs produced byte-identical results in 32.813 seconds. An interim index attempt rejected the unfinished alternate evidence file as empty. Regeneration after completion passed. No unfinished calculation was counted as evidence.

The [audit index](../THEOREM_INDEX.md) links every claim to its proof and evidence. [Reproduction notes](../REPRODUCIBILITY.md) record flags, costs and replay scope. [Final assessment](../FINAL_MATHEMATICAL_ASSESSMENT.md) and [open questions](../OPEN_PROBLEMS.md) separate the strongest full-depth results from the remaining uncertainties. No historical entries were removed. The new work strengthens earlier bounds without changing the outcomes of earlier tests.

Only the authorized scalar files, this campaign's documents and the dedicated campaign artifact directories were consulted, with ordinary local tool dependencies. Inventory was confined to experiments, evidence, logs and iterations plus named root files. No new isolation incident occurred. The Iteration 01 line-count glob might have matched extra files. No unauthorized content was visible. No external comparison was performed.

Original SHA-256 fingerprints verified before and after experimentation against SOURCE_MANIFEST.sha256.

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

The independent campaign ends here after twelve iterations.
