# Cumulative scientific ledger

Iteration 01. Permanent entries incorporate the identically numbered sections of [the report](iterations/ITERATION_01.md) and [raw results](evidence/results.txt). Append corrections without replacing entries.

* K01-01 — Analytical theorem. Scalar rounds bijective. Constant check limited to little-endian execution.
* K01-02 — Exact finite proof. M has byte branch number 9.
* K01-03 — Exact finite proof and theorem. S differential maximum 4, paired chi maximum probability 1/64 under uniform input.
* K01-04 — Theorem with finite proof. Single-byte variation before chi gives rank-9 projected one-round differences for the specified position.
* K01-05 — Exact finite exclusion. Same zero-based sweep spans rank 32 at rounds 2 and 8.

## Iteration 02

Permanent entries incorporate [the proofs and reproduction details](iterations/ITERATION_02.md), [witnesses](evidence/rate.txt) and [adjacent-slice enumeration](logs/adjacent.txt).

* K02-01 — Analytical theorem. Common-state full blocks permit arbitrary rate XOR. Equal final lengths permit exactly prefix-supported XOR. Unequal final lengths force highest nonzero byte 06.
* K02-02 — Analytical and exact finite proof. Separate first-chi minima are six raw bytes, four cells and five active substitutions for rate-only differences and over valid single-block padded pairs. Exactly eight rate differences attain four cells.
* K02-03 — Analytical and finite result. A four-cell rate difference confines the one-round K01 projection to a rank-26 space. The specified two- and eight-round sweeps span all 32 dimensions.
* K02-04 — Analytical theorem and finite certificates. Five conditioned first inputs predict 60 rate bits of one-round XOR, 90 bits with full visibility. The saved pair contradicts this prediction at two and eight rounds.

Historical isolation note retained from Iteration 01. The initial line-count glob could have counted additional matches. No unauthorized content was visible. Iteration 02 used explicit filenames.

## Iteration 03

Entries incorporate the [proofs and protocols](iterations/ITERATION_03.md), [rank witnesses](evidence/continue03.txt) and [two-round certificate](evidence/two03.txt).

* K03-01 — Analytical theorem with finite verification. Four fully visible pressure pairs give 512 predictable transformed XOR bits after one round for K02-04. The raw 256-bit prefix has 16 proven mask bits.
* K03-02 — Exact finite exclusion. K02-04's specified 159-byte family spans all 2048 dimensions affinely in pair differences after second chi, round two and round eight separately. First-round dimension lies between 1955 and 1958.
* K03-03 — Analytical construction and exact projected rank. Two unrestricted inputs pass a two-round test with 26 constraints on transformed rate observations. The fixed difference changes 391 capacity bits. The saved pair fails the analogous three- and eight-round tests.

No correction or new isolation incident. The Iteration 01 line-count uncertainty remains recorded.

## Iteration 04

Permanent entries incorporate [the verification report](iterations/ITERATION_04.md), [affine sweep](evidence/check04.txt), [dual checks](evidence/dual04.txt), [visibility and padding controls](evidence/domain04.txt), [field certificate](evidence/field04.txt) and [carry certificate](evidence/carry04.txt).

* K04-01 — Exact finite and analytical. S is inversion modulo 0x11d followed by XOR of identity and left rotations by 1 and 4, then XOR 0xa5. Only multipliers 0 and 1 commute with this binary linear map.
* K04-02 — Analytical and conditional on K02-02 for completeness. Unequal final lengths exclude all four-cell differences. Equal n permits max(0,n−153) of them. Padding controls passed for 320 messages.
* K04-03 — Exact finite. Independent model and least-pivot elimination reproduce the three full affine ranks on the K03-02 family and its earlier first-round sample ranks.
* K04-04 — Analytical and finite. First-round affine dimension on that family is exactly 1957. Output XOR bit 1887 is zero by low-two-bit complementation. Projected dimensions are 240 and 1220.
* K04-05 — Exact support ranks. K03-03 has six projected constraints with 144 or 152 bytes and 26 with 160 bytes. The selected unrestricted pair fails the corresponding 160-byte test at three and eight rounds.

Earlier bounds stand. No correction or new isolation incident. The initial Iteration 01 line-count limitation remains recorded.

## Iteration 05

Permanent entries incorporate [the proofs and reproduction protocols](iterations/ITERATION_05.md), [algebra](evidence/algebra05.txt), [support list](evidence/list05.txt), [domain witnesses](evidence/domain05.txt), [population checks](evidence/count05.txt) and [carry checks](evidence/carry05.txt).

* K05-01 — Analytical and exhaustive. D inverse is R⁶D. The trace criterion accounts for every nonzero-input differential count.
* K05-02 — Exact binary rank. HM+MH has rank 42 and nullity 22 per 64-bit diffusion slice for componentwise D.
* K05-03 — Exact support enumeration. Eight four-cell and 2384 five-cell directions exhaust the nonzero rate differences through five cells.
* K05-04 — Analytical and finite. Equal final lengths 89–120, 121–153 and 154–159 have minimum 6, 5 and 4 cells respectively. Unequal lengths with larger remainder 153–159 have minimum 5.
* K05-05 — Exact populations. Each of 24 full-rate directions admits five active operations on a fraction 2^−35 of bases. Equal n=122–152 has minimum 6 operations and 153–159 minimum 5. Unequal final lengths cannot attain 5.
* K05-06 — Analytical classification with truth tables. The unrotated second pressure word has constant low k-bit XOR for 3≤k≤31 exactly when the three effective masks vanish below k−1. Two bits admit the additional triple low flip.

No correction to earlier entries. The Iteration 01 line-count limitation remains recorded.

## Iteration 06

Entries incorporate the [proofs and protocols](iterations/ITERATION_06.md), [stability certificate](evidence/stability06.txt), [pressure witnesses](evidence/pressure06.txt), [transposed verification](evidence/review06.txt), [short-domain checks](evidence/short06.txt) and [three-column scan](evidence/three06.txt).

* K06-01 — Exact finite. The 704-dimensional full commutation space intersects its inverse image under the linear prefix only at zero. Individual H and M invariance also fails.
* K06-02 — Analytical reduction and finite counterexamples. K05-06's universal second-word prefix criterion extends through 64 bits. The shift-free expression itself fails at width 32.
* K06-03 — Exact independent elimination. All 2392 small-support directions match, with 24 rank-40 five-operation directions.
* K06-04 — Exact cell minima for equal final lengths 1–8, 9–24, 25–40, 41–72 and 73–88 are 34, 15, 14, 13 and 11. With K05-04 this completes equal nonempty final lengths. Unequal lengths remain partly open.

No previous entry was superseded. The historical line-count uncertainty remains documented.

## Iteration 07

Entries incorporate the [report and scope audit](iterations/ITERATION_07.md), [projected counts](evidence/prob07.txt), [scalar witness](evidence/witness07.txt), [arithmetic checks](evidence/arith07.txt), [domain witnesses](evidence/domain07.txt), [operation feasibility](evidence/ops07.txt) and [composition ranks](evidence/composition07.txt).

* K07-01 — Analytical and exact finite. Maximum one-round point probability of the K01 projected XOR is 3/16 for nonzero fixed differences and uniform unrestricted bases. The exhibited difference changes 107 capacity bits.
* K07-02 — Analytical. Fixed second operand gives an exact joint pressure criterion by composition of two fixed-addend tests.
* K07-03 — Exact cell minima for unequal final lengths with larger remainder 32–39, 72–87, 88–95 and 120–127 are respectively 32, 12, 8 and 7.
* K07-04 — Exact finite. Local operation lower-bound attainment for 40 fixed minimizing directions depends on the shorter message length. The first state is zero.
* K07-05 — Exact finite. Butterfly order 192 and fixed dimension 10. The linear products BL and LB have fixed dimension three.

No correction to earlier entries. Pilot failures and the historical line-count limitation are retained in the report.

## Iteration 08

Permanent entries incorporate [the proofs, scope and costs](iterations/ITERATION_08.md), [probability certificates](evidence/rank08.txt), [invariant spaces](evidence/linear08.txt), [orders and primality certificates](evidence/orders08.txt), [support search](evidence/dom08.txt), [four-row exclusion](evidence/sparse08.txt), [witnesses](evidence/witness08.txt), [relaxation](evidence/single08.txt), [rotation boundary](evidence/wrap08.txt) and [upper bounds](evidence/upper08.txt).

* K08-01 — Analytical and finite. All 2392 four- or five-cell listed directions have full joint rank at their shortest prefix. Each of the eight six-cell examples has a conditionally uniform cell there.
* K08-02 — Exact conditional upper bounds. The 24 seven-cell directions also obey the 3/16 point bound for uniform equal-length bases where admissible. Joint rank can be deficient despite uniform marginals.
* K08-03 — Analytical classification with finite closure certificates. Exactly nine common binary invariant subspaces of L and B, of dimensions 256j for j=0 through 8.
* K08-04 — Exact orders. L has order 64(2^113−1)(2^137−1). BL and LB have order 32(2^250−1).
* K08-05 — Analytical and finite. The 256 binary linear maps commuting separately with L and B reduce to eight with chi and one with pressure also required.
* K08-06 — Exact unequal-length cell minima at larger lengths 104–111, 112–119, 136–143, 144–151 and 152 are 11,10,9,8,6 respectively.
* K08-07 — Certified lower and upper bounds at 64–70, 71, 96–103 and 128–135 are [21,31], [20,31], [14,30], [11,28]. The preliminary lower bound 21 at 71 omitted the incoming wrap bit. The corrected branch certificate gives 20.

No earlier permanent result was changed. The historical Iteration 01 isolation limitation remains recorded.

## Iteration 09

Entries incorporate [the complete table, proofs and cumulative assessment](iterations/ITERATION_09.md), [extension exclusions and witnesses](evidence/extend09.txt), [global certificates](evidence/global09.txt), [independent controls](evidence/controls09.txt) and [hash controls](evidence/sponge09.txt). The report indexes the six primary and six alternate slice searches.

* K09-01 — Exact finite classification. At unequal larger final lengths 64–71, 96–103 and 128–135 the minimum first-chi cell counts are 24, 19 and 13. All 976 residual full-state feasibility systems were excluded in both directions. This completes the common-state final-block cell table.
* K09-02 — Full scalar orbit certificate. The first 2050 iterates of zero span the 2048-bit space. Identity is the only binary linear endomorphism commuting with F. No proper binary linear subspace is forward invariant.
* K09-03 — Indexed rounds are even permutations and their relative translations generate a group of order 128. F is even.
* K09-04 — Exact graph exclusions. Full permutation affine graph dimension 4096 and 159-byte message to final state graph dimension 3320. Direct observable graph dimension 2552 for the 160-byte hash prefix.
* K09-05 — Exhaustive one-round Q histograms. All nonzero one-byte XORs have maximum count two. Two-byte XOR 257 gives count four, falsifying a universal extension.
* K09-06 — Analytical sponge coset characterization. Two-block full collisions require matching first-state suffixes and compensating final bytes. The resulting counting lower bound gives no efficient collision construction.

No previous entries were removed or revised. Historical isolation limitation retained.

## Iteration 10

[Proofs, quantifiers and evidence index](iterations/ITERATION_10.md) and [ten-iteration assessment](CUMULATIVE_ASSESSMENT_01_10.md).

* K10-01 — Exact first-chi operation minima at equal lengths 1–8 from zero are 67,65,64,63,62,61,61,60. At 9–24 and 25–32 they are 25 and 24 for every common state.
* K10-02 — Exact common-state minima 11 at 89–120 and 8 at 121. Unequal larger length 88–95 costs at least 12, attained for shorter length at least eight.
* K10-03 — K09-02/03/04 reverified. No invariant binary coset partition of codimension one or two. The 159-byte to three-block graph has affine dimension 5112.
* K10-04 — Independent uniform full data blocks give an exact capacity collision recurrence. At least 769×2^1280 states occur after two. Even uniform initial states give dependent rate blocks.
* K10-05 — Exhaustive two-byte production minimum masked degrees 13,12,11,11 for 256,1280,2560,3840 bits. The first 256 bits are injective there.

No historical correction required. The Iteration 01 isolation limitation remains.

## Iteration 11

[Proofs, assumptions, reproduction and evidence](iterations/ITERATION_11.md)

* K11-01 — Exhaustive one- and two-byte degree profiles for every prefix through 3840 bits. Two-byte least masked degrees descend from 15 to 11.
* K11-02 — One-byte truth ranks 254 at 256 bits and 256 first at 259 bits. Exactly four individual input bits admit affine readout at 256 bits.
* K11-03 — Full F output parities have degree ≥14, inverse parities ≥12. No coset partition maps to another of equal codimension 1–14. Orbit and graph ranks independently reproduced.
* K11-04 — Exact capacity transition counts, entropy increments under independent uniform absorption and a 512-bit mutual information floor for two rate blocks from uniform state.
* K11-05 — Exact common-state first-chi operation minima 24,22,21 for equal lengths 33–40,41–56,57–64. Remaining bounds 14–21 at 65–72 and 12–21 at 73–88.
* K11-06 — Finite scalar verification on 4251 hash comparisons and 2050 state controls. Native byte ordering limits portability claims.

Previous entries and historical isolation caveat retained.

## Iteration 12 | Campaign closure

[Proofs and audit](iterations/ITERATION_12.md) · [All 59 findings and evidence](THEOREM_INDEX.md) · [Final assessment](FINAL_MATHEMATICAL_ASSESSMENT.md)

* K12-01 — Every nonzero output parity of F and its inverse has degree at least 15. No binary coset partition maps to another of the same codimension from 1 through 15.
* K12-02 — No universal nonzero affine-plus-quadratic graph equation using arbitrary linear terms and products within the first 64 input and first 64 output bits, for F or the 159-byte message to first-rate graph.
* K12-03 — Orbit span 2048, full graph affine dimension 4096, constant rank eight and message graph dimensions 3320, 2552, 5112 reproduced. The linear centralizer, invariant linear space and parity deductions survive review.

K12-01 strengthens K11-03. Earlier intervals, counterexamples and the Iteration 01 isolation limitation remain in force as historical records. Exact claims for equal 1–8 byte operation minima require initial zero. No new historical result was retracted. Closed after twelve iterations.

### Final activity addendum within Iteration 12

* K12-04 — Exact first-chi operation minima for all common states are 21 at equal 65–72 bytes and 17 at 73–88. This closes the intervals in K11-05. All 159 positive equal remainders are classified from zero, 151 for arbitrary common states.

The preceding count of 59 was the interim tally before the final activity cross-check. The final total is 60. The latest conclusion is incorporated into the final index and assessments.
