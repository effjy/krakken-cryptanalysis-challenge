# Krakken-2048 research manuscript

## Current manuscript — third revised edition, 27 December 2026

**Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence**  
*An eight-round SPN–ARX permutation with XOR-rotation butterfly diffusion*  
Jean-François Lachance-Caumartin — [ORCID 0009-0005-6377-1675](https://orcid.org/0009-0005-6377-1675)

- **[Third revised edition — PDF and publication on Figshare](https://doi.org/10.6084/m9.figshare.35499127)** (Research 01–30; DOI: 10.6084/m9.figshare.35499127)
- **[Third revised edition — PDF on GitHub](Krakken_Revision_III.pdf)** (byte-identical to the author-supplied manuscript, verified by matching Git blob SHA-1 and file size)
- **[Third revised edition — LaTeX source](Krakken_Revision_III.tex)** (byte-identical to the author-supplied source)
- [Complete mathematical results — 244 indexed entries](../KRAKKEN_MATHEMATICAL_RESULTS.md)
- [Research ledgers and evidence](../research/README.md)
- [Associated permanent research archive — Zenodo v2.0](https://doi.org/10.5281/zenodo.25696620) (Research 01–30; DOI: 10.5281/zenodo.25696620)
- [Published file checksums](SHA256SUMS)

The third edition adds new restricted capacity-contraction certificates in both directions for all eight round prefixes under independent uniform full-rate absorption, renewed degree-certificate evidence, and an ideal-model quantum sponge comparison. The corpus comprises 30 ledgers and 15 public reproducibility packages. The construction remains unchanged; the global mixing gap, cumulative degree saturation and concrete computational security remain open.

**Citation:** Lachance-Caumartin, Jean-François (2026). *Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (Third Revised Edition).* Figshare. [10.6084/m9.figshare.35499127](https://doi.org/10.6084/m9.figshare.35499127).

**Build:** Keep `Krakken-2048_revision_2_figshare.pdf` in this directory; the Revision III source incorporates its historical pages 3–15. Run `pdflatex Krakken_Revision_III.tex` twice with a suitable TeX Live installation. The Revision III PDF is available through Figshare and [GitHub](Krakken_Revision_III.pdf). The GitHub PDF and LaTeX source match the author-supplied files by Git blob identifiers and sizes. The author-supplied PDF SHA-256 is `e9be787d26b8ba4db3a2abbae322acb08b08715d51a1005bfe0d8a7a3ba3b893`. The source SHA-256 is `25851f9aa2a70d5ccf84d6621d40004581c309930d5cfc9d7b2636f02e505535`. The hosted Figshare files have not been independently downloaded and rehashed.

## Second revised edition — 16 December 2026 (superseded)

> Superseded by the third revised edition of 27 December 2026. The original files and DOI remain available for scientific provenance and compilation of Revision III.

**Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence**  
*An eight-round SPN–ARX permutation with XOR-rotation butterfly diffusion*  
Jean-François Lachance-Caumartin — [ORCID 0009-0005-6377-1675](https://orcid.org/0009-0005-6377-1675)

- **[Second revised edition — PDF on Figshare](https://doi.org/10.6084/m9.figshare.35349820)** (Research 01–20; DOI: 10.6084/m9.figshare.35349820)
- **[Second revised edition — PDF on GitHub](Krakken-2048_revision_2_figshare.pdf)** (byte-verified archival copy of the author's supplied deposit file)
- **[Second revised edition — LaTeX source](Krakken-2048_revision_2.tex)** (Research 01–20)
- [Complete mathematical results — 244 indexed entries across the current corpus](../KRAKKEN_MATHEMATICAL_RESULTS.md)
- [Research ledgers and evidence](../research/README.md)
- [Published file checksums](SHA256SUMS)

The corrected second edition incorporates Research 19–20, the exact degree-1443 proof and comparison, strengthened certificates, the general H159 first-Chi ceiling `2^-30`, and direct links to all twenty ledgers. It preserves the original construction and distinguishes conditional ideal-model benchmarks from unproved concrete security. The author's corrected LaTeX source is preserved byte-for-byte. The author reports publication of the 22-page PDF 1.4 compatibility copy on Figshare. This copy changes PDF structure, not the manuscript's scientific content. The DOI remains the primary publication reference; the author's supplied compatibility PDF is now also preserved in this repository. The first revised edition's PDF below is not the second edition.

**Citation:** Lachance-Caumartin, Jean-François (2026). *Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence (Second Revised Edition).* Figshare. [10.6084/m9.figshare.35349820](https://doi.org/10.6084/m9.figshare.35349820).

The [compatibility PDF supplied for the Figshare deposit](Krakken-2048_revision_2_figshare.pdf) has size 588,311 bytes and SHA-256 `f00751c71bc6e5ae4d6e761c9638b12f65d793d646dd038efe3eca301a4197a7`. The GitHub copy was independently rehashed on December 23, 2026 and matches the author's local fingerprint. The PDF served by Figshare has not been independently downloaded and rehashed here.

To compile the second edition with a suitable TeX Live installation, run `latexmk -pdf -interaction=nonstopmode -halt-on-error Krakken-2048_revision_2.tex` from this directory. A locally compiled PDF can differ in metadata from the author's supplied PDF.

<a id="current-research-corpus--research-0120"></a>

## Current research corpus — Research 01–30

All thirty ledgers support the current third revised edition. The first twenty support the historical second revised edition; Research 21–30 extend that manuscript. These links lead to the current repository versions, **not a newly certified manuscript-input checksum manifest**. For subject descriptions and reading order, see the [research index](../research/README.md) and [mathematical compendium](../KRAKKEN_MATHEMATICAL_RESULTS.md).

| Research 01–10 | Research 11–20 | Research 21–30 |
| --- | --- | --- |
| [KRAKKEN_RESEARCH_01.md](../research/KRAKKEN_RESEARCH_01.md) | [KRAKKEN_RESEARCH_11.md](../research/KRAKKEN_RESEARCH_11.md) | [KRAKKEN_RESEARCH_21.md](../research/KRAKKEN_RESEARCH_21.md) |
| [KRAKKEN_RESEARCH_02.md](../research/KRAKKEN_RESEARCH_02.md) | [KRAKKEN_RESEARCH_12.md](../research/KRAKKEN_RESEARCH_12.md) | [KRAKKEN_RESEARCH_22.md](../research/KRAKKEN_RESEARCH_22.md) |
| [KRAKKEN_RESEARCH_03.md](../research/KRAKKEN_RESEARCH_03.md) | [KRAKKEN_RESEARCH_13.md](../research/KRAKKEN_RESEARCH_13.md) | [KRAKKEN_RESEARCH_23.md](../research/KRAKKEN_RESEARCH_23.md) |
| [KRAKKEN_RESEARCH_04.md](../research/KRAKKEN_RESEARCH_04.md) | [KRAKKEN_RESEARCH_14.md](../research/KRAKKEN_RESEARCH_14.md) | [KRAKKEN_RESEARCH_24.md](../research/KRAKKEN_RESEARCH_24.md) |
| [KRAKKEN_RESEARCH_05.md](../research/KRAKKEN_RESEARCH_05.md) | [KRAKKEN_RESEARCH_15.md](../research/KRAKKEN_RESEARCH_15.md) | [KRAKKEN_RESEARCH_25.md](../research/KRAKKEN_RESEARCH_25.md) |
| [KRAKKEN_RESEARCH_06.md](../research/KRAKKEN_RESEARCH_06.md) | [KRAKKEN_RESEARCH_16.md](../research/KRAKKEN_RESEARCH_16.md) | [KRAKKEN_RESEARCH_26.md](../research/KRAKKEN_RESEARCH_26.md) |
| [KRAKKEN_RESEARCH_07.md](../research/KRAKKEN_RESEARCH_07.md) | [KRAKKEN_RESEARCH_17.md](../research/KRAKKEN_RESEARCH_17.md) | [KRAKKEN_RESEARCH_27.md](../research/KRAKKEN_RESEARCH_27.md) |
| [KRAKKEN_RESEARCH_08.md](../research/KRAKKEN_RESEARCH_08.md) | [KRAKKEN_RESEARCH_18.md](../research/KRAKKEN_RESEARCH_18.md) | [KRAKKEN_RESEARCH_28.md](../research/KRAKKEN_RESEARCH_28.md) |
| [KRAKKEN_RESEARCH_09.md](../research/KRAKKEN_RESEARCH_09.md) | [KRAKKEN_RESEARCH_19.md](../research/KRAKKEN_RESEARCH_19.md) | [KRAKKEN_RESEARCH_29.md](../research/KRAKKEN_RESEARCH_29.md) |
| [KRAKKEN_RESEARCH_10.md](../research/KRAKKEN_RESEARCH_10.md) | [KRAKKEN_RESEARCH_20.md](../research/KRAKKEN_RESEARCH_20.md) | [KRAKKEN_RESEARCH_30.md](../research/KRAKKEN_RESEARCH_30.md) |

[Browse supporting evidence and download complete archives](../research/README.md#evidence-access-at-a-glance). The historical provenance table below is intentionally limited to Research 01–18, the inputs to the November 29 first revised edition.

## First revised edition — 29 November 2026 (Research 01–18)

> [!NOTE]
> Superseded by the second revised edition of December 16, 2026. Retained with its original source files and historical input provenance for reproducibility.

**Krakken-2048: Design, Algebraic Structure and Cryptanalytic Evidence**  
*An eight-round SPN–ARX permutation with XOR-rotation butterfly diffusion*  
Jean-François Lachance-Caumartin — [ORCID 0009-0005-6377-1675](https://orcid.org/0009-0005-6377-1675)

- [Revised manuscript (LaTeX source)](Krakken-2048_revised.tex)
- [Original source SHA-256 manifest](Krakken-2048_source_manifest.sha256)
- [Primary research corpus and evidence index](../research/README.md)

The revised manuscript consolidates Research 01–18, including the observed five-to-six-round depth separation, exact algebraic and activity certificates, ideal-permutation comparisons and open security questions. It is an experimental research manuscript, not independent peer review or a proof of concrete security. The eight-round research configuration is retained. The author's supplied LaTeX source is preserved byte-for-byte.

- [Revised manuscript (PDF)](Krakken-2048_revised.pdf)
- [Historical draft (PDF; superseded)](archive/paper.pdf)
- [File SHA-256 checksums](SHA256SUMS)

## Historical manuscripts — superseded

> [!WARNING]
> These editions are retained solely for historical and scientific provenance. They are not current specifications or evidence of the security claims made in them. For current results, use the third revised edition above.

| Manuscript date | Preserved manuscript | Historical significance |
| --- | --- | --- |
| May 26, 2026 | [Krakken-2048 Abyssal: An SPN-ARX Hybrid Permutation and the Case for Algebraic Structure Disruption](archive/Krakken-2048_Abyssal_2026-05-26.pdf) | Original ten-round, eight-layer design, before XRBD |
| May 31, 2026 | [XRBD: A Bijective Butterfly Diffusion Layer with Optimal Dependency Expansion for Wide-State Cryptographic Permutations](archive/Krakken-2048_XRBD_2026-05-31.pdf) | Introduction of XRBD and the eight-round, nine-layer Butterfly design |
| June 5, 2026 | [Provable Differential and Linear Bounds for a Butterfly-Diffusion Permutation: The XRBD Layer and Krakken-2048](archive/Krakken-2048_XRBD_Bounds_2026-06-05.pdf) | Original dated historical PDF; its security claims are superseded |
| November 30, 2026 | [Historical XRBD draft with superseded warning](archive/paper.pdf) | Previously preserved warning-marked copy; distinct from the June 5 PDF |

The three recovered PDFs are preserved unchanged. Their SHA-256 fingerprints were independently verified against the GitHub file contents on December 23, 2026. See the [historical archive index](archive/README.md) for provenance, limitations and verification instructions.

### Previously preserved historical draft

[Original historical paper (LaTeX source)](archive/paper.tex): *Provable Differential and Linear Bounds for a Butterfly-Diffusion Permutation: The XRBD Layer and Krakken-2048.*

**Do not rely on the historical draft's withdrawn security claims.** The earlier 229-active-S-box claim, its associated `2^-1374` characteristic bound, the per-round arithmetic progression and the quantitative XRBD ablation claim are superseded by the revised manuscript. The historical source is preserved unchanged for provenance only.

## Manuscript input provenance

**Historical first-edition input snapshot — Research 01–18 only.** For the current thirty-ledger corpus, use the [current research corpus](#current-research-corpus--research-0120) above. The pinned table and verification commands below are preserved for the first revised edition and must not be interpreted as the complete current research index.

The following pinned source manifest and verification history apply to the **first revised edition** (29 November 2026), not the second or third revised edition.

The supplied manifest uses the filenames of the author's local input files, including `(1)` suffixes. The repository uses normalized ledger filenames. The original manifest is preserved without editing.

All 19 source fingerprints were verified: seventeen ledgers match the repository snapshot below, Research 06 matches its exact historical revision, and the historical paper matches the original `paper.tex` hash. The current Research 06 contains subsequent NIST reproduction/publication provenance updates; it is not replaced with the older version.

| Input | Exact verified source |
| --- | --- |
| Research 01 | [KRAKKEN_RESEARCH_01.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_01.md) |
| Research 02 | [KRAKKEN_RESEARCH_02.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_02.md) |
| Research 03 | [KRAKKEN_RESEARCH_03.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_03.md) |
| Research 04 | [KRAKKEN_RESEARCH_04.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_04.md) |
| Research 05 | [KRAKKEN_RESEARCH_05.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_05.md) |
| Research 06 | [KRAKKEN_RESEARCH_06.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/4c1bdf3405313c3848d98f36961e9aa8415870ea/research/KRAKKEN_RESEARCH_06.md) |
| Research 07 | [KRAKKEN_RESEARCH_07.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_07.md) |
| Research 08 | [KRAKKEN_RESEARCH_08.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_08.md) |
| Research 09 | [KRAKKEN_RESEARCH_09.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_09.md) |
| Research 10 | [KRAKKEN_RESEARCH_10.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_10.md) |
| Research 11 | [KRAKKEN_RESEARCH_11.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_11.md) |
| Research 12 | [KRAKKEN_RESEARCH_12.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_12.md) |
| Research 13 | [KRAKKEN_RESEARCH_13.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_13.md) |
| Research 14 | [KRAKKEN_RESEARCH_14.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_14.md) |
| Research 15 | [KRAKKEN_RESEARCH_15.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_15.md) |
| Research 16 | [KRAKKEN_RESEARCH_16.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_16.md) |
| Research 17 | [KRAKKEN_RESEARCH_17.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_17.md) |
| Research 18 | [KRAKKEN_RESEARCH_18.md](https://github.com/effjy/krakken-cryptanalysis-challenge/blob/b9b8f993f80123813a72784b04dda02bf44f0d80/research/KRAKKEN_RESEARCH_18.md) |
| Earlier draft | [archive/paper.tex](archive/paper.tex) |

The current [Research 06](../research/KRAKKEN_RESEARCH_06.md) remains the authoritative updated ledger for NIST replay provenance. Its SHA-256 differs from the manuscript input snapshot; the historical link above resolves that difference.

To independently reconstruct the input set and verify it, run the following from the repository root in Bash:

```bash
(
  set -euo pipefail
  dir=$(mktemp -d)
  trap 'rm -rf -- "$dir"' EXIT
  for n in {01..18}; do
    ref=b9b8f993f80123813a72784b04dda02bf44f0d80
    if [[ "$n" == 06 ]]; then
      ref=4c1bdf3405313c3848d98f36961e9aa8415870ea
    fi
    git show "$ref:research/KRAKKEN_RESEARCH_${n}.md" > "$dir/KRAKKEN_RESEARCH_${n}(1).md"
  done
  cp paper/archive/paper.tex "$dir/paper.tex"
  cp paper/Krakken-2048_source_manifest.sha256 "$dir/"
  (cd "$dir" && sha256sum -c Krakken-2048_source_manifest.sha256)
)
```

Use a full clone or fetch the referenced history first if using a shallow checkout.

## Reproduction packages

The original versioned evidence releases remain separate from the manuscript files. Research 17–20 also have directly browsable evidence directories.

| Research | Browse on GitHub | Original complete release |
| --- | --- | --- |
| 01–16 | Archive download required for the preserved reproduction tree | [Evidence v1.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) |
| 17 | [Selected evidence — all twelve iterations](../research/reproduce2/) | [Evidence v2.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0) |
| 18 | [reproduce3/](../research/reproduce3/) | [Evidence v3.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0) |
| 19 | [reproduce4/](../research/reproduce4/) | [Evidence v4.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0) |
| 20 | [reproduce5/](../research/reproduce5/) | [Evidence v5.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0) |
| 21 | `reproduce6/` (release archive) | [Evidence v6.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v6.0) |
| 22 | `reproduce7/` (release archive) | [Evidence v7.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v7.0) |
| 23 | `reproduce8/` (release archive) | [Evidence v8.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v8.0) |
| 24 | `reproduce9/` (release archive) | [Evidence v9.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v9.0) |
| 25 | `reproduce10/` (release archive) | [Evidence v10.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v10.0) |
| 26 | `reproduce11/` (release archive) | [Evidence v11.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v11.0) |
| 27 | `reproduce12/` (release archive) | [Evidence v12.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v12.0) |
| 28 | `reproduce13/` (release archive) | [Evidence v13.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v13.0) |
| 29 | `reproduce14/` (release archive) | [Evidence v14.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v14.0) |
| 30 | `reproduce15/` (release archive) | [Evidence v15.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v15.0) |

Research 17's browsing collection omits 67 large binary files; see the [omitted-dataset inventory](../research/reproduce2/OMITTED_DATASETS.tsv). Use the complete original archives for full reproduction and manifest verification. Some historical paths may require consulting the extracted archive inventory. Later comparative appendices may appear only in the published ledgers. Direct downloads and checksum links are available in the [evidence access index](../research/README.md#evidence-access-at-a-glance).

See [reproduction instructions](../docs/REPRODUCIBILITY.md) for source pins, archive hashes, extraction and verification. Source fingerprint verification establishes byte identity, not validity of every underlying cryptanalytic certificate.

## Research subsequent to the first revised edition (December 15–16, 2026)

Research 19 and 20 are incorporated into the second revised edition above. The notes below describe their chronology relative to the preserved first revised edition.

[Research 19](../research/KRAKKEN_RESEARCH_19.md) and its [Research Evidence v4.0 archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0) were published after the November 29 manuscript. The new ledger records the independent campaign and provisional historical comparison. It is not part of the manuscript's pinned Research 01–18 input snapshot; the manuscript and its provenance remain unchanged.

[Research 20](../research/KRAKKEN_RESEARCH_20.md) and its [Research Evidence v5.0 archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0) also postdate the November 29 manuscript. They record KGMAS (12 iterations, 53 findings) and the later SOL comparison in the published ledger; the archive predates that appendix. The manuscript's pinned Research 01–18 inputs, manuscript files and provenance remain unchanged.

## Build the first revised manuscript

From this directory, with a suitable TeX Live installation:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error Krakken-2048_revised.tex
```

The manuscript contains AI-assisted research and synthesis disclosures. Please cite the current third revised edition (December 27, 2026) and exact ledger IDs when discussing current results; cite earlier editions only when discussing their historical contents.

Research 21–30 companion releases v6.0–v15.0 are published; see the [current evidence index](../research/README.md#evidence-access-at-a-glance). Historical manuscript binaries, TeX sources, DOIs, and historical input fingerprints are retained unchanged.
