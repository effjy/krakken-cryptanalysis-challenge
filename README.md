# Krakken-2048 — Open Cryptanalysis Challenge

[![DOI](https://img.shields.io/badge/DOI-10.6084%2Fm9.figshare.35499127-blue)](https://doi.org/10.6084/m9.figshare.35499127)
[![Zenodo archive](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25696620-blue)](https://doi.org/10.5281/zenodo.25696620)
[![Reference checks](https://github.com/effjy/krakken-cryptanalysis-challenge/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/effjy/krakken-cryptanalysis-challenge/actions/workflows/ci.yml)
[![Research](https://img.shields.io/badge/Research-01%E2%80%9330-blue)](research/README.md)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0005--6377--1675-green)](https://orcid.org/0009-0005-6377-1675)
[![Page Views](https://hits.sh/github.com/effjy/krakken-cryptanalysis-challenge.svg?label=Page%20Views&color=007ec6)](https://hits.sh/github.com/effjy/krakken-cryptanalysis-challenge/)

> **Break Krakken.** Examine the implementation. Challenge the proofs. Find a weakness the existing research missed.

## 🔬 Found a weakness? Want to participate?

Independent cryptanalysis, mathematical counterexamples, new discoveries and reproducibility studies are welcome. You do not need to break the full permutation to make a valuable scientific contribution.

[![Submit a research finding](https://img.shields.io/badge/SUBMIT_A_RESEARCH_FINDING-8B0000?style=for-the-badge)](https://github.com/effjy/krakken-cryptanalysis-challenge/issues/new?template=cryptanalysis-result.md)
[![Participate in the challenge](https://img.shields.io/badge/PARTICIPATE_IN_THE_CHALLENGE-0066CC?style=for-the-badge)](CHALLENGE.md)
[![Report a bug](https://img.shields.io/badge/REPORT_A_BUG-228B22?style=for-the-badge)](https://github.com/effjy/krakken-cryptanalysis-challenge/issues/new?template=implementation-bug.md)

Research submissions and ordinary implementation reports are public GitHub issues. A GitHub account is required to submit, but repository membership is not. For submission criteria and contribution terms, see [CHALLENGE.md](CHALLENGE.md) and [CONTRIBUTING.md](CONTRIBUTING.md). Do not include private data, credentials or secrets in public issues.

Krakken-2048 is an **experimental 2048-bit cryptographic permutation and sponge-based hash construction** by Jean-François Lachance-Caumartin, published for independent adversarial scrutiny.

| Research campaigns | Consolidated mathematical entries | Evidence releases | Development history |
| :---: | :---: | :---: | :---: |
| **30** | **244** | **15** | **~10 years (author-reported)** |

The 244 indexed entries comprise 198 historical grouped results (Research 01–20) and 46 supplementary records (Research 21–30). See the [counting convention and index](KRAKKEN_MATHEMATICAL_RESULTS.md#research-2130--supplement); this is not a count of independent novel security theorems.

**Status:** experimental research target; not independently certified, not standardized, and not recommended for production security.

## 🎬 Inside a Round

[**Download Inside a Round**](https://github.com/effjy/krakken-cryptanalysis-challenge/raw/refs/heads/main/Krakken-Layers.mp4) · MP4 · 1 min 52 sec · 8.3 MiB · English narration and captions

Follow the same 2,048 bits through all nine layers of Krakken’s second round. Each square represents one 64-bit word. Watch Rho rotate bits within a square, Pi move whole squares, and Butterfly connect pairs of words across five stages.

The animation uses state values from the C implementation. Chapter markers let you jump directly to any layer.

## Research paper

### [Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (Third Revised Edition)](https://doi.org/10.6084/m9.figshare.35499127)

*An eight-round SPN–ARX permutation with XOR-rotation butterfly diffusion*

**Author:** Jean-François Lachance-Caumartin · [ORCID 0009-0005-6377-1675](https://orcid.org/0009-0005-6377-1675)  
**Published:** 27 December 2026 · Figshare · Research 01–30  
**DOI:** [10.6084/m9.figshare.35499127](https://doi.org/10.6084/m9.figshare.35499127)

[**Read or download the Third Revised Edition on Figshare**](https://doi.org/10.6084/m9.figshare.35499127) · [PDF on GitHub](paper/Krakken_Revision_III.pdf) · [LaTeX source on GitHub](paper/Krakken_Revision_III.tex) · [Manuscript history and provenance](paper/README.md)

**Research overview.** The manuscript presents Krakken-2048, an experimental 2048-bit cryptographic permutation and sponge-based hash construction combining a substitution–permutation network (SPN), XOR-rotation butterfly diffusion and modular-addition nonlinearities (ARX). It specifies the eight-round design, 1280-bit sponge rate, 768-bit capacity and default 256-bit digest, and consolidates thirty research ledgers covering algebraic degree, differential and linear cryptanalysis, structural properties, reduced-round distinguishers and reproducible mathematical certificates.

Among its principal results are the exact individual-round vectorial algebraic degree of 1443 and an eight-round minimum nonzero output-parity degree of at least 21 on unrestricted inputs. The paper distinguishes exact results, finite certificates and statistical observations from conditional ideal-permutation benchmarks; concrete computational resistance and general indistinguishability remain open.

The third edition adds bidirectional restricted capacity-contraction certificates for all eight round prefixes under independent uniform full-rate absorption, further algebraic-degree certificate checks, and a quantum sponge comparison under the ideal-permutation model. The global mixing gap, exact cumulative degree and concrete computational security remain open. This edition supersedes the [Second Revised Edition](https://doi.org/10.6084/m9.figshare.35349820) (16 December 2026, Research 01–20) and retains the earlier corrections. [Historical manuscripts](paper/archive/README.md) are retained for scientific provenance only; cite the current Figshare edition for current claims.

## Permanent research archive — Zenodo

### [Krakken-2048: Complete Cryptanalytic Research and Reproduction Archive (Research 01–30)](https://doi.org/10.5281/zenodo.25696620)

**Version 2.0 · Research 01–30 · DOI:** [10.5281/zenodo.25696620](https://doi.org/10.5281/zenodo.25696620)

The permanent archive contains all 30 research ledgers, 244 indexed mathematical results, 15 reproducibility packages, the third revised manuscript, a source snapshot, documentation and SHA-256 integrity manifests.

[**Access the complete research and reproduction archive on Zenodo**](https://doi.org/10.5281/zenodo.25696620)

Cite the Figshare DOI for the academic manuscript and the Zenodo DOI for this archived research corpus. GitHub remains the living project repository.

## Start here

| Resource | What you will find |
| --- | --- |
| [**Open cryptanalysis challenge**](CHALLENGE.md) | Attack targets, scope, submissions and disclosure |
| [**Mathematical results at a glance**](KRAKKEN_MATHEMATICAL_RESULTS.md#key-results-at-a-glance) | Principal exact, finite and conditional results |
| [Complete mathematical compendium](KRAKKEN_MATHEMATICAL_RESULTS.md) | 244 indexed mathematical entries (198 historical + 46 supplementary); 21 historical corrections |
| [Known results](docs/KNOWN_RESULTS.md) · [Open problems](docs/OPEN_PROBLEMS.md) | Current boundaries of the research and unresolved questions |
| [Reference construction](docs/REFERENCE.md) · [Test vectors](docs/TEST_VECTORS.md) | Specification, pinned sources and known-answer tests |
| [Research archive](research/README.md) | All thirty original research ledgers |
| [Evidence and reproduction](docs/REPRODUCIBILITY.md) | Archive checksums, extraction and replay instructions |
| [File-hashing utility](tools/khash/README.md) | Standalone streaming `khash` |
| [Contributing](CONTRIBUTING.md) | How to report counterexamples, attacks and independent replays |

<a id="the-target"></a>

## Construction at a glance

| Parameter | Original research configuration |
| --- | --- |
| State | 2048 bits (32 × 64-bit words) |
| Full permutation | 8 indexed rounds, 9 layers per round |
| Sponge rate | 1280 bits (160 bytes) |
| Sponge capacity | 768 bits (96 bytes) |
| Default challenge digest | 256 bits |
| Byte S-box | 8-bit Abyssal |
| Round constants | Public, SHAKE128-derived |
| Scalar reference | [krakken.c](krakken.c), [krakken.h](krakken.h) |
| Optimized sources | [AVX2](krakken_multi.c), [Latitude v3: AVX2 + optional AES-NI](krakken_faster_lattitude_3.c) |

**Round order:** Theta → Tentacle MDS → Rho → Pi → serial Chi → XRBD Butterfly → Pressure ARX → round-constant XOR → InkCloud.

The [reference construction](docs/REFERENCE.md) and [implementation notes](docs/IMPLEMENTATION_NOTES.md) define the exact little-endian challenge target. The pinned source is authoritative; optimized implementations are not a proof of universal equivalence.

<a id="complete-mathematical-results"></a>
<a id="published-lower-bounds-activity-not-security-bits"></a>

## Principal mathematical results

| Property | Result | Scope / details |
| --- | --- | --- |
| Permutation | Bijective; even | [Construction](KRAKKEN_MATHEMATICAL_RESULTS.md#01-scalar-construction) |
| S-box nonlinearity | 112 | Every nonzero component; [S-box](KRAKKEN_MATHEMATICAL_RESULTS.md#02-substitution-and-serial-cells) |
| S-box differential / boomerang uniformity | 4 / 6 | [S-box](KRAKKEN_MATHEMATICAL_RESULTS.md#02-substitution-and-serial-cells) |
| MDS branch number | 9 | Byte level; [diffusion](KRAKKEN_MATHEMATICAL_RESULTS.md#03-diffusion-and-invariant-spaces) |
| Individual indexed round vectorial degree | **1443 exactly** | Unrestricted; [degree](KRAKKEN_MATHEMATICAL_RESULTS.md#06-algebraic-degree) |
| Eight-round minimum nonzero output-parity degree | ≥21 unrestricted; ≥20 H159 | [Degree](KRAKKEN_MATHEMATICAL_RESULTS.md#06-algebraic-degree) |
| Eight-round inverse minimum nonzero output-parity degree | ≥16 | Unrestricted; [degree](KRAKKEN_MATHEMATICAL_RESULTS.md#06-algebraic-degree) |
| Eight-round active byte substitutions | ≥16 unrestricted; ≥20 H159; ≥22 H159 if A1=5 | [Activity](KRAKKEN_MATHEMATICAL_RESULTS.md#04-pressure-and-activity) |
| Binary linear symmetry | Only identity commutes with the full permutation | [Diffusion](KRAKKEN_MATHEMATICAL_RESULTS.md#03-diffusion-and-invariant-spaces) |
| Whole binary coset partition transfer | Excluded through codimension 21 | [Graph equations](KRAKKEN_MATHEMATICAL_RESULTS.md#07-graph-equations-and-integrals) |
| First-Chi prescribed difference ceiling | ≤2^-315 | Fixed single-byte H159 directions; [differential](KRAKKEN_MATHEMATICAL_RESULTS.md#08-differential-laws-and-endpoint-bounds) |
| Multiblock full-state support | ≥2^1296 | At least two fresh independent uniform full blocks from zero; [sponge dynamics](KRAKKEN_MATHEMATICAL_RESULTS.md#13-sponge-dynamics-and-entropy) |

H159 is the valid padded 159-byte message domain. Activity floors are not attained minima or security bits. Selected/local bounds are not full differential or linear hull bounds.

[**Read all 244 indexed mathematical entries, with scope and evidence classifications →**](KRAKKEN_MATHEMATICAL_RESULTS.md)

## Mathematical and cryptanalytic assessment

**Under the ideal-permutation model, established sponge security results provide conditional, generic benchmarks for Krakken-2048's sponge parameters. Its construction-specific properties have been investigated through extensive cryptanalytic research, exact mathematical certificates, methodologically independent research campaigns, including blind and AI-assisted investigations, and comparative experiments supporting consistency with ideal-permutation behavior within the evaluated domains.**

| Classical ideal-model comparison | Generic scale |
| --- | ---: |
| 256-bit digest collision | 2^128 |
| Independent-target 256-bit preimage | 2^256 |
| Capacity birthday scale (768-bit capacity) | 2^384 |

These are conditional ideal-model benchmarks, **not proven work factors for fixed Krakken**. No practical full-eight-round compromise is documented in Research 01–20; the later Research 21–30 records do not establish a concrete security guarantee. Exact local and reduced-round distinguishers do exist, including a two-complete-round rotational/DDT-support test. Matched comparisons support consistency with ideal behavior only in the evaluated domains. Independent investigations are separate research campaigns, including AI-assisted work, not independent external peer review.

Open questions include complete differential and signed linear hulls, quantitative capacity mixing, general adaptive-input security, and concrete collision/preimage resistance. See the [eight-round interpretation](KRAKKEN_MATHEMATICAL_RESULTS.md#eight-round-interpretation) and [open problems](docs/OPEN_PROBLEMS.md).

## Challenge the design

We welcome full-round attacks, reduced-round advances, counterexamples to published lemmas, independent certificate replays, implementation flaws and negative results with precise quantification.

- [Read the challenge and submission criteria](CHALLENGE.md).
- [Explore open problems](docs/OPEN_PROBLEMS.md) and [concrete H159 family witnesses](evidence/family_witnesses.json).
- [Submit a cryptanalysis result](https://github.com/effjy/krakken-cryptanalysis-challenge/issues/new?template=cryptanalysis-result.md) or open a pull request. Specify the source pin, attack domain, round count, complexity, conditioning costs and reproduction commands.

> Ten years of work is a reason to publish the evidence and invite adversarial scrutiny—not a substitute for it.

<a id="download-the-research-evidence-ledgers-0116"></a>

## Research evidence downloads

The fifteen versioned companion archives preserve the operator's research evidence. The complete Research 01–17 collections remain in release archives to keep clones lightweight. A [selected Research 17 evidence collection](research/reproduce2/) is directly browsable, with large datasets retained in the original release. Research 18–20 artifacts can also be browsed directly in [reproduce3/](research/reproduce3/), [reproduce4/](research/reproduce4/) and [reproduce5/](research/reproduce5/). See the [research evidence access index](research/README.md#evidence-access-at-a-glance) if a historical ledger link points outside the Git checkout.

Research 21–30 companion archives (`reproduce6/` through `reproduce15/`) are published in ten separate releases, v6.0–v15.0. These archives are distributed through releases rather than Git-tracked directories. See the [evidence access index](research/README.md#evidence-access-at-a-glance) for verified release metadata.

| Release | Coverage | Compressed archive | SHA-256 manifest |
| --- | --- | --- | --- |
| [v1.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) | Research 01–16 | [1.60 GiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst.sha256) |
| [v2.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0) | Research 17 | [664 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256) |
| [v3.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0) | Research 18 | [48.4 KiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256) |
| [v4.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0) | Research 19 | [447 KiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst.sha256) |
| [v5.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0) | Research 20 | [3.30 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst.sha256) |
| [v6.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v6.0) | Research 21 | [2.95 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v6.0/Krakken_reproduce6.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v6.0/Krakken_reproduce6.tar.zst.sha256) |
| [v7.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v7.0) | Research 22 | [3.49 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v7.0/Krakken_reproduce7.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v7.0/Krakken_reproduce7.tar.zst.sha256) |
| [v8.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v8.0) | Research 23 | [8.01 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v8.0/Krakken_reproduce8.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v8.0/Krakken_reproduce8.tar.zst.sha256) |
| [v9.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v9.0) | Research 24 | [9.27 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v9.0/Krakken_reproduce9.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v9.0/Krakken_reproduce9.tar.zst.sha256) |
| [v10.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v10.0) | Research 25 | [9.28 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v10.0/Krakken_reproduce10.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v10.0/Krakken_reproduce10.tar.zst.sha256) |
| [v11.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v11.0) | Research 26 | [10.67 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v11.0/Krakken_reproduce11.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v11.0/Krakken_reproduce11.tar.zst.sha256) |
| [v12.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v12.0) | Research 27 | [12.47 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v12.0/Krakken_reproduce12.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v12.0/Krakken_reproduce12.tar.zst.sha256) |
| [v13.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v13.0) | Research 28 | [13.76 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v13.0/Krakken_reproduce13.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v13.0/Krakken_reproduce13.tar.zst.sha256) |
| [v14.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v14.0) | Research 29 | [15.06 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v14.0/Krakken_reproduce14.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v14.0/Krakken_reproduce14.tar.zst.sha256) |
| [v15.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v15.0) | Research 30 | [17.56 MiB](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v15.0/Krakken_reproduce15.tar.zst) | [Checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v15.0/Krakken_reproduce15.tar.zst.sha256) |

[**Verification and extraction instructions**](docs/REPRODUCIBILITY.md) · [Evidence index](evidence/README.md)

Verify the checksums, inspect the inventory, and extract into the appropriate documented directory. Reproduce archived code in an isolated environment after inspection. Evidence availability does not imply independent validation of every artifact; later comparison appendices in the Git-tracked ledgers are not necessarily included in the original releases.

## Research highlights

| Study | Principal contribution |
| --- | --- |
| [Research 01–16](research/README.md) | Structural, differential, linear, algebraic, statistical and finite certificates, including exact individual-round degree 1443 |
| <a id="ideal-permutation-comparative-study-research-17"></a>[Research 17](research/KRAKKEN_RESEARCH_17.md) | Matched ideal-reference comparisons; no significant fixed-production R8 deviation identified within the investigated observations |
| <a id="source-based-adversarial-analysis-research-18"></a>[Research 18](research/KRAKKEN_RESEARCH_18.md) | Source-based structural analysis and sponge-framing results |
| <a id="independent-research-and-historical-comparison-research-19"></a>[Research 19](research/KRAKKEN_RESEARCH_19.md) | 12-iteration separate scalar campaign; 60 findings and a provisional historical comparison |
| <a id="global-mathematical-assurance-study-research-20"></a>[Research 20](research/KRAKKEN_RESEARCH_20.md) | 12-iteration global mathematical assurance study; 53 findings and subsequent comparison, including stronger inverse degree and selected differential/Fourier bounds |
| [Research 21](research/KRAKKEN_RESEARCH_21.md) | Algebraic degree and cumulative degree saturation; historical certificate replay and general composition bounds |
| [Research 22](research/KRAKKEN_RESEARCH_22.md) | Spectral gaps and quantitative mixing (note 000115); exact absorption compression and restricted contraction certificates |
| [Research 23](research/KRAKKEN_RESEARCH_23.md) | Quantum sponge indifferentiability (note 000094); ideal-model scope and three probability corollaries |
| [Research 24](research/KRAKKEN_RESEARCH_24.md) | AES-like t-wise independence (notes 000113/000114); ensemble hypotheses and three finite-law results |
| [Research 25](research/KRAKKEN_RESEARCH_25.md) | Statistical independence and round complexity (note 000114); three conditional and product-law probability results |
| [Research 26](research/KRAKKEN_RESEARCH_26.md) | Algebraic degree falls and regularity (note 000093); three graded algebra and restriction-filtration results |
| [Research 27](research/KRAKKEN_RESEARCH_27.md) | Quantum collision-finding memory bounds (note 000095); three finite-dimensional state-rank results |
| [Research 28](research/KRAKKEN_RESEARCH_28.md) | Indifferentiability of public permutation combinations (note 000098); three group-action probability results |
| [Research 29](research/KRAKKEN_RESEARCH_29.md) | Tweakable SPN constructions and disk encryption (note 000107); three bipartite marginal-map results |
| [Research 30](research/KRAKKEN_RESEARCH_30.md) | Cryptographic composition and quantum security (note 000117; companion 000140); three finite-probability results |

<a id="statistical-test-reproduction"></a>

[Research 06](research/KRAKKEN_RESEARCH_06.md) and [Research 08](research/KRAKKEN_RESEARCH_08.md) report 188/188 aggregate NIST STS rows passed in each of two datasets. Research 15 reports uniform-H159 collision mass <2^-36 and peak probability <2^-18.5 under its four-wise independent sampling model; [Research 20, G08-05](research/KRAKKEN_RESEARCH_20.md) refines the joint all-pass coverage from >99.188% to >99.3829% under the stated model, conditional on the reported pass. These are scoped statistical statements, not certification or concrete security estimates. The [current research map](docs/KNOWN_RESULTS.md) preserves detailed findings and historical qualifications.

## Run the supplied tests

```sh
git clone https://github.com/effjy/krakken-cryptanalysis-challenge.git
cd krakken-cryptanalysis-challenge
make test
make avx2-test  # requires AVX2 support
```

The [Makefile](Makefile) and [test vectors](docs/TEST_VECTORS.md) provide reference checks. The CI workflow tests scalar known answers, original AVX2 comparisons and standalone `khash`. These are implementation tests, not security proofs.

<details>
<summary>Source fingerprints and Latitude v3 build</summary>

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

</details>

## Hash a file with `khash`

```sh
make -C tools/khash
./tools/khash/khash /path/to/file
make -C tools/khash check
```

The utility streams files using the original 160-byte-rate sponge and prints its 256-bit digest. See [standalone build and compatibility tests](tools/khash/README.md).

## Related project — Krakken-Disk

For readers interested in how the author has used Krakken in an encrypted-volume application, see **[Krakken-Disk v22.0.1](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/krakken-disk-v22.0.1)**.

[Download the distribution archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/krakken-disk-v22.0.1/krakken-disk.v22.0.1.tar.gz) · [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/krakken-disk-v22.0.1/krakken-disk.v22.0.1.tar.gz.sha256)

This separate software project illustrates an application of Krakken; its publication does not establish the security of the encrypted-volume implementation.

## Project history

The [development history](docs/DEVELOPMENT_HISTORY.md) documents the author's account from Tsuki (2016) to the June 2026 redesign and distinguishes surviving records from recollections. The [previous detailed README](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/10083a866407141e3f3fdeb16be6fec672f82ce6/README.md) remains preserved in Git history.

## Design Origins and Acknowledgments

Krakken's architecture incorporates mathematical ingredients from established constructions. SHAKE128 (Keccak, FIPS 202) generates public round constants; the GF(2^8) polynomial and Tentacle MDS coefficients draw from Whirlpool. Credit belongs to the original designers as detailed in [design origins and acknowledgments](docs/DESIGN_ORIGINS.md). Neither reuse nor acknowledgment implies endorsement or transfers the security assurance of those constructions.

## Citation and licensing

Lachance-Caumartin, Jean-François (2026). *Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (Third Revised Edition).* Figshare. [doi:10.6084/m9.figshare.35499127](https://doi.org/10.6084/m9.figshare.35499127).

Use [CITATION.cff](CITATION.cff) or GitHub's **Cite this repository** control. Cite exact ledger IDs and source commits when reporting a cryptanalytic result.

### Licensing

Copyright © 2026 Jean-François Lachance-Caumartin.

Krakken-2048 uses a mixed licensing model to encourage open scientific investigation, reproducibility and independent cryptanalysis:

- **Software and source code:** [MIT License](LICENSES/MIT.txt).
- **Scientific manuscripts, research ledgers, mathematical documentation and original non-software research materials:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSES/CC-BY-4.0.txt).
- **Krakken-Disk:** MIT License, as provided with its distribution.

These grants cover material the copyright holder has authority to license. Third-party materials and artifacts carrying separate licensing terms remain subject to their respective terms.

See [LICENSE.md](LICENSE.md) for the licensing scope, exceptions and attribution guidance. The [LICENSES/](LICENSES/) directory contains the complete license texts.

When using or extending this research, please cite the preferred scientific manuscript, relevant ledger identifiers and applicable source revisions. Licensing does not imply security certification, endorsement or suitability for production use.
