# Iteration 09 | Complete unequal-length cell table and full-permutation exclusions

## Executive summary

The last 24 unequal-length cases now have matching exclusions and witnesses. The minimum number of paired cells active at the first chi is 24 for larger final lengths 64–71, 19 for 96–103 and 13 for 128–135. This completes the cell table for final blocks after a common state. It does not complete the substitution-operation table.

For the actual eight-round permutation F, the orbit of zero spans the entire binary state space. Consequently **the only binary linear map commuting with F is the identity**, even without invertibility as a premise. Full affine graph ranks also exclude every exact nontrivial input/output parity equation for F and for the scalar hash on 159-byte inputs observed through its first rate block. These results exclude particular structures. They neither establish pseudorandomness nor bound general attack costs.

All words, bits, bytes and indices are numbered from zero, least significant first on the tested little-endian scalar target. Use valid states, initialized constants and positive hash output lengths unless stated otherwise. The original functions in krakken.c lines 154–362 define the experiment. L is theta through pi, C paired chi, B butterfly, P pressure including rotations and J the final lane routing and rotation. The 2048-bit state has a 1280-bit rate and a 768-bit capacity. No ideal-permutation assumption enters the new finite certificates.

## K09-01 | Exact finite proof of the remaining unequal minima

Let U be the XOR of final blocks of lengths n<m<160 after the same history. Byte m must be 06 hex, all later bytes must vanish, and earlier bytes are free. This includes m=159 by XOR of 80 and 86. Conversely take the shorter message to be n zeros and the longer message to be the first m bytes of U XOR the padded shorter block. Thus any witness works for every n<m. Count a cell if either byte of its aligned even/odd pair in L(U) is nonzero. This count depends only on U. A cell can activate one or two substitutions.

### Cumulative final-block cell table

The following table consolidates K06-04, K07-03, K08-06 and K09-01. Every number is an attained minimum. The earlier reports contain the witnesses outside the three newly closed intervals.

| Larger remainder m | Unequal minimum | Source |
|---|---:|---|
| 1–7 | 39 | K06-04 |
| 8–15 | 16 | K06-04 |
| 16–23 | 17 | K06-04 |
| 24–31 | 18 | K06-04 |
| 32–39 | 32 | K07-03 |
| 40–47 | 14 | K06-04 |
| 48–63 | 15 | K06-04 |
| 64–71 | 24 | K09-01 |
| 72–87 | 12 | K07-03 |
| 88–95 | 8 | K07-03 |
| 96–103 | 19 | K09-01 |
| 104–111 | 11 | K08-06 |
| 112–119 | 10 | K08-06 |
| 120–127 | 7 | K07-03 |
| 128–135 | 13 | K09-01 |
| 136–143 | 9 | K08-06 |
| 144–151 | 8 | K08-06 |
| 152 | 6 | K08-06 |
| 153–159 | 5 | K05-04 |

For equal nonempty lengths 1–8, 9–24, 25–40, 41–72, 73–88, 89–120, 121–153 and 154–159 the respective minima are 34,15,14,13,11,6,5,4. At equal length zero no distinct pair exists. These results concern a single absorption with identical prior states. Different histories may change the inherited capacity and fall outside the table.

### Derivation of the slice conditions

Write m=32(s−1)+j where s is 3,4 or 5 and 0≤j≤7. Put T=theta(U), and write p_i for column i parity. Theta preserves parity by adding the same word to four lanes and is its own inverse. A column contains four lanes. In column s−1 only row zero can be nonzero, with byte j equal to 6. On the j-th byte slice, T has the following form in each row y.

* Column 7 is a shared byte a from p₀. Column 0 therefore has XOR a over the four rows.
* Column s is a shared byte r from the right rotation by one of p_(s−1). Its value is 3, or 131 if a set bit wraps into the high end. The latter is possible only at j=7. Both values were searched for every interval, enlarging the relaxation when j<7.
* Column s−1 is a shared byte b from the right rotation of p_(s−2), XOR 6 in row zero only. Hence the four bytes at column s−2 must XOR to ((2b) mod 256) XOR h for h in {0,1}. This h is a separate low-bit ambiguity and must not be identified with the incoming bit of r.
* Columns 0 through s−2 are otherwise free in the relaxation. All unmentioned columns vanish.

For this slice, after M each row has eight bytes. Rho and pi permute their bits. Assign each bit to its actual aligned pair using the source rotation vector and the four-byte offset in the odd lane. The support of one slice is a subset of the full active-cell support. Other slices can merge into the same slot but cannot cancel that bit. Costs across rows add because the pairing stays in a row.

### Exhaustive search and pruning certificate

experiments/slice09.cpp and experiments/join09.inc search the 65536 keys k=256a+b. First generate every row with support size at most a chosen cap. For each cap-sized mask of possible cell slots, solve the binary equations forcing all other bits zero. The last column of the augmented system is the contribution from r. Elimination tracks coefficients and full outputs. Enumerate every kernel combination of a feasible system by Gray code. A support smaller than the cap is retained on its unique extension by the first available unused slots. This only removes duplicates. The source M, rho and pi generate the row basis, and the code undoes routing for compact storage and uses aligned masks for the actual support.

The initial row caps are (8,6,8,8), (6,4,6,6) and (4,3,4,4) for s=3,4,5. For each key a lower bound l_y is the smallest generated cost for row y or cap+1 if none. For a strict cutoff t, discard only keys with sum l_y ≥ t. Otherwise regenerate any row needing a larger cap, holding the key fixed, up to t−1 minus the sum of the other three lower bounds. Every tuple costing less than t must survive that step. Pair rows 0,1 by their two endpoint XORs and match rows 2,3 to the required parities for both choices of h. Retain **all** compatible pairs below the cutoff. Equal-cost or more expensive alternatives sharing the same tag cannot be discarded before testing neighboring slices.

| s | Strict cutoff | r=3 candidates | r=131 candidates |
|---|---:|---:|---:|
| 3 | 24 | 0 | 0 |
| 4 | 19 | 12 | 0 |
| 5 | 14 | 5 | 1 |

Every s=5 candidate costs 13. Thus fewer than 13 is impossible. The cutoff was deliberately one higher than needed there. For s=3 there is no candidate below 24. The s=4 list contains one 17-cell and eleven 18-cell candidates. These are only necessary slice assignments. In particular the apparent 17-cell result is not a realizable witness below 19.

### Full extension check for s=4

For each of eight placements of each candidate, impose its entire T slice, the required U suffix, and zero L(U) outside an allowed cell support. For the 18-cell candidates allow exactly the observed support. For the 17-cell candidate allow each of the 111 possible extra cells in turn. This covers smaller extensions by inclusion. There are 88+888=976 binary systems.

The forward solver starts at U with byte m set to 6 and varies 8m earlier bits. It solves against columns combining theta and L, retaining only the constrained coordinates. The reverse solver instead varies all 16 bits per allowed cell of L(U), constructs L inverse by undoing pi and rho, applying M^7 divided by field scalar 28 decimal and then theta, and imposes the original U suffix and T slice. Every inverse column is checked forward. All 976 systems are inconsistent in both directions. If an extension merges new bits into old slots it is already in these systems. This closes the rotation and multi-slice gap.

The integrated runner repeats every slice search with the first row cap reduced by one and compares the complete sorted candidate lists. This is a pruning sensitivity check, not an independent reimplementation of the C++ search. The two independent extension formulations apply to the surviving slice cases. Earlier pair-minimizing pilots are not exclusion evidence.

### Witnesses and costs

To reconstruct each U, place the following low-to-high byte strings, shown as little-endian integers, at slice j in T columns 0 through s−2 in row order. Fill the remaining columns by the stated key and r=3. Apply theta to T.

| s | k in hex | Row 0 | Row 1 | Row 2 | Row 3 |
|---|---|---|---|---|---|
|3|7b3d|4c7a|e596|291e|fa89|
|4|f17b|8ab64b|aa5a81|9b293e|4d6d05|
|5|1f4d|1b3b2802|8199291d|828d7345|828d7345|

experiments/extend09.py verifies byte m, the zero suffix, and the counts using both the earlier model and the original scalar prefix. evidence/extend09.txt records all 24 raw differences. The search cost per mask is elimination on at most 48 variables and 64 output bits plus 2^nullity enumeration. Pair work depends on generated lists and their tag multiplicities. The six primary logs record row histograms, expansion sizes, inserted pair counts and every candidate. The largest forward systems have 824 free bits, and reverse systems at most 288. No solver timeout, statistical approximation or extrapolation is used.

## K09-02 | Full eight-round linear centralizer and orbit

Let x₀=0 and x_i=F(x_(i−1)). Exact binary ranks of x₁ through x_i at i=2046,2047,2048,2049,2050 are respectively 2046,2046,2047,2047,2048. The original full scalar entry point and an independent model using the SHAKE-derived constants agree on the orbit. Opposite pivot orders reproduce rank 2048. The SHA-256 of the first 2050 consecutive states serialized as 256 little-endian bytes each is recorded in evidence/global09.txt.

**Theorem.** Any GF(2)-linear endomorphism A satisfying AF=FA on every state is identity. Indeed A fixes zero, hence by induction every x_i, hence their entire span. Invertibility of A was not assumed. Also no proper binary linear subspace W satisfies F(W) contained in W, since W contains zero. The same argument excludes a proper affine invariant set that is a flat containing zero. This proves a full-composition result directly. An affine map moving zero, nonlinear symmetry, invariant partition or invariant flat away from zero need not satisfy this argument. The rank does not measure the order of F or guarantee typical cycle behavior.

These states can occur internally after consecutive all-zero full blocks, before the required final padded block. They are not directly visible as final digests. Replaying the certificate requires 2050 full evaluations and at most 2048 pivot reductions per vector. It uses a binary basis of at most 2048×2048 bits before implementation overhead.

## K09-03 | Indexed rounds and permutation parity

Write D_i=J(rc[i]) and G=J P B C L. Round i is R_i(x)=G(x) XOR D_i by linearity of J. The eight D_i have binary rank eight and their seven differences from D₀ have rank seven. The scalar decomposition was also checked for all eight prefixes on 16 deterministic initial states. In particular R_i composed with R_j inverse is exactly translation by D_i XOR D_j. The group generated by those relative maps has 128 elements. At a common input difference within a round the constants cancel. In the next round the actual bases include those constants, so one cannot remove them from a multiround characteristic by this calculation.

Each R_i and F are even as permutations of the 2^2048 states. Every invertible binary linear layer decomposes into bit swaps and controlled bit flips by elimination. Each of those is a product of 2^2046 transpositions. Bit translations are even too. The paired chi and pressure layers are products of local permutations on proper subsets of the bits, replicated an even number of times over unused bits, so their signs are positive. This is a global group restriction, with no demonstrated low-query sign test or implication for collision cost.

The bijection premise follows from K01-01 and the source. Theta preserves parities, M^8 is nonzero scalar multiplication, rotations and index maps are invertible, the two byte updates of chi can be undone in reverse using S inverse, butterfly stages reverse by XOR, pressure additions reverse by subtraction after undoing rotations, and constants translate. The indexed rounds are not assumed to be iterates of one identical round. K08's separate-commutation proof alone would not establish K09-02.

## K09-04 | Autonomous question: exact parity equations on the complete graphs

I selected this question because a map with trivial linear centralizer could still have a perfectly predictable output parity from input bits. The earlier rank tests mostly concerned differences on conditioned families. Here the test concerns the original eight-round graph itself.

For a binary function f, an equation a·x XOR b·f(x)=c on its entire domain forces every augmented vector (x,f(x),1) into a common homogeneous hyperplane unless all coefficients vanish. A full augmented rank on any finite subset excludes every such nontrivial equation universally.

* The first 4200 consecutive pairs (x_i,x_(i+1)) of the zero orbit have augmented rank 4097. Thus the affine span of the full permutation graph has dimension 4096. The rank was independently checked using highest pivots as well as lowest pivots. This strengthens the lower bound on the zero cycle length to 4097, since a permutation orbit has no transient and fewer distinct states cannot supply that rank.
* Take 3456 messages of exactly 159 bytes generated as SHAKE128 of ASCII 09 followed by a four-byte little-endian index starting at zero. Let f be the full state after absorbing the single final block, including its 86 delimiter. The augmented rank is 3321, the maximum 1272+2048+1. Each state was checked with the model and its first 160 bytes and next squeeze byte were compared with the original hash. Projection implies full affine graph dimension 1272+q for every q-bit initial prefix through 1280 bits, including the 256-bit digest.

These are exclusions of exact affine equations on the specified domains. They say nothing about small biases, higher-degree equations, nonlinear dependence or statistical independence. The 159-byte full-state image contains only 2^1272 points despite spanning the ambient state space affinely. The computation uses at most O(Nd) vector XORs on d-bit rows for N samples and O(d²) basis bits. No probabilistic premise is needed for the chosen samples.

## K09-05 | Exhaustive short-domain point probabilities

For a single padded block define f_n(m)=Q(R₀(pad(m))), with the 32-bit K01-04 projection, and m uniform over n-byte messages. This is a one-round internal projection, not the production digest. Q takes output bit (11,18,11,30)[i mod 4] from lane 7i mod 32. For every nonzero one-byte XOR d, the derivative f₁(m) XOR f₁(m XOR d) has exactly 128 outputs, each with two preimages. Thus its maximum point probability is 1/128, the smallest possible for a nonzero binary derivative on that input size. The two preimages are partners, so the observed difference determines the unordered input pair when d is known.

The apparent extension to all two-byte directions is false. For d=257 decimal, 65536 ordered inputs give 32767 occupied outputs and maximum count four. The pairs (23763,24018) and (43162,43419), in little-endian message integer notation, share the same projected XOR. The independent model in evidence/controls09.txt packs the selected bits in physical lane order, a fixed permutation of Q. It records the common value in that convention. For d=1,256,65535 the maxima are two. The two-byte domain was exhausted only for these four differences. Neither example is a hash collision.

The two implementations enumerate all 256 or 65536 bases once and build a histogram per direction. The first test costs 255×256 derivative evaluations, the second 4×65536, plus the initial scalar or model calls. Space is linear in the domain size. Exact counts assume the indicated uniform message distribution. An adversarially selected subset need not have these probabilities.

## K09-06 | Sponge foundations, reachable sets and unconditional collision multiplicity

For a fixed history state h and n final bytes, let E_n be the subspace supported on the first 8n bits and b_n the padded zero remainder, extended by zero capacity. The absorbed inputs form h XOR b_n XOR E_n. The final full states form F of this coset, of size 2^(8n) by bijectivity. In particular there is no full-state collision between different final blocks at the same h, even across lengths. This does not rule out truncated collisions. For any fixed padded transcript the transition from an arbitrary initial state is a bijection, since each absorbed block translates before F.

**Padding and domain distinctions.** A message of length 160k+n has k complete blocks and one mandatory final block. For n<159 it contains 06 after the remainder, zeros through byte 158 and 80 at 159. For n=159 the last byte is 86. Decode by removing the high-bit terminator and locating the last nonzero byte of the final block, which is 06. Thus the transcript encodes length and message injectively. The set of transcripts is not prefix-free: the padded bytes of a message can themselves be supplied as ordinary full blocks at the start of a longer message. This is not a padding collision. A squeeze permutation after the first output block performs the same transition as absorbing a zero full block, but a message extension still needs a final padded block.

Output length is absent from absorption. At fixed input, the shorter digest is always a prefix of the longer one. Different output lengths therefore cannot be modeled as independently domain-separated random functions. A shared random output stream has the appropriate prefix relation. The literal constant-generation label with its trailing space is used in the internal SHAKE-based constant setup, not as a user-controlled message tag. The supplied API provides no separate application context or encoded output length. This is an interface observation, not proof of an exploitable cross-protocol failure. The zero-output branch returns without evaluating the sponge after pointer validation.

**Exact two-block criterion.** For a variable full first block a let h_a=F(a extended by zero capacity). Partition the 2^1280 first blocks by the suffix of h_a after bit 8n−1. For a class of size t, every member has exactly the same set of 2^(8n) final states when followed by an arbitrary n-byte remainder. Each of those states is reached exactly t times within the class, once per first block. Different classes give disjoint final-state sets. This follows because the cosets above coincide exactly for equal suffixes and F is injective. Thus for independent uniform length-(160+n) messages, with class sizes t_i, full-state collision probability including identical messages is

    sum_i t_i² / 2^(2560+8n).

There are at most 2^(2048−8n) classes. In particular for n=159 some class contains at least 2^504 first blocks. At least 2^1272 different final states then each have at least 2^504 distinct 319-byte message preimages. Equal full final states force equal outputs for every requested length, including unlimited repeated squeezing in the mathematical model. This is an unconditional counting and alignment statement for any such permutation, not an efficient way to locate class members. It does not give a specified-target preimage method. For fixed n a pair of first blocks in the same class admits exactly 2^(8n) matching ordered remainder pairs, obtained by XOR compensation on the first n bytes.

**Ideal reference only.** If F were sampled uniformly and two distinct preselected full inputs were evaluated, their q-bit prefixes would coincide with probability (2^(2048−q)−1)/(2^2048−1). Applied to two preselected distinct first blocks, equality of the retained suffix in the class test has probability (2^(8n)−1)/(2^2048−1). Neither probability is asserted for the fixed Krakken map. Later absorb and squeeze calls reuse that same map on derived inputs. Replacing those calls by independent samples requires additional justification.

**Controls.** experiments/sponge09.py directly checks the original hash for one deterministic message of each length 0–159, prefixes of 1,32,159,160,161 bytes, a 321-byte squeeze and a longer message beginning with the padded first transcript. It separately obtains augmented rank 2553 for the observable 159-to-160-byte graph using the original hash and opposite pivot order. The controls are finite checks. The coset and prefix proofs are independent of their success.

## Cumulative assessment through Iteration 09

The pre-iteration ledger contained 39 findings. The following consolidation distinguishes proved facts from unresolved extrapolations.

| Area | Strongest justified conclusions | Boundaries |
|---|---|---|
| Exact algebra | K01-01/03, K04-01, K05-01 and K09-02/03. The byte map is field inversion modulo 0x11d followed by a binary circulant and translation. Its exceptional derivative count is four. F is an even bijection with trivial binary linear centralizer. | Local derivative counts do not compose by default. No complete cycle decomposition or exclusion of affine symmetries moving zero. |
| Diffusion and nonlinear activity | K01-02, K02-02, K05-03/04, K06-03/04, K07-03, K08-06/07 and K09-01. Slice branch number nine and exact first-chi cell tables for equal and unequal final lengths. | Raw bytes, paired cells and active operations are separate. The measured thresholds vary sharply with the highest occupied row. No multiround activity minimum follows. |
| Arithmetic | K03-01, K04-04, K05-06, K06-02 and K07-02. Complete universal low-prefix criterion for the second pressure word, fixed-operand joint criterion and exact conditioned first-round affine dimension 1957. | The shift-free formula stops at 31 bits. Universal necessity need not survive base restrictions. Direct arithmetic-pair inversion needs both visible lanes. |
| Probability and dependence | K01-04/05, K02-03/04, K03-02, K04-03, K05-05, K07-01/04, K08-01/02 and K09-05. Exact projected probabilities and conditional certificates, including examples of full marginal ranks with joint deficiency. | Point probability, support rank, affine dimension, differential characteristic and computational effort are distinct quantities. |
| Invariance and symmetry | K05-02, K06-01, K07-05, K08-03/04/05 and K09-02/04. Exactly nine common invariant spaces of L and B. The 256 shared linear commuting maps reduce to one under separate nonlinear and arithmetic commutation. The independent orbit proof establishes the full-map result. | A product can have symmetries absent from its factors. Linear orders and operator-space classifications do not describe nonlinear iteration. |
| Sponge and message domains | K02-01, K04-02, K09-01/06. Padding is injective, blockwise state updates are reversible, output streams share prefixes, and first-state suffix classes determine two-block full collisions. | Capacity is not an exposed digest. Distinct histories do not generally share a state. No ideal-permutation assumption follows from source structure. |
| Reduced observations | K03-03 and K04-05. Two-round transformed rate support test with 26 constraints and a six-constraint shorter observation. One-round padded tests include 16 raw mask bits in 256 observed bits and 512 transformed bits at the rate. | The two-round witness changes 391 capacity bits. A common-state message difference cannot inject it. The 512-bit test and raw masks reuse output information. |

### Probability consolidation

For uniform unrestricted X and a **fixed** nonzero input XOR d, L(X) is uniform. Within a chi cell the triangular variables u=a XOR b and v=b XOR S(u) are independent uniform bytes. Different cells are independent. K07-01's 3/16 is the maximum over d and specified 32-bit Q output XORs after one round, not an equality for every direction. The maximizing d changes 107 capacity bits. For uniform messages with fixed d and translated prefix support, only the rank of the selected image and its conditional fibers justifies analogous arguments. K08-01 transfers the unrestricted law for 2392 listed four- and five-cell directions at sufficient prefix length. One conditionally free cell suffices for the eight listed six-cell upper bounds. K08-02 directly counted the seven-cell conditional fibers. These are statements about the listed directions, not all padded pairs.

Without independence, conditioning on the other contributions still works if a point bound holds on every positive-mass fiber. Averaging cannot increase such a bound. Marginal uniformity alone is insufficient. For an arbitrary event of probability p>0, a prior bound b transfers only as min(1,b/p) absent more structure. At fixed qualified directions K05-05's 2^−35 population fraction counts 32 choices of the five constrained S inputs, while K02-04 uses one fixed choice of density 2^−40. Deterministic selection and random acceptance are different procedures. No multiplication of successive-round probabilities, conversion of these exponents into security bits or inference of uniformity from full rank is used here.

### Updated assessment

The strongest unrestricted full-depth conclusions are exact structural exclusions: a proper linear invariant subspace, a nonidentity commuting binary linear endomorphism, and a universal affine input/output equation are all impossible for F. K09-04 separately proves an observable affine exclusion on a valid fixed-length hash population. None measures closeness to an ideal permutation. The strongest demonstrated partial-output continuation remains the two-round unrestricted construction. No practical collision, preimage shortcut or full eight-round hash distinguisher has been established. The counting result predicts many full-state collisions for sufficiently long messages but does not locate one.

### Ranked priorities for Iteration 10

1. Determine the actual minimum number of active substitutions across variable admissible differences and bases, using the completed cell table as lower bounds. In particular a minimizing direction for cells need not minimize operations.
2. Characterize full-depth symmetries beyond origin-fixing linear maps and quantify nonlinear or biased relations left open by the graph certificates.
3. Analyze first-state suffix classes on restricted message families, separating necessary alignment conditions from constructive feasible pairs.
4. Extend dependence-aware point bounds beyond the 2424 listed directions and study short unequal populations without treating fixed directions as independent samples.

## Reproduction, costs and inventory

From the workspace root with assertions enabled

    { time bash experiments/run09.sh; } > logs/replay09.txt 2>&1
    { time python3 experiments/controls09.py > evidence/replay-controls09.txt; } > logs/replay-controls09.txt 2>&1
    { time python3 experiments/sponge09.py > evidence/replay-sponge09.txt; } > logs/replay-sponge09.txt 2>&1

GCC and G++ 13.3.0, Python 3.12.3. Compile flags are -O3 -fPIC for the original object, -O3 -pthread -shared -fPIC for the experimental model and -O3 -std=c++17 -pthread for the search. Main wall/user/system seconds 59.946/58.891/0.949. Independent controls 3.499/3.477/0.022. Sponge controls 1.671/1.662/0.005. Peak RSS was not measured. No solver, external seed or timeout. Loops terminate at fixed bounds or full rank as described. SHAKE inputs are deterministic. The original scalar functions and the separately compiled Iteration 04 model remain distinct. The latter shares the header table. The runner reads experiments/base08.py, experiments/check04.py and experiments/model04.c as dependencies.

New implementations are experiments/run09.sh, experiments/slice09.cpp, experiments/join09.inc, experiments/extend09.py, experiments/global09.py, experiments/controls09.py and experiments/sponge09.py. The exploratory experiments/probe09.sh and experiments/pilot09.inc are preserved. The probe shell file invokes the current search if rerun, while the archived pilot include records earlier pruning logic. Generated binaries are experiments/src09.o, experiments/check09.so and experiments/slice09.

Primary certificates are evidence/slice09-S-R.txt and corresponding logs/alternate09-S-R.txt for each S in {3,4,5} and R in {3,131}, plus evidence/extend09.txt, evidence/global09.txt, evidence/controls09.txt and evidence/sponge09.txt. The slice files give cap histograms, expanded keys and candidates with hexadecimal key and row payloads. The final limits line reports relaxed minimum, minimum bounds allowing one or two cap overflows, strict cutoff and inserted left-pair trials. The last two auxiliary bounds do not replace expansion. Execution records are logs/run09.txt, logs/controls09.txt and logs/sponge09.txt. Exploratory logs are logs/sliceprobe09.txt, logs/legal09.txt, logs/expand09.txt, logs/completeprobe09.txt, logs/extension09.txt and logs/globalprobe09.txt. Preliminary searches retained one pair per tag or restricted rotation bits to find witnesses. They were insufficient for exclusions. The completed run kept all qualifying pairs and included both rotation branches. This report and the ledger and map updates complete the inventory.

## Integrity and isolation

Initial and concluding SHA-256 checks against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Explicit authorized source names and campaign artifacts only. All generated files and compiler temporary storage stayed in the workspace. No other research environments, external services, directory searches or repositories were accessed. No new isolation incident occurred. The historical Iteration 01 line-count glob remains a limitation about possible additional matches, with no unauthorized information observed. No earlier permanent finding required retraction. K09-01 tightens the previous bounds including the previously corrected wrap branch.
