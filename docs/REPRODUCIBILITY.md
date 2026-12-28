# Reproduce and challenge Krakken results

This document distinguishes the Git checkout, the published research evidence releases and historical artifacts whose inclusion or independent validation is not established. The [research evidence access index](../research/README.md#evidence-access-at-a-glance) provides direct downloads. The complete large `reproduce/` and `reproduce2/` collections remain in releases to avoid burdening every clone. A selected Research 17 collection and the Research 18–20 evidence directories are directly browsable in Git.

## Permanent archive on Zenodo

The [complete Research 01–30 archive, version 2.0](https://doi.org/10.5281/zenodo.25696620) (DOI: `10.5281/zenodo.25696620`) provides an alternative download location for all 30 ledgers and 15 reproducibility packages, with the source snapshot and SHA-256 manifests. Verify downloaded files against the archive's `SHA256SUMS.txt` and use the relevant package checksums before extraction. The individual GitHub release links below remain valid.

## Download the research evidence

The [Research 01–16 evidence archive v1.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v1.0) was published November 27, 2026. The release contains the operator's preserved `reproduce/` tree, separate from the Git checkout.

- [Download Krakken_reproduce_complete.tar.zst](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst) — 1,712,820,163 bytes (approximately 1.60 GiB).
- [Download Krakken_reproduce_complete.tar.zst.sha256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst.sha256) — 101 bytes.
- Uncompressed TAR size: 4,389,038,080 bytes.
- SHA-256 of the compressed archive: `721c4f1875b63d6d65616a3bd8379c8cbd475d0ea675bd5e14f1f7f31a01f6e1`. GitHub reports the same asset digest as the operator's locally verified archive.

On Linux, install `zstd` and ensure GNU tar and sha256sum are available. Download the assets into a working directory:

```sh
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst'
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v1.0/Krakken_reproduce_complete.tar.zst.sha256'
sha256sum -c Krakken_reproduce_complete.tar.zst.sha256
zstd -t Krakken_reproduce_complete.tar.zst
tar --zstd -tf Krakken_reproduce_complete.tar.zst > archive_inventory.txt
mkdir -p reproduce
tar --zstd -xf Krakken_reproduce_complete.tar.zst -C reproduce/
```

Use a fresh working directory and inspect the archive inventory before extraction or execution. Allow space for both compressed and extracted files. The archive contains the **contents** of the reproduction tree, not an outer `reproduce/` directory; extract into that directory in a standalone working area, or into `research/reproduce/` in a Git checkout to resolve ledger-relative paths where the archived layout matches. Other historical paths may require consulting the extracted inventory. Never execute unfamiliar archived binaries or scripts without inspection; use a suitable isolated environment for replays.

The operator verified the archived NIST package, including the dataset and both reports, before publication. The following commands repeat that integrity check (see Research 06 for the pinned individual digests):

```sh
(cd reproduce/nist_sts && sha256sum -c SHA256SUMS && \
  (cd replay_20261127 && sha256sum -c SHA256SUMS) && \
  cmp finalAnalysisReport.txt replay_20261127/finalAnalysisReport.txt)
```

The release and server-reported asset digest have been checked; the entire archive has not been independently downloaded, inventoried or scientifically replayed here. The archive is a fixed publication baseline, not a guarantee that every historical file referenced by every ledger is included. Record the release tag, archive digest, relevant source pins and exact commands when reporting a reproduction.

## Build the reference target

```sh
git clone https://github.com/effjy/krakken-cryptanalysis-challenge.git
cd krakken-cryptanalysis-challenge
make test
make avx2-test   # x86 with AVX2 support only
```

The scalar `krakken.c`, `krakken.h`, and optimized `krakken_multi.c` were **not changed** in the November relaunch. The Makefile and existing `tests/kat.c`, `tests/compare_avx2.c` are retained. For AVX2-disabled hosts, `make test` remains the portable smoke test.

Verify the version:

```sh
sha256sum krakken.c krakken.h krakken_multi.c
```

Compare against [README](../README.md). The default challenge hash output is **32 bytes**; `docs/REFERENCE.md` describes the interface; `docs/TEST_VECTORS.md` lists expected output.

## The thirty ledgers

[research/README.md](../research/README.md) links the 30 published research files. Research 07, 08, and 11 include dated updates; Research 12 documents the XRBD/Pressure/H159 probability research and internal replays; Research 13 documents five attack-research bundles, including H159 exchange squares, Yoyo experiments, a constructed-input two-round rotational/DDT test, and a rebound-surrogate audit; [Research 14](../research/KRAKKEN_RESEARCH_14.md) covers eight-round probability estimates, finite-witness equations, digest separation ranks, quartets, adaptive parity selection, and a November 22 full-digest collision-hunter checkpoint. [Research 15](../research/KRAKKEN_RESEARCH_15.md) covers compact probability sampling and exact differential grids; [Research 16](../research/KRAKKEN_RESEARCH_16.md) extends the differential certificates and records exact individual-round and bounded cumulative/inverse algebraic degrees. Historical links, script names and campaign notes remain in the ledgers. A later completed result may supersede an older open work-in-progress entry; prefer the newest quantified statement.

Research 12 references `reproduce/xrbd_studies_20261118/` (XRBD/Pressure archives, scripts, compiler logs, and replays) and `reproduce/probability_foundation_20261118/` (H159 21-family first-round probability/fiber verification). Research 13 references `reproduce/exchange_bundle_v5_20261118/`, a preservation/replay directory for five attack ZIPs, checksums, scripts, witnesses, and aggregate JSONL campaigns. Research 12's probability follow-up records `Pr[A1=5]=2^-35` for each fixed H159 difference under uniform 159-byte base messages, not a two- or eight-round endpoint-differential probability bound. Research 14 cites `reproduce/related_digest_14/`, `reproduce/nibble_prediction_14/`, `reproduce/split_bounds_14/`, `reproduce/quartet_probability_14/` and `reproduce/affine_selection_14/`. These directories were listed by the operator in the reproduction tree now distributed via the release. Historical links may still not resolve in the GitHub source browser; consult the extracted inventory. Research 14 §14.12 records **operator-reported** collision-hunter progress, not an independently reproduced audit. Its source paths point outside the reproduction tree to `/home/user/Downloads/khash_collision_hunter/`; inclusion of the live SQLite database, WAL and executable is not established and they have not been audited. The input sequence is consecutive counters, so independent-uniform-message statistical claims are inapplicable. Read the evidence class and reproduce claims independently where possible. A numerical theorem must not be interpreted more broadly than its quantified population.

**Research 15–16 reproduction boundary.** The published Markdown ledgers reference local `reproduce/research15/`, `reproduce/research15_fixed_diff/`, `reproduce/research15_subspace/`, `source_continuation/`, and multiple Research 16 degree-certificate ZIPs and scripts. The released reproduction tree includes the operator-listed `reproduce/research_15_16/` directory; consult the archive inventory for the actual paths of individual packages and historical aliases. Their complete contents have not been independently checked. The ledgers describe original-source checks and local independent implementations; the GitHub upload verifies document identity, not the underlying experiments. Use the pinned original source fingerprints, archived inputs and complete certificate verifiers from the companion packages for a full replay. Some Research 16 analyses have optional AVX-512 paths and documented portable alternatives. Read the specific scope and replay limitations of each certificate.

## Research 17 — incremental evidence

The [browsable Research 17 evidence index](../research/reproduce2/) includes 300 of the 367 archive members across all twelve iteration ZIPs, plus the reviewer handoff, browsing README and [omitted-dataset inventory](../research/reproduce2/OMITTED_DATASETS.tsv). The 67 omitted `.bin` members exceed 64 KiB and remain available in release v2.0. Archive-relative paths and original checksum manifests are retained. This is not a standalone replay package: checksum checks or scripts requiring omitted inputs or original ZIPs need the complete release. Download and extract that release in a separate fresh working directory; do not overlay the browsable subset.

[Research 17](../research/KRAKKEN_RESEARCH_17.md) completes twelve iterations and reports 39 indexed results. Ledger SHA-256: `c57317aff38053d0f0f35d8a88842319893b101a41f351fe6a01b0215c37804f`. Research 17 companion evidence is now available in the separate [Research Evidence v2.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v2.0), published November 28, 2026. Download the [archive (696,189,018 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256). GitHub reports archive SHA-256 `244ddfebe2ad62ddffd7963ed0aa0fb2f9eeb66f986baa16dca5e97c1f7a9218`. Extract the archive contents into `reproduce2/`, separately from the unchanged Research 01–16 evidence release v1.0. Release metadata and asset digests were checked; the downloaded archive, its complete internal inventory and underlying experiments have not been independently verified here.

The operator listed all twelve companion ZIPs and `REVIEWER_HANDOFF.md` in the source directory before packaging. To verify and extract the new release in a fresh working directory:

```sh
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst'
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v2.0/Krakken_reproduce2.tar.zst.sha256'
sha256sum -c Krakken_reproduce2.tar.zst.sha256
zstd -t Krakken_reproduce2.tar.zst
tar --zstd -tf Krakken_reproduce2.tar.zst > reproduce2_inventory.txt
mkdir -p reproduce2
tar --zstd -xf Krakken_reproduce2.tar.zst -C reproduce2/
```

Inspect the inventory before extracting and compare the checksum with the pinned archive digest above. Check the individual ZIP integrity and included manifests before replay; preserve the original evidence files and follow the reviewer handoff.

The study records source pins, per-iteration frozen protocols, data and reference models, reproduction commands, and the final integrity audit in §§17.60–17.67. The final audit reports 344/344 manifest entries matching across eleven preceding ZIPs, as well as the historical ledger/source fingerprints and nine prefix commitments. This is integrity verification as reported by the study, not independent cryptanalytic reproduction. Preserve each ZIP (the final synthesis ZIP does not duplicate them), verify its manifest, and inspect the reproduction instructions before execution. Iteration 11 preserves an erroneous intermediate parity-analysis script and results explicitly marked invalid; use the corrected scripts and independently checked counts. Read the final reviewer handoff for the suggested replay order. Historical Research 01–16 dependencies may require the existing v1.0 archive.

## Research 18 — incremental evidence

The [Git-tracked `research/reproduce3/` directory](../research/reproduce3/) contains the 22 uploaded artifacts for direct browsing, including `ANALYSIS.md`, verification scripts, evidence transcripts and `REPRODUCE3_SHA256SUMS`. The original release remains available for archive-based verification and reproduction. Inspect the code and verify its manifest before executing a replay.

[Research 18](../research/KRAKKEN_RESEARCH_18.md) is published as supplied, through iteration 11 with iteration-12 handoff. Ledger SHA-256: `d1191dd326b7941de76917cfdb5c338ae7538a76da1fa1b0c89299ca9b53075c`. Research 18 companion evidence is now available in the separate [Research Evidence v3.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v3.0), published November 29, 2026. Download the [archive (49,545 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst) and [SHA-256 manifest](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256). GitHub reports archive SHA-256 `ab9fa205ae4fd9ec83c940dc5a4194513aacf88752d201484cd5fe8ff96d8b37`. Extract the archive contents into `reproduce3/`, separately from the existing Research 01–16 and Research 17 evidence releases. Release metadata and asset digests were verified; the downloaded archive, complete internal inventory and underlying experiments have not been independently verified here.

The operator's pre-packaging directory listing includes `ANALYSIS.md`, `krakken.c`, `krakken.h`, `verify.py`, verification scripts for iterations 2–11 (including `verify_iteration6.c`), and six supporting evidence/basis text files. The packaging procedure adds `REPRODUCE3_SHA256SUMS`. To verify and extract in a fresh working directory:

```sh
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst'
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v3.0/Krakken_reproduce3.tar.zst.sha256'
sha256sum -c Krakken_reproduce3.tar.zst.sha256
zstd -t Krakken_reproduce3.tar.zst
tar --zstd -tf Krakken_reproduce3.tar.zst > reproduce3_inventory.txt
mkdir -p reproduce3
tar --zstd -xf Krakken_reproduce3.tar.zst -C reproduce3/
(cd reproduce3 && sha256sum -c REPRODUCE3_SHA256SUMS)
```

Inspect the inventory before extraction, compare the checksum with the pinned archive digest above, and verify the original source fingerprints. Inspect the scripts before running them in an appropriate isolated environment.

The ledger specifies `python3 verify_iteration10.py` followed by `python3 verify_iteration11.py` from the source directory, using the pinned original scalar C/H, Python 3 and a compatible C compiler on a little-endian host. The first driver replays iterations 1–9; the second checks the repeated-absorption and extended-squeeze suite. Preserve the associated scripts and evidence. Inspect the published archive inventory before execution; the companion files have not been independently inspected or replayed here.

## Research 19 — incremental evidence

[Research 19](../research/KRAKKEN_RESEARCH_19.md) records the completed twelve-iteration independent scalar research campaign (December 15, 2026), with 60 permanent findings, and a subsequent provisional comparison against Research 01–18. The comparison classifies 24 findings as new relative to the historical record, 12 as strengthened, 18 as complementary, four as rediscoveries, one as independent verification and one as an apparent discrepancy reconciled by aligning input domains. The counts are provisional: full historical line-by-line review and deeper artifact-level verification remain outstanding. No practical eight-round break or concrete security guarantee was established.

Research 19 companion evidence is available in the [Research Evidence v4.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v4.0), published December 15, 2026: [archive (457,866 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst) and [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst.sha256). GitHub reports archive SHA-256 `d4c366f5bac14cb172460af56d92816d6458aec009a26de2538db1ba1de102d9`. The operator reports 304 archived files, 303/303 final-manifest entries and 2/2 source fingerprints verified. Release metadata and asset digests were checked; the downloaded archive and underlying certificates have not been independently replayed here. The release predates the comparative study and remains unchanged. See [reproduction instructions](#research-19--incremental-evidence).

Ledger SHA-256 (as supplied): `1e5bee67a08039952808093d72a039ba16724902b7175dcd67f7239bc3db5555`.

Download in a separate working directory, verify the external checksum against the published digest, and inspect the archive inventory before extraction. The ledger's relative evidence paths now resolve in the [Git-tracked `research/reproduce4/` directory](../research/reproduce4/). For an archive-based reproduction, extract into a separate fresh `reproduce4/` directory and locate the referenced files there; verify the archived manifest rather than overwriting the checkout.

```sh
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst'
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v4.0/Krakken_reproduce4.tar.zst.sha256'
sha256sum -c Krakken_reproduce4.tar.zst.sha256
zstd -t Krakken_reproduce4.tar.zst
tar --zstd -tf Krakken_reproduce4.tar.zst
mkdir reproduce4
tar --zstd -xf Krakken_reproduce4.tar.zst -C reproduce4/
(cd reproduce4 && sha256sum -c SOURCE_MANIFEST.sha256 && sha256sum -c FINAL_MANIFEST.sha256)
```

Consult the extracted `REPRODUCIBILITY.md`, `THEOREM_INDEX.md` and `FINAL_MATHEMATICAL_ASSESSMENT.md`. Preserve the verified archive and inspect experimental programs before running them in a separate copy; historical reproduction scripts may overwrite evidence. The comparison itself did not replay the executable certificates.

## Research 20 — incremental evidence

[Research 20](../research/KRAKKEN_RESEARCH_20.md) completes the Krakken Global Mathematical Assurance Study (KGMAS), with twelve iterations and 53 permanent findings, followed by SOL's document-based comparison against Research 01–19. SOL classifies 11 equivalent derivations, 16 strengthened results, 16 complementary results, eight new relative theorems and two corroborations, with no unresolved discrepancies or inconclusive classifications. These are relative contributions, not independent security gains or claims of worldwide priority. Historical certificates are accepted at their documented scope as the operator's previously verified baseline; local archive access limitations are not outstanding mathematical problems. No external peer review is claimed.

Research 20 companion evidence is available in the [Research Evidence v5.0 release](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v5.0), published December 16, 2026 (UTC): [archive (3,458,720 bytes)](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst) and [SHA-256 checksum](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst.sha256). GitHub reports archive SHA-256 `284922fbacab81d2db6c99533ae6c63090697383b8b2d6baad4fdec97a4381d2`. The operator reports verified source (2/2), historical (19/19) and final (195/195) manifest records and archive checksum. Release metadata and the uploaded ledger fingerprints were checked; the downloaded archive and underlying experiments have not been independently replayed here. The release preserves the completed KGMAS campaign, including Astra's comparison, and predates SOL's subsequent independent comparative appendix. It remains unchanged.

The published integrated ledger is byte-identical to the supplied final file (85,490 bytes; SHA-256 `068f13af2a49dff060b293056f4aabebbcc332a1c8492c3cdc032b0c904ce4a6`). Its initial 55,853 bytes match the pre-SOL integrated ledger (SHA-256 `aac6ed8b99b8a3045d90799cb2faf9db624a74dc38c4ea2557ee0a0afa0557c3`), independently checked from the supplied file. The archive contains the original campaign ledger and companion documents, not the later SOL appendix; do not expect its ledger to equal the final Git-tracked ledger. The ledger's relative evidence paths now resolve in the [Git-tracked `research/reproduce5/` directory](../research/reproduce5/). For archive-based reproduction, extract into a separate fresh directory and verify the archived manifest.

Download and verify the archive in a separate working directory before extraction:

```bash
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst'
curl -fLO 'https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v5.0/Krakken_reproduce5.tar.zst.sha256'
sha256sum -c Krakken_reproduce5.tar.zst.sha256
zstd -t Krakken_reproduce5.tar.zst
tar --zstd -tf Krakken_reproduce5.tar.zst
mkdir reproduce5
tar --zstd -xf Krakken_reproduce5.tar.zst -C reproduce5/
(cd reproduce5 && sha256sum -c SOURCE_MANIFEST.sha256 && sha256sum -c HISTORICAL_MANIFEST.sha256 && sha256sum -c FINAL_MANIFEST.sha256)
```

The archive includes the pinned source and Research 01–19 snapshots, twelve iteration reports, the historical comparison, verification register, final assessment, programs, evidence and logs. Consult the archived reports for exact reproduction commands and toolchain requirements; earlier historical links may require separate releases. Preserve the archive and earlier releases. SOL's later comparison is in the Git-tracked ledger only and is a document comparison, not a rerun or external peer review.

## H159 21-family witnesses

`evidence/family_witnesses.json` stores 21 difference families. Each entry includes `family_id`, `delta_hex`, two hex-encoded 159-byte messages, observed activity vector, and additional affine constraints.

A basic check of the archived pairs:

```python3 - <<'PY'
import json
from pathlib import Path
d=json.loads(Path('evidence/family_witnesses.json').read_text())
assert len(d['families']) == 21
ids = set()
for f in d['families']:
    i=f['family_id']
    assert i not in ids
    ids.add(i)
    m0, m1 = bytes.fromhex(f['msg0_hex']), bytes.fromhex(f['msg1_hex'])
    delta=bytes.fromhex(f['delta_hex'])
    assert len(m0) == len(m1) == len(delta) == 159
    assert bytes(x^y for x,y in zip(m0,m1)) == delta
    assert f['activity'][0] == 5
print('PASS: 21 archived H159 witness records, XORs, and A1 metadata')
PY
```

**This verifies file consistency, not the actual round activity.** The latter must be replayed with the original C permutation and suitable round-level instrumentation; a recorded array is evidence to test, not a proof.

## Collision and randomness experiments

The retained `experiments/collision/` subdirectory supports one reproducible subset of the collision work:

```sh
make collision-smoke
```

Read [Research 04](../research/KRAKKEN_RESEARCH_04.md) for exact experimental scope and [Research 05](../research/KRAKKEN_RESEARCH_05.md) / [06](../research/KRAKKEN_RESEARCH_06.md) for statistical test details. An STS pass is **not** a security proof.

**Research 06 provenance update (November 27, 2026).** The historical run `run_K1lVgTJu` used NIST STS 2.1.2 with 1,000 sequences of 1,000,000 bits, binary mode and all 15 test families. The run metadata records 125,000,000 bytes tested from a 10,000,000,000-byte source. The operator has prepared `reproduce/nist_sts/` containing `krakken_nist_tested_125MB.bin`, the historical configuration and report, wrapper, installation helper and STS archive. See Research 06 for the file inventory, checksum and replay commands. The operator completed the extracted-prefix replay (`run_t7rjuobx`) on November 27 with a byte-for-byte identical final report, confirmed by `cmp` and matching SHA-256 fingerprints. Research 06 records the extracted dataset SHA-256 and the archived replay directory `reproduce/nist_sts/replay_20261127/`. This is a same-dataset reproduction, not an independent statistical sample. The package is publicly available in the research evidence release, and its archived checksums and report comparison were verified locally before upload. Do not infer that a 10 GB download is required for the configured test, or that the later 250 MB dataset was its input.

## Submit evidence

Include the exact source pin, messages/states/masks, attack domain, full commands, software/solver versions, wall time, memory, RNG seeds and a minimal independent verifier. If a solver terminates with a relaxation-SAT assignment, label it **unvalidated**, and only call it a cipher trail after the original-C witness reproduces it.

See the [challenge rules](../CHALLENGE.md) and [issue templates](../.github/ISSUE_TEMPLATE/cryptanalysis-result.md).

## Research 21–30 — incremental evidence

The ten new ledgers and their SHA-256 receipts are in [research/](../research/README.md). Their matching release archives are published as v6.0–v15.0; the mapping is in the [evidence access index](../research/README.md#evidence-access-at-a-glance). Verify the ledger sidecars from the research directory (`sha256sum -c KRAKKEN_RESEARCH_2[1-9].md.sha256 KRAKKEN_RESEARCH_30.md.sha256`). Download the relevant release archive and sidecar into a fresh directory, verify `sha256sum -c` on the sidecar, test with `zstd -t`, and inspect `tar --zstd -tf` before extraction. Consult the extracted README and manifest for its layout, required scalar/ledger inputs and public verification scope. Some cumulative checkers require excluded private parent material; absence of these inputs must be reported, not represented as a failed mathematical result or a complete replay. Do not publish full private checkpoints, handoffs or private references; review source licenses, attribution and transcript privacy. Archive integrity and recorded owner-side Lean transcripts are distinct from independent proof replay.

### Verified release asset metadata — Research 21–30

All ten releases v6.0–v15.0 are published as of December 27, 2026 (UTC). GitHub release metadata confirms the archive and SHA-256 sidecar names and archive asset sizes/digests. The archive bytes, sidecar contents, internal manifests, licensing/privacy scope and underlying experiments were not independently downloaded, rehashed or replayed in this publication reconciliation.

| Research | Release | Downloads | Archive bytes | GitHub-reported archive SHA-256 |
| --- | --- | --- | ---: | --- |
| 21 | [v6.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v6.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v6.0/Krakken_reproduce6.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v6.0/Krakken_reproduce6.tar.zst.sha256) | 3,089,298 | `45686bdc9623fe41b861f29dda3fe05ff11ef8636b8c1bb759439564f7644974` |
| 22 | [v7.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v7.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v7.0/Krakken_reproduce7.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v7.0/Krakken_reproduce7.tar.zst.sha256) | 3,656,704 | `09e8844e292ad783e29ab073c536906e25beec749fbff57aa048b916a5a8c14d` |
| 23 | [v8.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v8.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v8.0/Krakken_reproduce8.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v8.0/Krakken_reproduce8.tar.zst.sha256) | 8,400,634 | `e7270e6e44bbc5086100509db0f06dd886e3189d543330cb430dbadc11898f97` |
| 24 | [v9.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v9.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v9.0/Krakken_reproduce9.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v9.0/Krakken_reproduce9.tar.zst.sha256) | 9,725,369 | `ab67785108e01520ff67061695ce65c973824c910408be32451d56032b50f394` |
| 25 | [v10.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v10.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v10.0/Krakken_reproduce10.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v10.0/Krakken_reproduce10.tar.zst.sha256) | 9,728,984 | `9ef3519503b14dcae6d93bbf6079eab0383f597e33ce994c21eba8ac402c6c91` |
| 26 | [v11.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v11.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v11.0/Krakken_reproduce11.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v11.0/Krakken_reproduce11.tar.zst.sha256) | 11,192,187 | `6827e9e990a4233126adc8da7d67f0ae01a6893a29c6aa230bd1adf14cf9701a` |
| 27 | [v12.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v12.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v12.0/Krakken_reproduce12.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v12.0/Krakken_reproduce12.tar.zst.sha256) | 13,080,134 | `bcc4fea9490d6d111c741f8fe6145cadcf931486fc2616da0b890923ea57098c` |
| 28 | [v13.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v13.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v13.0/Krakken_reproduce13.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v13.0/Krakken_reproduce13.tar.zst.sha256) | 14,433,235 | `04662c2e607ffbb21bfb879bff24c1feaa5481d33ce47c63ed08b189ec883ec8` |
| 29 | [v14.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v14.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v14.0/Krakken_reproduce14.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v14.0/Krakken_reproduce14.tar.zst.sha256) | 15,792,900 | `6caf26894a309ebcf31ea1231cf4d445c1149e1832550d7f62c8949423d6b1d0` |
| 30 | [v15.0](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/tag/research-evidence-v15.0) | [Archive](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v15.0/Krakken_reproduce15.tar.zst) · [SHA-256](https://github.com/effjy/krakken-cryptanalysis-challenge/releases/download/research-evidence-v15.0/Krakken_reproduce15.tar.zst.sha256) | 18,412,774 | `4437b8e9e22f30deca28ece9c80c0c34267c0625a6ebfa5edfaf63f9832a2b08` |

For example, from a fresh working directory:

```bash
gh release download research-evidence-v6.0 --repo effjy/krakken-cryptanalysis-challenge --pattern 'Krakken_reproduce6.tar.zst*'
sha256sum -c Krakken_reproduce6.tar.zst.sha256
zstd -t Krakken_reproduce6.tar.zst
tar --zstd -tf Krakken_reproduce6.tar.zst
```

Inspect the archive layout and its README before extracting; use the corresponding version and filenames for other research.
