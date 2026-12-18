# Iteration 10 | Nonlinear activity and complete construction

## Summary

Exact operation minima now cover 103 of 159 positive equal final lengths for messages starting at zero, combining this iteration with K05-05. Lengths 33–88 remain open here. The eight-round graph certificates survive an inverse implementation check. They also exclude two classes of invariant partitions. A separate exhaustive analysis finds the exact least degree over all nonzero linear output combinations on the two-byte message domain. These statements do not estimate attack work.

All vectors use the scalar little-endian convention. F denotes all eight indexed rounds in order. Activity counts concern only the first chi after absorbing the specified block. Common state means identical state immediately before both block XORs. All new finite results use deterministic enumeration or rank witnesses. File stems below identify experiments and matching evidence.

## K10-01 | Exact finite minima for short equal lengths

| Free bytes n | Minimum active S calls | Raw active bytes and cells in one witness |
|---|---|---|
| 1 through 8 in order | 67,65,64,63,62,61,61,60 | 36 and 34 each |
| 9–24 | 25 | 16 and 15 |
| 25–32 | 24 | 17 and 14 |

The first row assumes the initial zero state and standard final padding. The other rows hold for every common state. No distinct equal empty pair exists.

Write U for the block XOR, T=theta(U), and Z for T after M, rho and pi. A slice fixes row y and byte offset within the eight lanes 4c+y. Slice images have disjoint bits since M is slice local and routing permutes bits. Their cell masks therefore combine by union. Different rows have disjoint cells. Rotation of all lane words by whole bytes preserves cost and rotates masks. Before chi count nonzero Z bytes, then occupied pairs of byte positions k and k XOR 36 with bit 5 of k clear. For pair differences p,q the first S is active iff p differs from q. The second is inactive iff S(u) XOR S(u XOR p XOR q)=q for first base input u. Thus each occupied pair costs one plus an extra operation when p differs from q and no u works. This gives the independent local minimum. Actual simultaneous cancellation needs consistent base equations. By bijectivity of S the scalar chi output difference byte weight counts operations exactly.

For n≤8 only lane zero varies. A nonzero byte x forces that slice of T to have x in column zero row zero, x throughout column seven and floor(x/2)+128h throughout column one for incoming bit h. oneword10 relaxes h independently. Among 21 triples of offsets containing zero and 510 choices per position the smallest union is 67, also bounding every larger support. Exact two-byte tests over four separations and 255² values each give local minima 78,102,106,96. The only normalized single bytes below 67 are hex 02,04,08,0c,10,20,40,60.

opt10 tries these at every allowed location. It branches on every cancelling u or pays one extra and leaves u free. Each target gives eight affine binary equations on the base via unit propagation through the linear prefix including the fixed pad offset. Inconsistent systems are dropped. Every optimum has a path choosing all its cancellations, so pruning paid branches at the incumbent cannot lose an improvement. A free branch may accidentally cancel, which only improves a witness. At leaves back substitution and scalar chi verify attainable scores. All incumbents reach 67 or better. Evidence columns give n, operations, raw bytes, cells, XOR, unpadded base. The local minimum 57 cannot be realized at any of these lengths. Search is exponential in cancellable cells with at most five branches each and at most 64 base bits.

For n≤32 nonzero column parity forces at least 31 cells. parity10 fixes a nonzero parity byte p and incoming bit h. In row y use the same columns as above with arbitrary x_y in column zero and p replacing x in the other two. Minimize row costs in pairs for each XOR r by scanning 256 values, then combine r with r XOR p. Both h give 31. This costs O(256³) and relaxes unused bytes.

Zero parity implies T=U. pair10 gives single-slice row minima 13,10,14,13 and two-slice union bounds 11,10,12,12. Thus three or more rows cost at least 30. Exactly two rows must be identical. In pair order 01,02,03,12,13,23 the single-slice local minima are 25,28,29,25,24,27. To beat 25 without row three or 24 with it, every two slices must be cyclic neighbors by the recorded union minima. Three mutually adjacent offsets are impossible. All adjacent pairs passing the union filter cost at least 33 (99 denotes empty). This uses O(6×4×255²) comparisons. Row three first becomes available at n=25.

attain10 gives full cancellation-target ranks 40 and 32 at 9 and 25 and checks witnesses against scalar chi. Full row rank survives extra free bytes and arbitrary common-state and pad translations. This argument applies to the following full-rank witnesses as well.

## K10-02 | Exact finite minima at later boundaries

Equal n=89–120 costs exactly 11 and n=121 costs exactly 8 for every common state. For unequal n<m with m=88–95 the lower bound is 12 for every n and is attained for every n≥8. Smaller n remain unclassified here.

Suppose U uses the first s columns, s=4 for equal and 3 for unequal here. If all T rows occur each has a nonzero slice on at most s+2 columns. M branch number nine forces at least 7−s output lanes. Only row one can merge two lanes of one slice into a cell by the K02-02 rotation test. Total cells are thus at least 11 or 14 respectively. If a T row vanishes the common theta correction outside the s columns must vanish too. Hence T is confined to those columns and both endpoint parities vanish by the two exterior equations. With only one row, just interior columns can remain.

slice10 computes all one-slice images on at most b cells by enumerating b-subsets of possible cells, eliminating the projection outside each subset and expanding its binary kernel, deduplicating nonzero images. Smaller masks extend to b. Cost per row scales as the binomial support count times elimination on 8s columns and kernel expansion, then quadratic mask comparisons at four relative shifts. No truncation is used.

For s=4 min10 uses caps 6,4,6,6. Only row three has any qualifying two-slice unions, all adjacent, 11 value pairs. No triple fits. Local costs are at least the caps with 0,18,2,6 normalized images attaining them respectively. Two rows below 11 would require row one and another attaining their caps. Inverting routing and M and testing all eight relative shifts gives no matching pair of endpoint words, required by zero endpoint parities. Three rows already exceed ten.

For one row U column three equals T column two rotated right one bit throughout. Through n=120 lane 15 is zero, leaving only T column one. Testing its 255 values and shifted pairs leaves only 118 adjacent row-one pairs with union ≤10, all costing ≥11. No single beats 11. At 121 the free low byte of lane 15 permits exactly an even low byte and optional bit eight in T column two. combine enumerates these with arbitrary column one, groups by masks at each offset, verifies no triple fits seven cells and checks all singles and pairs fitting seven. Minimum retained cost is eight. For both lengths attain10 uses row one, interior column bytes (2,0) and (126,206), ranks 24 and 32. Witness raw/cell counts are 8/7 and 9/6. Cell minima alone would give 6 and 5.

For s=3 unequal10 tests caps 6,5,6,6. Every shifted pair exceeds its cap and single costs imply row bounds 7,5,7,7. Thus two rows cost ≥12. For one row only T column one remains. Its right rotation by one fills U column two. The highest nonzero byte there must be 06 because only the longer delimiter survives at m. Enumerating all offset subsets with cell union ≤11 gives 256,1832,560,432 singles by row and 3064 doubles in row one only. No cost ≤11 passes the delimiter test (no exception line). This DFS has crude upper bound 256^8 before pruning. T column one value 12 decimal shifted to offset m mod 8 in row one gives rank 32 at n=8 for all eight m, with 9 bytes, 8 cells and 12 operations. For unequal lengths the longer message absorbs every lower-byte adjustment, including the shorter delimiter. In attain10 evidence XOR is between padded blocks. Recover the second message by removing its own pad after applying XOR.

For equal 33–40, 41–72 and 73–88 retain cell lower bounds 14,13,11. A 24-operation upper bound throughout follows by extending the length-25 full-rank witness. Exploratory two-column mask counts alone do not establish attainability or exhaust nonzero parity.

## K10-03 | Full-depth verification and invariant partitions

Exact finite certificates plus analytical consequences. verify10 uses high pivots with a homogeneous coordinate for affine ranks. inverse10 independently constructs inverse substitution by undoing the constant and applying R⁶D then field reciprocal, inverts M by field elimination and reverses the round operations. It recovers inputs on 4200 consecutive orbit edges and 5250 padded states. Forward after inverse also succeeds on 128 deterministic arbitrary states. These tests complement the layer inversion proof of K01-01. They are finite consistency checks.

The zero orbit reaches rank 2048 at iterate 2050 with unchanged checksum. Every commuting linear map fixes zero and hence this spanning orbit. Every forward invariant linear space contains it. This also rules out an invariant proper affine flat containing zero. A commuting affine map moving zero need not fix this orbit. Constant bytes match independent SHAKE generation and rank eight. The final linear routing preserves rank, so differences from one indexed translation span seven dimensions. Composing one indexed round with another's inverse cancels the common bijection, giving the K09-03 translation group of size 128. Linear elementary swaps and shears have 2^2046 transpositions, translations are even and local nonlinear permutations repeat on even numbers of disjoint fibers. Hence each round and F are even.

The orbit graph has affine dimension 4096. Consequently no nontrivial affine equation links input and output. In particular F cannot permute the cosets of any binary subspace of codimension one or two. Otherwise quotient projection Q gives QF=gQ for a permutation g. In dimension one both permutations are affine and in dimension two the affine group has 4×3×2=24 distinct elements, exhausting all permutations. Each quotient output coordinate would contradict graph rank. In higher dimensions a nonlinear quotient action could escape this proof. Invariance of a partition allows its zero block to move, so the zero-orbit argument alone would be insufficient.

On 3456 deterministic 159-byte inputs the message versus full state and first rate graph dimensions again reach 3320 and 2552. On 5250 inputs the message versus three consecutive rate outputs reaches 5112, the entire ambient dimension. Inputs are SHAKE128 of ASCII 09 followed by the four-byte little-endian index starting at zero, expanded to 159 bytes. Spanning subsets exclude universal affine equations on the entire domain. They say nothing quantitative about biases. Rank cost for N samples in d bits is O(Nd²) bit operations and O(d²) bits of pivot storage.

## K10-04 | Absorption and squeezing without independence shortcuts

Analytical theorem using K10-03. Start from zero with k independently uniform full 160-byte data blocks before padding. Write p for the state law and c for its 768-bit capacity projection law. A fresh independent uniform rate XOR yields probability c(v)/2^1280 at each state with capacity v. F relabels these points. Thus next support size is exactly 2^1280 times the current capacity support. Next collision probability for independent copies is exactly 2^−1280 times the sum of squared c masses. This is at most the current sum of squared p masses by Cauchy–Schwarz, with equality precisely for uniform mass within each fiber including empty ones.

After one block the support has size 2^1280. Its capacity projection has full affine dimension 768 because the K10-03 padded inputs are a subset of unrestricted first blocks and graph span projects onto capacity. Thus at least 769 capacities occur. After two blocks at least 769×2^1280 states occur and collision probability strictly decreases below 2^−1280 since the first support cannot be one full fiber. Support never shrinks under further free blocks. Any fixed padded suffix preserves size and collision probability by bijectivity. For exactly two free blocks each resulting state multiplicity equals the number of first blocks reaching its intermediate capacity before F of block two, since the compensating rate is unique. No uniform capacity assumption follows. Correlated new blocks invalidate the averaging step.

Squeezing reads the rate and iterates F. Prefixes agree across lengths for the same message. State sequences are periodic from the start and stream block periods divide state periods. For uniform unrestricted initial state every block is marginally uniform. Given the first block, at most 2^768 choices of the entire continuation remain, so two consecutive blocks cannot be independent. Their independent-copy equality probability lies between 2^−2048 and 2^−1280 by same-state inclusion and first-block necessity. In general sum squared prefix masses for independent samples, decreasing weakly under extension. These counts give no computational capacity security exponent. K07-01's 3/16 projected maximum uses uniform unrestricted bases for a fixed nonzero difference. K08's restricted extensions require their individual rank conditions. Conditioning can destroy uniformity even when each marginal was uniform.

## K10-05 | Autonomous question about algebraic degree

Does repeated squeezing allow output cancellations down to low degree on a completely enumerable production domain? Affine graph rank would miss such cancellations. degree10 evaluates the unchanged 480-byte hash on every two-byte message. Binary subset Möbius transformation simultaneously gives every output ANF coefficient vector. A mask has degree below d exactly when orthogonal to every vector of weight-index ≥d. The following ranks are exhaustive.

| Prefix bits | d | Rows at degree ≥d | Rank | Rows above d |
|---|---|---|---|---|
|256|13|697|256|137|
|1280|12|2517|1280|697|
|2560|11|6885|2560|2517|
|3840|11|6885|3840|2517|

Each rank equals the width, while strictly higher rows are fewer than the width. Rank-nullity therefore proves d is the attained minimum degree over all nonzero masks at each width. Individual bits in successive blocks have degree 16 in 627,627,634 positions and degree 15 elsewhere. The first 256 bits already distinguish all 65536 messages. Independent uniform two-byte messages have prefix equality probability 2^−16 at 32 bytes or longer, zero conditional on distinct messages. All further outputs are determined by that prefix on this domain. High degree coexists with complete conditional predictability. No inference to longer message lengths is justified.

Controls compare 256 evenly spaced inputs against the earlier model through three blocks and reapply the involutive transform with five direct checks. Transform cost is 16×32768 vector XORs plus rank elimination and 65536 hash calls for the table. Raw table size is 30 MiB excluding overhead. The coefficient checksum and ranks are in degree10 evidence.

## Reproduction, inventory and limitations

From the workspace root on little-endian x86 with POPCNT, GCC 13.3 and Python 3.12.3, run the following. Redirect to new names if retaining run logs. The activity runner regenerates its named evidence files. No solver, random search or timeout is used.

    bash experiments/run10.sh
    time python3 -B experiments/verify10.py
    time python3 -B experiments/degree10.py
    sha256sum -c SOURCE_MANIFEST.sha256

The runner records compiler flags and builds check10.so from model04, inverse10 and scalar source plus separate oneword10 and parity10 executables. Python helpers activity10 and slice10 supply definitions through explicit source prefixes, reusing base08 and check04 definitions. Evidence and logs are under their respective workspace directories. Evidence stems are oneword10, parity10, pair10, opt10, min10, unequal10, attain10, verify10 and degree10 with .txt extension. logs/run10.txt records activity wall times totalling about 19 s excluding builds. The original n=16 unequal witness check was strengthened to n=8 and rerun separately in logs/attain10.txt. Verification and degree runs took 7.486 and 25.236 s in logs/verify10.txt and logs/degree10.txt. Timings are observations.

Exploratory edge10, short10, double10, shift10 Python work and two10.cpp with scalar10.o and two10 binary are outside the proof chain. Preliminary namespace and source-splitting errors were corrected before certification. Partial triple tests were superseded by all 21 cases. Pilot records include logs/wordprobe10.txt, pairprobe10.txt, minprobe10b.txt, unequalprobe10.txt, twoprobe10.txt and twotime10.txt. No conclusion relies on pilot completion. See the cumulative assessment and appended map for priorities.

## Integrity

Both source checks passed before and after experimentation against SOURCE_MANIFEST.sha256.

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only named scalar sources and this campaign's artifacts were consulted, with ordinary local tool dependencies. No external research, directory searches or new isolation incident. Iteration 01's line-count glob remains a historical limitation. Additional matches could not be excluded and no unauthorized information was observed. No prior result requires retraction.
