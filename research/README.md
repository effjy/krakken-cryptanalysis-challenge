# Krakken research — eighteen ledgers

These eighteen files form the Krakken cryptanalysis research corpus. Research **07, 08 and 11** contain November 17–18, 2026 theorem updates; **Research 12** records XRBD, conditional round-two activity, Pressure compatibility, and the exact H159 first-round probability foundation (`Pr[A1=5]=2^-35`); **Research 13** documents exchange squares, Yoyo tests, rotational/DDT constructions, and a full-versus-surrogate rebound audit; and **Research 14** records scoped eight-round probability, finite-witness, decomposition-rank and adaptive parity-selection results through November 20, plus the reported November 22 full-digest collision-hunter checkpoint. **Research 15** records compact probability certificates, exact derivative and higher-order differential grids; **Research 16** extends those grids analytically and computationally and reports exact individual-round degree 1443, cumulative-round degree bounds and inverse-degree certificates. **Research 17** completes the twelve-iteration ideal-permutation comparative study (November 28), with 39 result IDs and a final synthesis and integrity audit. **Research 18** records source-based adversarial analysis through iteration 11, with a handoff to iteration 12 (November 29). Earlier sections may preserve historical bounds superseded by these updates. The records are published for independent reproduction, scrutiny and challenge.

| Original ledger | Principal role |
| --- | --- |
| [KRAKKEN_RESEARCH_01.md](KRAKKEN_RESEARCH_01.md) | Security theorem program: formal attack families, scope, open proof obligations |
| [KRAKKEN_RESEARCH_02.md](KRAKKEN_RESEARCH_02.md) | Computational cryptanalysis working record and pressure/differential investigations |
| [KRAKKEN_RESEARCH_03.md](KRAKKEN_RESEARCH_03.md) | New theorem notes and independently scoped claims |
| [KRAKKEN_RESEARCH_04.md](KRAKKEN_RESEARCH_04.md) | Collision experiments, parameters and interpretation |
| [KRAKKEN_RESEARCH_05.md](KRAKKEN_RESEARCH_05.md) | Randomness assessment and limits of empirical certificates |
| [KRAKKEN_RESEARCH_06.md](KRAKKEN_RESEARCH_06.md) | NIST SP 800-22 statistical test certificate; November 27 provenance update: 125 MB tested prefix, exact parameters and public release evidence package; byte-identical report reproduced |
| [KRAKKEN_RESEARCH_07.md](KRAKKEN_RESEARCH_07.md) | Eight-round activity-bound corollaries and November 18 status addenda |
| [KRAKKEN_RESEARCH_08.md](KRAKKEN_RESEARCH_08.md) | Differential campaign, H159 family classification and updated bound status |
| [KRAKKEN_RESEARCH_09.md](KRAKKEN_RESEARCH_09.md) | Consolidation and provenance of earlier supporting research |
| [KRAKKEN_RESEARCH_10.md](KRAKKEN_RESEARCH_10.md) | Review, source-sensitive checks, output/correlation results |
| [KRAKKEN_RESEARCH_11.md](KRAKKEN_RESEARCH_11.md) | Attack theorem ledger, completed H159 [6,1] exclusion and all-family A1=5 continuation |
| [KRAKKEN_RESEARCH_12.md](KRAKKEN_RESEARCH_12.md) | XRBD exact structure, conditional `A2>=31` and 51-call activity floors, Pressure compatibility, and exact H159 `Pr[A1=5]=2^-35` first-round population |
| [KRAKKEN_RESEARCH_13.md](KRAKKEN_RESEARCH_13.md) | Exact one-round H159 exchange square; constructed-input two-round rotational/DDT test; Yoyo, rebound-model, integral, linear, and differential audit |
| [KRAKKEN_RESEARCH_14.md](KRAKKEN_RESEARCH_14.md) | Eight-round H159 probability and fixed-difference sampling bounds; finite-witness equations; digest separation-rank, prediction, quartet and adaptive parity-selection studies; reported fixed-counter collision-hunter checkpoint (November 19–22) |
| [KRAKKEN_RESEARCH_15.md](KRAKKEN_RESEARCH_15.md) | Compact four-wise independent sampling; scoped fixed-difference probability bounds; exact first- and second-order differential grids (November 25–26) |
| [KRAKKEN_RESEARCH_16.md](KRAKKEN_RESEARCH_16.md) | Differential packing and grid extensions; exact individual-round degree 1443; cumulative and inverse-round degree bounds (November 26) |
| [KRAKKEN_RESEARCH_17.md](KRAKKEN_RESEARCH_17.md) | Ideal-permutation comparative study (KIPCS), twelve iterations; calibrated reduced-round controls, exact affine and nonlinear exclusions, adaptive sponge observations, held-out predictor search and final integrity audit (November 28) |
| [KRAKKEN_RESEARCH_18.md](KRAKKEN_RESEARCH_18.md) | Source-based adversarial analysis: matrix structure, local spectra, exact coordinate degrees, reduced-round integrals, padding, capacity transitions and extended squeezing (November 29; through iteration 11) |

## Reading order

1. Start with [Known Results](../docs/KNOWN_RESULTS.md) for a brief current-status map.
2. Read the **current-status** updates in ledgers 07, 08, 10, 11, 12, 13, 14, 15, 16 and 17 before relying on older work-in-progress summaries.
3. Inspect theorem hypotheses and explicit quantifiers in the original statement.
4. Check whether evidence is analytic, exhaustive, solver-backed, empirical or an independently replayed implementation audit.
5. Try to falsify it. Submit witnesses, corrected proofs or independent reproductions.

## Public research evidence

The [Research 01–16 evidence archive v1.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) was published November 27, 2026. Download the [archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst.sha256), then follow [the extraction and verification instructions](../docs/REPRODUCIBILITY.md#download-the-research-evidence). The archive is separate from the repository's source tree.

Research 17 companion evidence is now available in the separate [Research Evidence v2.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0), published November 28, 2026. Download the [archive (696,189,018 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256). GitHub reports archive SHA-256 `244ddfebe2ad62ddffd7963ed0aa0fb2f9eeb66f986baa16dca5e97c1f7a9218`. Extract the archive contents into `reproduce2/`, separately from the unchanged Research 01–16 evidence release v1.0. Release metadata and asset digests were checked; the downloaded archive, its complete internal inventory and underlying experiments have not been independently verified here.

## Research 17 conclusion

The completed twelve-iteration study reports 39 indexed results. The original eight-round permutation behaves comparably to an ideal random permutation under the specific investigated cryptanalytic observations; no significant fixed-production R8 deviation was identified in these experiments. This supports the ideal-permutation design hypothesis, not a proof of general indistinguishability or concrete 128/256-bit security. Most tested first-round relations disappear at R2, but the exact constructed-input R2 rotational/DDT-support distinguisher remains valid; its predicate had 0/1,024 successes at every tested depth R3–R8. Related-schedule conjugacy is distinct from a fixed-schedule attack. See [Research 17](KRAKKEN_RESEARCH_17.md), §§17.60–17.67. The Keccak-inspired design rationale is not a direct comparison to Keccak or equivalent external assurance.

## Research 18

The source-based adversarial investigation, supplied through iteration 11 with a handoff to iteration 12, reports bijectivity and even sign, an exact circulant branch number of 9 and order 408, serial-cell differential/Walsh factorizations, exact degrees for 1,040 distinct single-round output coordinates, and a fixed 32-coordinate mask space of degree exactly 13 at R1 and at least 14 at R2 on H159. Its single-round degree intervals [832,1638] forward and [5,882] inverse are compatible with, but do not supersede, Research 16's stronger reported results. It also proves full-state separation for fixed-prefix short tails and fixed-continuation single-block variations, derives a doubly stochastic capacity transition kernel for independent uniform full data blocks, and reports scalar framing and squeeze checks. No concrete capacity mixing estimate, practical eight-round break or security-bit proof is established. The existing two-round rotational/DDT distinguisher of Research 13 remains valid; this separate investigation does not supersede it. See [Research 18](KRAKKEN_RESEARCH_18.md).

Research 18 companion evidence is now available in the separate [Research Evidence v3.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0), published November 29, 2026. Download the [archive (49,545 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256). GitHub reports archive SHA-256 `ab9fa205ae4fd9ec83c940dc5a4194513aacf88752d201484cd5fe8ff96d8b37`. Extract the archive contents into `reproduce3/`, separately from the existing Research 01–16 and Research 17 evidence releases. Release metadata and asset digests were verified; the downloaded archive, complete internal inventory and underlying experiments have not been independently verified here.

## Important caveats

Research 06's November 27 provenance update identifies the local `reproduce/nist_sts/` package and the 125,000,000-byte tested prefix of the original 10 GB source; the operator completed the extracted-prefix replay with a byte-for-byte identical final report and recorded the dataset SHA-256. The package is now distributed in the public evidence release; the operator verified the archived NIST evidence before upload.

These research records retain historical section names, references, source paths and links to scripts, logs, JSONs and certificates from the researcher's working tree. The public release distributes the preserved reproduction tree, including the operator-listed Research 12 directories `reproduce/xrbd_studies_20261118/` and `reproduce/probability_foundation_20261118/`, Research 13 directory `reproduce/exchange_bundle_v5_20261118/`, Research 14 directories `reproduce/related_digest_14/`, `reproduce/nibble_prediction_14/`, `reproduce/split_bounds_14/`, `reproduce/quartet_probability_14/` and `reproduce/affine_selection_14/`, and Research 15–16 directory `reproduce/research_15_16/`. Historical relative links may not resolve in the GitHub web interface: locate their targets in the extracted archive. Research 14 §14.12 references a collision-hunter source path outside `reproduce/` in the author's Downloads directory; the live SQLite database and executable have not been audited, and their inclusion is not established. The [21-family H159 witnesses](../evidence/family_witnesses.json) remain directly available in Git. The release's existence and archive digest are verified, but its complete internal inventory and every certificate have not been independently audited.

Statements from earlier dates can be superseded by later completed campaigns. The current high-level status is summarized in [Known Results](../docs/KNOWN_RESULTS.md) with explicit pointers.

These are author-produced research records and internal audits, **not a claim of independent peer review**.

For reproduction advice, see [Reproducibility](../docs/REPRODUCIBILITY.md).
