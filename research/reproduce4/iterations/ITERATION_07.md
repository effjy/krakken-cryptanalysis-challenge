# Iteration 07 | Composition, observation and restricted domains

## Executive summary

The exact maximum point probability for the K01 32-bit projected XOR after one complete round is **3/16**, over nonzero fixed differences and uniform unrestricted bases. This rules out any nonzero deterministic whole-round XOR transition. It also supplies a high-probability projected event. Its specific input XOR changes 107 capacity bits. The proof uses independent uniform inputs to the first chi cells, a premise unavailable in general for padded messages.

Four more unequal-length intervals now have attained first-chi cell minima. On fixed minimizing directions, changing the shorter length can change whether the best local substitution count is attainable. A fixed-word arithmetic theorem and a separate butterfly order calculation illustrate how strongly component properties depend on the surrounding maps.

Use zero-based little-endian lane, byte and bit indexing. L denotes theta through pi, C paired chi, B butterfly, and P pressure including its rotations. All XOR differences compare two evaluations with identical round constants. Absorption comparisons concern a common prior state, valid buffers and positive output length. The source hash always uses eight rounds. No new eight-round distinguisher follows.

## K07-01 | Exact one-round projected differential maximum

Let Q extract bit (11,18,11,30)[i mod 4] of output lane 7i mod 32 into bit i, for 0≤i<32. Let R be a full single round. Then

    max over d≠0 and z of Pr_X[Q(R(X) XOR R(X XOR d))=z] = 48/256,

where X is uniform over all 2048-bit states. This is a point probability on a specific projection. It does not quantify the probability of a full 2048-bit output XOR. The latter is bounded above by the former.

**Composition.** Undoing routing and rotations in Q selects the two low arithmetic bits per word pair. For pre-pressure words A,B these are A₀ XOR B₀ XOR B₁₇ and A₀ XOR B₁₇. Constants cancel. Consequently the projected difference is a binary linear image of the chi output difference. experiments/composition07.py builds its 2048 columns from original scalar B, P and routing, with 256 additional composition checks. Every nonzero S derivative has affine dimension eight by direct centered elimination. The individual odd-byte projection ranks are 3–6. No odd byte is invisible.

By L bijectivity the cell bases are mutually independent and uniform. Within one cell with aligned inputs a,b, put u=a XOR b and v=b XOR S(u). These are independent uniform bytes by invertibility. For fixed input XOR p,q, put h=S(u) XOR S(u XOR p XOR q). The odd output XOR is the S derivative at v with direction q XOR h. The even projected contribution is fixed once h is given.

For each cell let T be the projected map on the odd byte and let m(e) be the largest count of a single T-projected S derivative value over all 256 v at direction e. Set m(0)=256. The script computes all 128×255 nonzero-direction histograms. If p=q≠0, h=0 and the largest count across cells and directions is 48. If p differs from q, the distribution of h has one count four and 126 counts two by K01-03/K05-01. For any specified target, conditional counts are at most m(q XOR h), including the degenerate direction zero. Thus among 65536 bases the event count is at most twice the sum of the 127 largest m entries plus twice the largest entry. The maximum of these upper bounds across cells is 11712, below 48×256. This bound need not be attained. For multiple active cells, conditioning on every other independent cell only translates the target. Their XOR cannot have a larger atom. Every nonzero d activates some cell.

**Witness and checks.** Set L(d) to byte 244 decimal at offsets 206 and 206 XOR 36, zero elsewhere. The maximizing target is 0xff00ff00. experiments/witness07.py inverts pi and rho by powers and uses M^7 times (M^8)^254, since M^8 is a nonzero field scalar. Theta is self-inverse. Forward verification confirms the saved d in evidence/witness07.txt. Varying both aligned base bytes together through all 256 values fixes u=0 and enumerates v uniformly. Full original one-round calls give 48 hits. This finite cross-section attains the uniform count because p=q and the event depends only on v. An initial attempted check varied only b while fixing a=0. Then v=b XOR S(b) need not be uniform. That check failed and its log is preserved. It does not contradict the uniform-base theorem.

**Test interface.** With saved d choose a uniform unrestricted X and query X and X XOR d. Accept on the target above. This needs two full-state observations, O(1) state buffers and 32 extractions. Preprocessing from scratch for the witness uses a fixed number of inverse layer evaluations. The maximizing search costs O(128×256³) or less in byte operations, using the stored 255×256 derivative table and projected histograms. The nonzero target has uniform random permutation probability 2^2016/(2^2048−1) and independent-string probability 2^−32. The specified simple uniform test succeeds with probability 3/16 on the reduced construction. The test requires bits outside both 256- and 1280-bit prefixes. The direction cannot arise from a common-state block change. The maximum is not a claim about adaptively conditioned bases, other projections or a product across rounds.

## K07-02 | Analytical criterion for pressure with one fixed word

For width n≥2 let A_c(x)=x+c modulo 2^n. Use t equal to the number of trailing zero bits of c, setting t=n for zero. Define admissibility of XOR α by

    t ≥ n−2  or  (α mod 2^(n−1)) < 2^t.

This is necessary and sufficient for A_c(x) XOR A_c(x XOR α) to be constant on all x. The constant is A_c(α) XOR c.

For t≥n−2 only an addition on the top two bits remains. This is binary affine since its only internal carry is the low variable bit times a constant. Otherwise admissible flips change only untouched low bits and possibly the top bit. For necessity, carry into the top bit is the indicator of a terminal interval of length c mod 2^(n−1) in the lower half-word domain. Its XOR derivative must be constant. Complementation would require half the domain, impossible for t<n−2. Thus the interval must be preserved. It consists of whole blocks of size 2^t, with an odd number of blocks. Any nonzero XOR on the block index pairs all indices without fixed points, so cannot preserve an odd-sized subset. This proves necessity. experiments/arith07.py exhausts all constants, directions and bases for widths 2–7, O(2^(3n)) worst case.

For scalar pressure fix the second input word b, allow every a and change only a by α. Use width 64. Put c=b XOR (b>>17). The **joint** output XOR is constant precisely when α is admissible for c and, with δ=A_c(α) XOR c, the mask δ XOR (δ<<31) truncated to 64 bits is admissible for b. The first condition is necessary from the first output. When it holds, u=a+c runs over all words and u XOR (u<<31) also runs over all words by triangular inversion. Its difference is the specified mask, so the second criterion applies exactly. Rotations do not affect constancy. For example b=0 admits all α, whereas b=1 admits only zero and the top-bit mask. The script checks accepted unit directions for eight b values on 67 deterministic bases each against scalar pressure. This supplements the proof. It is not a classification when b varies or when only the second output is observed. K06-02 used different quantifiers.

## K07-03 | Exact unequal-length cell minima

For final lengths n<m the XOR U has highest nonzero byte 06 at offset m and is otherwise arbitrary below it. This follows from the two padding positions, including their coincident case at 159. Choose the shorter message zero, then read the first m bytes of U XOR its padded block as the longer message. This realizes each witness for every n<m.

| Larger remainder m | Minimum active cells | Status |
|---|---:|---|
|1–7|39|K06-04|
|8–15|16|K06-04|
|16–23|17|K06-04|
|24–31|18|K06-04|
|32–39|32|New, attained|
|40–47|14|K06-04|
|48–63|15|K06-04|
|64–71|≥14|Open|
|72–87|12|New, attained|
|88–95|8|New, attained|
|96–119|≥8|Open|
|120–127|7|New, attained|
|128–152|≥6|Open|
|153–159|5|K05-04|

Write T=theta(U) and use the byte slice j=m mod 8. Restricting T to that slice before M cannot increase the active-cell count, since the remaining slices enter disjoint bit positions. Rotation alignment permits two same-slice lanes per cell only in row 1. The original source prefix verifies all 40 new witnesses in evidence/domain07.txt.

**32–39.** Let x_y be the column-zero bytes at j, p their XOR and h the next cyclic parity bit entering by right rotation. The four T bytes in columns 0,1,2,7 of row y are x_y XOR 6, (p>>1) XOR (128h) XOR (6 if y=0 else 0), 3, p. The 06 delimiter has zero bottom bit so contributes no outgoing spill. For fixed p,h compute each row's cell cost for every x_y. Minimize rows 0,1 for each common XOR r and rows 2,3 for XOR r XOR p, then minimize their sum over r. This includes all feasible assignments, even allowing h free. Minima by (h,p parity) are 32,32,33,33 in lexicographic order. All four x_y=5 and no other free bytes attain 32. The C implementation uses 512 choices of p,h and two 256² pair scans per choice. evidence/bound07.txt records successive improvements.

**72–87.** With all four rows active the K06-04 bound is 14. Three active rows cost at least 15. With a missing row T is confined to columns 0–2 and its endpoint parities vanish. Just one active row would populate all four U words in column 2, contradicting absent lane 11. For two active rows i<k, their T triples at j have form (a,b,c),(a,r,c). Inverse theta gives U column 2 by XORing the same right-rotated column 1 parity into every row. Since U row 3 there vanishes, that common word is zero if k≠3, and the T column 2 word otherwise. Hence the nonzero 06 at the top position forces c=6 in either case. The byte b XOR r is either 0 or 1 when k≠3 and 12 or 13 otherwise, allowing the unknown bottom bit. Scanning all six row pairs, both possibilities and 256² a,b choices gives a minimum of 12. The relaxation ignores additional row restrictions, which is safe for exclusion. Equal triples (14,2,6) on rows 0,1 or 1,2 attain 12 for the two respective intervals. The original exploratory scan assigned c=0 when row 3 was absent. A scalar witness assertion exposed the mistake. It is the common XOR word that vanishes in that case. The final calculation uses c=6 throughout.

**88–95.** K05-04 excludes fewer than eight cells. T confined to row 1 column 1 with byte 12 at j attains eight.

**120–127.** With all rows active T has at most six columns, so every active slice has at least three lanes and the cell count is at least 11. If a row is absent T is confined to columns 0–3. Two or more active rows cost at least 5+3=8. A single row must vanish at both endpoints. Then U column 3 is the rotation of T column 2 repeated in every row. Its top byte forces T column 2 at j to be 12 or 13. Scanning the other byte of T column 1 across all four rows gives minimum seven, attained by row 1 with column 1 zero and column 2 byte 12. The scan uses 2048 choices. These are cell counts only.

## K07-04 | Exact feasibility of local operation minima on 40 fixed directions

Restrict to initial zero state and the specific 40 differences above. For cell XOR p,q the first substitution changes if p≠q. The second changes unless S(u) XOR S(u XOR p XOR q)=q for the first base input u. Each active cell costs at least one. Count a second operation for every cell with p≠q for which cancellation is impossible. To attain this local lower bound all remaining cancellable cells must simultaneously take values in their respective solution sets.

For each n<m, the shorter base has n free bytes and a known padding offset. Project L onto the first-input XORs of the cancellable cells. Incremental binary elimination of its first 8n columns tests membership of each target tuple translated by padding. Every successful solve is checked by both original scalar prefixes and chi, counting changed output bytes. Each absent solution excludes only the local bound at that n and fixed U. There are at most 256 tuples and 64 projected bits per case. Work per direction is one insertion per free bit plus at most 256 reductions per length. No random search is involved.

| m | Cells | Local operation lower bound | Actual count at n=0 |
|---|---:|---:|---:|
|32–39|32|56|64|
|72–79|12|22|24|
|80–87|12|21|24|
|88–95|8|12|15 at 88, otherwise 16|
|120–127|7|10|14|

For instance at m=32 the bound 56 is impossible for n=0–16 and attained at every n=17–31 for this witness. evidence/ops07.txt gives m, cell count, local bound, empty-base cost, cancellable cells, tuple count, result frequencies and excluded n values. A cell minimum need not minimize operations. This experiment does not optimize over other U, compute the exact next attainable cost in failed cases, or impose arbitrary chaining states.

## K07-05 | Additional question on butterfly order and composition

I selected the order of B because repeated linear mixing can have short cycles despite substantial single-pass diffusion. The relevant falsification check is whether its fixed space describes even a simple composition with the input prefix.

The exact order of B is 192. Dimensions of ker(B^k+Id) at k=1,2,3,6,12,24,48,64,96,192 are respectively 10,20,32,64,128,256,512,640,1024,2048. Identity at 192 and failure at both 192/2 and 192/3 suffice by divisibility. The model applies each power to the low bit of every lane. All other columns follow by simultaneous cyclic rotation, which commutes with every butterfly XOR and rotation. Full binary elimination then gives the dimensions. The independent model's B and L basis equivalence was established in K04-03. Cost is 32 times the sum of the tested exponents in butterfly evaluations and ten eliminations in dimension 2048.

L alone has fixed dimension one. Both BL and LB have dimension three, consistent with conjugacy by invertible L. Thus the fixed-space dimension of B does not persist even in this linear composition. BL omits chi. Neither it nor repeated B is a scalar round. These calculations do not establish the order or cycle statistics of the eight-round permutation.

## Critical review of the 27 earlier entries

This is a scope audit, not a rerun of every prior certificate. The campaign ledger contains 5+4+3+5+6+4 entries before this iteration.

| Findings | What survives scrutiny | Limitation most relevant to interpretation |
|---|---|---|
|K01-01, K01-02|Round bijectivity and optimal branch number of a fixed slice|Neither entails a hash collision bound or an inter-round activity bound.|
|K01-03, K01-04, K01-05|Exact local counts and one projected family with finite later exclusions|Projecting and aggregating outcomes changes probabilities, as K07-01 demonstrates. Later exclusions concern the specified masks and inputs.|
|K02-01, K02-02|Exact common-state support rules and separately attained minima|Identical prior states are essential. The three minima refer to different quantities.|
|K02-03, K02-04|A support relaxation and a conditioned carry prediction|The relaxed rank need not be the actual span. The base-selection cost and observation length matter.|
|K03-01, K03-02, K03-03|Arithmetic inversion on visible pairs, family-specific affine exclusion and a two-round support test|The two-round witness changes 391 capacity bits. Its input model remains the largest obstacle to a hash interpretation.|
|K04-01, K04-02|Exhaustive inversion formula and padding classification|A common field does not make the byte linear map a field multiplier. The padding controls cover selected messages.|
|K04-03, K04-04, K04-05|Independent rank checks, exact affine dimension 1957, projected dual certificate|Full affine span does not imply uniformity. The 91st bit is outside the rate. A visible inverse-layer test reuses information from the same outputs.|
|K05-01, K05-02|Exact trace criterion and commuting equation|An equation on a subspace need not persist under composition.|
|K05-03, K05-04, K05-05|Complete small-support classification and exact specified populations|Lower bounds outside the enumerated domain require separate witnesses. K07-04 shows how padding restricts local feasibility.|
|K05-06, K06-02|Full universal prefix criterion after extending the shift analysis|K07-02 gives a different answer for fixed b. Neither solves general message-conditioned arithmetic.|
|K06-01, K06-03, K06-04|Strong nonpreservation result, independent small-support check and all equal cell minima|Failure of this particular invariant cannot exclude others. Unequal supports require extra equations.|

The strongest complete-construction conclusion remains scalar permutation bijectivity. The strongest reduced-depth test remains K03-03 under unrestricted input. K07-01 establishes a sharp projected differential maximum for one round, with no successive-round independence assumption. A fixed-predicate ideal probability is not a work estimate for attacking a public hash. There is neither an established eight-round hash break nor evidence sufficient for a security guarantee. No earlier permanent entry required correction.

## Reproduction, evidence and limitations

From the workspace root with Python assertions enabled run

    { time bash experiments/run07.sh; } > logs/replay07.txt 2>&1

Python 3.12.3 and GCC 13.3.0. Shared build -O3 -shared -fPIC -pthread and standalone scan -O3 -pthread. The final run used 19.461 seconds wall, 19.305 user and 0.104 system. Peak memory was not measured. All searches are deterministic with fixed bounds or stop at the first feasible tuple. SHAKE128 of the index generates reproducible test bases. No solver, external seeds or unfinished computation. The scripts load campaign definitions from experiments/short06.py, experiments/stability06.py and experiments/check04.py and compile experiments/model04.c alongside the unchanged source. The derivative search, inverse witness and arithmetic checks also call original scalar functions. No constant-time claim is made for the models.

New implementations are experiments/run07.sh, experiments/bound07.c, experiments/domain07.py, experiments/ops07.py, experiments/composition07.py, experiments/prob07.py, experiments/arith07.py and experiments/witness07.py. Generated binaries are experiments/check07.so and experiments/bound07. Evidence files are evidence/bound07.txt, evidence/domain07.txt, evidence/ops07.txt, evidence/composition07.txt, evidence/prob07.txt, evidence/arith07.txt and evidence/witness07.txt. logs/run07.txt records the successful run. Exploratory logs are logs/bound07.txt, logs/pair07.txt, logs/verify07.txt, logs/checkpair07.txt, logs/finalprobe07.txt, logs/pilot07.txt and logs/witness07.txt. The early pair and verification outputs are superseded by the corrected c=6 reduction. The report, cumulative ledger and map complete the record.

## Ranked priorities for Iteration 08

1. Determine what replaces K07-01 when first-chi inputs are correlated by the padded rate domain.
2. Resolve unequal cell minima at larger lengths 64–71, 96–119 and 128–152.
3. Optimize actual substitution counts across all admissible differences, including non-cell-minimizers.
4. Test joint arithmetic identities for base populations where both input words vary dependently.

## Integrity and isolation

Initial and final SHA-256 checks against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only the original scalar files and campaign artifacts were consulted. Source access used explicit filenames. Compiler temporary storage and generated artifacts remained within the workspace. No external services, directory searches or unrelated research environments were used. No new isolation incident occurred. The initial Iteration 01 line-count glob remains a historical uncertainty about possible additional matches, with no unauthorized information observed.
