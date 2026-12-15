# Cumulative scientific ledger

Iteration 01. Permanent entries incorporate the identically numbered sections of [the report](reproduce4/iterations/ITERATION_01.md) and [raw results](reproduce4/evidence/results.txt). Append corrections without replacing entries.

* K01-01 — Analytical theorem. Scalar rounds bijective. Constant check limited to little-endian execution.
* K01-02 — Exact finite proof. M has byte branch number 9.
* K01-03 — Exact finite proof and theorem. S differential maximum 4, paired chi maximum probability 1/64 under uniform input.
* K01-04 — Theorem with finite proof. Single-byte variation before chi gives rank-9 projected one-round differences for the specified position.
* K01-05 — Exact finite exclusion. Same zero-based sweep spans rank 32 at rounds 2 and 8.

## Iteration 02

Permanent entries incorporate [the proofs and reproduction details](reproduce4/iterations/ITERATION_02.md), [witnesses](reproduce4/evidence/rate.txt) and [adjacent-slice enumeration](reproduce4/logs/adjacent.txt).

* K02-01 — Analytical theorem. Common-state full blocks permit arbitrary rate XOR. Equal final lengths permit exactly prefix-supported XOR. Unequal final lengths force highest nonzero byte 06.
* K02-02 — Analytical and exact finite proof. Separate first-chi minima are six raw bytes, four cells and five active substitutions for rate-only differences and over valid single-block padded pairs. Exactly eight rate differences attain four cells.
* K02-03 — Analytical and finite result. A four-cell rate difference confines the one-round K01 projection to a rank-26 space. The specified two- and eight-round sweeps span all 32 dimensions.
* K02-04 — Analytical theorem and finite certificates. Five conditioned first inputs predict 60 rate bits of one-round XOR, 90 bits with full visibility. The saved pair contradicts this prediction at two and eight rounds.

Historical isolation note retained from Iteration 01. The initial line-count glob could have counted additional matches. No unauthorized content was visible. Iteration 02 used explicit filenames.

## Iteration 03

Entries incorporate the [proofs and protocols](reproduce4/iterations/ITERATION_03.md), [rank witnesses](reproduce4/evidence/continue03.txt) and [two-round certificate](reproduce4/evidence/two03.txt).

* K03-01 — Analytical theorem with finite verification. Four fully visible pressure pairs give 512 predictable transformed XOR bits after one round for K02-04. The raw 256-bit prefix has 16 proven mask bits.
* K03-02 — Exact finite exclusion. K02-04's specified 159-byte family spans all 2048 dimensions affinely in pair differences after second chi, round two and round eight separately. First-round dimension lies between 1955 and 1958.
* K03-03 — Analytical construction and exact projected rank. Two unrestricted inputs pass a two-round test with 26 constraints on transformed rate observations. The fixed difference changes 391 capacity bits. The saved pair fails the analogous three- and eight-round tests.

No correction or new isolation incident. The Iteration 01 line-count uncertainty remains recorded.

## Iteration 04

Permanent entries incorporate [the verification report](reproduce4/iterations/ITERATION_04.md), [affine sweep](reproduce4/evidence/check04.txt), [dual checks](reproduce4/evidence/dual04.txt), [visibility and padding controls](reproduce4/evidence/domain04.txt), [field certificate](reproduce4/evidence/field04.txt) and [carry certificate](reproduce4/evidence/carry04.txt).

* K04-01 — Exact finite and analytical. S is inversion modulo 0x11d followed by XOR of identity and left rotations by 1 and 4, then XOR 0xa5. Only multipliers 0 and 1 commute with this binary linear map.
* K04-02 — Analytical and conditional on K02-02 for completeness. Unequal final lengths exclude all four-cell differences. Equal n permits max(0,n−153) of them. Padding controls passed for 320 messages.
* K04-03 — Exact finite. Independent model and least-pivot elimination reproduce the three full affine ranks on the K03-02 family and its earlier first-round sample ranks.
* K04-04 — Analytical and finite. First-round affine dimension on that family is exactly 1957. Output XOR bit 1887 is zero by low-two-bit complementation. Projected dimensions are 240 and 1220.
* K04-05 — Exact support ranks. K03-03 has six projected constraints with 144 or 152 bytes and 26 with 160 bytes. The selected unrestricted pair fails the corresponding 160-byte test at three and eight rounds.

Earlier bounds stand. No correction or new isolation incident. The initial Iteration 01 line-count limitation remains recorded.

## Iteration 05

Permanent entries incorporate [the proofs and reproduction protocols](reproduce4/iterations/ITERATION_05.md), [algebra](reproduce4/evidence/algebra05.txt), [support list](reproduce4/evidence/list05.txt), [domain witnesses](reproduce4/evidence/domain05.txt), [population checks](reproduce4/evidence/count05.txt) and [carry checks](reproduce4/evidence/carry05.txt).

* K05-01 — Analytical and exhaustive. D inverse is R⁶D. The trace criterion accounts for every nonzero-input differential count.
* K05-02 — Exact binary rank. HM+MH has rank 42 and nullity 22 per 64-bit diffusion slice for componentwise D.
* K05-03 — Exact support enumeration. Eight four-cell and 2384 five-cell directions exhaust the nonzero rate differences through five cells.
* K05-04 — Analytical and finite. Equal final lengths 89–120, 121–153 and 154–159 have minimum 6, 5 and 4 cells respectively. Unequal lengths with larger remainder 153–159 have minimum 5.
* K05-05 — Exact populations. Each of 24 full-rate directions admits five active operations on a fraction 2^−35 of bases. Equal n=122–152 has minimum 6 operations and 153–159 minimum 5. Unequal final lengths cannot attain 5.
* K05-06 — Analytical classification with truth tables. The unrotated second pressure word has constant low k-bit XOR for 3≤k≤31 exactly when the three effective masks vanish below k−1. Two bits admit the additional triple low flip.

No correction to earlier entries. The Iteration 01 line-count limitation remains recorded.

## Iteration 06

Entries incorporate the [proofs and protocols](reproduce4/iterations/ITERATION_06.md), [stability certificate](reproduce4/evidence/stability06.txt), [pressure witnesses](reproduce4/evidence/pressure06.txt), [transposed verification](reproduce4/evidence/review06.txt), [short-domain checks](reproduce4/evidence/short06.txt) and [three-column scan](reproduce4/evidence/three06.txt).

* K06-01 — Exact finite. The 704-dimensional full commutation space intersects its inverse image under the linear prefix only at zero. Individual H and M invariance also fails.
* K06-02 — Analytical reduction and finite counterexamples. K05-06's universal second-word prefix criterion extends through 64 bits. The shift-free expression itself fails at width 32.
* K06-03 — Exact independent elimination. All 2392 small-support directions match, with 24 rank-40 five-operation directions.
* K06-04 — Exact cell minima for equal final lengths 1–8, 9–24, 25–40, 41–72 and 73–88 are 34, 15, 14, 13 and 11. With K05-04 this completes equal nonempty final lengths. Unequal lengths remain partly open.

No previous entry was superseded. The historical line-count uncertainty remains documented.

## Iteration 07

Entries incorporate the [report and scope audit](reproduce4/iterations/ITERATION_07.md), [projected counts](reproduce4/evidence/prob07.txt), [scalar witness](reproduce4/evidence/witness07.txt), [arithmetic checks](reproduce4/evidence/arith07.txt), [domain witnesses](reproduce4/evidence/domain07.txt), [operation feasibility](reproduce4/evidence/ops07.txt) and [composition ranks](reproduce4/evidence/composition07.txt).

* K07-01 — Analytical and exact finite. Maximum one-round point probability of the K01 projected XOR is 3/16 for nonzero fixed differences and uniform unrestricted bases. The exhibited difference changes 107 capacity bits.
* K07-02 — Analytical. Fixed second operand gives an exact joint pressure criterion by composition of two fixed-addend tests.
* K07-03 — Exact cell minima for unequal final lengths with larger remainder 32–39, 72–87, 88–95 and 120–127 are respectively 32, 12, 8 and 7.
* K07-04 — Exact finite. Local operation lower-bound attainment for 40 fixed minimizing directions depends on the shorter message length. The first state is zero.
* K07-05 — Exact finite. Butterfly order 192 and fixed dimension 10. The linear products BL and LB have fixed dimension three.

No correction to earlier entries. Pilot failures and the historical line-count limitation are retained in the report.

## Iteration 08

Permanent entries incorporate [the proofs, scope and costs](reproduce4/iterations/ITERATION_08.md), [probability certificates](reproduce4/evidence/rank08.txt), [invariant spaces](reproduce4/evidence/linear08.txt), [orders and primality certificates](reproduce4/evidence/orders08.txt), [support search](reproduce4/evidence/dom08.txt), [four-row exclusion](reproduce4/evidence/sparse08.txt), [witnesses](reproduce4/evidence/witness08.txt), [relaxation](reproduce4/evidence/single08.txt), [rotation boundary](reproduce4/evidence/wrap08.txt) and [upper bounds](reproduce4/evidence/upper08.txt).

* K08-01 — Analytical and finite. All 2392 four- or five-cell listed directions have full joint rank at their shortest prefix. Each of the eight six-cell examples has a conditionally uniform cell there.
* K08-02 — Exact conditional upper bounds. The 24 seven-cell directions also obey the 3/16 point bound for uniform equal-length bases where admissible. Joint rank can be deficient despite uniform marginals.
* K08-03 — Analytical classification with finite closure certificates. Exactly nine common binary invariant subspaces of L and B, of dimensions 256j for j=0 through 8.
* K08-04 — Exact orders. L has order 64(2^113−1)(2^137−1). BL and LB have order 32(2^250−1).
* K08-05 — Analytical and finite. The 256 binary linear maps commuting separately with L and B reduce to eight with chi and one with pressure also required.
* K08-06 — Exact unequal-length cell minima at larger lengths 104–111, 112–119, 136–143, 144–151 and 152 are 11,10,9,8,6 respectively.
* K08-07 — Certified lower and upper bounds at 64–70, 71, 96–103 and 128–135 are [21,31], [20,31], [14,30], [11,28]. The preliminary lower bound 21 at 71 omitted the incoming wrap bit. The corrected branch certificate gives 20.

No earlier permanent result was changed. The historical Iteration 01 isolation limitation remains recorded.

## Iteration 09

Entries incorporate [the complete table, proofs and cumulative assessment](reproduce4/iterations/ITERATION_09.md), [extension exclusions and witnesses](reproduce4/evidence/extend09.txt), [global certificates](reproduce4/evidence/global09.txt), [independent controls](reproduce4/evidence/controls09.txt) and [hash controls](reproduce4/evidence/sponge09.txt). The report indexes the six primary and six alternate slice searches.

* K09-01 — Exact finite classification. At unequal larger final lengths 64–71, 96–103 and 128–135 the minimum first-chi cell counts are 24, 19 and 13. All 976 residual full-state feasibility systems were excluded in both directions. This completes the common-state final-block cell table.
* K09-02 — Full scalar orbit certificate. The first 2050 iterates of zero span the 2048-bit space. Identity is the only binary linear endomorphism commuting with F. No proper binary linear subspace is forward invariant.
* K09-03 — Indexed rounds are even permutations and their relative translations generate a group of order 128. F is even.
* K09-04 — Exact graph exclusions. Full permutation affine graph dimension 4096 and 159-byte message to final state graph dimension 3320. Direct observable graph dimension 2552 for the 160-byte hash prefix.
* K09-05 — Exhaustive one-round Q histograms. All nonzero one-byte XORs have maximum count two. Two-byte XOR 257 gives count four, falsifying a universal extension.
* K09-06 — Analytical sponge coset characterization. Two-block full collisions require matching first-state suffixes and compensating final bytes. The resulting counting lower bound gives no efficient collision construction.

No previous entries were removed or revised. Historical isolation limitation retained.

## Iteration 10

[Proofs, quantifiers and evidence index](reproduce4/iterations/ITERATION_10.md) and [ten-iteration assessment](reproduce4/CUMULATIVE_ASSESSMENT_01_10.md).

* K10-01 — Exact first-chi operation minima at equal lengths 1–8 from zero are 67,65,64,63,62,61,61,60. At 9–24 and 25–32 they are 25 and 24 for every common state.
* K10-02 — Exact common-state minima 11 at 89–120 and 8 at 121. Unequal larger length 88–95 costs at least 12, attained for shorter length at least eight.
* K10-03 — K09-02/03/04 reverified. No invariant binary coset partition of codimension one or two. The 159-byte to three-block graph has affine dimension 5112.
* K10-04 — Independent uniform full data blocks give an exact capacity collision recurrence. At least 769×2^1280 states occur after two. Even uniform initial states give dependent rate blocks.
* K10-05 — Exhaustive two-byte production minimum masked degrees 13,12,11,11 for 256,1280,2560,3840 bits. The first 256 bits are injective there.

No historical correction required. The Iteration 01 isolation limitation remains.

## Iteration 11

[Proofs, assumptions, reproduction and evidence](reproduce4/iterations/ITERATION_11.md)

* K11-01 — Exhaustive one- and two-byte degree profiles for every prefix through 3840 bits. Two-byte least masked degrees descend from 15 to 11.
* K11-02 — One-byte truth ranks 254 at 256 bits and 256 first at 259 bits. Exactly four individual input bits admit affine readout at 256 bits.
* K11-03 — Full F output parities have degree ≥14, inverse parities ≥12. No coset partition maps to another of equal codimension 1–14. Orbit and graph ranks independently reproduced.
* K11-04 — Exact capacity transition counts, entropy increments under independent uniform absorption and a 512-bit mutual information floor for two rate blocks from uniform state.
* K11-05 — Exact common-state first-chi operation minima 24,22,21 for equal lengths 33–40,41–56,57–64. Remaining bounds 14–21 at 65–72 and 12–21 at 73–88.
* K11-06 — Finite scalar verification on 4251 hash comparisons and 2050 state controls. Native byte ordering limits portability claims.

Previous entries and historical isolation caveat retained.

## Iteration 12 | Campaign closure

[Proofs and audit](reproduce4/iterations/ITERATION_12.md) · [All 59 findings and evidence](reproduce4/THEOREM_INDEX.md) · [Final assessment](reproduce4/FINAL_MATHEMATICAL_ASSESSMENT.md)

* K12-01 — Every nonzero output parity of F and its inverse has degree at least 15. No binary coset partition maps to another of the same codimension from 1 through 15.
* K12-02 — No universal nonzero affine-plus-quadratic graph equation using arbitrary linear terms and products within the first 64 input and first 64 output bits, for F or the 159-byte message to first-rate graph.
* K12-03 — Orbit span 2048, full graph affine dimension 4096, constant rank eight and message graph dimensions 3320, 2552, 5112 reproduced. The linear centralizer, invariant linear space and parity deductions survive review.

K12-01 strengthens K11-03. Earlier intervals, counterexamples and the Iteration 01 isolation limitation remain in force as historical records. Exact claims for equal 1–8 byte operation minima require initial zero. No new historical result was retracted. Closed after twelve iterations.

### Final activity addendum within Iteration 12

* K12-04 — Exact first-chi operation minima for all common states are 21 at equal 65–72 bytes and 17 at 73–88. This closes the intervals in K11-05. All 159 positive equal remainders are classified from zero, 151 for arbitrary common states.

The preceding count of 59 was the interim tally before the final activity cross-check. The final total is 60. The latest conclusion is incorporated into the final index and assessments.

---

# Comparative scientific investigation

## Method and integrity

The comparison uses one primary classification per permanent finding. Match the object, domain, quantifier, initial state, round and observation width before comparing the conclusions. For mixed results the main contribution determines the primary class. The individual entries record important differences among components. A denotes equivalent independent derivation, B a strengthening, C a distinct complementary result, D a contribution with no historical equivalent identified in this pass, E historical corroboration through verification, F a discrepancy requiring reconciliation, and G an indeterminate comparison. The archived evidence codes A, E and C separately denote analytical argument, exact finite certificate and finite implementation check.

Before editing, Ledger 19 matched the archived ledger byte for byte. Initial SHA-256 `6edf397f81d664abe253d547490c3390e30fa809ad218d4dbfdfd1f84fffd635`. Both manifests passed before and after editing, with 2 source entries and 303 final entries. The inventory covers historical ledgers 01–18, all twelve independent reports and all 60 independent identifiers. The supporting documentation includes the [research map](reproduce4/RESEARCH_MAP.md), [theorem index](reproduce4/THEOREM_INDEX.md), [ten-iteration assessment](reproduce4/CUMULATIVE_ASSESSMENT_01_10.md), [twelve-iteration assessment](reproduce4/CUMULATIVE_ASSESSMENT_01_12.md), [final assessment](reproduce4/FINAL_MATHEMATICAL_ASSESSMENT.md), [open problems](reproduce4/OPEN_PROBLEMS.md) and [reproduction notes](reproduce4/REPRODUCIBILITY.md).

## Primary classification of all findings

| Finding | Classification |
|---|---|
| [K01-01](#k01-01-comparison) | A — Independent rediscovery |
| [K01-02](#k01-02-comparison) | A — Independent rediscovery |
| [K01-03](#k01-03-comparison) | A — Independent rediscovery |
| [K01-04](#k01-04-comparison) | C — Complementary result |
| [K01-05](#k01-05-comparison) | C — Complementary result |
| [K02-01](#k02-01-comparison) | B — Strengthened historical result |
| [K02-02](#k02-02-comparison) | F — Discrepancy |
| [K02-03](#k02-03-comparison) | C — Complementary result |
| [K02-04](#k02-04-comparison) | C — Complementary result |
| [K03-01](#k03-01-comparison) | C — Complementary result |
| [K03-02](#k03-02-comparison) | C — Complementary result |
| [K03-03](#k03-03-comparison) | C — Complementary result |
| [K04-01](#k04-01-comparison) | B — Strengthened historical result |
| [K04-02](#k04-02-comparison) | B — Strengthened historical result |
| [K04-03](#k04-03-comparison) | C — Complementary result |
| [K04-04](#k04-04-comparison) | D — New contribution |
| [K04-05](#k04-05-comparison) | C — Complementary result |
| [K05-01](#k05-01-comparison) | B — Strengthened historical result |
| [K05-02](#k05-02-comparison) | D — New contribution |
| [K05-03](#k05-03-comparison) | B — Strengthened historical result |
| [K05-04](#k05-04-comparison) | D — New contribution |
| [K05-05](#k05-05-comparison) | B — Strengthened historical result |
| [K05-06](#k05-06-comparison) | B — Strengthened historical result |
| [K06-01](#k06-01-comparison) | D — New contribution |
| [K06-02](#k06-02-comparison) | B — Strengthened historical result |
| [K06-03](#k06-03-comparison) | C — Complementary result |
| [K06-04](#k06-04-comparison) | D — New contribution |
| [K07-01](#k07-01-comparison) | D — New contribution |
| [K07-02](#k07-02-comparison) | C — Complementary result |
| [K07-03](#k07-03-comparison) | D — New contribution |
| [K07-04](#k07-04-comparison) | C — Complementary result |
| [K07-05](#k07-05-comparison) | D — New contribution |
| [K08-01](#k08-01-comparison) | B — Strengthened historical result |
| [K08-02](#k08-02-comparison) | C — Complementary result |
| [K08-03](#k08-03-comparison) | D — New contribution |
| [K08-04](#k08-04-comparison) | D — New contribution |
| [K08-05](#k08-05-comparison) | D — New contribution |
| [K08-06](#k08-06-comparison) | D — New contribution |
| [K08-07](#k08-07-comparison) | D — New contribution |
| [K09-01](#k09-01-comparison) | D — New contribution |
| [K09-02](#k09-02-comparison) | D — New contribution |
| [K09-03](#k09-03-comparison) | A — Independent rediscovery |
| [K09-04](#k09-04-comparison) | D — New contribution |
| [K09-05](#k09-05-comparison) | C — Complementary result |
| [K09-06](#k09-06-comparison) | B — Strengthened historical result |
| [K10-01](#k10-01-comparison) | D — New contribution |
| [K10-02](#k10-02-comparison) | D — New contribution |
| [K10-03](#k10-03-comparison) | D — New contribution |
| [K10-04](#k10-04-comparison) | B — Strengthened historical result |
| [K10-05](#k10-05-comparison) | D — New contribution |
| [K11-01](#k11-01-comparison) | D — New contribution |
| [K11-02](#k11-02-comparison) | D — New contribution |
| [K11-03](#k11-03-comparison) | C — Complementary result |
| [K11-04](#k11-04-comparison) | B — Strengthened historical result |
| [K11-05](#k11-05-comparison) | D — New contribution |
| [K11-06](#k11-06-comparison) | E — Independent verification |
| [K12-01](#k12-01-comparison) | C — Complementary result |
| [K12-02](#k12-02-comparison) | C — Complementary result |
| [K12-03](#k12-03-comparison) | C — Complementary result |
| [K12-04](#k12-04-comparison) | D — New contribution |

## Individual mathematical comparisons

### K01-01 comparison

Analytical theorem. Scalar rounds bijective. Constant check limited to little-endian execution. All indexed scalar rounds. Actual constant bytes checked on little-endian host only.

**Archived verification** · AC · Program output replayed, reasoning reviewed. [K01-01](reproduce4/iterations/ITERATION_01.md) · [study.py](reproduce4/experiments/study.py) [results.txt](reproduce4/evidence/results.txt)

**Comparative class A** · 18 “Full-round sign and invertibility” proves the same scalar bijection by layer inversion. Constant-byte checks share the little-endian premise.

### K01-02 comparison

Exact finite proof. M has byte branch number 9. Single M byte slice over the stated field. No multi-round trail bound.

**Archived verification** · E · Program output replayed, reasoning reviewed. [K01-02](reproduce4/iterations/ITERATION_01.md) · [study.py](reproduce4/experiments/study.py) [results.txt](reproduce4/evidence/results.txt)

**Comparative class A** · 18 “Circulant power versus byte diffusion” obtains nine for the same single-slice byte branch number. Neither branch argument transfers directly through a nonlinear round.

### K01-03 comparison

Exact finite proof and theorem. S differential maximum 4, paired chi maximum probability 1/64 under uniform input. Uniform 16-bit pair with fixed nonzero XOR. No intercell independence inferred for messages.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K01-03](reproduce4/iterations/ITERATION_01.md) · [study.py](reproduce4/experiments/study.py) [results.txt](reproduce4/evidence/results.txt)

**Comparative class A** · 18 “Exact serial-cell model and spectra” and 01 “maximum differential-probability trichotomy” cover the same maxima. Exact DDT counts under uniform local bases leave correlated cell inputs outside scope.

### K01-04 comparison

Theorem with finite proof. Single-byte variation before chi gives rank-9 projected one-round differences for the specified position. One round, low byte of lane zero before chi via inverse prefix. Unrestricted base.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K01-04](reproduce4/iterations/ITERATION_01.md) · [study.py](reproduce4/experiments/study.py) [results.txt](reproduce4/evidence/results.txt)

**Comparative class C** · 13 §7 uses inverse-prefix placement and tail peeling for sparse Chi support. Rank nine on a specified 32-bit projection measures affine restrictions and is distinct from peeled support.

### K01-05 comparison

Exact finite exclusion. Same zero-based sweep spans rank 32 at rounds 2 and 8. Zero-base 256-value sweep, same 32-bit projection only.

**Archived verification** · E · Program output replayed, reasoning reviewed. [K01-05](reproduce4/iterations/ITERATION_01.md) · [study.py](reproduce4/experiments/study.py) [results.txt](reproduce4/evidence/results.txt)

**Comparative class C** · 17 §17.24 and 11 RX-001 use later-round affine exclusion with different pair families. Full rank here concerns the same pre-Chi position sweep and only its 32-bit projection.

### K02-01 comparison

Analytical theorem. Common-state full blocks permit arbitrary rate XOR. Equal final lengths permit exactly prefix-supported XOR. Unequal final lengths force highest nonzero byte 06. Common incoming state and final remainders below 160. Independent earlier states excluded.

**Archived verification** · A · Historical review. [K02-01](reproduce4/iterations/ITERATION_02.md) · [rate.py](reproduce4/experiments/rate.py) [rate.txt](reproduce4/evidence/rate.txt)

**Comparative class B** · 18 Iteration 9 proves injective byte framing. Comparing two padded encodings at a common state gives exact difference sets, including the unequal-length delimiter; an arbitrary common state cancels.

### K02-02 comparison

Analytical and exact finite proof. Separate first-chi minima are six raw bytes, four cells and five active substitutions for rate-only differences and over valid single-block padded pairs. Exactly eight rate differences attain four cells. Common-state rate and union of padded domains. Separate minima may require different directions.

**Archived verification** · AE · Historical review. [K02-02](reproduce4/iterations/ITERATION_02.md) · [rate.py](reproduce4/experiments/rate.py) [rate.txt](reproduce4/evidence/rate.txt) [adjacent.py](reproduce4/experiments/adjacent.py) [adjacent.txt](reproduce4/logs/adjacent.txt)

**Comparative class F** · 01 “exact first-block Chi1 minimum is 5” proves the five-call H159 minimum and six H159 four-cell directions. Eight here counts full-rate directions. K04-02 predicts six at n=159. The raw-byte, cell and call optima concern separate counts.

### K02-03 comparison

Analytical and finite result. A four-cell rate difference confines the one-round K01 projection to a rank-26 space. The specified two- and eight-round sweeps span all 32 dimensions. Specific four-cell difference and Q. Later spans disprove only affine continuation on that sweep.

**Archived verification** · AE · Historical review. [K02-03](reproduce4/iterations/ITERATION_02.md) · [rate.py](reproduce4/experiments/rate.py) [rate.txt](reproduce4/evidence/rate.txt)

**Comparative class C** · 17 §§17.31–35 studies minimum-activity H159 endpoints. Same motivation, different selected direction and projection. Rank 26 and later rank 32 are claims about the stated sweep.

### K02-04 comparison

Analytical theorem and finite certificates. Five conditioned first inputs predict 60 rate bits of one-round XOR, 90 bits with full visibility. The saved pair contradicts this prediction at two and eight rounds. Five prescribed S inputs on the stated message family. Later failure is a counterexample.

**Archived verification** · AE · Historical review. [K02-04](reproduce4/iterations/ITERATION_02.md) · [rate.py](reproduce4/experiments/rate.py) [rate.txt](reproduce4/evidence/rate.txt)

**Comparative class C** · 14 §14.10.1 has conditioned one-round mask relations in a different visibility and direction-selection design. Compare exact masks and bases, not only counts. A later witness invalidates continuation of the stated predictor.

### K03-01 comparison

Analytical theorem with finite verification. Four fully visible pressure pairs give 512 predictable transformed XOR bits after one round for K02-04. The raw 256-bit prefix has 16 proven mask bits. K02-04 family with first 160 output bytes. Transformed and raw tests overlap.

**Archived verification** · AC · Historical review. [K03-01](reproduce4/iterations/ITERATION_03.md) · [two03.py](reproduce4/experiments/two03.py) [two03.txt](reproduce4/evidence/two03.txt) [continue03.py](reproduce4/experiments/continue03.py) [continue03.txt](reproduce4/evidence/continue03.txt)

**Comparative class C** · 14 §14.10.1 and 17 §§17.31–35 use fixed first-round bits. Invertible Pressure-pair coordinates change the observation model; 512 transformed bits cannot be counted as 512 raw digest masks.

### K03-02 comparison

Exact finite exclusion. K02-04's specified 159-byte family spans all 2048 dimensions affinely in pair differences after second chi, round two and round eight separately. First-round dimension lies between 1955 and 1958. Fixed difference and five-target family only. K04-04 sharpens first-round interval.

**Archived verification** · E · Historical review. [K03-02](reproduce4/iterations/ITERATION_03.md) · [continue03.py](reproduce4/experiments/continue03.py) [continue03.txt](reproduce4/evidence/continue03.txt)

**Comparative class C** · 17 §§17.24,17.34 and 11 REB-001-R3 use spanning certificates on other fixed-difference or conditioned families. The after-second-Chi node and the full-state round endpoints here have distinct certificates.

### K03-03 comparison

Analytical construction and exact projected rank. Two unrestricted inputs pass a two-round test with 26 constraints on transformed rate observations. The fixed difference changes 391 capacity bits. The saved pair fails the analogous three- and eight-round tests. Two unrestricted permutation inputs. Capacity changes preclude a common-state rate pair.

**Archived verification** · AE · Historical review. [K03-03](reproduce4/iterations/ITERATION_03.md) · [two03.py](reproduce4/experiments/two03.py) [two03.txt](reproduce4/evidence/two03.txt)

**Comparative class C** · 13 ROT-DDT-R2-001 gives a different two-round related-input test using local DDT support under a rotational construction. Capacity-changing XOR here excludes a common-state message interpretation.

### K04-01 comparison

Exact finite and analytical. S is inversion modulo 0x11d followed by XOR of identity and left rotations by 1 and 4, then XOR 0xa5. Only multipliers 0 and 1 commute with this binary linear map. Given byte basis and S table. Multiplier commutation is with D only.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K04-01](reproduce4/iterations/ITERATION_04.md) · [field04.py](reproduce4/experiments/field04.py) [field04.txt](reproduce4/evidence/field04.txt)

**Comparative class B** · 18 “Exact serial-cell model and spectra” models the substitution and its spectra. The byte-field expression and exact multiplier commutation test add a structural algebraic description.

### K04-02 comparison

Analytical and conditional on K02-02 for completeness. Unequal final lengths exclude all four-cell differences. Equal n permits max(0,n−153) of them. Padding controls passed for 320 messages. Final blocks sharing state, using K02-02 completeness. Padding tests finite.

**Archived verification** · AC · Historical review. [K04-02](reproduce4/iterations/ITERATION_04.md) · [domain04.py](reproduce4/experiments/domain04.py) [domain04.txt](reproduce4/evidence/domain04.txt) [dual04.txt](reproduce4/evidence/dual04.txt)

**Comparative class B** · 01 four-cell support census treats H159. The prefix admissibility test recovers six there and gives exact counts for all equal final lengths, with a separate unequal exclusion.

### K04-03 comparison

Exact finite. Independent model and least-pivot elimination reproduce the three full affine ranks on the K03-02 family and its earlier first-round sample ranks. Same K03-02 family. Finite spanning sets suffice for exclusion.

**Archived verification** · E · Historical review. [K04-03](reproduce4/iterations/ITERATION_04.md) · [check04.py](reproduce4/experiments/check04.py) [check04.txt](reproduce4/evidence/check04.txt)

**Comparative class C** · 17 §17.24 offers a historical methodological analogue. The independent model and opposite pivot convention verify K03-02 within the campaign, with no established historical certificate on this exact family.

### K04-04 comparison

Analytical and finite. First-round affine dimension on that family is exactly 1957. Output XOR bit 1887 is zero by low-two-bit complementation. Projected dimensions are 240 and 1220. Same conditioned family, one round. Projections at 32 and 160 bytes.

**Archived verification** · AE · Historical review. [K04-04](reproduce4/iterations/ITERATION_04.md) · [check04.py](reproduce4/experiments/check04.py) [check04.txt](reproduce4/evidence/check04.txt) [carry04.py](reproduce4/experiments/carry04.py) [carry04.txt](reproduce4/evidence/carry04.txt)

**Comparative class D** · 14 §14.10.1 has lower bounds on the number of fixed bits of specified families. Here dual constraints plus spanning witnesses determine the whole affine dimension on a specified family and its projections.

### K04-05 comparison

Exact support ranks. K03-03 has six projected constraints with 144 or 152 bytes and 26 with 160 bytes. The selected unrestricted pair fails the corresponding 160-byte test at three and eight rounds. Selected unrestricted pair. Constraints from relaxed support, no global optimality.

**Archived verification** · E · Historical review. [K04-05](reproduce4/iterations/ITERATION_04.md) · [domain04.py](reproduce4/experiments/domain04.py) [domain04.txt](reproduce4/evidence/domain04.txt) [dual04.txt](reproduce4/evidence/dual04.txt)

**Comparative class C** · 13 §§5,11 reports a different two-round related-input construction. Varying visible bytes yields a projection-rank comparison at 144, 152 and 160 bytes; it does not order the strength of the two tests.

### K05-01 comparison

Analytical and exhaustive. D inverse is R⁶D. The trace criterion accounts for every nonzero-input differential count. Byte field with zero inverted to zero. Component differential counts only.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K05-01](reproduce4/iterations/ITERATION_05.md) · [algebra05.py](reproduce4/experiments/algebra05.py) [algebra05.txt](reproduce4/evidence/algebra05.txt)

**Comparative class B** · 01 serial-Chi differential trichotomy and 18 exact spectra give count information. The finite-field trace condition classifies which nonzero-input transitions attain each count, with an explicit inverse of the output linear map.

### K05-02 comparison

Exact binary rank. HM+MH has rank 42 and nullity 22 per 64-bit diffusion slice for componentwise D. Commutator kernel over binary slices. No closure implication.

**Archived verification** · E · Program output replayed, reasoning reviewed. [K05-02](reproduce4/iterations/ITERATION_05.md) · [algebra05.py](reproduce4/experiments/algebra05.py) [algebra05.txt](reproduce4/evidence/algebra05.txt)

**Comparative class D** · 18 Iterations 2–3 classify the M slice and prefix transport. Rank of the componentwise substitution-linear-map commutator supplies a different exact matrix invariant.

### K05-03 comparison

Exact support enumeration. Eight four-cell and 2384 five-cell directions exhaust the nonzero rate differences through five cells. Nonzero rate directions through five cells. See independent K06-03.

**Archived verification** · E · Historical review. [K05-03](reproduce4/iterations/ITERATION_05.md) · [domain05.py](reproduce4/experiments/domain05.py) [domain05.txt](reproduce4/evidence/domain05.txt) [list05.txt](reproduce4/evidence/list05.txt)

**Comparative class B** · 01 first-block census covers supports up to four on H159. Extending the support enumeration to five on full rate adds a complete direction list; account for the last fixed byte before comparing counts.

### K05-04 comparison

Analytical and finite. Equal final lengths 89–120, 121–153 and 154–159 have minimum 6, 5 and 4 cells respectively. Unequal lengths with larger remainder 153–159 have minimum 5. Common-state final lengths, cells only. Earlier gaps closed later.

**Archived verification** · AE · Historical review. [K05-04](reproduce4/iterations/ITERATION_05.md) · [domain05.py](reproduce4/experiments/domain05.py) [domain05.txt](reproduce4/evidence/domain05.txt) [list05.txt](reproduce4/evidence/list05.txt)

**Comparative class D** · 01 fixes length 159 or a full absorb for its main first-Chi minima. These exact length-indexed minima count cells, including unequal-padding constraints.

### K05-05 comparison

Exact populations. Each of 24 full-rate directions admits five active operations on a fraction 2^−35 of bases. Equal n=122–152 has minimum 6 operations and 153–159 minimum 5. Unequal final lengths cannot attain 5. Uniform free bases for each full-rank direction. Conditional fraction excludes direction selection cost.

**Archived verification** · AE · Historical review. [K05-05](reproduce4/iterations/ITERATION_05.md) · [count05.py](reproduce4/experiments/count05.py) [count05.txt](reproduce4/evidence/count05.txt)

**Comparative class B** · 12 §9 and 14 §14.10 give five-call fibers and mass 2^-35 on specified H159 directions. Here a full-rate census and padding cutoffs extend the domain. The fixed-direction fraction carries no probability of selecting the direction.

### K05-06 comparison

Analytical classification with truth tables. The unrotated second pressure word has constant low k-bit XOR for 3≤k≤31 exactly when the three effective masks vanish below k−1. Two bits admit the additional triple low flip. Fixed masks over all pressure bases before rotation. K06-02 extends the range.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K05-06](reproduce4/iterations/ITERATION_05.md) · [carry05.py](reproduce4/experiments/carry05.py) [carry05.txt](reproduce4/evidence/carry05.txt)

**Comparative class B** · 01 “second shear and second-output LSB” and low-two-bit Pressure gate treat related low-word identities. The universal fixed-mask prefix criterion extends the examined output window and includes the special two-bit case.

### K06-01 comparison

Exact finite. The 704-dimensional full commutation space intersects its inverse image under the linear prefix only at zero. Individual H and M invariance also fails. K05-02 kernel and linear prefix. Does not classify all invariant spaces.

**Archived verification** · E · Historical review. [K06-01](reproduce4/iterations/ITERATION_06.md) · [stability06.py](reproduce4/experiments/stability06.py) [stability06.txt](reproduce4/evidence/stability06.txt)

**Comparative class D** · 18 Iteration 3 transports linear flags; the tested 704-dimensional space here instead comes from a commutator. The zero intersection is stronger than failure of invariance for that space alone.

### K06-02 comparison

Analytical reduction and finite counterexamples. K05-06's universal second-word prefix criterion extends through 64 bits. The shift-free expression itself fails at width 32. Universal over unrotated base pairs. Shift-free formula and constant-XOR criterion differ.

**Archived verification** · AE · Program output replayed, reasoning reviewed. [K06-02](reproduce4/iterations/ITERATION_06.md) · [pressure06.py](reproduce4/experiments/pressure06.py) [pressure06.txt](reproduce4/evidence/pressure06.txt)

**Comparative class B** · 01 low-bit Pressure results and 12 PRESS-CARRY-01 inspect feasibility at specified widths. The constant-XOR condition now covers the entire second word; the simpler shift-free expression itself does not extend.

### K06-03 comparison

Exact independent elimination. All 2392 small-support directions match, with 24 rank-40 five-operation directions. Transposed enumeration of the same support restriction. No larger supports.

**Archived verification** · E · Historical review. [K06-03](reproduce4/iterations/ITERATION_06.md) · [review06.py](reproduce4/experiments/review06.py) [review06.txt](reproduce4/evidence/review06.txt)

**Comparative class C** · 01 opposite-pivot H159 audit is the methodological predecessor. Transposed elimination confirms K05-03 and the ranks of the full-rate five-call directions within this campaign.

### K06-04 comparison

Exact cell minima for equal final lengths 1–8, 9–24, 25–40, 41–72 and 73–88 are 34, 15, 14, 13 and 11. With K05-04 this completes equal nonempty final lengths. Unequal lengths remain partly open. Common-state remainders. Also unequal m=1–7,8–15,16–23,24–31,40–47,48–63 give 39,16,17,18,14,15 cells respectively.

**Archived verification** · AE · Historical review. [K06-04](reproduce4/iterations/ITERATION_06.md) · [short06.py](reproduce4/experiments/short06.py) [short06.txt](reproduce4/evidence/short06.txt) [three06.c](reproduce4/experiments/three06.c) [three06.txt](reproduce4/evidence/three06.txt)

**Comparative class D** · 01 first-block support theorem provides the H159 endpoint. The shorter-length table partitions equal-length prefixes and completes the cell-count domain with K05-04.

### K07-01 comparison

Analytical and exact finite. Maximum one-round point probability of the K01 projected XOR is 3/16 for nonzero fixed differences and uniform unrestricted bases. The exhibited difference changes 107 capacity bits. Uniform full state, fixed nonzero difference, one round. Maximizer uses capacity.

**Archived verification** · AE · Historical review. [K07-01](reproduce4/iterations/ITERATION_07.md) · [prob07.py](reproduce4/experiments/prob07.py) [prob07.txt](reproduce4/evidence/prob07.txt) [witness07.py](reproduce4/experiments/witness07.py) [witness07.txt](reproduce4/evidence/witness07.txt)

**Comparative class D** · 03 dependence-safe bounds and 10 affine-frequency fibers address other outputs/populations. A sharp unrestricted uniform-base maximum for Q uses an explicit capacity-changing witness, so provides no sharp admissible-message result.

### K07-02 comparison

Analytical. Fixed second operand gives an exact joint pressure criterion by composition of two fixed-addend tests. Restricted second operand. No independence assumption across additions.

**Archived verification** · AC · Program output replayed, reasoning reviewed. [K07-02](reproduce4/iterations/ITERATION_07.md) · [arith07.py](reproduce4/experiments/arith07.py) [arith07.txt](reproduce4/evidence/arith07.txt)

**Comparative class C** · 12 PRESS-CARRY-01/02 treats reachability or sparse exclusions. Fixing the second operand permits composition of two exact fixed-addend criteria; this concerns joint output conditions rather than an unconditional law.

### K07-03 comparison

Exact cell minima for unequal final lengths with larger remainder 32–39, 72–87, 88–95 and 120–127 are respectively 32, 12, 8 and 7. Common-state unequal remainders. Counts cells, not S calls.

**Archived verification** · AE · Historical review. [K07-03](reproduce4/iterations/ITERATION_07.md) · [domain07.py](reproduce4/experiments/domain07.py) [domain07.txt](reproduce4/evidence/domain07.txt) [bound07.c](reproduce4/experiments/bound07.c) [bound07.txt](reproduce4/evidence/bound07.txt)

**Comparative class D** · 18 Iteration 9 framing explains the delimiter but does not supply these unequal-length support minima. The larger remainder indexes the class, with attainability requiring appropriate shorter lengths.

### K07-04 comparison

Exact finite. Local operation lower-bound attainment for 40 fixed minimizing directions depends on the shorter message length. The first state is zero. Initial zero and 40 particular directions. Failure does not exclude competing directions.

**Archived verification** · E · Historical review. [K07-04](reproduce4/iterations/ITERATION_07.md) · [ops07.py](reproduce4/experiments/ops07.py) [ops07.txt](reproduce4/evidence/ops07.txt)

**Comparative class C** · 01 first-block Chi minimum separates support and call counts. This finite check adds dependence on the shorter remainder for the specified directions and zero start.

### K07-05 comparison

Exact finite. Butterfly order 192 and fixed dimension 10. The linear products BL and LB have fixed dimension three. Binary L and B products only. Omits nonlinear layers.

**Archived verification** · E · Program output replayed, reasoning reviewed. [K07-05](reproduce4/iterations/ITERATION_07.md) · [composition07.py](reproduce4/experiments/composition07.py) [composition07.txt](reproduce4/evidence/composition07.txt)

**Comparative class D** · 18 Iteration 2 order 408 concerns M. The butterfly order, fixed space and product fixed spaces involve other operators; there is no conflict between orders.

### K08-01 comparison

Analytical and finite. All 2392 four- or five-cell listed directions have full joint rank at their shortest prefix. Each of the eight six-cell examples has a conditionally uniform cell there. Uniform free bases on the listed directions. Six-cell examples are selective.

**Archived verification** · AE · Historical review. [K08-01](reproduce4/iterations/ITERATION_08.md) · [rank08.py](reproduce4/experiments/rank08.py) [rank08.txt](reproduce4/evidence/rank08.txt)

**Comparative class B** · 01 “133-byte first-Chi independence” and 18 “Exact independence on padded inputs” certify selected ranks. This checks the whole listed low-support census at each direction’s shortest prefix and gives a conditional uniformity result for eight examples.

### K08-02 comparison

Exact conditional upper bounds. The 24 seven-cell directions also obey the 3/16 point bound for uniform equal-length bases where admissible. Joint rank can be deficient despite uniform marginals. Listed equal-length directions with uniform base only. No joint independence from marginals.

**Archived verification** · AE · Historical review. [K08-02](reproduce4/iterations/ITERATION_08.md) · [rank08.py](reproduce4/experiments/rank08.py) [rank08.txt](reproduce4/evidence/rank08.txt)

**Comparative class C** · 03 dependence-safe probability proof and 08 NOTE-003 provide methods on other observed quantities. This applies conditional bounds to 24 specified directions despite deficient joint rank.

### K08-03 comparison

Analytical classification with finite closure certificates. Exactly nine common binary invariant subspaces of L and B, of dimensions 256j for j=0 through 8. Common binary invariant spaces of L and B separately. No nonlinear transfer.

**Archived verification** · AE · Historical review. [K08-03](reproduce4/iterations/ITERATION_08.md) · [linear08.py](reproduce4/experiments/linear08.py) [linear08.txt](reproduce4/evidence/linear08.txt)

**Comparative class D** · 18 Iterations 2–3 classify M flags and their transport. Joint invariant subspaces of L and B require simultaneous stability and yield a different nine-member lattice.

### K08-04 comparison

Exact orders. L has order 64(2^113−1)(2^137−1). BL and LB have order 32(2^250−1). Orders of linear products only. See order and primality certificates.

**Archived verification** · AE · Historical review. [K08-04](reproduce4/iterations/ITERATION_08.md) · [orders08.py](reproduce4/experiments/orders08.py) [orders08.txt](reproduce4/evidence/orders08.txt)

**Comparative class D** · 18 Iteration 2 computes the order of M. L includes other prefix factors. Orders of BL and LB agree because invertible factors make the products conjugate.

### K08-05 comparison

Analytical and finite. The 256 binary linear maps commuting separately with L and B reduce to eight with chi and one with pressure also required. Commutation with each specified layer separately. Composition could behave differently.

**Archived verification** · AE · Historical review. [K08-05](reproduce4/iterations/ITERATION_08.md) · [linear08.py](reproduce4/experiments/linear08.py) [linear08.txt](reproduce4/evidence/linear08.txt)

**Comparative class D** · 01 exact rotation covariance exclusion and 17 §17.47 study particular symmetries or schedules. Exhausting common binary linear centralizers of L and B and imposing Chi and Pressure is a different quantifier.

### K08-06 comparison

Exact unequal-length cell minima at larger lengths 104–111, 112–119, 136–143, 144–151 and 152 are 11,10,9,8,6 respectively. Unequal common-state final blocks. Exact for displayed ranges only.

**Archived verification** · AE · Historical review. [K08-06](reproduce4/iterations/ITERATION_08.md) · [dom08.py](reproduce4/experiments/dom08.py) [dom08.txt](reproduce4/evidence/dom08.txt) [sparse08.py](reproduce4/experiments/sparse08.py) [sparse08.txt](reproduce4/evidence/sparse08.txt) [witness08.py](reproduce4/experiments/witness08.py) [witness08.txt](reproduce4/evidence/witness08.txt)

**Comparative class D** · 18 Iteration 9 padding does not classify the first-Chi cell minima of these unequal-length classes. Support exclusions and witnesses add exact values.

### K08-07 comparison

Certified lower and upper bounds at 64–70, 71, 96–103 and 128–135 are [21,31], [20,31], [14,30], [11,28]. The preliminary lower bound 21 at 71 omitted the incoming wrap bit. The corrected branch certificate gives 20. Historical bounds including corrected incoming bit at 71. Superseded by K09-01.

**Archived verification** · AE · Historical review. [K08-07](reproduce4/iterations/ITERATION_08.md) · [single08.py](reproduce4/experiments/single08.py) [single08.txt](reproduce4/evidence/single08.txt) [upper08.py](reproduce4/experiments/upper08.py) [upper08.txt](reproduce4/evidence/upper08.txt) [wrap08.py](reproduce4/experiments/wrap08.py) [wrap08.txt](reproduce4/evidence/wrap08.txt)

**Comparative class D** · 12 PRESS-CARRY-01 tracks a distinct reachability problem. Here branch exclusions and witnesses bound padded cell minima. The wrap-bit correction is internal and K09-01 supersedes the intervals.

### K09-01 comparison

Exact finite classification. At unequal larger final lengths 64–71, 96–103 and 128–135 the minimum first-chi cell counts are 24, 19 and 13. All 976 residual full-state feasibility systems were excluded in both directions. This completes the common-state final-block cell table. Remaining unequal cell cases with prescribed last byte. All six slice searches and alternates needed.

**Archived verification** · AE · Historical review. [K09-01](reproduce4/iterations/ITERATION_09.md) · [extend09.py](reproduce4/experiments/extend09.py) [extend09.txt](reproduce4/evidence/extend09.txt) [slice09.cpp](reproduce4/experiments/slice09.cpp) [slice09-3-3.txt](reproduce4/evidence/slice09-3-3.txt) [slice09-3-131.txt](reproduce4/evidence/slice09-3-131.txt) [slice09-4-3.txt](reproduce4/evidence/slice09-4-3.txt) [slice09-4-131.txt](reproduce4/evidence/slice09-4-131.txt) [slice09-5-3.txt](reproduce4/evidence/slice09-5-3.txt) [slice09-5-131.txt](reproduce4/evidence/slice09-5-131.txt)

**Comparative class D** · 01 exact H159 support and 18 framing are adjacent results. Two feasibility routes and witnesses close the residual unequal-length minimum-cell classes for common entering states.

### K09-02 comparison

Full scalar orbit certificate. The first 2050 iterates of zero span the 2048-bit space. Identity is the only binary linear endomorphism commuting with F. No proper binary linear subspace is forward invariant. Full F, linear maps fixing zero. Affine maps moving zero outside proof.

**Archived verification** · AE · Rank replay. [K09-02](reproduce4/iterations/ITERATION_09.md) · [global09.py](reproduce4/experiments/global09.py) [global09.txt](reproduce4/evidence/global09.txt) [controls09.py](reproduce4/experiments/controls09.py) [controls09.txt](reproduce4/evidence/controls09.txt)

**Comparative class D** · 17 §17.47 and 01 lane-rotation covariance concern restricted map families. A spanning orbit of zero forces a commuting linear map to fix a spanning set and forces any forward-invariant linear subspace to be full.

### K09-03 comparison

Indexed rounds are even permutations and their relative translations generate a group of order 128. F is even. Indexed rounds sharing nonlinear part. Translation group refers to relative maps.

**Archived verification** · AE · Constant rank replay, sign reviewed. [K09-03](reproduce4/iterations/ITERATION_09.md) · [global09.py](reproduce4/experiments/global09.py) [global09.txt](reproduce4/evidence/global09.txt) [controls09.py](reproduce4/experiments/controls09.py) [controls09.txt](reproduce4/evidence/controls09.txt)

**Comparative class A** · 18 “Full-round sign and invertibility” and “Exact limit of sign information” give indexed and full parity and the translation construction. Parity is independent of affine graph rank.

### K09-04 comparison

Exact graph exclusions. Full permutation affine graph dimension 4096 and 159-byte message to final state graph dimension 3320. Direct observable graph dimension 2552 for the 160-byte hash prefix. Full graph and fixed 159-byte domain. Excludes exact affine equations only.

**Archived verification** · E · Ranks replayed. [K09-04](reproduce4/iterations/ITERATION_09.md) · [global09.py](reproduce4/experiments/global09.py) [global09.txt](reproduce4/evidence/global09.txt) [controls09.py](reproduce4/experiments/controls09.py) [controls09.txt](reproduce4/evidence/controls09.txt)

**Comparative class D** · 15 §15.5 supplies a digest graph check on a restricted H159 family and 17 §17.45 uses finite equation windows. Full raw-state graphs, the full message domain, and the rate graph give distinct all-affine exclusions.

### K09-05 comparison

Exhaustive one-round Q histograms. All nonzero one-byte XORs have maximum count two. Two-byte XOR 257 gives count four, falsifying a universal extension. Q after first round on padded short messages. Two-byte example refutes extension.

**Archived verification** · E · Historical review. [K09-05](reproduce4/iterations/ITERATION_09.md) · [global09.py](reproduce4/experiments/global09.py) [global09.txt](reproduce4/evidence/global09.txt) [controls09.py](reproduce4/experiments/controls09.py) [controls09.txt](reproduce4/evidence/controls09.txt)

**Comparative class C** · 10 ATLAS-IV-CENSUS-002 enumerates selected first-round outputs with its own base/direction definitions. The Q census has exact counts on short-message domains and a two-byte counterexample to extending the one-byte count.

### K09-06 comparison

Analytical sponge coset characterization. Two-block full collisions require matching first-state suffixes and compensating final bytes. The resulting counting lower bound gives no efficient collision construction. Full-state equality after free first block and specified final length. Truncation changes criterion.

**Archived verification** · AC · Historical review. [K09-06](reproduce4/iterations/ITERATION_09.md) · [sponge09.py](reproduce4/experiments/sponge09.py) [sponge09.txt](reproduce4/evidence/sponge09.txt)

**Comparative class B** · 18 Iteration 11 proves fixed continuations preserve separation and gives counting limits. With unequal first blocks and compensating final bytes the coset criterion gives exact conditions for merging at the full state.

### K10-01 comparison

Exact first-chi operation minima at equal lengths 1–8 from zero are 67,65,64,63,62,61,61,60. At 9–24 and 25–32 they are 25 and 24 for every common state. Zero initial for 1–8, arbitrary common for 9–32. S calls at first chi.

**Archived verification** · AE · Historical review. [K10-01](reproduce4/iterations/ITERATION_10.md) · [oneword10.c](reproduce4/experiments/oneword10.c) [oneword10.txt](reproduce4/evidence/oneword10.txt) [parity10.c](reproduce4/experiments/parity10.c) [parity10.txt](reproduce4/evidence/parity10.txt) [pair10.py](reproduce4/experiments/pair10.py) [pair10.txt](reproduce4/evidence/pair10.txt) [opt10.py](reproduce4/experiments/opt10.py) [opt10.txt](reproduce4/evidence/opt10.txt) [attain10.py](reproduce4/experiments/attain10.py) [attain10.txt](reproduce4/evidence/attain10.txt)

**Comparative class D** · 01 first-block minimum and 07 NEW-BND-002 concern H159 or multiple rounds. Here short equal remainders have exact first-Chi minima, with the 1–8 values requiring zero initialization.

### K10-02 comparison

Exact common-state minima 11 at 89–120 and 8 at 121. Unequal larger length 88–95 costs at least 12, attained for shorter length at least eight. Common state. Shorter unequal n below eight only lower bounded.

**Archived verification** · AE · Historical review. [K10-02](reproduce4/iterations/ITERATION_10.md) · [min10.py](reproduce4/experiments/min10.py) [min10.txt](reproduce4/evidence/min10.txt) [unequal10.py](reproduce4/experiments/unequal10.py) [unequal10.txt](reproduce4/evidence/unequal10.txt) [attain10.py](reproduce4/experiments/attain10.py) [attain10.txt](reproduce4/evidence/attain10.txt)

**Comparative class D** · 01 first-block minimum does not distinguish these equal/unequal remainder classes. The unequal lower bound and conditional attainment are separate statements.

### K10-03 comparison

K09-02/03/04 reverified. No invariant binary coset partition of codimension one or two. The 159-byte to three-block graph has affine dimension 5112. Full scalar and 159-byte stream graphs. Inverse checks finite. Quotient scope enlarged later.

**Archived verification** · AE · verify10 replayed. [K10-03](reproduce4/iterations/ITERATION_10.md) · [verify10.py](reproduce4/experiments/verify10.py) [verify10.txt](reproduce4/evidence/verify10.txt)

**Comparative class D** · 18 Iterations 9–11 describes multi-block output and dependence. Three-block affine graph rank and invariant coset-partition exclusion add distinct structure. Internal orbit, parity and rank rechecks are secondary.

### K10-04 comparison

Independent uniform full data blocks give an exact capacity collision recurrence. At least 769×2^1280 states occur after two. Even uniform initial states give dependent rate blocks. Independent uniform fresh full blocks for collision law, unrestricted uniform initial state for squeeze dependence.

**Archived verification** · A · Historical review. [K10-04](reproduce4/iterations/ITERATION_10.md) · [verify10.py](reproduce4/experiments/verify10.py) [verify10.txt](reproduce4/evidence/verify10.txt)

**Comparative class B** · 18 Iteration 11 derives rate reset, reachable-state multiplicities and two-output dependence. The shared kernel and collision identities are already in Research 18. The 769 capacity-support bound adds a concrete consequence of the affine certificate.

### K10-05 comparison

Exhaustive two-byte production minimum masked degrees 13,12,11,11 for 256,1280,2560,3840 bits. The first 256 bits are injective there. All two-byte messages and indicated prefix widths. No unrestricted degree conclusion.

**Archived verification** · E · Historical review. [K10-05](reproduce4/iterations/ITERATION_10.md) · [degree10.py](reproduce4/experiments/degree10.py) [degree10.txt](reproduce4/evidence/degree10.txt)

**Comparative class D** · 16 §§16.13,16.18 studies masked degree on different maps and domains. Exhaustive short-message Möbius transforms and rank determine minima by width and an injectivity check on the two-byte digest restriction.

### K11-01 comparison

Exhaustive one- and two-byte degree profiles for every prefix through 3840 bits. Two-byte least masked degrees descend from 15 to 11. Complete one- and two-byte domains, through 3840 bits. Zero-function masks separated.

**Archived verification** · E · Historical review. [K11-01](reproduce4/iterations/ITERATION_11.md) · [degree11.py](reproduce4/experiments/degree11.py) [degree11.txt](reproduce4/evidence/degree11.txt)

**Comparative class D** · 16 §16.18 and 18 Iteration 6 certify simultaneous parities on first-round coordinates. This gives an exact prefix-by-prefix profile for one- and two-byte production truth tables, separating zero-function masks.

### K11-02 comparison

One-byte truth ranks 254 at 256 bits and 256 first at 259 bits. Exactly four individual input bits admit affine readout at 256 bits. All 256 single-byte messages, least bits first. No large-domain recovery inference.

**Archived verification** · E · Column replay. [K11-02](reproduce4/iterations/ITERATION_11.md) · [decoder11.py](reproduce4/experiments/decoder11.py) [decoder11.txt](reproduce4/evidence/decoder11.txt) [assurance11.py](reproduce4/experiments/assurance11.py) [assurance11.txt](reproduce4/evidence/assurance11.txt)

**Comparative class D** · 15 §15.5 checks a different message graph by rank. Truth-function span and explicit coordinate membership here answer affine readout on an eight-variable table, with no extrapolation to H159.

### K11-03 comparison

Full F output parities have degree ≥14, inverse parities ≥12. No coset partition maps to another of equal codimension 1–14. Orbit and graph ranks independently reproduced. Zero-fixed coordinate restrictions give lower bounds only on unrestricted degree.

**Archived verification** · AE · Forward cube independently recomputed, other bounds strengthened. [K11-03](reproduce4/iterations/ITERATION_11.md) · [degree11.py](reproduce4/experiments/degree11.py) [degree11.txt](reproduce4/evidence/degree11.txt) [extend11.py](reproduce4/experiments/extend11.py) [extend11.txt](reproduce4/evidence/extend11.txt) [assurance11.py](reproduce4/experiments/assurance11.py) [assurance11.txt](reproduce4/evidence/assurance11.txt)

**Comparative class C** · 02 WORK-PERM-R8-FULLSTATE-DEGREE20-033 supplies a stronger forward minimum of 20. Inverse parity coverage and exclusion of partitions mapping to another partition add results with different scope.

### K11-04 comparison

Exact capacity transition counts, entropy increments under independent uniform absorption and a 512-bit mutual information floor for two rate blocks from uniform state. Counting unconditional. Entropy update assumes independent uniform new rate and squeeze bound assumes uniform state.

**Archived verification** · A · Historical review. [K11-04](reproduce4/iterations/ITERATION_11.md) · [assurance11.py](reproduce4/experiments/assurance11.py) [assurance11.txt](reproduce4/evidence/assurance11.txt)

**Comparative class B** · 18 Iteration 11 already gives the capacity transition, entropy identity and its fresh-block hypothesis. Those clauses independently reproduce the historical mathematics, while the 512-bit floor strengthens qualitative dependence under uniform full state.

### K11-05 comparison

Exact common-state first-chi operation minima 24,22,21 for equal lengths 33–40,41–56,57–64. Remaining bounds 14–21 at 65–72 and 12–21 at 73–88. Common state equal lengths. Uses K10 row exclusions. Remaining intervals are bounds.

**Archived verification** · AE · Historical review. [K11-05](reproduce4/iterations/ITERATION_11.md) · [two11.cpp](reproduce4/experiments/two11.cpp) [two11.txt](reproduce4/evidence/two11.txt) [shift11.py](reproduce4/experiments/shift11.py) [shift11.txt](reproduce4/evidence/shift11.txt)

**Comparative class D** · 01 first-absorb five-call minimum and 07 cumulative bounds use other domains. The common-state equal-length table adds exact intermediate results and two intervals later closed by K12-04.

### K11-06 comparison

Finite scalar verification on 4251 hash comparisons and 2050 state controls. Native byte ordering limits portability claims. Specific model, endian and sanitizer checks only. No all-platform assurance.

**Archived verification** · C · Historical review. [K11-06](reproduce4/iterations/ITERATION_11.md) · [assurance11.py](reproduce4/experiments/assurance11.py) [assurance11.txt](reproduce4/evidence/assurance11.txt)

**Comparative class E** · 18 “Reproduction and coverage audit” checks original implementation agreement. The independently modeled scalar controls add finite instances, with the same need to control native byte order.

### K12-01 comparison

Every nonzero output parity of F and its inverse has degree at least 15. No binary coset partition maps to another of the same codimension from 1 through 15. Full F and inverse via restricted cubes. No exact global minimum or general nonlinear partition exclusion.

**Archived verification** · AE · New calculation. [K12-01](reproduce4/iterations/ITERATION_12.md) · [cubes12.py](reproduce4/experiments/cubes12.py) [cubes12.txt](reproduce4/evidence/cubes12.txt)

**Comparative class C** · 02 WORK-PERM-R8-FULLSTATE-DEGREE20-033 exceeds the forward degree floor of 15. The inverse floor and equal-codimension partition exclusion are additions. Neither floor determines the exact global minimum.

### K12-02 comparison

No universal nonzero affine-plus-quadratic graph equation using arbitrary linear terms and products within the first 64 input and first 64 output bits, for F or the 159-byte message to first-rate graph. All affine coordinates plus specified 128-bit quadratic window. Other products and biases unresolved.

**Archived verification** · E · New calculation. [K12-02](reproduce4/iterations/ITERATION_12.md) · [quad12.py](reproduce4/experiments/quad12.py) [quad12.txt](reproduce4/evidence/quad12.txt) [dual12.py](reproduce4/experiments/dual12.py) [dual12.txt](reproduce4/evidence/dual12.txt) [fast12.py](reproduce4/experiments/fast12.py) [fast12.txt](reproduce4/evidence/fast12.txt)

**Comparative class C** · 17 §§17.42–46 tests mixed nonlinear windows; 01 ALG-REL-001 uses smaller coordinate windows. Here arbitrary affine terms are allowed alongside one specified quadratic feature set. Domains and allowed products must match before asserting logical dominance.

### K12-03 comparison

Orbit span 2048, full graph affine dimension 4096, constant rank eight and message graph dimensions 3320, 2552, 5112 reproduced. The linear centralizer, invariant linear space and parity deductions survive review. Orbit, graph and constant rank replay. No classification of affine centralizers moving zero.

**Archived verification** · AE · New calculation. [K12-03](reproduce4/iterations/ITERATION_12.md) · [replay12.py](reproduce4/experiments/replay12.py) [replay12.txt](reproduce4/evidence/replay12.txt)

**Comparative class C** · 18 parity is historical, while the exact orbit, graph and constant-span replays principally confirm the campaign’s own K09 and K10 results. Characterizing centralizers that move zero remains outside the proof.

### K12-04 comparison

Exact first-chi operation minima for all common states are 21 at equal 65–72 bytes and 17 at 73–88. This closes the intervals in K11-05. All 159 positive equal remainders are classified from zero, 151 for arbitrary common states. Equal lengths 65–88, every common state, first chi only. Depends on K10-02 and K11-05.

**Archived verification** · AE · New calculation. [K12-04](reproduce4/iterations/ITERATION_12.md) · [rows12.py](reproduce4/experiments/rows12.py) [rows12.txt](reproduce4/evidence/rows12.txt) [ends12.py](reproduce4/experiments/ends12.py) [ends12.txt](reproduce4/evidence/ends12.txt) [residual12.py](reproduce4/experiments/residual12.py) [residual12.txt](reproduce4/evidence/residual12.txt) [triples12.cpp](reproduce4/experiments/triples12.cpp) [triples12.txt](reproduce4/evidence/triples12.txt) [unions12.cpp](reproduce4/experiments/unions12.cpp) [unions12.txt](reproduce4/evidence/unions12.txt) [finalpair12.cpp](reproduce4/experiments/finalpair12.cpp) [finalpair12.txt](reproduce4/evidence/finalpair12.txt) [witness12.py](reproduce4/experiments/witness12.py) [witness12.txt](reproduce4/evidence/witness12.txt)

**Comparative class D** · 01 first-block census gives the long-message baseline; 07 concerns cumulative calls. Exact 21 and 17 close the campaign’s intermediate common-state intervals. The all-length summary retains a separate zero-state requirement.

## Thematic analysis

1. **Foundational algebra.** Research 18 and K01/K09 establish invertibility and even sign through layer structure. Invertibility, sign and the rank-seven relative translations answer different questions. K04 and K05 add field-algebra descriptions of the S-box and its linear map. Binary linearity is weaker than linearity over the byte field.
2. **Linear diffusion and composition.** The branch number nine is a byte-slice statement about M. Its order 408 in Research 18 differs from the orders of L, B and BL. K05–K08 use binary ranks and closure certificates for particular operators. Stability under two generators implies stability under their products, but stability under a product need not imply joint stability. The full F zero-orbit proof addresses yet another space of candidate symmetries.
3. **Nonlinear activity.** A nonzero pair may activate one or both calls in a serial cell. The direction minimizing active cells need not minimize active calls. Research 01, 07, 08, 09 and 12 investigate adjacent-round constraints, search status and probability-safe cut arguments. The independent exact first-Chi tables solve a separate boundary problem. They cannot establish exact minimum cumulative activity. Match the padded remainder and distinguish unrestricted, common-state and initial-zero models before transferring either a bound or a witness.
4. **Arithmetic.** Research 01 low-bit gates and Research 12 fixed-difference reachability address output feasibility and identities. K05–K07 address constancy over every base and fixed-addend composition. Truncation before or after rotations is significant. The corrected wrap treatment at remainder 71 illustrates the cost of omitting an incoming bit.
5. **Probability and dependence.** Research 03 and 08 use dependence-safe bounds. Research 10 has exact Walsh-based results on other projections. Research 14–17 distinguish exhaustive restricted grids, population confidence statements and ideal-model controls. K07-01 is a sharp local-projection point probability over uniform unrestricted bases. K08 conditions on what other cells reveal, where marginal uniformity alone cannot prove the same bound. Exact rank exclusions of constant parities give no estimate of small nonzero biases.
6. **Full-permutation algebra.** Research 02's degree-20 coefficient span covers every forward parity. Research 16 and 18 contain exact degrees for other rounds and coordinate restrictions. The pooled forward/inverse cube ranks answer whether one mask cancels on all chosen cubes. Degree bounds survive affine restriction in the direction used by the certificate. Graph affine rank excludes all affine graph equations. K12-02 checks an enlarged feature space with 8,128 quadratic products, including cross products, plus all affine coordinates. Full evaluation rank excludes a universal equation even when the evaluation set is a strict subset. A deficient rank on a sample cannot certify an equation on the entire domain.
7. **Sponge.** Research 02 and 18 prove separation under a single varied block and fixed common continuation. K09-06 locates the condition for compensation across two variable blocks. Research 18 and K10/K11 share the fresh uniform-block kernel and full-state entropy law. The extra 769 support bound comes from projecting a full affine spanning family to the 768-bit capacity, then varying the next block freely. For uniform full state, each rate observation has entropy 1280 and their joint entropy is at most 2048, giving at least 512 bits of mutual information. Research 18's ideal fixed-message joint law averages over a random permutation and differs in experiment and quantifiers. These calculations leave the production capacity mixing rate and the stream law on reachable states open.
8. **Implementation.** Source fingerprints pin the scalar target. Research 18 uses layer-instrumented, inverse and public-API controls. The independent campaign additionally varies pivot conventions, ANF coefficient order and model implementations. Checks with a shared primitive can expose framing mistakes while sharing primitive defects. Integer byte ordering remains a documented portability qualification.

## Independently recovered or verified conclusions

The clearest equivalences are indexed scalar bijectivity, even sign and the accompanying relative translation construction, byte branch number nine, and local S-box/paired-cell differential maxima. The capacity kernel, entropy and collision identities are independently recovered portions of mixed findings. Scalar API controls add independent finite corroboration. Reproduction of the zero orbit and graph ranks across independent iteration programs is replication within that campaign. The Iteration 01 line-count glob could have counted other matches. The record says no unauthorized content was visible and later iterations used explicit filenames. This supports scoped reproducibility, with no claim of external human peer review.

## Strengthened historical conclusions

Length-indexed direction admissibility extends the H159 support enumeration, and the full-rate five-call census extends the 21-direction H159 activity fibers. Trace-based transition classification supplies an analytical explanation of the local counts. The full-width Pressure constancy criterion goes beyond local low-bit identities. The concrete capacity-support lower bound and the mutual-information floor add quantitative consequences to the overlapping sponge laws.

## New and complementary contributions

The strongest provisional additions are the exact common entering state cell table, the equal-remainder operation classification with the zero-start qualification, simultaneous invariant subspaces of L and B, and the full-permutation zero orbit and affine graph certificates. The inverse degree and unequal-partition mapping exclusions, bounded quadratic graph search and projected short-message degree profiles answer different questions from the historical forward degree and small-window algebraic results. The distinct chosen pair constructions and prefix-specific ranks complement historical related-input experiments. These novelty judgments concern the supplied Krakken record and warrant cross-checking against any historical passages omitted in this pass.

## Discrepancies and reconciliation

- **Four-cell counts.** Research 01 proves six in the 1272-dimensional H159 image. K02-02 counts eight on the 1280-dimensional full rate; K04-02 gives max(0,159−153)=6 in H159. The reported counts agree on the shared domain.
- **Five-call counts.** Research 12 §9 counts 21 H159 directions. K05-05 gives 3(n−152) at equal n=153–159, hence 21 at 159 and 24 on full 160-byte blocks. The fraction 2^−35 is conditional on a fixed admissible direction and a uniform base.
- **Degree floors.** Research 02's forward 20 and K11/K12's forward 14/15 are consistent lower bounds. K12 strengthens K11 within the campaign. The historical forward bound cannot be transferred to the inverse by swapping axes in the graph. A single restricted cube can have a smaller minimum than the pooled lower certificate for the unrestricted map.
- **Correction versus disagreement.** For larger remainder 71, K08-07 corrects the preliminary 21-cell lower bound to 20 after accounting for wrap. K09-01 later gives the exact minimum 24 for the entire 64–71 class. The first-round K03-02 interval becomes the exact value 1957 in K04-04. K12-04 closes K11-05's remaining equal-length operation intervals. The archived phrase “All 59 findings” is an interim tally that the addendum explicitly updates to 60.
- **Visibility and distributions.** Raw digest masks, transformed rate bits, full-state differences and state graphs answer different questions. An ideal equality probability of 1/R does not imply independence of successive rate blocks. Statistical null agreement and an exact graph exclusion can coexist with exact positive results on selected reduced-round families.

## Cumulative assessment and open questions

Analytical foundations settle scalar bijectivity, parity, byte padding and the conditional sponge formulas. Exact finite certificates settle the stated matrices, particular support minima, affine ranks and equation exclusions. Finite implementation controls support linkage to the pinned source. Statistical observations in the historical ledgers retain their populations, confidence conditions and tested observables. A conjecture on actual mixing, pseudorandomness or security work cannot be substituted for any of these evidence classes.

The production map still has unresolved cycle structure, capacity mixing and attainable multiblock distributions, digest collision and preimage work, and concrete advantage bounds under adaptive adversarial input selection. Stronger adjacent-round differential activity theorems and the gap from activity counts to endpoint probabilities remain separate. The exact unrestricted minimum degrees, general affine symmetries moving zero, nonlinear partitions and equations outside the tested quadratic window also remain open. State width, capacity, activity, algebraic degree and affine rank alone yield no concrete bits-of-security estimate for the fixed construction.

## Scientific limitations and conclusion

This comparison uses read-only documents, archived certificates and manifest checks. The executable evidence was not replayed. Obtaining the same theorem with a different mathematical derivation differs from rerunning the same arithmetic with different elimination order. Source equivalence and matching coordinate conventions are prerequisites to either conclusion. The public release endpoint was inaccessible through the browsing tool, so release identity and chronology were taken from the task and were not independently authenticated. Git working-tree inspection was unavailable because the workspace had no discoverable Git repository. The individual comparisons above records a provisional source comparison, with full historical line-by-line review and deeper artifact-level verification outstanding.

The two campaigns agree on core algebra and give wider coverage together than either supplies alone. The exact first-Chi length tables and full-map certificates materially narrow specified mathematical possibilities. They leave the security of the production digest under adaptive use as a distinct open question.

## Statistical dashboard

| Primary class | Count | Share |
|---|---:|---:|
| A — Independent rediscovery | 4 | 6.7% |
| B — Strengthened historical result | 12 | 20.0% |
| C — Complementary result | 18 | 30.0% |
| D — New contribution | 24 | 40.0% |
| E — Independent verification | 1 | 1.7% |
| F — Discrepancy | 1 | 1.7% |
| G — Inconclusive comparison | 0 | 0.0% |
| Total | 60 | 100% |

Historical inventory screened across 18 ledgers. Independent inventory covers 12 reports and 60 findings. One primary apparent discrepancy is reconciled by aligning rate domains. Zero unresolved disagreements were identified in this pass. Percentages are independently rounded.
