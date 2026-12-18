# Iteration 11 | Global algebraic properties and mathematical assurance

All statements concern the original little-endian scalar map F with eight indexed rounds unless a restriction is specified. Bit zero is the low bit of byte zero. Arithmetic on Boolean polynomials is over GF(2) with square-free monomials. All finite computations are deterministic.

## K11-01 | Degree profiles and output length

Exact finite proof. For n free bits and w output bits let A_S be the w-bit ANF coefficient of monomial S. XORing each table entry containing a given variable with the entry omitting it, for each variable in turn, computes these vectors by subset inversion. Let r_d be the rank of rows with |S|≥d. Exactly 2^(w−r_d) masks have degree below d, including the zero mask and any masks giving the zero function. The count of degree exactly d is obtained by subtracting adjacent kernel sizes. Coordinate degree counts instead record the highest row weight containing each output bit.

Elimination in degree-descending order with least-bit pivots gives every prefix rank by counting pivots inside the prefix. If b_d is the consecutive leading pivot count, every positive width through b_d forces degree at least d for every nonzero mask. Every larger width admits a nonzero mask annihilating those rows. Restrict to multiples of eight for actual byte requests. Prefix consistency lets one 480-byte call supply all of them.

For the two-byte hash, evidence/degree11.txt reproduces the K10-05 coefficient checksum. All 3840 coordinates have degree 16 (1888 bits) or 15 (1952 bits). Yet the exact least masked degrees are as follows.

| Prefix bits | Minimum |
|---|---|
| 1–13 | 15 |
| 14–137 | 14 |
| 138–696 | 13 |
| 697–2514 | 12 |
| 2515–3840 | 11 |

For the one-byte hash the coordinate counts at degrees 8,7,6 are 1890,1942,8. The corresponding leading pivot counts for d=8 down through 0 are 0,9,36,92,163,218,246,254,254. Thus at width 255 and beyond a nonzero mask gives the zero function. We keep that case separate from degree-zero nonzero constants. Extending a prefix can only decrease the minimum by zero-extension of masks. Adding message bytes changes padding and hence the underlying function. These two domains are not nested restrictions of the same padded input cube.

## K11-02 | Autonomous question about linear readout

Can a digest with individually high-degree bits express every Boolean function of a one-byte message by XOR alone? The small domain allows exact evaluation of the entire function space and provides a test of how much coordinate degree conceals.

Exhaustive proof. Arrange 256 messages as rows of a binary truth matrix. At 256 output bits its column rank is 254. The input parities k·m obtainable by linear readout are precisely k orthogonal to both hex 5b and b4. Allowing an affine constant leaves only orthogonality to b4. Thus 64 and 128 masks respectively qualify, including zero. No individual bit is linearly readable and exactly bits 0,1,3,6 are affinely readable. decoder11 eliminates the columns, tests all 256 target parities for membership and enumerates the annihilator of the successful targets. Counts saturate the stated subspaces. assurance11 independently solves the row equations for individual bits and checks the solutions against every message. The low bit of each recorded solution is the added constant, remaining bits select digest bits.

Ranks at widths 257,258,259 are 254,255,256. Hence 259 is the first bit width allowing every Boolean truth table and 33 bytes is the shortest byte prefix with that property. Any output population of 256 independent rows would do this. With 256 evaluations to build the matrix and cubic binary elimination, even exhaustive lookup is cheap. This gives no evidence of efficient recovery on large domains. The two-byte rank profile excludes even one affine input readout via a nonzero output mask through 480 bytes.

## K11-03 | Global degree and invariant partitions

For the low 16 bits varying freely with all other bits zero, F and its inverse each have exact least masked degree 12. The 697 possible rows of weight at least 13 cannot span 2048 columns and degree ≥12 rows have rank 2048 in both tests. Forward coordinate counts at degrees 16 and 15 are 1029 and 1019, inverse counts 1038 and 1010. The inverse is the experimental algebraic inverse from K10-03. Restriction cannot increase degree. Thus these minima give unconditional lower bounds on unrestricted degrees, without asserting equality there.

The stronger forward test varies the low 18 bits. Ranks from degree 18 down through 14 are 1,19,172,988,2048. The minimum on this cube is exactly 14. Every nonzero output parity of unrestricted F therefore has degree at least 14. All such parities are balanced by bijectivity, giving upper bound 2047 since the top coefficient is the XOR of all truth values. The unrestricted minimum is unresolved.

**Consequence for partitions.** Suppose F maps all cosets of a codimension-k subspace to cosets of another of the same codimension, possibly itself. With quotient projections Q and P one has PF=gQ for a permutation g on k bits, since blocks have equal size and F is bijective. At k≥2 each coordinate of g has even weight 2^(k−1) and thus degree at most k−1. At k=1 its degree is one. Linear substitution cannot raise this degree. The new certificate contradicts the equation for every k from 1 through 14. This excludes even moving between two such parallel-flat partitions. It leaves larger quotient dimensions and general nonlinear partitions open.

The independent model in assurance11 again obtains orbit span 2048 from 2050 iterates and affine graph dimension 4096 from 4200 edges by augmented elimination. A commuting linear endomorphism fixes zero, thus every orbit point and hence a basis. A forward invariant linear subspace contains this orbit. A moving affine origin escapes that argument. Full graph dimension excludes affine input-output parity equations, sufficient for k≤2 since every permutation on up to two bits is affine. Graph rank alone does not bound degree above one from below any further. Even permutation sign follows separately by the K09-03 layer decomposition. Sign alone permits invariant partitions, as identity illustrates. These arguments neither establish general primitivity nor exclude biased relations.

## K11-04 | Absorption, entropy and squeezing

Analytical theorem. Write a state as (R,C) with 1280 rate and 768 capacity bits. For k free full blocks from zero, let N_k(c) count histories ending at capacity c, including multiplicity. Define M_cd by counting rate strings r with capacity of F(r,c) equal to d. Row and column sums are exactly 2^1280 by bijectivity. Each history at c can choose every pre-permutation rate exactly once. Thus N_{k+1}=N_k M in row convention. The multiplicity of a particular next state y is N_k(capacity(F inverse(y))). Fixed suffixes merely relabel states. This counting argument needs no random model. Exact support after the step is 2^1280 times the number of positive N_k, and K10-04 gives at least 769×2^1280 states after two blocks.

For an independent uniform new block the capacity law evolves by the doubly stochastic M/2^1280. It is a mixture of permutations in the sense that each new mass is a convex average of old masses with both sums one. Jensen's inequality gives nondecreasing capacity Shannon entropy, nonincreasing maximum mass and nonincreasing sum of squares. The full-state Shannon entropy after the step is exactly 1280+H(C), a gain of 1280−H(R|C). Equality of old and new state entropy requires uniform conditional rates on all occupied capacities. Min-entropy and collision entropy after the step likewise equal 1280 plus their respective previous capacity entropies by direct replication of masses. No irreducibility, convergence speed or uniformity on reachable states follows. With a correlated block chosen equal to R the pre-permutation rate instead collapses to zero.

For any state law and t≥1 successive full rate observations Y, the compatible initial states are a subset of the first rate fiber. Consequently H(state)−768 ≤ H(Y) ≤ min(H(state),1280t), and all future observations together add at most 768 conditional bits after the first rate. For uniform initial state each marginal is uniform and the total correlation (sum of marginal entropies minus joint entropy) is at least 1280t−2048, hence at least 512 bits for two blocks. For a q-bit first prefix the corresponding remaining entropy ceiling is 2048−q for q≤1280. These bounds describe information, without specifying any efficient predictor. Finite permutation trajectories are periodic from their start. Reading a shorter output takes the same initial bytes because output length never enters the permutation. No ideal-permutation premise is used.

## K11-05 | First-chi substitution counts

Exact finite proof with K10-01/02 definitions. For equal final lengths and arbitrary common pre-absorption states the newly attained minima are 24 at 33–40, 22 at 41–56 and 21 at 57–64. The complete current table follows.

| Bytes | Initial zero | Arbitrary common state |
|---|---|---|
|1–8|67,65,64,63,62,61,61,60|57–68 bounds|
|9–24|25|25|
|25–40|24|24|
|41–56|22|22|
|57–64|21|21|
|65–72|14–21 bounds|14–21 bounds|
|73–88|12–21 bounds|12–21 bounds|
|89–120|11|11|
|121|8|8|
|122–152|6|6|
|153–159|5|5|

The first row bounds follow from K10's local minimum and two operations per cell on a 34-cell direction. Other inherited rows use K10-01/02 and K05-05. Empty equal pairs cannot differ. Unequal lengths remain separate. In particular K10-02 gives 12 at m=88–95 for 8≤n<m and at least 12 for smaller n. K07-04's fixed-direction tests do not exclude alternative differences.

Write U for rate XOR occupying columns 0,1 and T=theta(U). Nonzero parity of either column forces every row of T active through exterior column 7 or 2. Each row is supported within 7,0,1,2. shift11 applies the K10 kernel enumeration to these four columns. For each row at one byte offset enumerate every possible cell mask of size b=6,4,6,6 respectively over reachable positions. Eliminate the 32 input bit images outside that mask and expand all nonzero kernel images. This includes every smaller mask by extension. Results contain 2818,781,9008,3579 images with local minima 7,4,6,7. Different slices occupy disjoint routed bits, hence cell masks unite. Of all shifted pairs fitting the caps only adjacent offsets survive, two pairs in row zero and 19 in row three costing ≥10 and ≥9. No three offsets are mutually adjacent on the eight-cycle. Thus rows together cost at least 24. Kernel work scales with binomial support counts plus expansion and four quadratic mask comparisons per row.

With zero parity T=U. two11 enumerates 65535 nonzero two-column byte values per row. The local cost for aligned differences p,q is one per occupied cell plus one if p differs from q and no u solves S(u) XOR S(u XOR p XOR q)=q. For one slice the row minima are 12,6,11,11. For multiple slices the minimum pair unions are 11,8,11,11. Three active rows therefore cost ≥28. A lone row cannot have zero column parities. Two rows must be identical in both columns.

For row pairs 01,02,03,12,13,23 the one-slice minima are 22,26,26,23,21,26. Grouping values by cell mask, test every mask pair at separations 1–4 using cyclic rotation. The packed mask reverses byte order, so the second value is placed at offset 8−j. Only adjacent slices allow union below 22. All qualifying value pairs (41,3,23 in pairs 01,12,13) cost at least 30. A third slice cannot fit. These are exact exclusions costing four quadratic comparisons per distinct mask set (at most 5553 masks) plus rescoring the survivors. Sentinel 999 means empty or unscored for single-row union tests.

Through length 40 only one lane of column one is available, so zero parity forces it zero and K10's length-32 bound applies. Through 56 pair 13 cannot use column one, again reducing that pair to the one-column bound. At 41 the repeated column-byte pair (2,2) in rows 0,1 attains 22. At 57 the pair (117,90) in rows 1,3 attains 21. Witnesses use respectively 15 and 19 raw bytes, 13 and 15 occupied cells. Full target ranks 32 and 72 for jointly cancelling first S inputs allow arbitrary common offsets and longer prefixes. The saved padded pairs were checked by actual scalar chi output byte weight, exact by S bijectivity.

For 65–72 any nonzero column two has nonzero parity, forcing all four T rows via column three. Each has a slice in at most five columns, so branch nine and the K02-02 routing bound give 4+2+4+4=14. Through 88, if a row vanishes the K10-02 three-column argument forces endpoint parities zero and two or more rows cost at least 12. A single active row could occupy only interior column one, forcing a nonzero rotated copy in U lane 11, unavailable through 88. Hence the stated lower bounds. The length-57 witness supplies both upper bounds. The cell table alone would not establish the operation table.

## K11-06 | Scalar assurance

Finite verification and source review. assurance11 reconstructs padding as zero extension to the next strictly larger multiple of 160 followed by XOR of 06 at the first spare byte and 80 at the last. At remainder 159 those combine to 86. At exact multiples an entire new block is necessary. This agrees with the source mask (255 for remainder below 159, zero otherwise). A separate model04 implementation with Python SHAKE constants computes absorption and squeezing. All 4251 comparisons pass for lengths 0–320,479–481,639–641 and output lengths 0,1,32,159,160,161,319,320,321,479,480,481,640. Inputs are SHAKE128 of ASCII 11 and the length as two little-endian bytes. No invalid pointers were tested.

For zero, all ones and each of 2048 unit states, scalar round counts −1 and 0 return the input, 9 clamps to 8 and agrees with model04. Model forward after inverse10 and inverse after model forward both return the input. These tests supplement algebraic inversion, without exhaustive functional equivalence. Additions are unsigned modulo 2^64, shifted operands are unsigned and reverse pressure must undo the second addition first using the updated first word. Scalar rotate helpers mask the count and handle zero separately. No undefined-behavior sanitizer diagnostic occurred in the instrumented runs. This does not check every path, compiler, threading schedule or API misuse.

The byte views of Keccak lanes and the sponge state depend on native word layout. Constant assembly later explicitly decodes little endian, which does not undo a changed SHAKE byte layout. Reproduction assumes little endian, 8-bit bytes, the source execution character encoding for the domain including its trailing space, GCC alignment support and POSIX once initialization. The scalar permutation initializes constants, while direct rc_get requires caller initialization and valid indices. No big-endian equivalence claim is made. The experimental binaries are checks, with no changes to either original file.

## Reproduction and evidence

From the workspace root run the following on little-endian x86 with POPCNT. The runners regenerate their named evidence. Preserve old copies separately if needed.

    bash experiments/run11.sh
    bash experiments/activity11.sh
    sha256sum -c SOURCE_MANIFEST.sha256

GCC and G++ 13.3.0, Python 3.12.3. The runners contain the complete compiler flags, workspace temporary directory and execution order. run11 uses check11.so built with GCC -O2 and undefined-behavior sanitizer with recovery disabled. The Python scripts reuse the campaign's verify10, base08 and check04 definitions by explicit source prefixes. The inverse and model are experimental. Activity uses separate -O3 builds activity11.so, scalar11.o and two11. No solver, random seed, early timeout or search limit. Scripts ran individually with the same flags during development. Timings in logs are observed wall times.

| Experiment under experiments/ | Certificate under evidence/ | Time log under logs/ |
|---|---|---|
|degree11.py|degree11.txt|degree11.txt, 77.026 s|
|extend11.py|extend11.txt|extend11.txt, 58.325 s|
|assurance11.py|assurance11.txt|assurance11.txt, 19.320 s|
|decoder11.py|decoder11.txt|decoder11.txt, 0.442 s|
|two11.cpp and shift11.py|two11.txt and shift11.txt|activity11.txt, 10.958 and 6.430 s|
|standalone shift11 rerun|recheck11.txt|recheck11.txt, 6.481 s|

The initial shift check used the earlier campaign helper definitions and check10 build. The standalone version duplicated the needed definitions and rebuilt the same scalar helpers. Byte comparison was identical. logs/sections11.txt is an intermediate copy of report sections. For ANF, n2^(n−1) vector XORs and 2^n evaluations suffice before elimination. The largest raw table occupies 64 MiB plus Python overhead and checksum copies. Rank elimination on N rows of w bits costs O(Nw²) bit operations with O(w²) pivot bits. Decoder membership tests reuse pivots. The inverse implementation shares field conventions and the model shares constants with prior checks. This limits implementation independence.

## Assessment, priorities and integrity

The strongest new global exclusion is the quotient bound through 14. The one-byte decoder and the two-byte degree profile demonstrate the danger of transferring claims between domains. The evidence gives no eight-round security-work estimate. Priority order is to investigate larger nonlinear quotients and unrestricted masked degree, tighten capacity multiplicity and squeeze ambiguity, then close the 65–88 and unequal activity gaps. No earlier permanent entry needs correction.

Both original fingerprints passed before and after execution.

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only explicitly named scalar sources, campaign artifacts and normal local tool dependencies were used. All research files and compiler temporary storage stayed within the workspace. No new isolation incident. The Iteration 01 line-count glob remains a historical limitation because extra matches could not be excluded. No unauthorized information was observed.
