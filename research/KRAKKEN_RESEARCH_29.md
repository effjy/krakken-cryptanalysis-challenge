# KRAKKEN RESEARCH 29

## Tweakable SPN Constructions and Disk Encryption

**Project:** Krakken-2048. **Owner and designer:** Jean-François Lachance-Caumartin. **Date:** 2026-12-27 (America/Toronto). **Checkpoint:** baseline initialization. **Primary upstream note:** `000107`, *Tweakable ciphers in half the rounds*. Evidence directory: `reproduce14/`.

## 1. Scope and starting point

This ledger continues Research 28 without altering its historical bytes. Its purpose is to examine the preserved upstream mathematical model, proof statements, applicability assumptions and general mathematical consequences. A tweakable wide-block construction and a concrete disk encryption implementation are distinct objects. No assertion that Krakken or Krakken-Disk meets the upstream theorem hypotheses is made here. No disk implementation source was supplied for this baseline; any future implementation-specific comparison requires the exact relevant source and interface documentation. No production or remote changes are authorized by this checkpoint.

The upstream README describes a sector-oriented tweakable substitution–permutation network with independently keyed layers and large idealized substitution permutations, classical queries and a round-count theorem under specified universality assumptions. This is a source description only. The actual definitions, quantifiers and proof correspondence will be examined in later phases. The formal registry declares 15 principal and 41 supporting names; these are registrations, not fresh proof verification or new findings.

## 2. Provenance and integrity

- Parent final private archive SHA-256: `19ecea17ec011d38f2db85c6139f584310d4b2bb21e78b5ad2b0024f58fbf3d7` (matches supplied external receipt and the delivered Research 28 Phase G digest).
- Parent ledger SHA-256: `a25f5492c4d9d8cce30d471d0509d29cc76b853add85edb80c301d66f3621edc`.
- Parent scientific manifest SHA-256: `406596c172a4c5c0e9ad3634799948205e0525e5b3e67b5968a7a9b9d4ebea2b` (2,332 entries).
- Parent private handoff SHA-256: `381136087309db5b1b3700d032b74df2e32faacfd74219eeed248c5f422abe4e`; independently supplied handoff and checksum match archived bytes exactly. The parent handoff records final owner replay pending at delivery; no separate final owner replay receipt was provided in this conversation.
- Standalone note archive SHA-256: `e44fd2581585cce78ad42b86fc1db4a93b886f1200ab77b23fe24053a395f4eb` (locally computed; independent checksum not supplied).
- Inherited 2,266 upstream regular files and 78 new note files; original scalar source and archived source bytes preserved, including executable flags.
- Inherited Anthropic revision `a9d52cd52f439085d5bcb306a8c318cd258878e9` and Krakken revision `a15757470e42b65d0ff269b5561eb3eead22ed78` are prior pins, not freshly authenticated remote objects.
- Declared Lean toolchain `leanprover/lean4:v4.34.1` and Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612` match inherited shared dependency. No Lean execution has occurred in Research 29.

See `reproduce14/evidence/BASELINE_PROVENANCE.json` and `reproduce14/checks/check_baseline.py` for the reproducible offline integrity procedure. The exact final Research 28 private archive, its original external receipt, handoff and roadmap are retained under `PRIVATE_REFERENCES/`. All prior open mathematical questions remain open.

## 3. Provisional phase plan

A — selected-source provenance and historical correspondence; B — exact definitions, assumptions and statements; C — separate owner-side Lean replay and offline correspondence; D — selected abstract mathematical statement analysis; E — scoped model and interface comparison; F — independent general mathematical deductions if justified; G — final historical reconciliation and classified index. Adjust after examining the primary sources. No new numbered mathematical results at baseline.

## 4. Scope of verification

Offline file integrity and declared dependency correspondence only. No execution of archived parent checkers or upstream code, no new Lean replay, no remote authentication, no concrete security estimate or mathematical result. Local archive hashes establish byte identity, not independent origin authentication. Parent and private data are not intended for publication. Next: Phase 29-A only after owner baseline verification and authorization.

## 5. Phase 29-A — selected-source provenance and historical correspondence

The owner independently reported the baseline checker PASS. Its conversation receipt exactly matches a fresh offline replay on the externally verified baseline archive. All 2,362 baseline scientific entries other than the appended ledger and README remain byte-identical. The historical manifest and private handoff are preserved.

Four GitHub connector file receipts at the pinned Anthropic revision match local Git blob IDs: README, project registry, toolchain and lakefile. The 78-file local note tree is `ef8be447789d918a2d7a4542f5fcf8f636acd04a`. All eight local note trees and eight present inherited Git object pins are checked; 000094 is absent. The seven prior local tree records match the R28 provenance. Five selected R28 evidence/ledger fingerprints are preserved. No full remote tree or signature verification; the new note archive checksum remains locally computed.

The note describes a classical idealized tweakable wide-block construction. Its assumptions about independently keyed layers and primitive laws must be established separately from concrete implementation claims. Prior R24–25 and R28 work is thematically related but concerns distinct models. No disk implementation source has been provided. The 15 principal and 41 supporting registrations remain an inventory, not new proof verification. See `reproduce14/evidence/PHASE_29_A_HISTORICAL_OVERLAP.md`, `PHASE_29_A_PROVENANCE.json` and `PHASE_29_A_REMOTE_BLOBS.tsv` for the evidence; `reproduce14/checks/check_phase29a.py` reproduces the offline correspondence. No new numbered finding, upstream execution, Lean replay, concrete security claim, production modification or remote write. Next Phase B after owner verification and authorization.

## 6. Phase 29-B — definitions, assumptions and statement correspondence

Owner Phase A PASS receipt matches a fresh offline replay of both prior checkers. Exact Phase A ledger and README prefixes and the 2,369 other prior scientific entries are preserved. The retained manifest and private handoff suffix pin the parent state.

The preserved source defines a fixed-width tweakable network with r+1 keyed whole-state layers and r independent round permutations in its idealized primitive law. Super-universality is a two-direction law on sampled layers, including fixed-output and distinct-triple collision inequalities. The generalized Forward/Backward assumptions are conditional and do not imply unrestricted key reuse. The real game shares public primitive permutations across independently keyed users; the ideal game samples independent permutations per user and tweak. Cipher and primitive budgets are separate. The transcript inequality is one-sided and distinct from the adaptive advantage bound.

The main bound is 64 r q (4 epsilon)^r under epsilon=w(p+wq)delta and (r+1)^2 w epsilon <= 1/4. The one-block corollaries use distinct law assumptions. Query-only reductions, single-key timed reductions and many-key timed reductions are separately quantified and have different resource accounting. The Lean README documents changes to intermediate arguments, explicit circuit accounting and excluded comparison/optimality claims. The table verifies listed levels, not optimality. The finite-type Lean domain is more general than the printed bit-block domain.

Evidence: `reproduce14/evidence/PHASE_29_B_MODEL_CORRESPONDENCE.md` and `PHASE_29_B_STATEMENT_INVENTORY.json` (15 source hashes, 60 selected exact source spans, 15 principal declaration lines, 41 supporting registry names). This phase is static statement correspondence, not a PDF or exhaustive proof audit, new Lean replay, new theorem, concrete security result or implementation-specific disk evaluation. Original scalar and prior evidence unchanged. No production or remote modification. Next: Phase 29-C after independent verification and authorization.

## 7. Phase 29-C — owner formal Lean replay and offline correspondence

The owner Phase B PASS receipt matches a fresh offline replay of all three prior checkers. Exact Phase B ledger and README prefixes and the other 2,375 prior scientific entries are retained. The owner replay of note 000107 reports Lean 4.34.1, pinned Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`, 94 main and 10 trusted compilation entries, 15 principal and 41 supporting registrations, reported declaration sum 1,841 (not distinct theorems), three rejected negative controls, permitted axioms only, `DONE bad=0`, group pass and exit zero, elapsed 329 seconds. The raw log SHA-256 is `24c1b13ad75c78a0e61a6fdb0b1a9ec52b6b7aabe19c504feea7ea5e52d48a26`. The driver hashes, local source graph, import order, trusted/library counts and registry order were checked offline.

Evidence: `reproduce14/evidence/PHASE_29_C_REPLAY_CORRESPONDENCE.md`, `PHASE_29_C_REPLAY_INVENTORY.json`, and raw log and receipt under `reproduce14/logs/`. This is owner-side replay evidence, not independent machine attestation or assistant-side kernel execution. Phase B printed/formal distinctions and excluded literature statements remain. No new mathematical theorem, concrete security guarantee, implementation-specific disk evaluation, production change or remote write. Exact Krakken-Disk source has not been supplied. Prior open questions remain open. Next: Phase 29-D abstract mathematical statement analysis after independent verification and authorization.

## 8. Phase 29-D — selected abstract mathematical statement arithmetic

Owner Phase C verification PASS lines match a fresh offline replay of all four prior checkers on the externally verified Phase C archive. The additional SUBJECTS.md.sha256 line is retained as reported, separate from the checker-output comparison. The exact Phase C ledger/README prefixes, 2,383 other scientific entries and private handoff are preserved.

The source main expression with p=q and delta=c/N (c>=0,N>0) factors as 64 r [4w(1+w)c]^r q^(r+1)/N^r under its side condition and law assumptions. The Lean conjecture proof uses a larger constant with the factor (r+1)^2 w, and the trivial advantage bound outside the side condition; this is not an unconditional use of Main. Reproduced the existing FourRounds numerical example and both formalized Table rows using exact rational arithmetic and integer tenth-power enclosures. The last two width-256 table entries are inherited from seven rounds via FurtherRound, not direct eight/ten-round Main calculations. No optimality or excluded comparison claims are established. The single-key gate-count overhead expands to A q+B q^2, with A=2[(r+1)ell+rw e], B=112 n r w^2; the many-key overhead is linear in q under a separate joint-law hypothesis. Gate counts are not empirical timing.

Evidence: `reproduce14/evidence/PHASE_29_D_ABSTRACT_ARITHMETIC.md`, `PHASE_29_D_ARITHMETIC.json` and `reproduce14/checks/check_phase29d.py`. Five source pins and exact arithmetic checks, not a new theorem or proof replay, concrete security estimate, scalar execution, production modification or remote write. Exact Krakken-Disk source remains unsupplied. Prior open questions remain open. Next: Phase 29-E scoped model correspondence after independent verification and authorization.

## 9. Phase 29-E — scoped model and interface correspondence

The owner Phase D conversation PASS lines match a fresh replay of all five prior offline checkers on the externally verified Phase D archive. Exact Phase D ledger/README prefixes and 2,389 other scientific entries are preserved, together with the previous private handoff.

The pinned upstream model is a fixed-domain tweakable permutation network with independently sampled blockwise primitive permutations, tweak-dependent whole-state layers, explicit forward/inverse query access and real/ideal laws. Main assumes independent super-universal layers; General assumes conditional Forward/Backward universality. The preserved scalar pair instead declares a fixed forward state transformation and variable-length sponge hash with a 2048-bit state, 1280-bit rate, 768-bit capacity and eight full rounds. Round constants are derived from a fixed public string. Its scalar interface does not declare a key, tweak or inverse oracle. AVX2 declarations are not implementations. Descriptive state sizes and round counts do not identify the upstream theorem's parameters or establish its hypotheses. No direct transfer or concrete disk-security conclusion follows.

Evidence: `reproduce14/evidence/PHASE_29_E_APPLICABILITY.md` and `PHASE_29_E_APPLICABILITY.json`; four source files and fourteen exact line spans, with static width checks. Exact Krakken-Disk source and mode documentation remain unsupplied; a future implementation-specific comparison requires a pinned source and interface specification. This phase does not audit the disk program, execute the scalar, prove a reduction, establish a new numbered result, replay Lean or change production code. No remote writes. Earlier open questions remain open. Next: Phase 29-F independent general mathematics after owner verification and authorization.

## 10. Phase 29-F — joint laws on prescribed finite supports

The owner Phase E conversation PASS lines match fresh offline replay of all six earlier checkers on the externally verified Phase E archive. Exact Phase E ledger/README prefixes, 2,395 other scientific entries and the previous private handoff are retained. The eight historical ledgers were fingerprinted and scanned for selected terminology; R22 support graph/singular-space and R27 joint/marginal state-rank results remain attributed to their original ledgers. This is not exhaustive historical or external novelty verification.

R29-001 establishes the rank v−c, component-balanced image and kernel dimension m−v+c of the marginal map of a finite bipartite support (v vertices, m edges, c components including isolates), for signed real tables. R29-002 establishes a basis of alternating fundamental cycle vectors of the zero-marginal space and its explicit nonforest-coordinate expansion, including integer coefficients for integer tables. R29-003 proves that, if a strictly positive feasible probability table exists on the permitted edges, the prescribed-marginal feasible set has affine dimension m−v+c and is unique exactly for a forest; without positivity a forest still guarantees uniqueness when feasible, but a cycle alone does not. A boundary example demonstrates the latter distinction.

The general proofs and result index are in `reproduce14/evidence/PHASE_29_F_GENERAL_MATHEMATICS.md` and `PHASE_29_F_THEOREM_INDEX.tsv`. The exact checker enumerates all 512 labelled 3-by-3 supports, uses rational elimination and verifies the cycle basis and strictly positive feasible perturbations. These are standard general mathematical deductions independently recorded in this ledger; the finite checks corroborate rather than replace the proofs. No new Lean formalization, historical proof replay, concrete disk security estimate, transfer reduction, scalar execution, production change or remote write. Krakken-Disk source remains unsupplied; previous open questions remain open. Next: Phase 29-G historical reconciliation and scoped closure after owner verification and authorization.

## 11. Phase 29-G — historical reconciliation and scoped scientific closure

The externally verified Phase F archive was freshly extracted. All seven prior offline checkers passed; the 58 owner conversation PASS lines match the fresh replay, and six extra private-reference OK lines are preserved separately. The exact Phase F ledger/README prefixes and 2,402 other scientific entries remain unchanged; the previous private handoff is preserved as a suffix.

The eight nested historical Research 21–28 archives match their accompanying SHA-256 receipts; their ledger fingerprints match the earlier Phase F scan. The selected manifest fingerprints are recorded in `reproduce14/evidence/PHASE_29_G_HISTORICAL_PINS.json` (Research 21 uses its Section 20 manifest). This is scoped integrity and attribution, not historical proof replay or a full historical audit. The final classified index `PHASE_29_G_FINAL_INDEX.tsv` contains 15 upstream principal registrations, 41 upstream supporting registrations and three locally proved general deductions, totaling 59 distinct records. The owner-side Lean transcript reports 94+10 compilation entries, 1,841 summed replay declarations (not distinct theorem count), three rejected controls and zero exit code. R29-001–003 remain general paper-level proofs with finite exact corroboration, not new Lean formalizations or worldwide novelty claims. Earlier related results retain their attribution.

The principal and generalized upstream theorem assumptions, finite side conditions, timed versus query-only resource models and literature exclusions remain as documented in Phases B–E. No concrete Krakken-Disk implementation was supplied; no disk evaluation, transfer reduction, concrete security estimate or change in recommended round count follows. No new mathematical result in G, new Lean replay, historical proof replay, scalar execution, production change or remote write. Previous open questions remain open. Public release requires separate review of private dependencies and raw log paths.

Research 29 closes within its planned scope. Evidence: `reproduce14/evidence/PHASE_29_G_CLOSURE.md`, historical pins, classified index, normalized receipt and `reproduce14/checks/check_phase29g.py`. Final owner-side verification remains pending at delivery. Research 30 (note 000117, Cryptographic Composition and Quantum Security) is the next proposed research, not yet started.

END OF RESEARCH 29
