# Historical Krakken-2048 manuscripts

> [!WARNING]
> **SUPERSEDED — HISTORICAL MATERIAL ONLY.** These manuscripts preserve the evolution of the design and its research record. Do not rely on their withdrawn or obsolete security claims. The original PDFs are intentionally unchanged; this notice applies even when an archived PDF contains no warning of its own.

## Current authoritative research manuscript

**[Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (Third Revised Edition)](https://doi.org/10.6084/m9.figshare.35499127)** — December 27, 2026, Research 01–30.

The [Second Revised Edition](https://doi.org/10.6084/m9.figshare.35349820) (December 16, 2026, Research 01–20) is superseded and retained for provenance.

[Current PDF on Figshare](https://doi.org/10.6084/m9.figshare.35499127) · [Current PDF on GitHub](../Krakken_Revision_III.pdf) · [Revision III LaTeX source](../Krakken_Revision_III.tex) · [Historical Revision II PDF](../Krakken-2048_revision_2_figshare.pdf) · [Historical Revision II LaTeX source](../Krakken-2048_revision_2.tex) · [Manuscript history and provenance](../README.md) · [Current research index](../../research/README.md)

The current design has eight rounds and nine layers, including XRBD. This manuscript supersedes the earlier security analyses; it does not constitute independent certification or a proof of concrete security.

## Chronological archive

| Date on manuscript | PDF | Pages | Historical context |
| --- | --- | ---: | --- |
| May 26, 2026 | [Krakken-2048 Abyssal: An SPN-ARX Hybrid Permutation and the Case for Algebraic Structure Disruption](Krakken-2048_Abyssal_2026-05-26.pdf) | 41 | Original ten-round, eight-layer pre-XRBD design, including Beta/Iota |
| May 31, 2026 | [XRBD: A Bijective Butterfly Diffusion Layer with Optimal Dependency Expansion for Wide-State Cryptographic Permutations](Krakken-2048_XRBD_2026-05-31.pdf) | 27 | Introduction of XRBD; eight-round, nine-layer Butterfly architecture |
| June 5, 2026 | [Provable Differential and Linear Bounds for a Butterfly-Diffusion Permutation: The XRBD Layer and Krakken-2048](Krakken-2048_XRBD_Bounds_2026-06-05.pdf) | 9 | Original dated historical bounds manuscript; withdrawn security claims |
| November 29, 2026 | [Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (First Revised Edition)](../Krakken-2048_revised.pdf) | — | Research 01–18; superseded by the December 16 edition |
| November 30, 2026 | [Historical XRBD draft with superseded warning](paper.pdf) | — | Warning-marked archival copy previously preserved with its [LaTeX source](paper.tex) |

The June 5 original and November 30 warning-marked PDF are separate files. The latter is retained with its existing source and provenance; neither is a current research reference.

## Provenance and limitations

The author recovered the May 26, May 31 and June 5 PDFs from the historical backup on December 23, 2026. The May 26 file was preserved locally in the original Figshare manuscript directory. Its historical DOI is `10.6084/m9.figshare.32527359`; it is recorded as an identifier, not an active download link. The old Figshare publications were unpublished at the author's request. Byte identity with the former hosted deposits has not been independently established.

The original Abyssal manuscript describes a different construction from the present eight-round Butterfly design. In particular, symbolic degree upper bounds in the early papers must not be read as exact attained degrees. The historical XRBD active-S-box count of 229, associated `2^-1374` characteristic bound, per-round progression and quantitative ablation claims are superseded. Consult the current manuscript and [mathematical results](../../KRAKKEN_MATHEMATICAL_RESULTS.md) for corrected results and their scope.

## Integrity verification

The three recovered PDFs and current compatibility PDF were committed in [the manuscript preservation commit](https://github.com/effjy/krakken-cryptanalysis-challenge/commit/dfc359c9981372d650e0f65d4b7e5e4ac0236d64). The GitHub file contents were independently rehashed on December 23, 2026 and matched the author's local SHA-256 fingerprints.

All manuscript fingerprints are registered in [SHA256SUMS](../SHA256SUMS). From the repository root:

```sh
cd paper
sha256sum -c SHA256SUMS
```

A checksum establishes byte identity, not scientific validity. For current citations, use the December 27 Figshare DOI; cite an earlier edition only when discussing its historical contents.
