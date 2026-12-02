# Historical Development: Tsuki to Krakken-2048 (2016–2026)

This document records the designer's account of the project's development from its first 2016 incarnation, **Tsuki**, to the current **Krakken-2048** research construction. It preserves the distinction between remembered history, recovered material, and changes made during the 2026 redesign.

Because the original Tsuki source code was lost in a computer crash, this history is based on the designer's recollection and surviving documents. It is not a claim that the original implementation can be reconstructed exactly.

## 2016 — Tsuki

The project began in 2016 under the name **Tsuki** (月, Japanese for “moon”).

The original Tsuki design used an S-box based on a **Feistel network**. Its source code was later lost in a computer crash. Some documents survived, and the designer retained memories of the mathematical operations and much of the architecture.

## 2016 — Reconstruction and the first Krakken

After losing the Tsuki source, the designer reconstructed the project from memory and from scattered surviving documents. By the designer's estimate, approximately **75% of Tsuki** was recovered.

The recovered design became **Krakken**, replacing Tsuki as the active project. During this transition:

- the S-box was changed from the original Feistel-network design;
- the round count was set to **10**;
- one or two Tsuki layers could not be recovered.

Those missing layers remain part of the project's undocumented history. They should not be treated as known components of either the reconstructed Krakken design or the original Tsuki implementation.

## June 2026 — Krakken-2048 redesign

In June 2026, approximately ten years after the original project began, the designer made two major changes to the Krakken design:

- the round count was changed from **10 to 8**;
- the **butterfly diffusion layer** was added.

The current reference implementation identifies this layer as the butterfly diffusion function and applies it after Chi and before Pressure ARX. The current permutation is an eight-round construction.

## The current research project

The present Krakken-2048 project continues the 2016 line of work, but it should be understood as an evolved and reconstructed design—not as a byte-for-byte continuation of the lost Tsuki source.

The project now includes a documented reference implementation, a mathematical construction specification, research ledgers, reproducibility material, and an open cryptanalysis challenge. Its current status and security limitations are described in the repository README and research manuscript. Krakken-2048 remains an experimental construction and is not independently certified or recommended for production security.

## Historical provenance note

The chronology and recovery details in this document are **designer-reported historical information**. The current eight-round structure and placement of the butterfly layer can be checked against the published reference source. The lost Tsuki source is unavailable, so its exact implementation, complete layer sequence, and precise relationship to every component of the reconstructed Krakken cannot be independently established.

The approximate “75% recovered” figure is the designer's estimate, not a measured source-code comparison.
