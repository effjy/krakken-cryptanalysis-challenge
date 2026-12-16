# Krakken-2048 — Open Cryptanalysis Challenge

> **Break Krakken.** Examine the implementation. Challenge the proofs. Find a weakness the existing research missed.

Krakken-2048 is an **experimental 2048-bit permutation and sponge-based hash construction** published for open cryptanalysis. Its designer reports approximately ten years of development and investigation, and is inviting independent researchers to attempt to break the construction.

**Status:** publicly available research target; **not independently certified**, **not standardized**, and **not recommended for production security**.

## Mathematical and cryptanalytic assessment

**Krakken-2048 possesses mathematically established sponge security benchmarks under the ideal-permutation model, supported by extensive construction-specific cryptanalytic research, exact mathematical certificates, independently conducted investigations, and comparative experiments demonstrating consistency with ideal-permutation behavior within the evaluated domains.**

The ideal-model benchmarks are conditional; the construction-specific evidence does not establish that the fixed eight-round permutation is ideal, nor does it prove concrete collision or preimage resistance. The independent investigations are separate research campaigns, not external peer review. See the [cumulative mathematical assessment](KRAKKEN_MATHEMATICAL_RESULTS.md#eight-round-interpretation) and [Research 20](research/KRAKKEN_RESEARCH_20.md) for the precise claims and limitations.

**Independent scrutiny is invited:** verify the certificates, challenge the conclusions, and investigate the unresolved questions in the [open cryptanalysis challenge](CHALLENGE.md).

## Complete mathematical results

**[Krakken-2048 — Key results at a glance](KRAKKEN_MATHEMATICAL_RESULTS.md#key-results-at-a-glance)** — start here for the principal mathematical properties: state 2048 bits, rate 1280 bits, capacity 768 bits, S-box nonlinearity 112, byte-level MDS branch number 9, and exact individual-round vectorial algebraic degree 1443.

The [complete mathematical compendium](KRAKKEN_MATHEMATICAL_RESULTS.md) consolidates Research 01–20 into 198 principal entries across 16 subjects, with historical references, evidence classifications and 21 corrections. The quick-reference table links directly to detailed sections. These are scoped research results, not a certification or proof of fixed-construction security.

## The target

| Item | Specification |
| --- | --- |
| State | 2048 bits, 32 × 64-bit words |
| Full permutation | 8 rounds |
| Hash absorption | 160-byte rate |
| Default challenge output | 256-bit digest |
| Reference | [`krakken.c`](krakken.c) and [`krakken.h`](krakken.h) |
| Optimized implementation | [`krakken_multi.c`](krakken_multi.c) (AVX2/multithread) |
| Further optimized implementation | [`krakken_faster_lattitude_3.c`](krakken_faster_lattitude_3.c) (AVX2 + AES-NI, multithread; runtime AES-NI detection with AVX2-only fallback) |
| Round constants | SHAKE128-derived, public and deterministic |

The full construction, unrestricted permutation, individual layers, and reduced-round variants are all legitimate cryptanalytic targets. **Specify exactly which interface and number of rounds your result addresses.**

Reference SHA-256 pins:

```text
krakken.c                     4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6
krakken.h                     83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c
krakken_multi.c               9dd76eb1397ca433572ede8308b37b79e546e2b430f156e9c7b08f4f2ffc71f2
krakken_faster_lattitude_3.c  abc8a79090897c26794dc0fb8c2cea21f70af16dff81b64b5691534e9012c917
```

The additional Latitude v3 implementation is a standalone optimization of the same permutation and hash, designed for CPUs such as the Intel Core i5-8365U. It requires AVX2 and uses legacy AES-NI when available; GFNI, VAES and AVX-512 are not required. Build its standalone benchmark with:

```sh
gcc -O3 -mavx2 -mtune=skylake -pthread -DKRAKKEN_MAIN krakken_faster_lattitude_3.c -o krakken_latitude_v3
./krakken_latitude_v3
```

Add `-DKRAKKEN_FORCE_AVX2_ONLY` to test the fallback path. The pinned research reference sources remain unchanged; this alternative implementation is not an independently certified equivalence proof.

**The implementation is the attack target; the twenty research ledgers linked below are evidence and claims to test, not an assertion of invulnerability.** Source revisions or differing hash interface conventions must be reported.

## Project history

The development history from the 2016 **Tsuki** design through the reconstructed Krakken project to the June 2026 Krakken-2048 redesign is documented in [**DEVELOPMENT_HISTORY.md**](docs/DEVELOPMENT_HISTORY.md). The document distinguishes the designer's recollections and surviving records from facts verifiable in the current source; the original Tsuki source was lost.

## Research paper

The **second revised edition** of **Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence** (16 December 2026) consolidates Research 01–20, including the exact individual-round vectorial degree of 1443, a sourced comparison of round degrees, stronger inverse-degree, differential and selected linear certificates, and updated sponge mathematics. It retains the original eight-round research configuration and supersedes the earlier XRBD draft's withdrawn security claims.

- [Research paper and source provenance](paper/README.md)
- **[Second revised edition — LaTeX source (Research 01–20)](paper/Krakken-2048_revision_2.tex)**
- **[Second revised edition — PDF on Figshare (DOI: 10.6084/m9.figshare.35349820)](https://doi.org/10.6084/m9.figshare.35349820)**
- [First revised edition — PDF (29 November 2026; Research 01–18)](paper/Krakken-2048_revised.pdf)
- [First revised edition — LaTeX source](paper/Krakken-2048_revised.tex)
- [Original source manifest and historical draft](paper/README.md#manuscript-input-provenance)

The paper is a revised experimental research manuscript, not independent certification or a proof of production security.

## Start here

- [**CHALLENGE.md**](CHALLENGE.md) — what counts as a break; scope and disclosure.
- [**Known results**](docs/KNOWN_RESULTS.md) — latest bounded claims, including what remains unproved.
- [**Open attack problems**](docs/OPEN_PROBLEMS.md) — independent research opportunities.
- [**Implementation specification**](docs/REFERENCE.md) and [test vectors](docs/TEST_VECTORS.md).
- [**Research archive**](research/README.md) — **all 20 research ledgers**, including the November 18 XRBD/Pressure and exchange/Yoyo/rotational studies, the November 19–22 probability, rank and prediction research, the November 25–26 differential and algebraic-degree certificates, the completed November 28 ideal-permutation comparative study, the November 29 source-based adversarial analysis, and the December 15 independent campaign and provisional historical comparison, and Research 20's global mathematical assurance study.
- [**Reproduction guidance**](docs/REPRODUCIBILITY.md) — build, verify, interpret, and submit results.
- [**Family witnesses**](evidence/family_witnesses.json) — 21 H159 first-round-minimal differential families with concrete message pairs.
- [**khash command-line utility**](tools/khash/README.md) — stream a file through the exact eight-round Krakken hash, with runtime scalar/AVX2 selection.

## Download the research evidence (Ledgers 01–16)

**Published November 27, 2026:** [Research evidence v1.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) is the versioned archive of the operator's preserved reproduction tree. Download the [TAR/Zstandard archive (1.60 GiB)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst) and its [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst.sha256).

```text
721c4f1875b63d6d65616a3bd8379c8cbd475d0ea675bd5e14f1f7f31a01f6e1  Krakken_reproduce_complete.tar.zst
```

The uploaded archive is exactly 1,712,820,163 bytes; GitHub's reported SHA-256 matches the locally verified archive. See [download, extraction and verification instructions](docs/REPRODUCIBILITY.md#download-the-research-evidence). The release is separate from the Git checkout: extract it into `reproduce/` to resolve the historical evidence paths. Publication provides access to the preserved evidence, not independent validation of every certificate or a guarantee that every historical auxiliary file is included.

Research 17 companion evidence is now available in the separate [Research Evidence v2.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0), published November 28, 2026. Download the [archive (696,189,018 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256). GitHub reports archive SHA-256 `244ddfebe2ad62ddffd7963ed0aa0fb2f9eeb66f986baa16dca5e97c1f7a9218`. Extract the archive contents into `reproduce2/`, separately from the unchanged Research 01–16 evidence release v1.0. Release metadata and asset digests were checked; the downloaded archive, its complete internal inventory and underlying experiments have not been independently verified here.

## Published lower bounds (activity, not security bits)

The research records the following **established lower bounds on active serial-Chi S-box calls** over eight rounds:

| Input domain | Certified lower bound |
| --- | ---: |
| Unrestricted nonzero state differences | **16** |
| Valid 159-byte first-block hash-message differences (**H159**) | **20** |
| H159, conditioned on exactly five first-round active S-box calls (`A1=5`) | **22** |

The complete H159 `A1=5` classification consists of **21 distinct input differences**, with the newly established conditional `A2>=5` and an eight-round activity floor of 22 for this class. The completed H159 `[6,1]` exclusion gives `A1+A2>=8` and the universal H159 eight-round floor of 20. The unrestricted eight-round floor remains 16. These are **lower bounds**, not attained minima, differential-hull probability bounds, or security-bit certifications. See [Research 07](research/KRAKKEN_RESEARCH_07.md), [Research 08](research/KRAKKEN_RESEARCH_08.md), and [Research 11](research/KRAKKEN_RESEARCH_11.md) for premises, scope, exceptions, and later refinements.

**New in [Research 12](research/KRAKKEN_RESEARCH_12.md) (November 18, 2026):** for a specific class of complete first-round output differences confined to words 0 and 14, each with bit 11 set, the next round has **`A2>=31`** active byte S-box calls. An explicit unrestricted fixed-input-difference subevent occurs with probability **`2^-48`** and satisfies **`A1+A2>=39`** and **eight-round activity `>=51`**. These are **conditional, non-H159 results** and do not change the general **16 / 20 / 22** bounds or establish security bits. See the research evidence release for the preserved replay artifacts.

**H159 first-round probability follow-up ([Research 12, §9](research/KRAKKEN_RESEARCH_12.md)):** for each of the **21 classified fixed H159 input differences**, a uniformly chosen 159-byte base message satisfies `A1=5` with **exact probability `2^-35`**. The qualifying bases form an affine space of dimension **1,237**, containing `2^1237` of the `2^1272` possible base messages. This is an **exact first-round activity-event probability**, **not** a two- or eight-round endpoint-differential bound, and it does not upgrade the 16 / 20 / 22 activity guarantees. The research evidence release provides the preserved reproduction tree, including the operator-listed probability-foundation directory.

**New in [Research 13](research/KRAKKEN_RESEARCH_13.md) (November 18, 2026):** a valid-H159 **four-message exchange square** with 32 guaranteed complete-one-round full-state parity coordinates (four inside the 256-bit reduced-round digest projection); a **carry-controlled rotational/DDT-support test through two complete rounds** for specifically constructed unrestricted related inputs; and documented exchange/Yoyo, boomerang, differential, linear and integral experiments. The two-round test has an approximate **`2^-129.448` ideal-permutation false-positive probability** for its specified 128-byte membership criterion, **not** a Krakken differential-probability bound or security-bit claim. The preserved rebound four-stage trail is a **surrogate-model** result, not a demonstrated four-round full-permutation attack. The general **16 / 20 / 22** bounds remain unchanged. The operator-listed `reproduce/exchange_bundle_v5_20261118/` evidence tree is distributed via the research evidence release.

**No practical full eight-round break appears in the supplied research record.** That is not proof no break exists. Local and reduced-round distinguishers **do** exist and are published; independent generalizations are especially welcome.

**New in [Research 14](research/KRAKKEN_RESEARCH_14.md) (November 19–22, 2026):** source-specific eight-round H159 digest probability and finite-witness bounds, algebraic separation-rank lower bounds for digest parities, and restricted quartet/adaptive parity-selection analyses. For two independent pairs under each studied fixed-difference sampling model, the new samples support a **`<2^-20`** ceiling for matching full digest differences at **greater than 99% simultaneous confidence** across the two specified population panels. Other claims use different input distributions or exact finite classes. This does **not** establish a worst-case chosen-difference bound, concrete collision/preimage security bits, or changes to the general **16 / 20 / 22** active-S-box lower bounds. The operator-listed Research 14 reproduction directories are distributed via the research evidence release.

**November 22 collision-hunter checkpoint ([Research 14, §14.12](research/KRAKKEN_RESEARCH_14.md#1412--full-digest-collision-hunter-checkpoint-22-november-2026)):** the operator reports **272,776,683** consecutive-counter, fixed-format messages with **zero full 256-bit digest collisions**. The prefix contains all `2^28` low-28-bit counter values. This is a finite, **reported** experiment: the live SQLite database and running binary were not audited, and deterministic counter enumeration is **not** an independent-uniform-message sample or a security-bit certificate.

**New in [Research 15](research/KRAKKEN_RESEARCH_15.md) (November 25–26, 2026):** compact four-wise independent sampling gives a reported uniform-H159 eight-round collision-probability ceiling `<2^-36` and point-probability ceiling `<2^-18.5` with joint confidence >99.188%. Fixed-difference and higher-order differential censuses provide exact finite-family certificates; separate population bounds apply only to specified directions and sampling models.

**New in [Research 16](research/KRAKKEN_RESEARCH_16.md) (November 26, 2026):** the reported exact unrestricted algebraic degree of each individual indexed round is **1443**. The unrestricted inverse-round degree is bounded by **573–882**; the cumulative two-round vectorial degree is at least 29, not known exactly. On the specified 18-dimensional message grid, all nonzero directions have maximum endpoint differential probability at most `2^-11`, with exact `2^-17` for 2,047 specified directions. These are scoped computational and analytic results, not security-bit estimates. The research evidence release includes the operator-listed `reproduce/research_15_16/` directory; consult individual ledgers and locate the specific certificates before replay.

## Ideal-permutation comparative study (Research 17)

[Research 17](research/KRAKKEN_RESEARCH_17.md), completed November 28, 2026, compares the original permutation against mathematically calibrated ideal-reference models across differential, linear, integral, rotational, bidirectional, boomerang, algebraic, symmetry, and sponge-specific observations. The completed twelve-iteration study reports 39 indexed results. The original eight-round permutation behaves comparably to an ideal random permutation under the specific investigated cryptanalytic observations; no significant fixed-production R8 deviation was identified in these experiments. This supports the ideal-permutation design hypothesis, not a proof of general indistinguishability or concrete 128/256-bit security. Most tested first-round relations disappear at R2, but the exact constructed-input R2 rotational/DDT-support distinguisher remains valid; its predicate had 0/1,024 successes at every tested depth R3–R8. Related-schedule conjugacy is distinct from a fixed-schedule attack.

Krakken follows an ideal-permutation sponge design rationale comparable in spirit to the hermetic sponge strategy used for Keccak. Research 17 does not provide a direct matched Keccak-f comparison, transfer Keccak's security assurance to Krakken, or establish that fewer than eight rounds suffice. All eight rounds are retained. See §§17.60–17.67 for the final synthesis, conditional security targets, evidence integrity audit and open questions.

## Source-based adversarial analysis (Research 18)

[Research 18](research/KRAKKEN_RESEARCH_18.md). The source-based adversarial investigation, supplied through iteration 11 with a handoff to iteration 12, reports bijectivity and even sign, an exact circulant branch number of 9 and order 408, serial-cell differential/Walsh factorizations, exact degrees for 1,040 distinct single-round output coordinates, and a fixed 32-coordinate mask space of degree exactly 13 at R1 and at least 14 at R2 on H159. Its single-round degree intervals [832,1638] forward and [5,882] inverse are compatible with, but do not supersede, Research 16's stronger reported results. It also proves full-state separation for fixed-prefix short tails and fixed-continuation single-block variations, derives a doubly stochastic capacity transition kernel for independent uniform full data blocks, and reports scalar framing and squeeze checks. No concrete capacity mixing estimate, practical eight-round break or security-bit proof is established. The existing two-round rotational/DDT distinguisher of Research 13 remains valid; this separate investigation does not supersede it.

Research 18 companion evidence is now available in the separate [Research Evidence v3.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0), published November 29, 2026. Download the [archive (49,545 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256). GitHub reports archive SHA-256 `ab9fa205ae4fd9ec83c940dc5a4194513aacf88752d201484cd5fe8ff96d8b37`. Extract the archive contents into `reproduce3/`, separately from the existing Research 01–16 and Research 17 evidence releases. Release metadata and asset digests were verified; the downloaded archive, complete internal inventory and underlying experiments have not been independently verified here.

## Independent research and historical comparison (Research 19)

[Research 19](research/KRAKKEN_RESEARCH_19.md) records the completed twelve-iteration independent scalar research campaign (December 15, 2026), with 60 permanent findings, and a subsequent provisional comparison against Research 01–18. The comparison classifies 24 findings as new relative to the historical record, 12 as strengthened, 18 as complementary, four as rediscoveries, one as independent verification and one as an apparent discrepancy reconciled by aligning input domains. The counts are provisional: full historical line-by-line review and deeper artifact-level verification remain outstanding. No practical eight-round break or concrete security guarantee was established.

Research 19 companion evidence is available in the [Research Evidence v4.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0), published December 15, 2026: [archive (457,866 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst) and [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst.sha256). GitHub reports archive SHA-256 `d4c366f5bac14cb172460af56d92816d6458aec009a26de2538db1ba1de102d9`. The operator reports 304 archived files, 303/303 final-manifest entries and 2/2 source fingerprints verified. Release metadata and asset digests were checked; the downloaded archive and underlying certificates have not been independently replayed here. The release predates the comparative study and remains unchanged. See [reproduction instructions](docs/REPRODUCIBILITY.md#research-19--incremental-evidence).

## Global mathematical assurance study (Research 20)

[Research 20](research/KRAKKEN_RESEARCH_20.md) completes the Krakken Global Mathematical Assurance Study (KGMAS), with twelve iterations and 53 permanent findings, followed by SOL's document-based comparison against Research 01–19. SOL classifies 11 equivalent derivations, 16 strengthened results, 16 complementary results, eight new relative theorems and two corroborations, with no unresolved discrepancies or inconclusive classifications. These are relative contributions, not independent security gains or claims of worldwide priority. Historical certificates are accepted at their documented scope as the operator's previously verified baseline; local archive access limitations are not outstanding mathematical problems. No external peer review is claimed.

Principal results include a full-state support floor of `2^1296` after at least two fresh independent uniform data blocks from zero; the H159 fixed-single-byte first-Chi prescribed difference ceiling improves from `2^-310` to `2^-315`; selected V10 one-round correlation and partial eight-round hull ceilings improve from `2^-220` to `2^-223`, without controlling the omitted hull. The eight-round inverse all-mask degree floor improves from 15 to 16, and quadratic graph windows expand from 64+64 to 72+72 coordinates. The first 48 digest bits are injective on a specified union of 327,937 messages only. SOL's corrected historical baseline retains Research 02's unrestricted R8 all-mask degree floor 21 and H159 floor 20, implying whole binary coset-partition exclusion through codimension 21; the new forward-degree certificate reconstructs rather than strengthens the historical floor. These bounds are not security-bit estimates.

The 768-bit capacity is theoretically adequate for the intended classical generic collision (`2^128`) and independent-target preimage (`2^256`) benchmarks under the specified ideal public-permutation sponge model. The cumulative record has not demonstrated a practical compromise of the complete eight-round construction, but does not prove those fixed-construction work factors, general adaptive security, global differential/linear hull bounds or quantitative capacity mixing.

Research 20 companion evidence is available in the [Research Evidence v5.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0), published December 16, 2026 (UTC): [archive (3,458,720 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst) and [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst.sha256). GitHub reports archive SHA-256 `284922fbacab81d2db6c99533ae6c63090697383b8b2d6baad4fdec97a4381d2`. The operator reports verified source (2/2), historical (19/19) and final (195/195) manifest records and archive checksum. Release metadata and the uploaded ledger fingerprints were checked; the downloaded archive and underlying experiments have not been independently replayed here. The release preserves the completed KGMAS campaign, including Astra's comparison, and predates SOL's subsequent independent comparative appendix. It remains unchanged. See [reproduction instructions](docs/REPRODUCIBILITY.md#research-20--incremental-evidence).

## Statistical-test reproduction

[Research 06](research/KRAKKEN_RESEARCH_06.md) records the November 12 NIST STS experiment (188/188 reported evaluations passed). The November 27 provenance update identifies 1,000 sequences of 1,000,000 bits, totaling **125,000,000 bytes**, from the original 10 GB source. The operator has prepared a local `reproduce/nist_sts/` package with the extracted prefix, original report, run configuration and suite archive. The operator's November 27 replay reproduced the original final report byte for byte, with identical SHA-256; the extracted dataset fingerprint is recorded in Research 06. The package is now distributed in the [public research evidence release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0); its archived dataset, reports and replay manifest were verified locally before publication. This is a statistical experiment, not NIST certification or a proof of cryptographic security.

## Run the supplied tests

```sh
make test
make avx2-test  # requires a CPU/compiler supporting AVX2
```

The scalar reference and original AVX2 source remain unchanged; the additional Latitude v3 implementation is supplied separately. The repository provides known-answer tests, implementation notes and a collision experiment; these are **tests, not proofs of security**. See [Makefile](Makefile) and [Reproducibility](docs/REPRODUCIBILITY.md).

## Hash a file with `khash`

The author's original standalone file-hashing program is available at [`tools/khash/`](tools/khash/README.md). It keeps the cryptographic source files unchanged, streams files using the same hash interface, and prints a 256-bit digest:

```sh
make -C tools/khash
./tools/khash/khash /path/to/file
make -C tools/khash check
```

The `check` target compares streaming results against the reference C hash for boundary-length test files. This tool is for research and interoperability, **not a certification or recommendation to use the experimental hash to protect production systems**.

## Challenge the design

We welcome successful full-round attacks, reduced-round advances, counterexamples to documented lemmas, independent replays, corrected proofs, implementation flaws and entirely new methods. Please include a clear attack target, source version, reproducible code/data and honest complexity accounting.

Submit an issue with the supplied [cryptanalysis template](.github/ISSUE_TEMPLATE/cryptanalysis-result.md), or open a pull request. Criticism and failed replications are welcome.

> **Ten years of work is a reason to publish the evidence and invite adversarial scrutiny—not a substitute for it.**

## Design Origins and Acknowledgments

**Krakken-2048 is an original cryptographic permutation design that incorporates selected elements from established cryptographic constructions.**

The overall 2,048-bit permutation architecture, organization of its nine layers, and their integration into the complete round function are original to the Krakken project. However, several important mathematical and cryptographic components draw upon earlier work, which deserves explicit recognition.

### Keccak / SHAKE128

Krakken uses **SHAKE128**, based on the **Keccak-f[1600] permutation**, to deterministically generate its public round constants.

SHAKE128 is part of the SHA-3 family standardized in **NIST FIPS 202**.

Keccak was designed by **Guido Bertoni, Joan Daemen, Michaël Peeters, and Gilles Van Assche**.

The use of SHAKE128 for round-constant generation does not mean that Krakken's main eight-round permutation is Keccak.

### Whirlpool — Finite Field and MDS Matrix

Krakken incorporates two mathematical elements associated with the **Whirlpool cryptographic hash function**, designed by **Paulo S. L. M. Barreto and Vincent Rijmen**.

**1. Finite-field arithmetic**

Krakken uses arithmetic in GF(2⁸), defined by the irreducible polynomial:

`x⁸ + x⁴ + x³ + x² + 1` (`0x11D`)

This is the same finite-field polynomial used by Whirlpool.

Krakken's **Abyssal S-box** is constructed using multiplicative inversion in this field followed by an affine transformation. The resulting S-box is specific to Krakken and is not a copy of Whirlpool's S-box.

**2. MDS diffusion matrix**

Krakken's **Tentacle MDS** layer uses the eight-byte circulant coefficient sequence:

`01 01 04 01 08 05 02 09`

These coefficients originate from Whirlpool's diffusion matrix and are applied within Krakken's own state organization and round structure.

### Originality and Attribution

Krakken combines established mathematical ingredients with its own permutation architecture, serial nonlinear transformations, diffusion mechanisms, and round organization.

The author gratefully acknowledges the designers of **Keccak** and **Whirlpool** for their contributions to cryptography and for the mathematical foundations incorporated into this project.

These acknowledgments identify the origins of specific components. They do not imply endorsement by the original designers, nor do security analyses of Keccak or Whirlpool automatically establish the security of Krakken.

© Contributors; see repository history for authorship and license terms. No license is implied by publication where none is provided.
