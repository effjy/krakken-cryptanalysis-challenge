# Current research map (December 15, 2026)

**Read this as an attacker's index, not a security certification.** The 19 ledgers in [research/](../research/README.md), including November 17–18 updates to Research 07, 08 and 11, Research 12's XRBD/Pressure/H159 probability results, Research 13's exchange/Yoyo/rotational/rebound audit, Research 14's November 19–22 probability, separation-rank, adaptive-selection and collision-hunter checkpoint analyses, Research 15–16's November 25–26 differential and algebraic certificates, Research 17's November 28 comparative study, Research 18's source-based analysis, and Research 19's independent campaign and provisional comparison, remain the primary records for exact quantified statements. Claims below summarize the supplied research and do not imply outside validation.

The [public Research 01–16 evidence release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) is now available; see [reproduction instructions](REPRODUCIBILITY.md#download-the-research-evidence). Availability of the archive does not establish independent verification of its mathematical or experimental claims.

## Established activity bounds

Write `A_r` for the number of active serial-Chi **byte S-box calls** in round `r`.

| Domain / condition | Established statement | Main record |
| --- | --- | --- |
| Nonzero unrestricted permutation input difference | `sum(A1..A8) >= 16` | [07](../research/KRAKKEN_RESEARCH_07.md) |
| Nonzero valid H159 message-pair difference | `A1+A2 >= 8`; `sum(A1..A8) >= 20` | [11](../research/KRAKKEN_RESEARCH_11.md) |
| H159, conditional on `A1=5` | `A2 >= 5`; `sum(A1..A8) >= 22` (all 21 classified input differences) | [11](../research/KRAKKEN_RESEARCH_11.md), [08](../research/KRAKKEN_RESEARCH_08.md) |
| H159, conditional on `A1=6` | `A2 >= 2` (global `[6,1]` exclusion) | [11](../research/KRAKKEN_RESEARCH_11.md) |
| R1 output difference confined to words 0 and 14, with bit 11 set in both | **`A2 >= 31`** for every qualifying state pair | [12](../research/KRAKKEN_RESEARCH_12.md) |
| Specific unrestricted fixed-input-difference subevent (probability `2^-48`) | `A1=8`; `A1+A2 >= 39`; **`sum(A1..A8) >= 51`** for that subevent | [12](../research/KRAKKEN_RESEARCH_12.md) |

The new Research 12 bounds apply **only to their stated restricted differential classes**; its 51-call subevent is **not H159** and does not strengthen the unrestricted or general H159 bounds. The integers are **necessary lower bounds**, not attained minima or bits of security. An abstract low-activity assignment may be impossible to realize in the full permutation. The exact eight-round activity minimum and useful global differential probabilities remain unknown.

The archived [21-family witness catalog](../evidence/family_witnesses.json) includes real H159 pairs with `A1=5`. Its observed high second-round activities are **witness values**, not lower-bound certificates.

## Exact H159 first-round activity-event probability (Research 12 follow-up)

For **each of the 21 classified fixed H159 input differences**, a uniform 159-byte base message activates exactly five first-round byte S-box calls with **`Pr[A1=5]=2^-35`**. The qualifying base messages form an affine subspace of dimension **1,237** (`2^1237` messages out of `2^1272`); the finite audit also reports 80-bit paired local input rank and checks all 1,272 message-bit prefix columns against the original C under GCC and Clang. See [Research 12, §9](../research/KRAKKEN_RESEARCH_12.md).

**Scope limitation:** the `A1=5` event has only `2^-35` of the base-message probability mass. Endpoint probabilities require counting both this subset **and its complement**; this certificate establishes **no new two-round or eight-round differential endpoint-probability bound**. Uniform H159 base messages are not the same distribution as uniform unrestricted permutation states. The preserved probability-foundation directory is listed in the released reproduction tree.

## New reduced-round attack constructions (Research 13)

**EXCH-H159-001 (one complete round):** four distinct valid 159-byte messages can be arranged as an exchange square whose quartet XOR vanishes at 32 specified full-state output bits after one round. Exactly **four** of those positions lie in the first 256 bits (a reduced-round hash projection). This is a deterministic **quartet parity relation**, not a pairwise hash collision or an eight-round statement. The associated four-bit parity event has ideal-random reference probability **1/16**. See [Research 13, §3](../research/KRAKKEN_RESEARCH_13.md).

**ROT-DDT-R2-001 (two complete rounds):** specifically constructed unrestricted *related-input* pairs satisfy a 128-byte DDT-support membership test after two rounds, with approximate independent-ideal false-positive probability **`(127/256)^128 ≈ 2^-129.448`**. Inputs are selected through carry-controlled public preprocessing, and their XOR difference is **not fixed across bases**. This is a reduced-round related-input distinguisher, **not a fixed-difference differential probability**, eight-round distinguisher, or security-bit certificate. See [Research 13, §5](../research/KRAKKEN_RESEARCH_13.md).

**Rebound-model limitation:** a reported four-stage sparse S-box/MDS surrogate trail was reproduced, but it omits important original Krakken layers. The supplied full-permutation checks **did not reproduce a four-round rebound distinguisher**; they do not exclude all such attacks. The tested exchange/Yoyo, boomerang, integral, and other signatures similarly show limited measured continuation at rounds 2–8, not universal impossibility. See [Research 13, §§4, 6–11](../research/KRAKKEN_RESEARCH_13.md).

**The universal eight-round activity floors remain 16 / 20 / 22.** Research 13 establishes no new unrestricted eight-round endpoint-differential probability bound. Its reproduction tree `reproduce/exchange_bundle_v5_20261118/` is listed in the released archive.

## Eight-round H159 probability and prediction results (Research 14)

**Precisely quantified populations, not a general security level.** [Research 14](../research/KRAKKEN_RESEARCH_14.md) adds (a) an injectivity-based upper bound on a specified full-state difference **averaged over independently uniform nonzero H159 input differences**, (b) an over-99%-confidence **`<2^-30.5`** collision-probability bound for 64-bit digest prefixes at each of eight depths under the Research 04 independent-uniform-message sampling assumption, and (c) fixed-difference finite-witness and sampling analyses for all 21 H159 first-round five-call families, across two through eight rounds. For independently sampled same-difference pairs in its two specified population panels, the probability of matching *full digest differences* is bounded **`<2^-20`** at greater than 99% simultaneous confidence. The sampling claims do not control the worst adversarially chosen message difference.

The ledger also records deterministic **separation-rank** bounds across every contiguous H159 message-byte cut: at least **64** separable product terms for any nonzero digest parity and at least **252** for an individual digest bit; plus restricted quartet and adaptive parity-based selection certificates. These statements have their own exact input and observation models. They are not cryptographic attack-work lower bounds or collision/preimage security guarantees. The release distributes the operator-listed Research 14 reproduction directories; inspect the ledger's proofs and reproduction requirements before treating them as independently checked.

**The general 16 / 20 / 22 active-S-box lower bounds are unchanged.** The repository still does not certify 128-bit collision resistance, 256-bit preimage resistance, or an eight-round worst-case differential bound.

**November 22 collision-hunter checkpoint ([Research 14, §14.12](../research/KRAKKEN_RESEARCH_14.md#1412--full-digest-collision-hunter-checkpoint-22-november-2026)):** the operator reports **272,776,683** distinct 48-byte counter-derived messages checked without a full 256-bit collision. This implies **37,203,559,257,852,903** tested pairs, including complete coverage of the `2^28`-message low-counter affine family, **conditional on the reported counts and implementation**. The live SQLite database and executable have **not** been independently audited. Consecutive counter enumeration does **not** justify an independent-random-draw confidence estimate or a 50.5-bit resistance claim.

## Compact probability and differential certificates (Research 15)

[Research 15](../research/KRAKKEN_RESEARCH_15.md) reports uniform-H159 eight-round collision probability `<2^-36` and maximum digest point probability `<2^-18.5` (joint confidence >99.188% under its four-wise independent random-coefficient model). For eight prescribed differences, uniform-H159 maximum differential point probability is `<2^-16.5`, zero probability `<2^-17.5`, and matching-difference probability `<2^-32` (joint confidence >99.10%). Separate 255-direction/651-plane population and exact grid results have their own quantifiers; the exact first- and second-order grid maxima are `2^-17` and `2^-16` for the specified directions and planes. These are not chosen-difference universal bounds or attack-work estimates.

## Differential extensions and exact algebraic degree (Research 16)

[Research 16](../research/KRAKKEN_RESEARCH_16.md) reports exact maximum DP `2^-13` for all 16,383 nonzero directions on its 14D grid and derivative parity degree at least 10 for those directions on H159. On the specified 18D grid, exact DP `2^-17` holds for 2,047 directions; all 262,143 nonzero directions have DP at most `2^-11`. Zero quartet XOR is excluded for 266,906,283 plane directions on that grid. These finite-family results do not extend to arbitrary H159 bases.

The ledger's exact unrestricted **individual indexed-round vectorial algebraic degree is 1443** (§§16.21–16.24), supported by the described symbolic composition and rank certificates. The cumulative two-round vectorial degree is at least 29, each coordinate at least 28, and each nonzero output parity at least 26. The unrestricted inverse-round degree lies in `[573,882]` (§§16.27–16.32). Exact cumulative-round and unrestricted inverse degrees remain open. Algebraic degree is not security bits. The activity floors remain **16 / 20 / 22**. The release includes the operator-listed Research 15–16 evidence directory; these summaries report the ledgers' results rather than independent replays.

## Ideal-permutation comparative study (Research 17)

[Research 17](../research/KRAKKEN_RESEARCH_17.md) documents 12 completed iterations and 39 indexed results. The completed twelve-iteration study reports 39 indexed results. The original eight-round permutation behaves comparably to an ideal random permutation under the specific investigated cryptanalytic observations; no significant fixed-production R8 deviation was identified in these experiments. This supports the ideal-permutation design hypothesis, not a proof of general indistinguishability or concrete 128/256-bit security. Most tested first-round relations disappear at R2, but the exact constructed-input R2 rotational/DDT-support distinguisher remains valid; its predicate had 0/1,024 successes at every tested depth R3–R8. Related-schedule conjugacy is distinct from a fixed-schedule attack.

The study includes 2,147,475,200 dependent reference DDT entries, exact 4097-column joint exchange rank and 2049-column defect rank certificates in specified geometries, full rank of 697 degree-at-most-three monomial columns on specified 16-bit windows, and a held-out search following 12,533,760 byte-parity candidates and 49,152 balanced classifiers. In the conditioned family-18 sample, first-round activity is exactly five and sampled second-round activity is 250–256, not a universal activity floor. The adaptive sponge comparison gives exact capacity-merge criteria but no concrete collision/preimage work-factor bound. The existing 16/20/22 activity floors remain unchanged. The final audit reports 344/344 manifest entries matching in eleven earlier evidence ZIPs; these archives have not been independently replayed here. Research 17 companion evidence is now available in the separate [Research Evidence v2.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0), published November 28, 2026. Download the [archive (696,189,018 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256). GitHub reports archive SHA-256 `244ddfebe2ad62ddffd7963ed0aa0fb2f9eeb66f986baa16dca5e97c1f7a9218`. Extract the archive contents into `reproduce2/`, separately from the unchanged Research 01–16 evidence release v1.0. Release metadata and asset digests were checked; the downloaded archive, its complete internal inventory and underlying experiments have not been independently verified here.

## Source-based adversarial analysis (Research 18)

[Research 18](../research/KRAKKEN_RESEARCH_18.md). The source-based adversarial investigation, supplied through iteration 11 with a handoff to iteration 12, reports bijectivity and even sign, an exact circulant branch number of 9 and order 408, serial-cell differential/Walsh factorizations, exact degrees for 1,040 distinct single-round output coordinates, and a fixed 32-coordinate mask space of degree exactly 13 at R1 and at least 14 at R2 on H159. Its single-round degree intervals [832,1638] forward and [5,882] inverse are compatible with, but do not supersede, Research 16's stronger reported results. It also proves full-state separation for fixed-prefix short tails and fixed-continuation single-block variations, derives a doubly stochastic capacity transition kernel for independent uniform full data blocks, and reports scalar framing and squeeze checks. No concrete capacity mixing estimate, practical eight-round break or security-bit proof is established. The existing two-round rotational/DDT distinguisher of Research 13 remains valid; this separate investigation does not supersede it.

The ledger reports a complete iteration-10 replay of the nine preceding verification entry points and 2,607 iteration-11 public API comparisons. These are local replay and conformance results, not external peer review. Its theoretical two-round zero-sum at internal dimension 1,639 is computationally prohibitive and has no valid-message construction. The existing activity floors 16/20/22 are unchanged. Research 18 companion evidence is now available in the separate [Research Evidence v3.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0), published November 29, 2026. Download the [archive (49,545 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256). GitHub reports archive SHA-256 `ab9fa205ae4fd9ec83c940dc5a4194513aacf88752d201484cd5fe8ff96d8b37`. Extract the archive contents into `reproduce3/`, separately from the existing Research 01–16 and Research 17 evidence releases. Release metadata and asset digests were verified; the downloaded archive, complete internal inventory and underlying experiments have not been independently verified here.

## Independent research and historical comparison (Research 19)

[Research 19](../research/KRAKKEN_RESEARCH_19.md) records the completed twelve-iteration independent scalar research campaign (December 15, 2026), with 60 permanent findings, and a subsequent provisional comparison against Research 01–18. The comparison classifies 24 findings as new relative to the historical record, 12 as strengthened, 18 as complementary, four as rediscoveries, one as independent verification and one as an apparent discrepancy reconciled by aligning input domains. The counts are provisional: full historical line-by-line review and deeper artifact-level verification remain outstanding. No practical eight-round break or concrete security guarantee was established.

The archived campaign records full-permutation affine graph and zero-orbit certificates, restricted algebraic-degree bounds, and exact first-round equal-length activity classifications under stated initial-state assumptions. The comparative ledger preserves the stronger historical forward degree lower bound of 20, rather than replacing it with the independent bound of 15. The latter adds inverse and partition coverage. These findings do not revise the historical eight-round activity floors or establish a numerical security level.

Research 19 companion evidence is available in the [Research Evidence v4.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0), published December 15, 2026: [archive (457,866 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst) and [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst.sha256). GitHub reports archive SHA-256 `d4c366f5bac14cb172460af56d92816d6458aec009a26de2538db1ba1de102d9`. The operator reports 304 archived files, 303/303 final-manifest entries and 2/2 source fingerprints verified. Release metadata and asset digests were checked; the downloaded archive and underlying certificates have not been independently replayed here. The release predates the comparative study and remains unchanged. See [reproduction instructions](REPRODUCIBILITY.md#research-19--incremental-evidence).

## Cryptanalytic structures worth investigating

- **Local serial Chi:** exact differential/nonperfect linear properties and perfect nontrivial local boomerang/differential-linear families. These are **real local distinguishers**, not full-round attacks. [01](../research/KRAKKEN_RESEARCH_01.md)
- **Differential:** detailed [1,1], [1,2] and [2,1] restrictions, domain-sensitive H159 classifications, and unresolved continuation boundaries. [01](../research/KRAKKEN_RESEARCH_01.md), [08](../research/KRAKKEN_RESEARCH_08.md)
- **XRBD / Pressure structure:** exact standalone XRBD collapse, invariant subspace, first-round truncated differential, solver-free conditional next-round activity floor, and carry-compatibility exclusions. These do not demonstrate an eight-round distinguisher. [12](../research/KRAKKEN_RESEARCH_12.md)
- **Integral and subspace:** selected one-round balanced-mask spaces, affine compression and explicit sampled/exhaustive continuation studies. Some given relations disappear by round two, but a finite failed continuation does not exclude all integrals/subspace attacks. [01](../research/KRAKKEN_RESEARCH_01.md), [11](../research/KRAKKEN_RESEARCH_11.md)
- **Rotational/RX, boomerang, rebound:** strong local or one-round structures, a two-round constructed related-input rotational/DDT test, selected two-round obstructions, and longer restricted partial matches. The four-stage rebound surrogate is not a verified full-permutation four-round attack. Broader attacks remain possible. [09](../research/KRAKKEN_RESEARCH_09.md), [11](../research/KRAKKEN_RESEARCH_11.md), [13](../research/KRAKKEN_RESEARCH_13.md)
- **Collision experiments:** reproducible datasets and bounds for stated digest widths and numbers of rounds; no generic full-digest security proof. [04](../research/KRAKKEN_RESEARCH_04.md)
- **Statistical testing:** reported NIST SP 800-22 results are **188/188 evaluations passed**. The November 27 Research 06 update records 1,000 sequences of 1,000,000 bits, totaling 125,000,000 bytes from a 10 GB source, and identifies the local `reproduce/nist_sts/` evidence package. The operator's extracted-prefix replay completed with a byte-for-byte identical final report, matching its historical SHA-256. The extracted dataset SHA-256 is now recorded in Research 06; the archived evidence package is now publicly downloadable in the research evidence release. Statistical passes do not establish ideal-permutation behavior. [05](../research/KRAKKEN_RESEARCH_05.md), [06](../research/KRAKKEN_RESEARCH_06.md)

## Not established

The record does **not** certify:

- 128-bit collision resistance or 256-bit preimage resistance of the real eight-round hash.
- Absence of any eight-round distinguisher or exploitable structural weakness.
- A quantitative all-mask/all-difference eight-round differential or complete linear-hull bound.
- Exact eight-round minimum active-S-box counts, beyond stated lower bounds.
- Complete exclusion of all boomerang, rebound, rotational, integral or multi-block attacks.
- Independent public replication of every mathematical or computational certificate.

**A full break has not been demonstrated in the supplied records.** That is narrower than a universal assertion that no break exists.

## Evidence classes

- **Proved:** analytic derivation or fully documented finite exhaustion under exact hypotheses.
- **Solver certificate:** valid only for the modeled original constraints and verified solver termination; a relaxed SAT solution may be spurious.
- **Observed:** reproducible finite experiments with specified samples, not universal claims.
- **Open:** relevant security question not settled by the documents.

To challenge a claim, report the exact theorem identifier and a reproducible contradictory witness or argument. [Challenge instructions](../CHALLENGE.md).
