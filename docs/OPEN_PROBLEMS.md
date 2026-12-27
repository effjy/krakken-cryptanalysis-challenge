# Open cryptanalysis questions

The goal is to find **new** attacks or independently falsify published claims, not to confirm that Krakken is secure. All thirty ledgers are preserved at [research/](../research/README.md).

## Full eight-round targets

**1. Cryptanalyze the actual hash interface.** Find a collision, preimage, second preimage, distinguisher or multi-block strategy with clearly stated advantage and cost, relative to an appropriate generic baseline. Include padding and capacity/reachability constraints; unrestricted-permutation trails are not necessarily hash attacks.

**2. Distinguish the full 2048-bit permutation.** Differential, linear, algebraic, integral, rotational/RX, rebound, subspace or adaptive attacks are welcome. Explain data, time, memory and the null model used.

**3. Extend the best local and reduced-round phenomena.** The documented serial-Chi boomerang/differential-linear relations, rotational predictors, balanced masks, low-dimensional affine hulls, rebound partial matches, and Research 13's H159 exchange square and two-round constructed related-input rotational/DDT test suggest concrete starting points. Some selected continuations are already excluded; study different degrees of freedom instead of relabeling old failures.

## Exact mathematical targets

**4. Raise the general H159 two-round activity bound.** Research 11 records the completed exclusions of `[5,4]` across all 21 `A1=5` input-difference families and of `[6,1]` across the valid H159 domain. Consequently `A1=5 => A2>=5`, while the general H159 bounds are `A1+A2>=8` and eight-round activity `>=20`. The remaining first-two-round activity-total-eight cases are **`[6,2]` and `[7,1]`**. Exclude both universally (or construct a real valid-message witness); under the established unrestricted adjacent-round premises this would improve the general H159 bounds to `A1+A2>=9` and eight-round activity `>=21`. **These proposed improvements are open, not proved.** Use exact H159 reachability, serial-Chi support, and Pressure carry conditions; do not infer realizability from a relaxed solver model. [Families and examples](../evidence/family_witnesses.json); [Research 11](../research/KRAKKEN_RESEARCH_11.md).

**5. Determine whether the H159 activity floors are attainable.** The established general eight-round floor `>=20` and the conditional `A1=5` floor `>=22` are **lower bounds, not exact minima**. Construct actual distinct valid 159-byte message pairs attaining a candidate activity total, or derive stronger universal exclusions; verify witnesses against the unchanged original C permutation and all eight indexed rounds. The completed `[6,1]` and all-family `[5,4]` exclusions must not be reopened as unfinished campaigns. [Research 11](../research/KRAKKEN_RESEARCH_11.md); [Known Results](KNOWN_RESULTS.md).

**6. Strengthen unrestricted short-window activity bounds.** Study unclosed `[2,2]`, `[1,3]` or other necessary patterns; any new inequality must apply to the real permutation, not only a modeled XOR surrogate.

**7. Quantify complete differential and linear hulls.** Activity is not a differential probability. Obtain all-mask/all-difference bounds that account for nonlinear trail clustering, Pressure carries and cancellations. A selected-mask or selected-difference statement is not a universal bound.

**8. Explore multi-block hash reachability.** Most sharp H159 theorems concern first-block messages with a fixed initial capacity. Later absorbing blocks may change the available conditional state distribution.

**Additional algebraic targets (Research 16).** The exact unrestricted vectorial degree of each individual indexed round is reported as 1443, but exact cumulative-round degrees remain open. Strengthen the cumulative two-round vectorial lower bound of 29, determine the unrestricted inverse-round degree (currently bounded by 573 and 882), resolve the remaining 112 first-round coordinate degrees, and determine the minimum degree over arbitrary nonzero output parities. Investigate whether symbolic composition, inverse-moment duality, or rank certificates can establish stronger results without exhaustive high-dimensional cubes. These degree questions are distinct from differential probabilities and attack-work estimates. See [Research 16](../research/KRAKKEN_RESEARCH_16.md), §§16.21–16.32.

**Extend the endpoint differential certificates (Research 15–16).** The exact finite-grid probabilities and population bounds for specified directions do not establish a universal worst-case eight-round differential bound. Seek a concrete-function bound for arbitrary nonzero input differences, including rare conditioned populations, or a counterexample to a proposed bound. See [Research 15](../research/KRAKKEN_RESEARCH_15.md) and [Research 16](../research/KRAKKEN_RESEARCH_16.md).

**Research 17 comparative frontier.** [Research 17](../research/KRAKKEN_RESEARCH_17.md) reports ideal-like behavior for the original eight-round permutation under specified observations, not a universal indistinguishability theorem. Seek new structural deviations using independently chosen rare or adaptive input classes, stronger forward/inverse conjugators, rebound and meet-in-the-middle methods, full-round differential/linear hulls, and concrete sponge collision/preimage methods. Evaluate costs against the correct ideal-model baseline; preserve the known two-round rotational/DDT positive control and distinguish partial three-round observations from useful attacks. See §§17.63–17.67.

**Research 18 frontier.** [Research 18](../research/KRAKKEN_RESEARCH_18.md) gives an exact capacity kernel under independent uniform full blocks; stationarity does not establish mixing. Investigate concrete transition behavior, nonuniform and adaptive absorption, and dependencies during squeezing. The source-derived cell and degree results motivate further structural research without changing the stronger historical degree certificates or the known reduced-round distinguishers.

## Reproducibility challenges

**9. Independently verify a published theorem.** Reproduce a full finite classification using an independently written implementation, ideally with a compact certificate that outsiders can check.

**10. Break a theorem, not just the cipher.** Find a counterexample to an asserted equality, scope, rank, probability or modeling soundness. Document the exact ledger section, source revision, and witness.

**11. Find something we missed.** No existing research program enumerates all conceivable attacks.

**Research 19 frontier.** [Research 19](../research/KRAKKEN_RESEARCH_19.md) adds the independent campaign and provisional historical comparison. Consult its archived `OPEN_PROBLEMS.md` for remaining mathematical and implementation questions. The new results do not settle concrete production security.

**Research 20 frontier.** [Research 20](../research/KRAKKEN_RESEARCH_20.md) distinguishes established local, restricted and conditional results from genuinely open global guarantees. Its remaining questions include complete dependent differential endpoints and signed linear hulls, capacity irreducibility/aperiodicity and quantitative mixing, fixed-construction collision/preimage work factors with explicit resource models, and general adaptive-input guarantees. The historical forward all-mask degree floors (unrestricted R8 ≥21 and H159 ≥20) remain established; the new inverse R8 floor is ≥16. Whole binary coset-partition exclusion through codimension 21 is a historical degree consequence, not a proof excluding arbitrary nonlinear invariants. Exact global degrees and stronger global bounds remain open. Consult the archived `PROOF_OBLIGATIONS.md` and final assessment in [v5.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0). Historical certificate import is no longer treated as an open mathematical obligation; external scrutiny remains welcome.

## Research reporting discipline

Specify whether your result addresses a full round, an internal checkpoint, a modified construction, the unrestricted state or the actual hash interface. **An SMT/MILP model that returns SAT only demonstrates model feasibility until an original-C witness is constructed.** See [CHALLENGE](../CHALLENGE.md) and [REPRODUCIBILITY](REPRODUCIBILITY.md).

## Research 21–30 frontier

Research 21–30 are closed within their planned research scopes, not resolutions of the outstanding mathematical questions. [Research 21](../research/KRAKKEN_RESEARCH_21.md) leaves cumulative degree saturation at 2047 and its persistence unresolved. [Research 22](../research/KRAKKEN_RESEARCH_22.md) leaves unrestricted positive capacity gap, irreducibility and quantitative mixing unresolved despite restricted observable contraction. [Research 23–30](../research/README.md) distinguish ideal random oracle/permutation, independently keyed ensemble, random polynomial system, bounded quantum memory and idealized composition models from the fixed scalar construction. Concrete transfer theorems, fixed-construction round complexity and algebraic regularity, quantum resource bounds, and disk-interface correspondence remain unestablished. These open questions supplement rather than supersede the historical Research 20 frontier.
