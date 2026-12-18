# Research map after iteration 01

[Report and ranked questions](iterations/ITERATION_01.md)

| Area | Established | Next unresolved question in priority order |
|---|---|---|
| Rate and capacity | K01-01, K01-04 | 1. K01-Q1 rate-only reachability |
| Diffusion and carries | K01-02, K01-04, K01-05 | 2. K01-Q2 alternative two-round projections |
| Nonlinear layer | K01-03 | 3. K01-Q3 affine structure |
| Scalar hash | K01-01 source reconstruction | 4. K01-Q4 independent boundary tests |

Full-round differential trails, nonlinear invariants, collision and preimage resistance remain unassessed. No AVX2 implementation was supplied for comparison.

## Iteration 02 update

[Proofs and current priorities](iterations/ITERATION_02.md). K01-Q1 resolved for global first-round rate minima and four-cell classification (K02-01/02). K01-Q2 advanced through conditional carry analysis (K02-03/04). The two-round question remains open beyond specific exclusions.

1. K02-Q1 — Propagate conditioned families through round two.
2. K02-Q2 — Classify minima under shorter and unequal padding lengths.
3. K02-Q3 — Complete the five-cell classification and tighten carry predictions.
4. K02-Q4 — Revisit K01-Q3 and remaining K01-Q4 checks.

No full hash attack established. The strongest reduced prediction uses a modeled one-round rate output.

## Iteration 03 update

[Report](iterations/ITERATION_03.md). K02-Q1 splits into an affine exclusion for the padded family (K03-02) and a two-round unrestricted construction (K03-03). K03-01 gives partial arithmetic inversion at the rate. A 256-bit observation contains no complete pressure pair.

1. K03-Q1 — Seek a rate-reachable first pressure transition with sparse second support.
2. K03-Q2 — Analyze incomplete pressure pairs at short output lengths.
3. K03-Q3 — Close the first-round affine dimension gap of three.
4. K03-Q4 — Continue earlier padding and local classifications.

No established extension to the original eight-round hash.

## Iteration 04 update

[Verification report](iterations/ITERATION_04.md). K03-Q3 closed by K04-03/04. K01-Q3 closed by K04-01. Padding classification advanced in K04-02. K04-05 confirms the unrestricted projection and adds shorter observation thresholds.

1. K04-Q1 — Common-state rate reachability of related transitions remains unresolved.
2. K04-Q2 — Characterize partial arithmetic pairs at short observation lengths.
3. K04-Q3 — Determine five-cell attainability for short and unequal padding lengths.
4. K04-Q4 — Investigate implications of the substitution formula across layers.

The visible two-round support test still uses unrestricted input. No claim of full hash compromise.

## Iteration 05 update

[Iteration report](iterations/ITERATION_05.md). K04-Q3 is settled for five-cell attainability across final lengths by K05-03/04. K05-05 distinguishes operation minima from cell minima. K04-Q4 advanced through K05-01/02. K05-06 generalizes the arithmetic identity. K04-Q1 and the partial observation problem K04-Q2 remain open.

1. K05-Q1 — Attainment at shorter and unequal lengths outside the established ranges.
2. K05-Q2 — Later-layer restrictions for the enumerated five-operation directions.
3. K05-Q3 — Pressure prefixes above 31 bits and isolated output coordinates.
4. K05-Q4 — Stability of the diffusion commutation kernel under neighboring transformations.

No extension to the full scalar hash has been established.

## Iteration 06 update

[Report and exact intervals](iterations/ITERATION_06.md). K05-Q4 resolved for the indicated maps by K06-01. K05-Q3 resolved for universal prefixes through 64 bits by K06-02. K05-Q1 resolved for equal cell minima, partly resolved for unequal lengths. K05-Q2 remains open.

1. K06-Q1 — Unequal upper remainder 32–39 or 64–152, where the minima remain open.
2. K06-Q2 — Attainable substitution counts under short support constraints.
3. K06-Q3 — Isolated and population-restricted arithmetic relations.
4. K06-Q4 — Candidate invariants under actual compositions.

No inference from commutation failure to full-round security is justified.

## Iteration 07 update

[Report and review of 27 previous findings](iterations/ITERATION_07.md). K06-Q1 and Q2 advanced on 40 unequal-length witnesses. K06-Q3 has a fixed-word criterion. K06-Q4 motivated the independent butterfly order and composition check.

1. K07-Q1 — Projected differential laws with correlated padded inputs.
2. K07-Q2 — Unequal cell minima for upper remainder 64–71, 96–119 or 128–152.
3. K07-Q3 — Global substitution minima beyond the fixed witness directions.
4. K07-Q4 — Joint arithmetic properties on dependent two-word populations.

The uniform unrestricted one-round maximum does not transfer automatically to production hashing.

## Iteration 08 update

[Report](iterations/ITERATION_08.md). K07-Q1 now has uniform and conditional bounds across all 2424 listed differences. K07-Q2 is closed for 33 more larger remainders. The common linear invariant spaces, orders and separate linear symmetries are classified. These classifications do not describe the complete nonlinear permutation.

1. K08-Q1 — Close unequal upper remainders 64–71, 96–103 and 128–135 with full parity and wrap constraints.
2. K08-Q2 — Sharp projected probabilities for padded and unequal populations.
3. K08-Q3 — Global substitution minima over variable directions.
4. K08-Q4 — Composite symmetries beyond separate layer commutation.

K07-Q4 remains open for dependent arithmetic operands. No full-round hash break established.

## Iteration 09 update

[Complete unequal-length table and consolidation](iterations/ITERATION_09.md). K08-Q1 closed. K08-Q2 advanced for short messages. K08-Q4 resolved for binary linear endomorphisms commuting with the actual eight-round permutation. K08-Q3 remains open. The domain table counts paired cells, not active S operations.

1. K09-Q1 — Minimize actual active substitutions over both directions and bases.
2. K09-Q2 — Full-depth affine symmetries moving zero and nonlinear or biased relations.
3. K09-Q3 — Characterize attainable first-state suffix classes on restricted message populations.
4. K09-Q4 — Extend conditional probability bounds across padded and unequal domains.

No computational security estimate follows from the exact structural exclusions.

## Iteration 10

K09-Q1 partially resolved by K10-01/02. K10-03 strengthens K09-Q2 exclusions and K10-04 bounds K09-Q3 populations. K10-05 opens the study of masked degree across squeezes.

1. K10-Q1 — Full-depth nonlinear quotient actions and commuting affine maps moving zero.
2. K10-Q2 — Capacity multiplicity bounds and squeeze ambiguity for padded messages.
3. K10-Q3 — Equal 33–88 and remaining unequal substitution minima, especially m=88–95 with n<8. Separate translated bases from zero initialization.
4. K10-Q4 — Controlled restricted-domain bias measurements beyond affine rank and degree.

## Iteration 11

K10-Q1 now excludes even distinct input and output coset partitions through codimension 14. K10-Q2 has exact entropy and multiplicity recurrences. K10-Q3 closes 33–64. Restricted-domain bias remains separate from degree.

1. K11-Q1 — Improve unrestricted degree bounds, test larger quotient actions and affine symmetries moving zero.
2. K11-Q2 — Bound entries and mixing of the capacity count matrix and ambiguity after repeated squeezing.
3. K11-Q3 — Equal 65–88 and unequal operation minima, plus translated short bases.
4. K11-Q4 — Compare masked degree and bias across independently fixed larger message domains.

## Iteration 12 | Closed

* K11-Q1 advanced by K12-01 to degree 15 in both directions and codimension 15. K12-02 excludes a specified quadratic graph space. K12-03 replays the main global rank premises.
* K11-Q2 retains exact transition identities without quantitative mixing bounds.
* K11-Q3 retains common-state S-call gaps at 65–88 and several unequal-length cases.
* K11-Q4 remains open for bias and larger domains.

[Final problem list](OPEN_PROBLEMS.md) · [Audit](THEOREM_INDEX.md) · [Reproduction](REPRODUCIBILITY.md). No further iteration is authorized.

Final addendum to K11-Q3 within this iteration. K12-04 closes both remaining equal-length intervals for the initial zero state. For arbitrary common states only 1–8 remain unresolved in that table. Unequal operation minima are separate.
