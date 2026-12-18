# Iteration 08 | Probability, common invariant spaces and unequal final blocks

## Executive summary

The one-round K07-01 point-probability upper bound transfers to all 2,424 listed fixed differences at their shortest available uniform equal-length prefixes and above, including examples with correlated cells. This does not establish a maximum over arbitrary padded differences. Independent marginal uniformity is insufficient. The two linear layers have exactly nine simultaneous binary invariant subspaces. Their common linear symmetries can also be classified. The nonlinear and arithmetic layers eliminate most of these properties. Thirty-three more unequal-length cases have attained cell minima.

All indices are zero based. Bit and byte notation follows the little-endian scalar implementation. L denotes theta through pi, C chi, B butterfly, P pressure and Q the K01-04 selection of one routed bit per lane. Specifically bit i of Q reads bit (11,18,11,30)[i mod 4] of lane 7i mod 32. Q uses the full output state. These are local or reduced observations. The original positive-length scalar hash uses eight rounds per permutation.

## K08-01 | Analytical probability transfer and exact rank certificates

For fixed nonzero XOR d, let K be the active aligned cells of L(d), where flat even-column byte k pairs with k XOR 36. Only the base bytes in those cells influence the projected one-round difference. This follows from cell locality and the binary linear map from chi output differences to Q through B and the low arithmetic bits. In particular, it does not require the full pressure map to be linear.

**Populations.** A uniform unrestricted 2048-bit base remains uniform after L. For a fixed prior state and uniformly sampled n-byte base message, the first input is uniform on a translated binary space of dimension 8n. Padding and the prior state contribute only a translation. The partner is obtained by XOR d, not an independent sample. For two independent equal-length uniform messages, conditioning on their XOR gives precisely this coupling. Without conditioning, probabilities are mixtures over directions, including zero unless distinctness is required. For unequal final lengths n<m at fixed admissible XOR, there are 256^n possible shorter bases. Independent uniform sampling conditioned on that XOR makes them uniform, with the longer message determined. Here n, not m, governs the free dimension. A distribution over lengths requires its own weights.

Let r(J,n) be the binary rank of the first 8n input columns of L restricted to the two bytes per cell in J. The observed base is uniform on a translate of an r-dimensional image, since all fibers have equal cardinality. A single cell is uniform iff its rank is 16. The joint base is uniform on the entire cell product iff r(K,n)=16|K|. More generally independence of the cell variables is equivalent to joint rank equal to the sum of marginal ranks. Given all the other active cell values, the remaining cell k is uniform on an affine fiber of dimension

    r(K,n) − r(K without k,n).

This is rank-nullity on the kernel of the other observations. Rank 16 here permits the K07-01 single-cell argument without any mutual independence assumption on those other cells. All their projected contributions are fixed under this conditioning. The result survives averaging over their values.

**Finite results.** The program builds the L rows from 1280 unit inputs to the original scalar prefix. Every cell individually has rank 16 at n=32, hence at every longer prefix. At n=16 there are 16 cells of rank 10 and 112 of rank 16. At n=1 there are 66 cells of rank zero. The following uses every direction in evidence/list05.txt. Shortest means the last nonzero byte index plus one. Prefix 160 refers to a complete free absorption block, not a final remainder.

| Cells | Directions | Shortest joint rank | Full-rate rank | Uniform cells conditional on all others at shortest |
|---|---:|---:|---:|---:|
|4|8|64|64|4|
|5|2384|80|80|5|
|6|8|92|96|1|
|7|8|96|110|0|
|7|8|97|112|0|
|7|8|106|112|0|

Consequently the full K07-01 projected law for each of the four- and five-cell differences is identical to that direction's unrestricted law. In particular every specified point has probability at most 3/16. The six-cell cases have the same bound by conditional isolation, without asserting equality of laws. Full conditional rank persists under adding input columns. The eight seven-cell cases with rank 110 at full rate demonstrate exact dependence: every individual cell is uniform but only 2^110 of the 2^112 base tuples occur for each fixed translation.

For any fixed admissible direction at n≥32, a specified **whole chi difference** has probability at most 1/64 by containment in the event for any one active cell and K01-03. The same applies after invertible B. One cannot multiply marginal probabilities without a joint argument, or carry that particular bound through nonlinear P by bijectivity alone.

## K08-02 | Exhaustive conditional bounds for dependent seven-cell examples

For each of the remaining 24 listed directions choose a cell maximizing the conditional dimension at the shortest prefix. First eliminate the rows for the other six cells. Append the 16 rows of the chosen cell tagged by 16 unit bits. Dependencies give independent binary checks on this cell's two bytes when the other six cells are fixed. The number of checks is verified against a separate rank difference. Their syndromes index all affine translates, including any unattainable ones.

For every one of the 65536 byte pairs in that cell, compute its aligned chi output XOR using the header S table. Apply its two projected byte maps built from scalar butterfly, pressure and routing unit images. Count by syndrome and projected XOR. For a fixed syndrome the denominator is 2^dimension. The remaining six cells only translate the target. Thus the largest count divided by that denominator bounds any specified total projected point. The same bound holds for longer uniform prefixes because their conditional spaces contain the earlier direction space and are disjoint unions of its equally weighted cosets.

| Highest nonzero byte value in d (decimal) | Directions | Conditional dimension | Largest count across eight directions | Point upper bound |
|---|---:|---:|---:|---:|
|1|8|12|42|42/4096|
|8|8|13|104|104/8192|
|16|8|15|258|258/32768|

These are upper bounds, not attained joint probabilities. The verifier covers 24×65536 inputs plus the rank work, using one histogram at a time. evidence/rank08.txt records each chosen cell, check masks, dimensions and counts. Together K08-01/02 cover the listed directions for equal final lengths from their shortest prefix through 159 when available and for complete blocks at 160. They do not automatically cover an unequal pair with fewer free bytes.

**Counterexamples to broader transfer.** At shorter length zero, a fixed unequal-length difference determines the entire pair. A point then has probability one. Within the K02-04 five-input-conditioned family the first chi difference is fixed, so Q is deterministic even though the corresponding uniform base has full joint rank. For an arbitrary conditioning event of probability p>0 a valid prior bound b gives at most min(1,b/p), absent further information. The 3/16 unrestricted maximum is not a distribution-free statement or a work factor. No new oracle protocol is needed for these bounds.

## K08-03 | Exact joint invariant-space classification

Let V be the 2048-dimensional binary space, S the simultaneous rotation of all 32 words left by eight bits and N=I+S. Here S denotes rotation only. Each word consists of eight cyclic byte positions with eight bit planes. On each plane the rotation is the eight-cycle, with cyclic polynomial X^8+1=(X+1)^8. Hence N has 256 chains of length eight. Write V_j=ker N^j=im N^(8−j) for 0≤j≤8, of dimension 256j.

**Theorem.** The only binary subspaces invariant under both L and B are these nine V_j. No assumption of invariance under S is needed.

L commutes with S because theta uses rotations and XOR, M acts identically on each byte offset, and rho and pi commute with simultaneous rotation. B does too. This proves preservation of every V_j. The script also checks commutation and the original scalar L and B on all binary basis vectors.

The remaining proof uses two finite certificates. L and its transpose each have a one-dimensional fixed space. Starting with the nonzero right fixed vector, close its span under both L and B by adding independent images until no new vector is added. Dimensions grow through 1,2,4,8,16,32,64,128,255,256 and stabilize. The dual process with the two transposes grows through powers of two to 256 and stabilizes. Both fixed vectors are fixed by S or its transpose since the corresponding commuting map is invertible and the fixed line is unique. Thus the closures are precisely V₁ and ker Nᵀ. Their full binary representatives are recorded in evidence/linear08.txt.

On V/NV the dual fixed functional and its orbit therefore span the entire dual. Every layer V_j/V_(j−1) is isomorphic to this same representation via N^(8−j). Take any nonzero common invariant W and the least j with W contained in V_j. If L+I were injective on W, it would be surjective there. The induced top-layer fixed functional would vanish on W, since it annihilates every (L+I)w. Its whole dual orbit would vanish there by invariance, contradicting the nonzero image of W in that layer. Hence W contains the right fixed line and therefore V₁. Now NW is a common invariant with least layer j−1 for j>1. Inducting gives NW=V_(j−1). The kernel on W is V₁, so dimension forces W=V_j. This proves completeness without searching all subspaces.

In particular no assumption that the pair acts irreducibly on V is valid. The attempted full-space closure stopped at 256. The proper quotient layers are irreducible by the theorem. The computation uses elimination on 2048-bit vectors and two breadth-first spans. Each accepted basis vector requires two images. Transposes are formed explicitly.

## K08-04 | Exact orders of L, B and the linear compositions

For operator products the rightmost map acts first. The orders on V are

| Map | Order |
|---|---|
| B | 192 from K07-05 |
| L | 64 × (2^113−1) × (2^137−1) |
| BL and LB | 32 × (2^250−1) |

BL and LB are conjugate by invertibility. Neither expression includes chi, arithmetic or round constants. In particular the order of the product need not be obtained by multiplying or taking the least common multiple of the factors' orders.

**Certificate.** On the repeated-byte space V₁, compute each unit vector's first binary dependence under successive powers. The least common multiple of those annihilators is the minimal polynomial. A degree-256 result allows early termination by dimension. In evidence/orders08.txt hexadecimal digits encode polynomial coefficients with the constant term at the low bit. Repeated squaring and gcd with X^(2^d)+X strip irreducibles by increasing degree d, removing multiplicities. At each recorded nontrivial degree the square-free gcd has degree d itself, proving a single irreducible because all smaller degrees are already removed.

For L the degree-256 minimal polynomial has factors (X+1)^6 and one each of degrees 113 and 137. It equals the characteristic polynomial. For BL the minimal polynomial has (X+1)^3, X²+X+1 and one degree-250 factor. Its degree is 255. The extra characteristic factor must be X+1 by invertibility. The eight equal quotient layers make the full characteristic polynomial the eighth power of the layer characteristic polynomial.

Modulo each large irreducible, the order of X divides 2^d−1. The script verifies exact integer products, recursively proves primality of the supplied factors by Lucas witnesses using the full factorization of each predecessor, and tests removal of each prime by modular exponentiation. The three orders are 2^113−1, 2^137−1 and (2^250−1)/3. The latter quotient is coprime to three, and the quadratic supplies order three. The first two orders are coprime by gcd(113,137)=1. The logs contain the integer factors, witnesses and modular orders.

In characteristic two the power-of-two multiplier is the smallest power of two covering the largest elementary-divisor exponent. This follows by raising a square-free annihilator to powers of two. L has multiplicity 48 at one and full-space fixed dimension 32 for L^32. Thus exponent 32 is insufficient and 64 suffices. BL has multiplicity 32 at one and fixed dimension 31 for (BL)^16. Hence 16 is insufficient and 32 suffices. These dimension tests isolate eigenvalue one since X^(2^k)+1=(X+1)^(2^k). Other factors have multiplicity eight.

The program uses at most 256 cyclic eliminations on 256-bit vectors per map plus two full 2048-column power tests. Integer factor discovery was exploratory. A combined direct factor command was interrupted, and a three-second individual probe for 2^137−1 timed out. A candidate divisor 32032215596496435569 divided it exactly. Its primality and that of the quotient were independently certified along with all other factors. No timeout is used as evidence. An optional symbolic algebra package was unavailable, so the polynomial operations use explicit binary arithmetic.

## K08-05 | Additional question: which shared linear symmetries survive nonlinear layers?

A common invariant subspace need not be the fixed space of a symmetry. I therefore asked for all binary linear endomorphisms commuting separately with L and B, and then tested the extra restrictions imposed by C and P. This addresses a possible route from the linear classification to the real round.

**Theorem.** The simultaneous linear commutant consists precisely of the 256 polynomials in N of degree below eight, equivalently all XOR combinations of the eight byte rotations. To prove this, let T commute with L and B and be nonzero. Its image and kernel are common invariant spaces. By K08-03 they are V_j and V_(8−j) respectively. The map N^(8−j) has those same spaces. Both induce isomorphisms between the top quotient and V_j/V_(j−1), since the preimage of V_(j−1) has dimension 1792 and is the unique such common invariant. These induced maps agree: the layer representation is isomorphic to V₁, on which a commuting automorphism fixes the unique nonzero L-fixed vector and hence its entire spanning orbit. Subtracting N^(8−j) strictly reduces image dimension. Induction proves the assertion, with independence of the eight powers from nilpotency index eight.

Exactly eight of those maps commute with C: the individual rotations. They commute by bytewise substitution and alignment. Every even-weight sum fails at zero because C(0) is nonzero and repeated across each lane. Every odd sum with at least three terms fails by placing bytes 1 and 2 at two contributing offsets of lane zero and leaving other entries zero. The first even output compares Sbox(3) to Sbox(1) XOR Sbox(2) XOR Sbox(0), which differ. All 248 exclusions were checked. Of the eight rotations only identity also commutes with pressure. Scalar counterexamples for the seven others use a single set bit in lane two. This is a statement about **separate commutation**, not a classification of symmetries of the composite round.

For j=1,2,4 the spaces V_j are periodic-word spaces preserved by chi because N^j=I+S^j. For j=3,5,6,7 explicit chi counterexamples occur at deterministic index zero. Pressure and the first complete round difference against zero fail preservation at index zero for all seven proper nonzero spaces. The test vectors are N^(8−j) applied to the 256-byte SHAKE128 expansion of a two-byte little-endian index. The script checks up to 256 vectors per case. A single counterexample disproves universal preservation. Absence of a sampled failure alone would not prove it. Chi preservation for periodic inputs is a state-set statement, not differential closure about arbitrary bases.

## K08-06 | Exact unequal-length minima for 33 further lengths

Fix final remainders n<m with identical prior state. U is their nonzero padded XOR with highest nonzero byte 06 at offset m. Conversely every such U is attainable for every n<m by taking the shorter message zero and reading the first m bytes of U XOR the shorter padded block. We count paired cells touched by L(U) immediately before chi, not operations. Lower bounds apply to every base and witnesses give actual pairs.

| Larger remainder m | Attained minimum | Rows used for witness |
|---|---:|---|
|104–111|11|0,1|
|112–119|10|1,2|
|136–143|9|0,1|
|144–151|8|1,2|
|152|6|1|

Write T=theta(U), Z=MT and s=floor(m/32). A row is active if its eight words are not all zero. M is invertible. Work on the original byte slice j=m mod 8, before rho. Distinct slices cannot cancel bits in a rotated slot, so counting just one slice is a lower bound. As in K02-02 only row 1 can combine two lanes of one slice into a single cell. Each other row costs at least its lane count in every individual slice.

**Missing-row case for the first four intervals.** If a row is missing, its T row is zero. Then T is confined to columns 0 through s since the common theta word vanishes outside this range. Endpoint column parities at 0 and s vanish by applying inverse theta and inspecting the two outside neighbors. With one active row U column s would be a repeated word in all four rows, impossible because its last row is absent and it contains 06. With three active rows the branch property gives costs at least 5+5+3=13 for s=3, or 4+4+2=10 for s=4.

With two active rows i<k, their T endpoint words agree. At column s the common inverse-theta correction is the right rotation by one of the column s−1 parity. Since U row 3 is zero at that column, the correction is zero if k≠3 and equals the T endpoint word otherwise. Therefore on the top slice the endpoint in both active T rows equals 6. Their column s−1 bytes differ by 0 or 1 for k≠3 and by 12 or 13 for k=3. The low-bit ambiguity accommodates the neighboring slice. The two nonzero U rows of that column are i,k for k≠3 and their complement otherwise. Their later index must be the row containing byte m.

For each row, enforce the endpoint 6 and enumerate the allowed post-routing cell supports. Map each free input bit and the endpoint through the original M, rho and pi. Delete allowed output slots and solve the remaining affine binary system by tracked elimination. Enumerate all solutions on each support, including subsets. Store the minimum cost for each pair of first and penultimate bytes. Join two such tables on the common first byte and the allowed penultimate XOR. The caps for rows 0–3 are (7,5,7,7) at s=3 and (6,4,6,6) at s=4. A row exceeding a cap plus the minimum of the other row already costs at least 11 or 9 respectively. No better solution is omitted.

For top row 1 the possible active pairs are 01 and 23. For top row 2 they are 02,12,03,13. evidence/dom08.txt gives every pair minimum within the caps, for both boundary bits. Taking the corresponding minima gives 11,10,9,8. Unconstrained neighboring slices were relaxed for exclusion. For attainment, the two indicated rows have identical T strings 0x06030003, 0x0679d90a, 0x061832f717 or 0x06260b5369 respectively, least significant byte at column zero, placed at slice j. experiments/witness08.py applies inverse theta and checks the highest byte and cell count with the original prefix. At m=152, take T row 1 column 3 byte zero equal to 12 decimal, all else zero. This reaches six. K05-04 excludes fewer at this length.

**Four active rows.** For s=3 the possible T columns are 7,0,…,4. Each active row has at least one slice with at least three lanes by K01-02, giving 11 cells. For s=4 the naive bound is seven. The stronger exclusion below is needed for the claimed minima.

Suppose four rows cost at most eight. T column 6 vanishes, so every nonzero slice has at least two lanes. Each non-1 row costs at least two cells. Either the three non-1 rows each cost two and row 1 costs at most two, or row 1 costs one, two others cost two and the remaining row costs at most three. Pick a slice active in one of the two-cell non-1 rows. Its Z slice has exactly two lanes, hence its T column 5 must be nonzero or the slice would need three lanes. Column 5 is common across the rows, so all rows occur in this slice. Three designated rows have exactly two Z lanes each. The fourth is the remaining row in the alternatives above.

Pack the eight T bytes of a slice in increasing column order. Under M inverse, solve for every two-lane Z support and every nonzero value of T₅, imposing T₆=0. Group solutions by (T₅,T₆,T₇), common to all rows. There are 6885 keys and at most two possible packed T vectors per key. Since the XOR of three elements from a set of at most two equals one of them, the three designated rows' XOR v is one of those vectors. Filter keys by whether each designated row could fit its cost. For the remaining row, require the common key and two additional coordinates:

    T₀ = v₀ XOR common_T₇
    T₄ = v₄ XOR ((2·common_T₅ mod 256) XOR h),   h in {0,1}.

These follow from T₇ equaling parity at 0 and T₅ being rotated parity at 4. The script solves these five coordinates on every permitted remaining support, using two cell slots for row 1 or three for another row. It verifies column independence on each such restricted system and checks all two-lane inverses against the source. The 455,66,364,286 systems by remaining row give zero feasible completions across all retained keys. This contradiction excludes eight or fewer, even allowing the relaxed choice of v. No assumption that separate slices' costs add was used.

The support enumeration costs at most C(15,7) masks per row in the two-row computation, with at most 32 free bits per affine system plus solution enumeration. The four-row check starts with 28×255 two-lane inversions, then finitely many systems on at most 32 input bits. Intermediate counts and all witnesses are in evidence/dom08.txt, evidence/sparse08.txt and evidence/witness08.txt.

## K08-07 | Stronger bounds for the remaining unequal lengths

The open classes are exactly those where the highest nonzero byte lies in the first row of a new column. Only that word can be nonzero in its column. Consequently the parity cannot vanish and theta injects a shared byte into the following column.

| Larger remainder | Proven lower bound | Realizable upper bound |
|---|---:|---:|
|64–70|21|31|
|71|20|31|
|96–103|14|30|
|128–135|11|28|

Let s=1+floor(m/32). On the top slice T column s equals 3 for every row when the incoming rotation bit is zero, since the top 06 rotates right and all other rows there vanish in U. Column 7 of T is common. Column s−1 is common apart from XOR 6 at row zero. The other earlier bytes are left free per row.

For slice index 7 the incoming bit can be one, so the shared byte can be 131. experiments/wrap08.py repeats the affine search with this byte set to 131. The respective lower bounds for this branch are 20,17,11. Taking the smaller of the two branch bounds lowers the certificate at m=71 from the initial zero-incoming calculation of 21 to 20. The branch is irrelevant at earlier positions because the following byte is zero. The earlier unqualified 21 was a preliminary overstatement and is not used.

experiments/single08.py enumerates row solutions as in K08-06, now with column 7 free. Group by its value and the penultimate byte normalized by the row-zero XOR. Row caps are (6,4,6,6), (5,3,5,5) and (3,2,3,3). Initialize every missing key with cap+1, a lower bound, not an actual solution. Minimize the sum over common keys. This ignores additional parity constraints. The upper-bound scan chooses two earlier columns with repeated byte values across rows, varies both values and retains the best. All eight placements are checked on the original scalar prefix. This restricted search costs C(s−1,2)×65536 combinations per interval. The witnesses are in evidence/upper08.txt. These intervals are not closed.

## Verification review and limitations

The key probability distinction is between an unconditional marginal on one cell, the joint law of all active cells, and the conditional law of one cell after revealing the others. K07-01 explicitly used unrestricted uniform input. Its 3/16 witness still changes 107 capacity bits. The new results neither transfer that witness nor show that 3/16 is attained on any padded family. The K08-02 computations use the original S table and the analytically justified linear low-bit projection. The K07-01 general single-cell bound is a premise for K08-01. The K01-02 all-minors result and earlier rotation alignment argument remain premises for the domain exclusions. The K04-04 conditioned deterministic equations concern a different population and do not contradict these upper bounds.

K06-01 excluded the specific K05 commutation space from surviving the prefix. K08-03 concerns a different family, so the existence of common invariant spaces is consistent with that exclusion. The linear order identities are exact, with no implication for the order of a nonlinear round. The new common-commutant theorem does not exclude affine maps, symmetries requiring cross-layer cancellations or invariants defined by nonlinear equations. None of these results gives a collision, preimage shortcut or security guarantee for the eight-round hash. No previous permanent entry required correction.

## Reproduction, resources and inventory

Run from the workspace root with assertions enabled

    { time bash experiments/run08.sh; } > logs/replay08.txt 2>&1
    { time python3 experiments/wrap08.py > evidence/replay-wrap08.txt; } > logs/replay-wrap08.txt 2>&1

GCC 13.3.0 -O3 -shared -fPIC -pthread, Python 3.12.3 and GNU coreutils factor 9.4. The main run used 36.541 seconds wall, 36.203 user, 0.207 system. Supplement 4.987 seconds wall. Peak RSS was not measured. All final finite loops terminated as specified. The order program allows three seconds per predecessor factorization and validates products and primality. No solver. SHAKE inputs used in counterexamples are fixed public indices. The first integrated run stopped when a temporary list shadowed the ctypes array type in the upper-bound driver. Renaming it restored the driver. logs/pilot08.txt records that failure. The initial combined integer factor probe was interrupted and its empty output retained. The separate probe used three-second limits. Neither is required to reproduce the final certificates.

New scripts are experiments/run08.sh, experiments/base08.py, experiments/rank08.py, experiments/linear08.py, experiments/orders08.py, experiments/dom08.py, experiments/sparse08.py, experiments/witness08.py, experiments/single08.py, experiments/wrap08.py and experiments/upper08.py. The generated shared object is experiments/check08.so. Dependencies include experiments/check04.py, experiments/model04.c and evidence/list05.txt. New evidence files are evidence/rank08.txt, evidence/linear08.txt, evidence/orders08.txt, evidence/dom08.txt, evidence/sparse08.txt, evidence/witness08.txt, evidence/single08.txt, evidence/wrap08.txt and evidence/upper08.txt. Logs are logs/run08.txt, logs/wrap08.txt, logs/pilot08.txt, logs/probe08.txt, logs/probe08time.txt, logs/linprobe08.txt, logs/factors08.txt, logs/factorprobe08.txt, logs/orderprobe08.txt, logs/single08.txt and logs/rankprobe08.txt. This report and the two cumulative record updates complete the inventory.

## Ranked priorities for Iteration 09

1. Close the three remaining singleton-word intervals by enforcing all shared parity equations and coupling adjacent slices, especially wraparound at m=71.
2. Determine sharp projected point maxima for the padded families, including directions outside the small-support list and unequal lengths with few free bytes.
3. Optimize actual operation counts across all admissible directions, distinguishing uniform probabilities from attainable events.
4. Investigate whether any common linear symmetry failure can be offset by a specific neighboring layer, without assuming separate commutation is necessary for a composite symmetry.

## Integrity and isolation

SHA-256 values checked before and after execution against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Explicit authorized source names and campaign artifacts only. No directory searches, external research, other repositories or connected applications. Compiler temporary storage and generated artifacts stayed in the working directory. No new isolation incident occurred. The initial Iteration 01 line-count glob remains a historical uncertainty about other possible matches. No unauthorized information was observed.
