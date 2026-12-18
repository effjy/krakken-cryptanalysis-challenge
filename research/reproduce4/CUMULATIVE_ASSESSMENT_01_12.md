# Twelve-iteration scientific synthesis

The [theorem index](THEOREM_INDEX.md) records all 60 entries, including verification results and conditional findings. Counts of entries are not counts of independent theorems. [Final assessment](FINAL_MATHEMATICAL_ASSESSMENT.md) ranks their significance.

## From components to full depth

| Stage | What changed | Boundary |
|---|---|---|
|01|Round inversion, byte branch nine, local differential maximum and projected rank nine|The projected sweep spans all 32 bits after two and eight rounds|
|02|Rate reachability and five conditioned substitution inputs|Common-state rate constraints limit input selection|
|03|512 transformed one-round constraints on a selected message family and 26 at two rounds for an unrestricted pair|The latter pair changes 391 capacity bits|
|04|Independent ranks, substitution formula, first-round family affine dimension 1957 and carry identity|The 256-bit prefix lacks complete pressure pairs|
|05|Inverse field algebra, exact small-support census, joint target ranks and carry criteria|Local cancellation may be jointly impossible|
|06|Commutation instability, full-width arithmetic criterion and equal-length cell completion|A universal criterion need not remain necessary after conditioning|
|07|Exact projected probability maximum 3/16 and restricted-base arithmetic|A uniform permutation input is a distinct population from padded messages|
|08|Common linear invariant spaces, exact orders and separate commutants|Layer conclusions require fresh proofs for the composition|
|09|Unequal cell completion, full graph and orbit certificates, two-block suffix classes|No general collision construction|
|10|Operation minima, squeeze graph rank and exhaustive two-byte degree|Full affine rank coexists with small entropy|
|11|Degree-based coset exclusions, readout and entropy identities|Truth-table rank depends strongly on message dimension|
|12|Degree ≥15 in both directions, mixed quadratic exclusions, replay and completion of the equal-length table|Selected product coordinates only, unrestricted minimum degree unknown|

## Nonlinear accounting

At the first chi after XOR absorption, count changed raw bytes, occupied aligned pairs and active S calls separately. For aligned XOR p,q the first call changes iff p differs from q. The second is unchanged iff S(u) XOR S(u XOR p XOR q)=q. Thus independent cancellation tests are necessary for local minima. Simultaneous attainability requires solving the base constraints. Scalar output byte weight verifies actual calls by S bijectivity. Rate-only minima 6 bytes, 4 cells and 5 calls are separate. Eight directions attain four cells. Each of 24 full-rate directions permits five operations on exactly a fraction 2^−35 of uniform bases. These fractions condition on the direction.

### Equal final remainders

All lengths are bytes. A single number is attained. Brackets give inclusive bounds. The two histories have the same incoming state. Zero initialization applies directly to single-block padded messages. The cells column is independent of the common state.

|Length|Cells|S calls from zero|S calls from arbitrary common state|
|---|---:|---|---|
|1–8|34|67,65,64,63,62,61,61,60 respectively|[57,68]|
|9–24|15|25|25|
|25–40|14|24|24|
|41–56|13|22|22|
|57–64|13|21|21|
|65–72|13|21|21|
|73–88|11|17|17|
|89–120|6|11|11|
|121|5|8|8|
|122–152|5|6|6|
|153|5|5|5|
|154–159|4|5|5|

The table combines K05-04/05, K06-04, K10-01/02 and K11-05 with K12-04. Exact for all 159 lengths from zero and 151 for every common state. The empty equal remainder has no distinct pair. The full-rank 57-byte target still works with additional free input bytes and translated bases. Through 72 a nonzero third column occupies only one lane, forcing nonzero parity and all four theta rows. A nonzero slice per row then occupies at most five input columns. Branch nine and the row-one pairing exception force 4+2+4+4 cells. A zero third column reduces to the earlier two-column difference lower bound, which holds even allowing arbitrary bases by the local support proof. Through 88 all four rows still give 14. If a row is absent, theta's common correction vanishes outside the first three columns and both endpoint parities vanish. A lone row would require a rotated copy in unavailable lane 11. With at least two rows the K10-02 three-column slice exclusions give at least 5+7 operations. Those preliminary bounds were sharpened in [K12-04](iterations/ITERATION_12.md). Matching the two exterior words raises the nonzero-exterior lower bound to 21. For zero exterior the two-row slice and wrap-bit test gives 17 through 88. The minimizing 73-byte witness uses 12 cells, one above the cell minimum.

Unequal final lengths have the mandatory highest nonzero byte 06 at the larger remainder. The complete cell table is in [Iteration 09](iterations/ITERATION_09.md). Operation minima remain separate. Five calls are impossible, at least eight are necessary through larger length 119, and K10-02 gives exactly 12 when the larger length is 88–95 and the shorter at least eight. For shorter lengths below eight the same 12 is a lower bound in that range. K07-04 excludes some cancellations on fixed directions only.

## Sponge identities and dependence

Take capacity c of 768 bits, rate r of 1280 bits, F bijective. A full block XOR translates r. At a fixed incoming state and final length n the state set after padding is F applied to a translated 8n-dimensional prefix space, of size 2^(8n). Distinct final blocks at that state give distinct full states. The delimiter 06 and final 80 combine into 86 at remainder 159. Exact multiples require one extra block. Decoding the last delimiter makes padded transcripts injective, but a valid transcript can be data at the start of another message. Output length is absent from absorption. Nonempty prefixes agree across requested lengths. There is no separate application tag in the scalar hash API.

For one free full block followed by n free bytes, group first states by their last 2048−8n bits. A class of size t yields exactly 2^(8n) states each of multiplicity t by choosing the unique compensating prefix per first block. Distinct classes have disjoint supports. For independent uniform messages of that length the full-state collision probability is sum(t²) divided by 2^(2560+8n), including identical messages.

Define M_cd as the number of rates r such that F(r,c) has capacity d. Both sums of this matrix are 2^1280 by bijectivity. If N_k counts histories by capacity after k arbitrary full blocks, N_0 is unit mass at zero and N_{k+1}=N_k M. A particular next state y has multiplicity N_k(capacity(F inverse(y))). Hence support size is exactly 2^1280 times the preceding number of occupied capacities. Fixed suffixes relabel these states. The rank-768 capacity projection of the K09-04 159-byte sample inside the first free block implies at least 769 capacities, hence at least 769×2^1280 states after two free blocks.

With independent uniform new data, a state with preceding capacity c receives probability p_C(c)/2^1280 before permutation. Capacity evolves by M/2^1280. For Shannon, collision and min-entropy the new state entropy equals 1280 plus previous capacity entropy of the same kind. Shannon gain is 1280−H(R|C). Independent-copy collision probability becomes 2^−1280 sum p_C(c)^2. It decreases weakly, strictly from step one to two because the first support cannot be a single complete fiber. Correlated data can erase the old rate and invalidate the averaging argument. No convergence rate or uniformity within arbitrary reachable sets follows.

Squeezing reads each rate then applies F. The state sequence is periodic from the start, with observed block period dividing the state period. A complete first rate leaves at most 2^768 possible continuations. Uniform initial state gives uniform marginals, yet joint entropy of any number of blocks is at most 2048. Two blocks therefore have mutual information at least 512 bits. Actual padded states need not have those marginals. For independent copies, prefix equality probabilities are sums of squared prefix masses and decrease weakly with requested length. None of these identities requires an ideal permutation. Treating the capacity as a work exponent would require additional assumptions and an explicit attack model.
