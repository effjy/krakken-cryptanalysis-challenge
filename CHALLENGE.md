# Break Krakken-2048

This is an open invitation to **independent, adversarial cryptanalysis** of the full eight-round Krakken permutation and the public 256-bit sponge-hash interface.

## Priority targets

1. **Full hash**: a reproducible collision, preimage, second preimage or distinguisher beating an appropriate generic baseline.
2. **Full permutation**: a distinguisher, invariant, differential, linear, integral, boomerang, rotational, rebound, subspace or algebraic structure with quantified advantage and cost.
3. **Reduced rounds and internal layers**: a meaningful advance beyond the records, including successful extensions of known one- or two-round distinguishers.
4. **Theorem audit**: invalidate, tighten or independently reproduce a published statement. Concrete counterexamples matter.
5. **Implementation audit**: correctness, portability and memory-safety reports (separate from mathematical attacks).

For a 256-bit digest, idealized generic reference complexities are approximately 2^128 hashes for collision search and 2^256 for single-target preimage search. **These are comparison baselines, not certified Krakken security levels.**

## Mandatory scope labels

- **H:** real hash API, with padding, message length, capacity initialization and output size stated.
- **H159:** exactly 159 message bytes at the defined first-block interface; the padding byte and other restrictions matter.
- **P:** unrestricted 2048-bit permutation state.
- **L:** local component or internal checkpoint, not necessarily a complete round.
- **R:** reduced-width, reduced-round or hypothetical modified construction.

Please specify rounds **and** exact beginning/end layer boundaries. A fixed difference or a solver-satisfying activity pattern isn't necessarily a reachable, valid message-pair trail. A model admitting nonrealizable carry transitions is a relaxation, not a counterexample.

## What to submit

- Exact source commit or source hashes and interface/domain.
- Claim, experimental hypothesis or counterexample; proof or analysis.
- Data/time/memory complexity; success probabilities and conditioning/embedding costs.
- Full input/output witnesses when applicable, including distinct messages for collision claims.
- Reproduction commands, code, seeds, parameters, solver name/version, termination status and logs.
- Whether evidence is analytic, finite exhaustive, complete-solver exclusion, or empirical.
- A careful distinction between local structure, reduced-round observation and a full-round attack.

**Negative results matter when their quantification is precise**: “no survivors among these N tested cases” is not “no survivor exists.”

## Current status

The twenty [research ledgers](research/README.md) document multiple local and reduced-round distinguishers plus numerous restrictions on their investigated continuations. They do **not** certify 128-bit collision resistance, 256-bit preimage resistance, a global eight-round differential probability or general full-round indistinguishability.

[Research 17](research/KRAKKEN_RESEARCH_17.md) (November 28, 2026) completes a twelve-iteration ideal-permutation comparative study. The original eight-round permutation behaved comparably to the ideal reference under the investigated observations, with no significant fixed-production R8 deviation identified. This is a scoped finding, not a proof of security or a reason to reduce the round count. The challenge remains open: independent attempts to falsify these results and develop new attacks are welcome.

[Research 18](research/KRAKKEN_RESEARCH_18.md) adds source-based adversarial analysis, including exact structural and sponge-framing results and their limitations. It does not establish practical eight-round attacks or concrete production security. The known reduced-round attacks remain in scope for generalization.

[Research 18](research/KRAKKEN_RESEARCH_18.md) adds source-based adversarial analysis, including exact structural and sponge-framing results and their limitations. It does not establish practical eight-round attacks or concrete production security. The known reduced-round attacks remain in scope for generalization.

[Research 19](research/KRAKKEN_RESEARCH_19.md) records the completed twelve-iteration independent scalar research campaign (December 15, 2026), with 60 permanent findings, and a subsequent provisional comparison against Research 01–18. The comparison classifies 24 findings as new relative to the historical record, 12 as strengthened, 18 as complementary, four as rediscoveries, one as independent verification and one as an apparent discrepancy reconciled by aligning input domains. The counts are provisional: full historical line-by-line review and deeper artifact-level verification remain outstanding. No practical eight-round break or concrete security guarantee was established.

[Research 20](research/KRAKKEN_RESEARCH_20.md) completes the Krakken Global Mathematical Assurance Study (KGMAS), with twelve iterations and 53 permanent findings, followed by SOL's document-based comparison against Research 01–19. SOL classifies 11 equivalent derivations, 16 strengthened results, 16 complementary results, eight new relative theorems and two corroborations, with no unresolved discrepancies or inconclusive classifications. These are relative contributions, not independent security gains or claims of worldwide priority. Historical certificates are accepted at their documented scope as the operator's previously verified baseline; local archive access limitations are not outstanding mathematical problems. No external peer review is claimed.

The 768-bit capacity is theoretically adequate for the intended classical generic collision (`2^128`) and independent-target preimage (`2^256`) benchmarks under the specified ideal public-permutation sponge model. The cumulative record has not demonstrated a practical compromise of the complete eight-round construction, but does not prove those fixed-construction work factors, general adaptive security, global differential/linear hull bounds or quantitative capacity mixing. The [v5.0 companion evidence](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0) preserves the original campaign; the published ledger adds SOL's later comparative assessment.

## Disclosure

Open, reproducible publication is encouraged. No embargo is imposed by this research challenge. Please report implementation bugs clearly and separately; see [implementation notes](docs/IMPLEMENTATION_NOTES.md).

**Do not deploy Krakken to protect real data based on this challenge.**
