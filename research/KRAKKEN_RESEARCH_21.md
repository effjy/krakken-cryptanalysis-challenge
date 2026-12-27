# KRAKKEN RESEARCH 21

## Algebraic degree of the scalar permutation — current research status

**Construction:** Krakken-2048 Abyssal v1 (pinned scalar reference implementation)  
**Research initiated:** 2026-12-21 (America/Toronto)  
**Editorial consolidation:** 2026-12-24 (America/Toronto)  
**Status:** Individual-round maximum degree established by a reproduced computer-assisted certificate; cumulative-degree saturation remains open.  
**Scope:** Unrestricted 2048-bit permutation, not the sponge interface, encryption application, or a security-strength estimate.

### Current mathematical result

Let \(R_i\) denote individual round \(i\), and let \(P_r=R_r\circ\cdots\circ R_1\) denote the cumulative permutation. The notation is one-based, as defined in §1. The current result recorded in §13.4 is

\[
\boxed{\deg(R_i)=1443\quad (i=1,\ldots,8).}
\]

This is the **maximum vectorial algebraic degree**, not the minimum degree over nonzero output masks or a claim about every output coordinate. The reported certificate was reviewed and replayed in a separate execution environment on 2026-12-21. This editorial consolidation does not constitute a fresh mathematical verification, a new proof from scratch, formal verification of the verifier code, or external peer review.

### Current evidence register

The following register is a reading guide to the evidence already recorded in §§1–13, not a new set of mathematical results. If earlier provisional statements differ from the current status, consult §13.4 for the updated classification.

| Claim | Current status in Research 21 | Evidence location |
|---|---|---|
| S-box degree = 7 | Exact exhaustive computation | §§3, 12.2 |
| CHI maximum degree = 13 | Exact exhaustive computation; reproduced | §§3, 12.2, 13.2 |
| Local Pressure maximum degree = 111 | Exact finite certificate; reproduced | §§13.2–13.3 |
| Individual-round degree ≤ 1651 | Earlier rigorous, weaker bound; retained | §5 |
| Individual-round degree = 1443 | Computer-assisted exact theorem; matching upper and lower bounds reproduced | §§13.2–13.4 |
| Individual maximal-degree coordinates | At least eight certified; total unresolved | §§12.5, 13.4 |
| Cumulative permutation degree ≤ 2047 | Universal ceiling by bijectivity and balance | §4 |
| Cumulative two-round degree = 2047 | Open conjecture | §§6, 9, 13.4 |
| Cumulative degrees at rounds 3–8 = 2047 | Open conjecture; persistence is a separate question | §§7, 9, 13.4 |
| Complete output-mask degree classification | Open | §13.4 |

Earlier cumulative lower bounds reported in Research 16 are outside the replay scope of §13 and are not newly certified by this document. The historical trivial lower bounds in §8 should not be interpreted as the strongest known bounds across all ledgers.

### Reading map and chronology

| Sections | Stage | Interpretation |
|---|---|---|
| 1–4 | Definitions, source identity, local computations and bijectivity | Foundational results |
| 5–11 | Initial degree investigation and saturation conjecture | Historical preliminary stage; the 1651 bound remains valid but is not the strongest bound |
| 12 | Review of Research 16 | Historical document review conducted before receipt of the certificate archive |
| 13 | Certificate receipt and reproduction | Governing evidence status for the exact individual-round degree |
| 14 onward | Future Research 21 entries | Reserved for subsequent work; no new findings claimed in this revision |

### Continuation and provenance

- Continue numbering at **§14**. Keep the distinction between individual rounds and cumulative compositions, and between exact values, upper bounds, lower bounds and conjectures.
- For subsequent entries, record the date, scope, inputs and hashes, evidence classification, results, limitations and reproducibility references. Update the front register only when the corresponding evidence status changes.
- Retain the historical results and their original evidence classifications; corrections or superseding results should be explicitly dated and cross-referenced.
- The source fingerprints, certificate archive hash and replay transcript hash are recorded in §§2, 12.1, 13.1 and 13.5. The present editorial revision has not re-executed the historical replay or checked the separate evidence files.
- The supplied pre-consolidation ledger SHA-256 is `7ab13f7a2c9398b06cb5c9a3e046da7e6bc8df82c42b039827d6155c49c8bde8`. The original title and the historical text below are preserved without changes; removing this editorial front section and its separator restores the supplied file exactly.

---

> **Historical record (sections 1–13).** The original text is retained below in chronological order. Its preliminary status statements and historical end markers are intentionally preserved; the current status is summarized above and established within the ledger in §13.4.

## Algebraic degree growth and the two-round saturation conjecture

**Date:** 2026-12-21 (America/Toronto)  
**Construction:** Krakken-2048 Abyssal v1  
**Scope:** Mathematical characterization of the original 2048-bit permutation, not its sponge interface or an attack on deployed systems.  
**Status:** Preliminary research ledger; exact local computations, proven upper bounds, and open cumulative-degree questions.

---

## 1. Research objective and notation

Let \(R_i:\mathbb F_2^{2048}\to\mathbb F_2^{2048}\) be the individual round function, indexed from 1 in this ledger (the C implementation indexes round constants from 0). Define

\[
P_0=\operatorname{Id},\qquad P_r=R_r\circ R_{r-1}\circ\cdots\circ R_1,
\qquad D_r=\deg(P_r).
\]

The algebraic degree of a vectorial Boolean function is the maximum algebraic normal form (ANF) degree of its coordinate functions, equivalently the maximum degree of a nonzero linear combination of its output coordinates.

The designer reports an individual-round algebraic degree of **1443** from earlier research. The objective is to investigate whether the cumulative degree reaches the maximum possible degree, **2047**, after two rounds and remains at that value throughout all eight rounds.

The research hypothesis is

\[
D_1=1443,\qquad D_2=D_3=\cdots=D_8=2047.
\]

### Evidence classifications

- **Exact (proof):** a value established by a mathematical argument.
- **Exact (exhaustive computation):** a value established by exhaustive evaluation and an exact Boolean ANF transform over the relevant finite domain.
- **Proven upper bound:** a value the true degree cannot exceed; not necessarily attained.
- **Proven lower bound:** a value demonstrably attained or exceeded.
- **Reported result:** a value from earlier research whose supporting derivation has not yet been independently reviewed in this ledger.
- **Conjecture:** a proposed statement that has not been proven.

## 2. Source implementation reviewed

Files supplied by the designer: `krakken(2).c` and `krakken(2).h`. The scalar round function uses 32 unsigned 64-bit words and eight rounds. Source line numbers below refer to the supplied copies.

| Order | Transformation | Classification | Source (`.c`) |
|---:|---|---|---|
| 1 | Theta | Linear | 154–163 |
| 2 | Tentacle MDS | Linear | 165–206 |
| 3 | Rho | Linear | 208–211 |
| 4 | Pi | Linear | 213–221 |
| 5 | CHI | Nonlinear | 223–235 |
| 6 | Butterfly Diffusion | Linear | 237–255 |
| 7 | Pressure ARX | Nonlinear | 257–274 |
| 8 | Beta Iota | Affine | 276–279 |
| 9 | Ink Cloud Shuffle | Linear | 281–287 |

Round order: `krakken_permute_scalar_rounds`, lines 289–310. The Abyssal S-box table is in the header, lines 25–42. Round constants are fixed independently of the input state (C lines 126–152). Since they are added by XOR after the nonlinear layers, changing the round constant does not change the individual-round degree. It can, however, affect the cumulative composition.

Source fingerprints (SHA-256):

- `krakken(2).c`: `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6`
- `krakken(2).h`: `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c`

Only the supplied scalar implementation is characterized here. No equivalence claim is made about the AVX2 implementation, which was not supplied.

## 3. Exact exhaustive S-box and CHI computations

The supplied Abyssal S-box was exhaustively evaluated on all 256 possible inputs. A corresponding 16-bit CHI block was exhaustively evaluated on all 65,536 inputs. Boolean Möbius transforms over the complete truth tables yielded the following results; the computations were rerun during preparation of this ledger.

| Property | Result | Evidence |
|---|---:|---|
| S-box table entries | 256 | Source and computation |
| Distinct S-box outputs | 256 | Exact exhaustive computation |
| S-box bijective | Yes | Exact exhaustive computation |
| S-box coordinate degrees | [7, 7, 7, 7, 7, 7, 7, 7] | Exact exhaustive computation |
| First CHI byte coordinate degrees | [7, 7, 7, 7, 7, 7, 7, 7] | Exact exhaustive computation |
| Second CHI byte coordinate degrees | [13, 13, 13, 13, 13, 13, 13, 13] | Exact exhaustive computation |
| Full CHI layer degree | **13** | Exact block computation and decomposition |

The 64-bit CHI operation for a paired word is

\[
a'=S_{64}(a\oplus\operatorname{ROL}_{32}(b)),\qquad
b'=S_{64}(b\oplus\operatorname{ROL}_{32}(a')),
\]

where \(S_{64}\) applies the same 8-bit substitution independently to each byte. Rotation by 32 bits exchanges byte positions without mixing bits within a byte. After relabeling the paired byte positions, each independent 16-bit block has the form

\[
u=S(a\oplus b),\qquad v=S(b\oplus u).
\]

The full CHI layer is a parallel product of these independent blocks, up to coordinate relabeling, so its maximum coordinate degree is exactly 13.

**Result 21.1 (exact):** \(\boxed{\deg(\mathrm{CHI})=13}\).

## 4. Proof of bijectivity and the universal 2047 ceiling

Each round is bijective:

- **Theta:** the same 64-bit quantity is XORed into all four words of each column. Since four is even, the column parity is unchanged. Reapplying Theta therefore restores the original state.
- **Tentacle MDS:** for each row and byte position, the linear map is circulant over \(\mathbb F_{2^8}\). The associated polynomial has coefficients `01, 01, 04, 01, 08, 05, 02, 09`. In characteristic two, \(z^8+1=(z+1)^8\). The polynomial evaluated at 1 is the XOR of its coefficients, `0x03`, which is nonzero. The circulant map is consequently invertible.
- **Rho and Pi:** fixed bit rotations and coordinate permutations.
- **CHI:** bijectivity of the S-box permits reversing the two substitutions in reverse order.
- **Butterfly Diffusion:** every pairwise stage consists of reversible XOR updates and fixed rotations.
- **Pressure ARX:** sequential modular additions can be undone by subtraction in reverse order, and the final rotations are invertible.
- **Beta Iota and Ink Cloud Shuffle:** XOR by a fixed constant, fixed rotations and a lane permutation are invertible. The lane multiplier 7 is relatively prime to 32.

Every cumulative function \(P_r\) is therefore a permutation on \(\mathbb F_2^{2048}\).

For a Boolean function \(f\) of \(n\) variables, the coefficient of its full-degree monomial in the ANF is

\[
[x_1x_2\cdots x_n]f=\bigoplus_{x\in\mathbb F_2^n}f(x).
\]

A coordinate of a permutation is balanced: its truth table contains exactly \(2^{n-1}\) ones. For \(n=2048\), this number is even, so the above coefficient is zero. Consequently no coordinate can have degree 2048.

**Result 21.2 (proven upper bound):**

\[
\boxed{D_r\le2047\quad\text{for every implemented round count }r=1,\ldots,8.}
\]

This is the universal ceiling for a bijective 2048-bit mapping. It is not evidence that Krakken actually attains that ceiling.

## 5. New independent individual-round upper bound: 1651

Pressure ARX processes two independent pairs of 64-bit words in each column: \((a,c)\) and \((b,d)\). Each pair defines a bijective 128-bit mapping. Applying the balanced-coordinate argument from Section 4 at dimension 128 gives

\[
\deg(\mathrm{Pressure\ ARX})\le128-1=127.
\]

The entire Pressure ARX layer is a parallel product of these pair mappings, so the same upper bound applies to the full layer.

All other round layers are linear or affine, except CHI, whose degree is exactly 13. For Boolean vectorial functions, the standard composition inequality is

\[
\deg(F\circ G)\le\deg(F)\deg(G).
\]

This follows by substitution of coordinate ANFs into the outer ANF and reduction under the Boolean relations \(x_i^2=x_i\), which cannot increase degree.

Therefore

\[
\deg(R_i)\le\deg(\mathrm{Pressure\ ARX})\deg(\mathrm{CHI})
\le127\cdot13=1651.
\]

**Result 21.3 (proven upper bound):**

\[
\boxed{\deg(R_i)\le1651\qquad(i=1,\ldots,8).}
\]

This bound is independent of the earlier reported value of 1443 and is derived from the supplied source structure and the exhaustive CHI degree computation. It is stronger than the generic single-round ceiling of 2047, by 396 degree units. It does not establish that 1651 is tight.

### Relationship to the reported 1443

The numerical factorization

\[
1443=13\cdot111
\]

is interesting. If the earlier research established a Pressure ARX degree of 111, the composition inequality would give an individual-round upper bound of 1443. But that interpretation is hypothetical: the original derivation was not available for review in this session.

Even exact degrees of two component functions do not in general imply an exact product degree for their composition. To certify 1443 as an exact degree would require a matching lower bound or another exact argument.

**Status of 1443:** designer-reported, not independently certified in this ledger. The new bound of 1651 is compatible with the reported value and neither proves nor contradicts it.

## 6. Two-round saturation: what is and is not established

If the reported single-round degree 1443 is exact, then

\[
D_2\le\min(2047,1443^2)=2047,
\qquad1443^2=2,082,249.
\]

Independently, using only the new certified upper bound gives

\[
D_2\le\min(2047,1651^2)=2047.
\]

Neither inequality supplies a matching lower bound. In a Boolean ANF, repeated variables collapse and equal monomials cancel in characteristic two. The individual-round degree alone does not determine the degree of the composition. More generally, degree-growth bounds for iterated permutations may depend on structural properties of the functions, including their inverses.

There is no contradiction between the established bounds and the proposed two-round saturation. However, this compatibility does not establish attainability for Krakken-2048.

## 7. Saturation persistence is a separate question

Even if \(D_2=2047\) is eventually proven, it does not automatically follow that \(D_3,\ldots,D_8\) are also 2047.

Algebraic degree is not monotone under arbitrary permutation composition: a permutation \(F\) followed by its inverse yields the identity, of degree 1, even if \(F\) has maximum degree. Thus reaching saturation and maintaining saturation are logically distinct research objectives.

## 8. Cumulative-round research ledger

| Cumulative rounds | Proven upper bound | Proven lower bound in this ledger | Reported value / conjecture | Exact-degree status |
|---:|---:|---:|---:|---|
| 0 | 1 | 1 | 1 | Proven identity |
| 1 | **1651** | 1 | 1443 (reported) | Not independently certified |
| 2 | 2047 | 1 | 2047 (conjecture) | Open |
| 3 | 2047 | 1 | 2047 (conjecture) | Open |
| 4 | 2047 | 1 | 2047 (conjecture) | Open |
| 5 | 2047 | 1 | 2047 (conjecture) | Open |
| 6 | 2047 | 1 | 2047 (conjecture) | Open |
| 7 | 2047 | 1 | 2047 (conjecture) | Open |
| 8 | 2047 | 1 | 2047 (conjecture) | Open |

The lower bound 1 is the trivial bound for a nonconstant permutation. The table deliberately does not import any nontrivial lower bounds from earlier work without reviewing their evidence. It does not assert that such bounds do not exist.

## 9. Formal conjecture

### Krakken-2048 Algebraic Degree Saturation Conjecture

For the cumulative scalar permutation \(P_r\) of Krakken-2048 Abyssal v1 as specified by the supplied source files,

\[
\boxed{\deg(P_r)=2047\quad\forall r\in\{2,3,4,5,6,7,8\}.}
\]

**Status:** open conjecture. No exact cumulative degree beyond the identity was established in this session.

## 10. Research limitations and next steps

A complete truth table on 2048 input variables has \(2^{2048}\) entries, making conventional exhaustive whole-state ANF computation infeasible. The local exhaustive CHI computation is tractable precisely because the layer decomposes into independent 16-bit blocks; this does not imply that the cumulative permutation admits the same decomposition.

The next proposed step is to review the original 1443 derivation and distinguish its assumptions, upper-bound arguments, and any exact or lower-bound evidence. Subsequent conclusions about saturation and persistence must be backed by independent mathematical evidence rather than extrapolation from individual-round degrees.

The discussion mentioned the broader literature on degree growth of iterated permutations. This ledger makes no specific external literature citation because the previously mentioned link was not independently verified for inclusion. The proofs above are self-contained except for the stated exhaustive local computation and the supplied source implementation.

## 11. Session summary

- **Exact:** Abyssal S-box bijectivity and degree 7 in all eight coordinates.
- **Exact:** CHI first byte degree 7, second byte degree 13, and full CHI layer degree 13.
- **Proven:** every implemented cumulative round function is bijective; its degree is at most 2047.
- **New proven bound:** every individual round has degree at most **1651**.
- **Reported:** individual-round degree 1443, pending review of the original derivation.
- **Open:** exact two-round degree and saturation persistence through round eight.

The central outcome of Research 21 is the independently established, source-grounded individual-round upper bound of **1651**, together with the formal separation of two-round saturation from saturation persistence.

---

*End of KRAKKEN RESEARCH 21.*


---

## 12. Independent review of Research 16: the reported exact degree 1443

**Review date:** 2026-12-21 (America/Toronto).  
**Review scope:** unrestricted individual-round vectorial algebraic degree, especially Research 16 §§16.21–16.24; selected consistency checks on its related degree statements. No new cumulative-round experiment, cryptanalytic campaign, or attack is performed. Sections 1–11 above, including the historical end marker, are preserved byte-for-byte; this addendum updates their evidence status.

### 12.1 — Materials and provenance

Reviewed `KRAKKEN_RESEARCH_16(2).md`, particularly §§16.16–16.24 and the limitations in §§16.26–16.29. The decisive claim is **R16-ALG-R1-EXACT1443-014**, in §§16.21–16.23, dated 2026-11-26.

| Reviewed input | SHA-256 independently computed in this review |
|---|---|
| Research 16 Markdown | `bdde6f8897055fcac41de0357b54a80a2558d3443e36ac595b8dde3d9b08a88c` |
| Original Research 21 Markdown (before this addendum) | `28b89ba663aa2f3a011780ea198eb64b1a402373e1e2fcc7f1cfda05bfa3028e` |
| `krakken(2).c` | `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6` |
| `krakken(2).h` | `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c` |

Both supplied source hashes exactly match Research 16 §16.12. The scalar construction is therefore pinned to the same source bytes cited in the historical derivation. The historical third source file, `krakken_multi.c`, was not supplied here.

The companion `KRAKKEN_RESEARCH_16_DEGREE1443.zip`, its `THEOREM.md`, replay scripts, rational weights, boundary-state enumeration, residual polynomials, full coefficient witnesses and basis matrices were referenced in the ledger, but were **not supplied for this review**. Their quoted SHA-256 commitments do not themselves prove that the artifacts are correct or that a replay passes. The claims of GCC/Clang and Python/C++ agreement remain historical reports, not runs performed in this review.

### 12.2 — Independently verified premises

The scalar code implements the stated round order and the two-step Pressure operation on independent 128-bit chains. In the notation of Research 16, additions are modulo 2^64:

\[
V=C\oplus(C\gg17),\quad A=U+V,\quad
D=C+(A\oplus(A\ll31)).
\]

The round decomposes into an invertible linear prefix, parallel serial-CHI cells, a linear Butterfly, parallel Pressure chains and an affine suffix. The proof of prefix invertibility in Research 21 §4 applies to these exact source bytes. A separate basis-column replay of the full prefix matrix was not needed or performed here.

Using the supplied S-box table, a fresh exact Boolean Möbius transform was executed over all 256 S-box inputs and all 65,536 inputs to one 16-bit CHI cell. GF(2) elimination was performed on the resulting degree-13 vector coefficients.

| Quantity | Independent result |
|---|---|
| S-box number of entries and distinct values | 256 and 256 |
| S-box coordinate degrees | All eight equal 7 |
| CHI first-byte coordinate degrees | All eight equal 7 |
| CHI second-byte coordinate degrees | All eight equal 13 |
| CHI maximum degree | 13 |
| Rank of CHI degree-13 vector coefficient span | 8 |

The 32-bit word rotations in CHI just relabel byte pairs, so the 128 disjoint 16-bit cell decomposition is valid. These computations corroborate the local CHI premises in Research 16 §§16.17 and 16.23. The rank-eight result is a **local** coefficient-span statement: it must not be confused with the reported rank-128 global lifting matrices.

### 12.3 — Upper-bound argument: what would establish degree at most 1443?

Research 16 §16.21 reports that the exact degree of a local Pressure chain is 111, reached by its second output word's highest bit. This is not the generic 127 bound of Research 21 §5.

If the historical local upper bound of 111 is correct, then the ordinary Boolean composition inequality, the independent CHI degree of 13, and the linear/affine remaining layers imply

\[
\deg(R_i)\le13\cdot111=1443.
\]

This implication is independently verified as a mathematical argument. It is conditional on the local upper bound; the numerical multiplication alone supplies no attainment proof.

Research 16 §16.22 describes the local upper-bound certificate in two stages:

1. A carry-state expansion and exact support analysis, including the substitution of the actual dependent word \(V=C\oplus(C\gg17)\), yields a ceiling of \(k+49\) for high second-output bits \(k=50,\ldots,63\).
2. The degree-\((k+49)\) contributions are reported to cancel in GF(2), improving this ceiling to \(k+48\). For bit 63 the claimed improvement is from 112 to 111.

The general support-weight inequality in that argument is sound. For weights \(0\le w_j\le1\), a product of Boolean monomials of union support \(S\) has

\[
|S|\le\sum_j(1-w_j)+\sum_{\text{factors }m}\sum_{j\in\operatorname{supp}(m)}w_j.
\]

Indeed, for an occurring variable the right-hand contribution is at least one, and for an absent variable it is nonnegative. Equality requires the occurrence of every variable with weight below one and no repeated occurrence of a positive-weight variable. Thus the stated equality conditions are legitimate necessary conditions. The exact arithmetic and XOR treatment described in Research 16 are appropriate in principle; counting possible terms without cancellations would be insufficient.

**Unverified dependency:** the actual weights, full transition definitions and boundary enumeration, exhaustive maximum-score residuals, and the computation of their vanishing are not present in the Markdown. The reported 14 cancellations and the claimed exact local upper bound cannot be independently checked from the supplied narrative alone. In particular, completeness of the carry-state representation, the weight inequalities for every relevant transition and every boundary, and cancellation of all possible top-degree terms must hold for this certificate to prove the ceiling. The LP discovery procedure is not itself a proof; exact verification of its proposed weights is the relevant evidence.

**Upper-bound verdict:** the composition step and general support argument are valid. The construction-specific bound of 1443 is a well-motivated, previously reported certificate-dependent upper bound; it has not been fully independently certified here. The unconditional independently established ceiling of **1651** in §5 remains valid.

### 12.4 — Attainability: a logically separate lower-bound argument

Research 16 does not merely multiply component degrees and declare equality. It explicitly supplies a second, structurally different argument in §16.23. It reports a nonzero degree-111 local coefficient and invertible projected coefficient matrices for eight Pressure chains, then invokes a lifting theorem to conclude that a degree-1443 coefficient survives the full round.

The general principle is mathematically sound: invertible linear input changes preserve Boolean algebraic degree, and in a parallel decomposition into disjoint variable groups, an exact top-degree coefficient can sometimes be certified without expanding the whole global ANF. The disjoint-cell and degree hypotheses in the stated lifting argument are essential for excluding contributions from lower-degree terms. The required full-rank matrices, together with the actual nonzero local coefficient, are sufficient for the stated lifting theorem; a mere estimate of the number of possible monomials is not sufficient.

The proof must establish both of the following construction-specific premises:

- the specified degree-111 local monomial has coefficient one in the actual 128-variable Boolean function (after the specified invertible coordinate change), not just in a formal polynomial with independent \(U,V,C\);
- each claimed full-rank projected matrix is formed from genuine degree-13 coefficients on distinct CHI cells, transported by the actual linear Butterfly and projected onto the correct Pressure chain.

The explicitly printed hexadecimal local witness mask in §16.22 has Hamming weight **111**, independently checked here. Its population count confirms the stated monomial size only; it does **not** confirm its coefficient. Similarly, the locally verified rank-eight CHI span does not independently establish any of the eight rank-128 lifting certificates.

The reported full-rank basis data, exact local witness coefficients and independent replays are in the absent companion archive. No new global monomial search or certificate replay was performed here.

**Attainability verdict:** the historical proof contains an appropriate, independent-of-the-upper-bound noncancellation argument, not an unsupported product-of-degrees assertion. The actual attaining coefficient and the full-rank lifting premises remain certificate-dependent in this review. Therefore neither the matching lower bound of 1443 nor the exact equality has been independently reproduced.

### 12.5 — Consistency checks, assumptions and limitations

- The arithmetic \(13\times111=1443\) is correct.
- The eight output indices reported in §16.21 match the code's rotations and lane shuffle for the eight named chains at bit 63. The independently calculated sorted indices are `349,394,861,906,1373,1418,1885,1930`. This verifies index bookkeeping, not the degrees at those coordinates.
- The reported coordinate count is internally consistent: \(1024+16(50)+8(14)=1936\), leaving \(8(14)=112\) unresolved individual degrees. The statement that eight coordinates attain 1443 should be read as **at least eight certified by the historical proof**, not exactly eight in the whole round. The other high coordinates are not classified by that proof.
- The historical maximum-degree statement does not require exact degrees for all 2048 coordinates. One valid global upper bound plus one attained matching degree suffices. The incomplete coordinate classification is therefore not, by itself, a flaw in the claimed vectorial maximum.
- The formal expansion uses dependent variables: \(V\) is determined by \(C\). Treating \(U,V,C\) as independent throughout would not prove the desired actual degree. The historical text explicitly acknowledges and addresses this issue; the missing detailed certificate prevents verification that the substitution and cancellations are complete.
- The lifting argument relies on an invertible prefix and actual disjoint pre-CHI variable groups, rather than treating original state variables as independent across overlapping linear forms. The source structure and prefix proof support this premise.
- Round indexing is consistent: Research 16's `R0` is Research 21's `R1`. Since only an output XOR translation varies with the index, all individual indexed rounds have the same degree. This fact is independently verified from the source and does not depend on whether the common exact value is 1443.
- The result concerns the unrestricted 2048-bit permutation, not a particular padded-message domain, digest projection, minimum degree across output parities, or a security-strength estimate.

No contradiction invalidating the central claimed theorem was found in the reviewed text. This is not equivalent to verifying the missing certificate computations or finding the theorem proven independently. The principal limitation is evidentiary completeness rather than an identified arithmetic contradiction.

### 12.6 — Cumulative degrees and saturation remain open

Research 16 already separates individual-round degrees from cumulative compositions (§§16.24–16.29). It reports earlier computational lower bounds for two rounds and for all eight depths, with separate companion evidence. These are historical results and were not replayed in this review. They do not establish saturation at 2047.

The independently verified general facts remain:

- Every cumulative scalar function is a permutation, so its vectorial degree is at most 2047.
- Equality of the degrees of the individual rounds does not determine the degree of their composition.
- Even a proof that two rounds reach 2047 would not prove that later rounds retain it.

No new conclusion about the actual two-round degree, its maximal-degree coordinates, or saturation persistence is derived or assumed here.

### 12.7 — Updated evidence register

This register supplements, rather than overwrites, Research 21's earlier status table.

| Claim | Evidence status after review |
|---|---|
| Identical scalar source and S-box header to the historical fingerprints | Independently verified |
| S-box degree 7; CHI degree 13; degree-13 local coefficient-span rank 8 | Independently verified by exhaustive ANF and GF(2) elimination |
| Invertibility of round; cumulative ceiling 2047 | Independently established in Research 21; source premises reviewed |
| Individual-round ceiling 1651 | Independently established, unconditional for this source |
| All indexed individual-round degrees coincide | Independently verified from affine output translation |
| Local Pressure degree at most 111 | Historical certificate-dependent claim; general argument reviewed, complete replay unavailable |
| Local Pressure degree at least 111 | Historical nonzero-coefficient certificate; mask weight checked, coefficient not replayed |
| Global degree at most 1443 | Valid conditional composition implication; depends on historical local ceiling |
| Global degree at least 1443 | Historical lifting certificate; general argument reviewed, concrete matrix and coefficient evidence not replayed |
| Exact individual-round degree 1443 | Previously reported computer-assisted theorem; internally coherent on review, not independently reproduced |
| Two-round degree 2047 and persistence through round eight | Open conjecture |

### 12.8 — Review conclusion and reproducibility requirements

Research 16 materially strengthens the documentary basis for the reported 1443: it identifies a construction-specific upper-bound certificate and a distinct lower-bound certificate addressing attainment and cancellation. It is not simply relying on an upper bound or on the authority of a previous researcher.

The strongest defensible independent numerical upper bound in this review remains **1651**. The historical exact claim **1443** is compatible with this bound, and the mathematical architecture of its proof is credible, subject to its unverified finite certificates. Full independent certification requires the referenced `KRAKKEN_RESEARCH_16_DEGREE1443.zip`, including the theorem, exact arithmetic/cancellation certificates, local coefficient witnesses, basis data and replay outputs. Comparing archive hashes and replaying those artifacts would distinguish a document-level review from full computational reproduction.

No certificate file is claimed to have been received, no absent artifact hash has been checked, no attack or new cumulative degree experiment has been performed, and the saturation conjecture is not adopted as a result.

---

*End of Research 21 independent-review addendum.*

## 13. Reproduction of the Research 16 exact-degree-1443 certificate

**21 December 2026 (America/Toronto).** This addendum records the subsequent receipt and local reproduction of the previously missing certificate archive. Sections 1–12 are preserved byte-for-byte as the historical record of the evidence available at those stages. Where Section 12 describes missing evidence or conditional conclusions, the updated status below supersedes that limitation for the maximum-degree theorem only.

### 13.1 — Archive identity and scope

Received `KRAKKEN_RESEARCH_16_DEGREE1443.zip`, SHA-256:

```
e318f7dadfe3904c0eb18fdb2c7133653c1c5237f513a1951cfb08f93a305bf0
```

The ZIP CRC check passed. All 57 entries in its internal `SHA256SUMS` manifest verified. Both scalar source files match the independently supplied source files byte-for-byte (SHA-256):

| File | SHA-256 |
|---|---|
| krakken.c | `4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6` |
| krakken.h | `83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c` |

Manifest verification establishes internal consistency, not external authorship or peer review. The archive includes `THEOREM.md`, the finite arithmetic certificates, the basis matrices, two arithmetic implementations, source audits, the original replay script and an embedded prior degree-871 archive.

### 13.2 — Actual reproduction performed

The supplied `bash reproduce.sh` was executed from the extracted `degree16_close` directory, with no modifications to the source or certificate files. Environment: GCC/G++ 14.2.0, Clang/Clang++ 17.0.0, Python 3.13.5. The run exited successfully (status 0); measured elapsed time was 20.97 seconds in this environment.

The script regenerated and compared its main C/C++ and Python results against the archived reference files. It reported:

| Check | Reproduction result |
|---|---|
| Manifest entries | 57/57 passed |
| Exact local Pressure maximum degree | 111; Python and C++ checks passed |
| High-bit top-degree cancellations and witness coefficients | All 14 checked; passed |
| Distinct-cell lifting columns | 1024 verified; eight matrices of rank 128 |
| Linear prefix rank | 2048 |
| New intermediate degree groups D35–D49 | 240 independent coefficient vectors; all 15 groups passed |
| Coordinate table | All 2048 rows regenerated; 1936 exact labels, 112 ceiling-only labels |
| Original scalar full-round control comparisons | 4096 states per compiler; passed |
| Original scalar local CHI checks | 8,388,608 comparisons; passed |
| Main replay | `PASS complete exact-degree-1443 replay` |

The primary replay also recomputes the local CHI ANF and checks the selected degree-13 coefficient masks by direct subset XOR. The included Python and C++ arithmetic checkers use different implementations of the finite polynomial calculation. The C certificate generators were reproduced with both GCC and Clang.

The older degree-871 archive was integrity-checked as a file but its separate replay script was not executed in this session. The maximum-degree theorem does not require replaying the earlier lower-coordinate classification. Accordingly, the regenerated table's 1936 exact labels should not be interpreted as a fresh end-to-end independent replay of every older coordinate theorem.

### 13.3 — Assessment of the two proof obligations

**Upper bound.** The detailed `THEOREM.md` and supplied arithmetic verifiers address the dependency and cancellation issues identified in Section 12. The finite checks establish the local maximum ceiling of 111 rather than the generic balanced-permutation ceiling of 127. The reported degree-112 candidate contributions for the highest local output bit cancel, and the verifier establishes a matching degree-111 nonzero local coefficient. The independent local CHI maximum is 13. The composition inequality therefore gives the global upper bound of 13 × 111 = 1443. This part alone would not establish equality.

**Attainment.** The separate lifting certificates were also successfully reproduced. They verify the full-rank property for eight matrices constructed from actual degree-13 local CHI coefficients on distinct cells. The reviewed lifting argument uses independent pre-CHI variables and an invertible linear prefix; the distinct-cell condition and the local degree bound exclude contributions from lower-degree terms to the specified top-degree coefficient. Together with the verified nonzero local top-degree coefficient, this establishes the matching lower bound of 1443. No assumption that component degrees multiply exactly is necessary. The proof is an existence certificate rather than a full expansion of the 2048-variable ANF.

**Verdict:** the proof of the vectorial maximum has now been reviewed and its supplied finite certificates successfully reproduced in a separate execution environment. This is a computer-assisted exact result, not a heuristic or statistical estimate. It is not a newly derived independent proof from scratch, formal verification of all verifier code, or external peer review. No defect invalidating the central maximum-degree proof was identified in this review.

### 13.4 — Updated theorem and evidence register

For the pinned scalar Krakken-2048 Abyssal v1 construction, using the unrestricted 2048-bit input and vectorial algebraic degree (maximum coordinate degree), the reproduced result is

\[
\boxed{\deg(R_i)=1443\quad\text{for every individual indexed round}.}
\]

The extension to all eight individual rounds follows because the indexed constants change only the affine output translation. This does not extend to their cumulative compositions.

| Claim | Current evidence classification |
|---|---|
| Local CHI degree = 13 | Exhaustively verified; reproduced |
| Local Pressure maximum degree = 111 | Exact finite certificate; reproduced |
| Individual-round degree <= 1651 | Earlier rigorous, weaker bound; still valid |
| Individual-round degree <= 1443 | Stronger upper bound; reproduced |
| Individual-round degree >= 1443 | Matching attainment proof; reproduced |
| Individual-round degree = 1443 | Computer-assisted exact theorem; locally reproduced |
| Number of maximal-degree coordinates | At least eight certified; total not resolved |
| Full classification of all output masks | Open |
| Cumulative two-round degree = 2047 | Open conjecture |
| Cumulative degrees for rounds 3–8 = 2047 | Open conjecture; persistence not assumed |

The previous conservative bound 1651 is retained for its independent and simpler proof. It is superseded as the strongest individual-round bound by the reproduced exact value 1443, not invalidated. The prior cumulative-round results in Research 16 are outside this archive's replay scope and are not newly certified here. The only universal cumulative upper bound invoked in this addendum is 2047 by bijectivity and balance. No new cumulative-round search, attack analysis, or security-strength claim is made.

### 13.5 — Reproduction record and remaining limitations

The main replay transcript is supplied separately as `KRAKKEN_RESEARCH_21_REPLAY1443.log` (SHA-256 `5957d17d11250b11592226a8fd4a38413bab7fc2d72adc66b047347413fa9baa`). It records this session's execution rather than merely copying the historical archive logs. The archive's main script checks byte equality against reference outputs. Any future change to the source, proof model, or certificate data requires a fresh identity check and verification.

No external reviewer has been contacted. The result describes algebraic degree, not security bits, not all-coordinate saturation, and not the exact cumulative degree after two or more rounds. The saturation conjecture remains a separate, unresolved mathematical question.

*End of Research 21 certificate-reproduction addendum.*


---

## 14. Historical algebraic-degree baseline and continuation register

**Date:** 2026-12-24 (America/Toronto).  
**Purpose:** Consolidate the relevant documented algebraic-degree results before undertaking further Research 21 work. This is a documentary synthesis and evidence inventory, not a new mathematical theorem or a fresh execution of a permutation certificate. The editorial front register and §§1–13 remain preserved as the earlier snapshot; this section supplies the updated baseline. Section 15 is the next unused section.

### 14.1 — Scope, notation and evidence levels

Use the one-based indexed rounds of §1: \(P_r=R_r\circ\cdots\circ R_1\), \(D_r=\deg(P_r)\). Research 16 uses zero-based indexed rounds and calls the cumulative function `F_r`; its `F2` and `F8` correspond to \(P_2\) and \(P_8\). Let \(m(F)=\min_{\beta\ne0}\deg(\beta\cdot F)\), distinguishing the minimum over nonzero output masks from the vectorial maximum \(\deg(F)\). A coordinate bound is neither of these unless the relevant quantifier is established. H159 denotes the fixed valid 159-byte padded-message domain described in the cited ledgers; results on that affine restriction must retain their domain labels. Lower bounds there also imply lower bounds for the corresponding unrestricted function, whereas an upper bound on a restriction does not imply an unrestricted upper bound.

Evidence labels used here:

- **R21-reproduced:** prior local certificate replay documented in §13; no new replay in §14.
- **R21-derived:** mathematical result already derived in §§1–13 for the pinned source.
- **Historical:** result recorded in the indicated earlier ledger, with its original scope; not independently replayed in §14.
- **Open:** exact value or claim remains unresolved in the reviewed records.

The documentary review covers the relevant entries located in Research 02, 16, 19, 20 and 21. It is not a line-by-line audit of all twenty earlier ledgers. The scalar source bytes in the user's new workspace have not been provided or checked during this continuation. All construction-specific entries remain conditional on identity with the cited pinned scalar source. The expected source fingerprints are retained in `reproduce6/SOURCE_MANIFEST.sha256` for verification from the workspace root.

### 14.2 — Consolidated forward and inverse degree register

| ID | Property and domain | Recorded result | Evidence level and reference |
|---|---|---|---|
| R21-B01 | Abyssal S-box, maximum degree | 7 | R21-reproduced, §§3, 12.2, 13 |
| R21-B02 | Full CHI layer, maximum degree | 13 | R21-reproduced, §§3, 13 |
| R21-B03 | Local forward Pressure chain, maximum degree | 111 | R21-reproduced, §13; R16 §§16.21–16.23 |
| R21-B04 | Every indexed scalar round, unrestricted vectorial maximum | 1443 exactly | R21-reproduced, §13.4; R16 -014 |
| R21-B05 | Every indexed scalar round, weaker upper bound | 1651 | R21-derived, §5; retained for its independent argument |
| R21-B06 | Indexed round coordinates | 1936 historical exact labels; 112 ceiling-only; at least 8 attain 1443 | R21 §13.2–13.4; earlier degree-871 archive was not separately replayed there |
| R21-B07 | Every indexed inverse round, unrestricted maximum | 573 ≤ degree ≤ 882 | Historical, R16 §§16.27–16.32; exact unrestricted value open |
| R21-B08 | Cumulative two-round vectorial maximum | 29 ≤ D2 ≤ 2047 | Historical lower bound R16 §§16.24–16.26; R21-derived ceiling §4 |
| R21-B09 | Every cumulative two-round coordinate | Degree ≥28 | Historical, R16 §§16.24–16.25 |
| R21-B10 | Every nonzero cumulative two-round output parity | Degree ≥26 | Historical, R16 §§16.24–16.25 |
| R21-B11 | Intermediate state in round two, after CHI and Butterfly, before Pressure | Maximum degree ≥207 | Historical, R16 §16.26; not an endpoint bound |
| R21-B12 | Cumulative depths 1–8, unrestricted maximum and H159 first-256 projection maximum | Degree ≥27 at each depth | Historical, R16 §16.24; common-depth result, not a minimum mask degree |
| R21-B13 | Every nonzero full-state forward eight-round output parity; H159 digest corollary | Degree ≥20 | Historical, R02 WORK-PERM-R8-FULLSTATE-DEGREE20-033; corroborated by R20 G11-01 |
| R21-B14 | Every nonzero full-state inverse eight-round output parity | Degree ≥16 | Historical, R20 G11-02; strengthens R19 K12-01 floor 15 |
| R21-B15 | Every cumulative unrestricted permutation depth 1–8 | Maximum degree ≤2047 | R21-derived, §4 |

The inverse bound in B07 supersedes the earlier lower bound 447 but does not invalidate the exact restricted-slice results of 438 and 447 in Research 16 §16.27. Research 19 K12-01 records a forward and inverse floor of 15; it remains a valid historical result, not the strongest documented floor for either direction. The 20 and 16 floors quantify all nonzero output parities and cannot be substituted for the maximum degree or for the degree of an individual inverse round.

### 14.3 — Existing two-round coordinate ceilings

Research 16 §§16.27–16.29 also records a finer result for the actual cumulative two-round permutation. Its coordinate classes, classified by the reported upper bound rather than the attained degree, are:

| Upper bound | Number of output coordinates |
|---:|---:|
| 2045 | 528 |
| 2046 | 1232 |
| 2047 | 288 |
| Total | 2048 |

The cited register consequently reports that 1760 coordinates cannot attain 2047, and only the remaining 288 are not excluded by this particular ceiling classification. The recorded upper bounds on the ranks of the degree-2047 coefficient span and the degree-at-least-2046 coefficient span are 288 and 1520, respectively. These are historical certificate-dependent statements; no new rank computation or certificate replay has been carried out here. An upper bound of 2047 does not imply attainment. The exact two-round vectorial degree remains unresolved.

### 14.4 — Evidence reconciliation and provenance

The 1443 theorem has a prior local replay record. The recovered `reproduce6/KRAKKEN_RESEARCH_21_REPLAY1443.log` was checked in this session against the SHA-256 commitment in §13.5; it matches exactly. This verifies transcript identity, not the validity of every underlying proof step, and is not a rerun. The transcript documents 57 successful manifest checks and completion of the historical replay. The separate cumulative and inverse certificates have not been received or executed in this session.

The historical evidence packages identified in Research 16 are:

- `KRAKKEN_RESEARCH_16_DEGREE1443.zip` — exact indexed-round degree (prior replay in §13).
- `KRAKKEN_RESEARCH_16_R2_DEGREE29.zip` — cumulative bounds and common-depth witnesses (§§16.24–16.26).
- `KRAKKEN_RESEARCH_16_INVERSE447_DUAL_R2.zip` — inverse bounds and cumulative coordinate ceilings (§§16.27–16.29).
- `KRAKKEN_RESEARCH_16_INVERSE573.zip` — strengthened unrestricted inverse lower bound (§§16.30–16.32).
- `KRAKKEN_R8_FULLSTATE_DEGREE20_EVIDENCE.zip` and `KRAKKEN_R8_FULLSTATE_DEGREE20_THEOREM_033.md` — earlier full-depth forward floor, as identified in the directory inventory and Research 02.

The Research 20 G11-02 evidence location should be resolved against its original archive and recorded before claiming a replay. The evidence inventory in `reproduce6/evidence/SECTION14_EVIDENCE_REGISTER.md` tracks the distinction between the available transcript and requested historical archives. Archive filenames alone are not proof of identity or correctness.

### 14.5 — Open questions and continuation gate

The immediate research question remains the exact unrestricted vectorial degree of \(P_2\), with 2047 as a conjectured value, not a conclusion. The exact unrestricted inverse indexed-round degree, the remaining coordinate classifications, and the exact degrees at subsequent cumulative depths are also open in the reviewed material. Neither reaching 2047 at depth two nor a large individual-round degree proves persistence of saturation, a minimum mask degree, or a security-strength guarantee.

Before adding new mathematical claims in §15, confirm the scalar source fingerprints, inventory the available historical archives and their integrity commitments, reconcile the source identity and notation in the cited earlier ledgers, and record any differences between the historical and current environments. Review the existing certificate scope and resource requirements before deciding which verification work is proportionate. Record checks that were actually executed separately from proposed work, including negative or incomplete results. Do not silently promote historical results to newly reproduced results.

**Result of §14:** a consolidated, source-referenced baseline, including previously documented inverse and two-round coordinate bounds, and a verified identity check for the recovered replay transcript. No new degree bound, saturation theorem, security estimate, or external peer review is claimed.

*End of Research 21 §14. Continue at §15.*


---

## 15. Independent verification and reproduction of historical algebraic-degree evidence

**Date:** 2026-12-24 (America/Toronto). **Status:** Three complete supplied certificate replays and one documented quick replay passed. No new construction-specific mathematical bound is claimed.

### 15.1 — Research objectives and scope

This continuation reproduces the existing Research 16 certificate artifacts for the pinned scalar construction, in a separate execution environment. The input Research 21 ledger is preserved byte-for-byte as the prefix of this updated file. No new cumulative-degree experiment or saturation proof was undertaken.

### 15.2 — Workspace integrity and source provenance

The supplied ledger SHA-256 is `64651cca1e5e42dff2f6fe9630d2417fa12fc19890f10e9492e0110359baeda7`, matching the prior §14 delivery and the user's reported local Codex audit. The prior §14 delivery manifest passed. All four uploaded ZIPs passed CRC tests, all 114 internal manifest entries passed, and the two embedded scalar files in each archive match the pinned hashes in §2. The local Codex audit was reported by the user; the full local audit transcript and all 21 local ledger files were not independently inspected here. The sandbox copies and archive hashes are documented in `reproduce6/logs/SECTION15_INTEGRITY.txt`.

### 15.3 — Historical theorem inventory

The four supplied archives correspond to R16-ALG-R1-EXACT1443-014, R16-ALG-R2-CUBE29-015, R16-ALG-INVERSE447-DUAL-R2-016 and R16-ALG-INVERSE573-AFFINE-RANK-017. The other historical claims in §14 retain their prior classifications unless specifically covered by these runs.

### 15.4 — Certificate archive verification

| Archive | SHA-256 |
|---|---|
| `KRAKKEN_RESEARCH_16_DEGREE1443.zip` | `e318f7dadfe3904c0eb18fdb2c7133653c1c5237f513a1951cfb08f93a305bf0` |
| `KRAKKEN_RESEARCH_16_INVERSE447_DUAL_R2.zip` | `95c2f6f1f6b5fb91b94474249ea015b98c343d24695bc4d28e6261b538d8f276` |
| `KRAKKEN_RESEARCH_16_INVERSE573.zip` | `d846d810d217a0dd13d1c56a3f7ac82d4afbf763be90e18285a03ea30594c20d` |
| `KRAKKEN_RESEARCH_16_R2_DEGREE29.zip` | `8573baf951ca872ac2fe2367c973336397b0d0cbe4ed26b1c16fe4eeb613839f` |

### 15.5 — Reproduction results

| Archive suffix | Replay | Manifest | Wall time (s) | Max RSS (KiB) | Exit | Evidence |
|---|---|---:|---:|---:|---:|---|
| `DEGREE1443` | Complete | 57/57 | 32.93 | 131288 | 0 | [Transcript](reproduce6/logs/SECTION15_degree16_close.log) |
| `INVERSE447_DUAL_R2` | Complete | 19/19 | 6.46 | 97292 | 0 | [Transcript](reproduce6/logs/SECTION15_degree16_inverse.log) |
| `INVERSE573` | Complete | 13/13 | 66.14 | 95628 | 0 | [Transcript](reproduce6/logs/SECTION15_degree16_inverse_next.log) |
| `R2_DEGREE29` | Quick | 25/25 | 11.79 | 105496 | 0 | [Transcript](reproduce6/logs/SECTION15_degree16_r2.log) |

The supplied full scripts for -014, -016 and -017 completed successfully; -015 was run in its documented quick mode. All four actual execution transcripts are preserved. The -014 replay reproduced the maximum degree 1443 certificate, local degree 111, 8,388,608 local CHI comparisons and the original full-round controls. The -016 replay reproduced the exact restricted inverse degrees 438 and 447 and the coordinate ceiling classification in §14.3. The -017 replay reproduced the degree-573 restricted witness. The -015 quick replay checked smaller original-source evaluations and archived large coefficient data, not a fresh enumeration of the full 28D/29D or 27D families.

### 15.6 — Mathematical consistency assessment

The supplied evidence retains the same quantifiers and source identity as §14. In particular, degree 573 is an inverse-round lower bound on the unrestricted domain, not an exact unrestricted degree; 882 remains the supplied upper bound. Coordinate ceilings are not attained degrees. The existing cumulative degree bounds cannot be upgraded to exact saturation. The fresh replay does not constitute a new proof from scratch or a full formal audit of every verifier.

### 15.7 — Updated evidence register

| Result | Current evidence classification |
|---|---|
| Indexed-round maximum degree 1443 | Complete supplied certificate replay passed again |
| Inverse-round degree bounds 573–882 | Complete supplied certificate replays passed |
| Two-round coordinate ceiling classes | Complete supplied duality certificate replay passed |
| Two-round degree floors 29/28/26 | Historical large certificates; fresh quick replay and archived data checks passed |
| Common-depth degree floor 27 | Historical; no fresh large enumeration |
| Eight-round parity floors 20/16 | Historical; respective archives not replayed here |
| Cumulative two-round saturation | Open |

See `reproduce6/evidence/SECTION15_EVIDENCE_REGISTER.md` and `SECTION15_THEOREM_CROSSWALK.md` in the same evidence directory.

### 15.8 — Unresolved questions and limitations

The full two-round large replay and common-depth enumeration were deferred under conservative runtime limits. The nested earlier degree-871 archive was not separately replayed. There has been no external peer review, new exhaustive whole-domain experiment or general proof of security. The exact unrestricted inverse degree, exact cumulative degree at depth two and saturation persistence remain open.

### 15.9 — Research readiness assessment

The existing four archives now have fresh recorded replay results at the specified scopes. This strengthens the reproducibility record but does not settle any new saturation question. Section 16 is not begun in this entry.

### 15.10 — Reproducibility and integrity closeout

Environment, resource limits and timings are in `reproduce6/logs/SECTION15_EXECUTION_SUMMARY.md`. The archive inputs remain unchanged and their extracted internal manifests passed after replay. The new evidence package includes `reproduce6/SECTION15_MANIFEST.sha256` covering its new evidence and logs; the updated ledger fingerprint is recorded separately in `reproduce6/logs/SECTION15_LEDGER_SHA256.txt`. The historical ledger prefix is byte-identical to the uploaded version. Existing §14 evidence is not replaced by this incremental package.

*End of Research 21 §15. Continue at §16.*

---

## 16. General mathematical bounds for algebraic degree under permutation composition

**Date:** 2026-12-26 (America/Toronto). **Status:** Literature-backed theoretical review and exact small-domain sanity checks completed. No new construction-specific degree certificate or saturation theorem is claimed.

### 16.1 — Objective and input baseline

This section reviews general composition inequalities and their limitations, preserving the distinction between a theorem concerning arbitrary Boolean permutations and an exact result for the pinned scalar construction. The renamed temporary workspace is `~/research21/`; reproducibility files remain under `reproduce6/`. The official research archive is outside this working copy and has not been changed.

The supplied §15 workspace was received as `researc21-workspace-section-15-completed.tar.gz`. All 21 listed source, historical evidence and reference checksum checks passed in a separate workspace. The input ledger is 56,406 bytes with SHA-256 `703317312cbcc7a5f4bb05d67253d83eb370c6c986358a48a862700aaf74a04f`, matching the §15 ledger fingerprint record. The earlier 50,193-byte ledger backup is an exact prefix. All 46 original regular files are inventoried; the only original file changed by this delivery is the ledger, by append only. The user-reported local checks are separate from the fresh workspace audit.

### 16.2 — Literature and scope of review

The primary reference is Christina Boura and Anne Canteaut, *On the Influence of the Algebraic Degree of F⁻¹ on the Algebraic Degree of G ∘ F*, IEEE Transactions on Information Theory 59(1), 691–702 (2013), DOI `10.1109/TIT.2012.2214203`. The author-hosted published PDF was consulted, with the formulae on printed pp. 693–694 visually checked. Corollaries 3.2 and 3.3 are especially relevant to the present theoretical questions. The review does not assume hypotheses for more specialized results, such as a parallel concatenation of smaller permutations. Further literature entries are identified in `reproduce6/references/SECTION16_LITERATURE.md`; those entries are bibliographic context, not a claim of exhaustive literature coverage or verification of all their theorems.

### 16.3 — General bounds and hypotheses

Let \(F:\mathbb F_2^n\to\mathbb F_2^n\) be a permutation, \(G:\mathbb F_2^n\to\mathbb F_2^m\) a vectorial function, and let \(d=\deg F\), \(e=\deg F^{-1}\), \(t=\deg G\), \(c=\deg(G\circ F)\). Assume \(n\ge2\); the convention for constants is degree zero. ANF substitution and the identity \(G=(G\circ F)\circ F^{-1}\) give the two-sided elementary inequality

\[
\left\lceil\frac{t}{e}\right\rceil\le c\le dt.
\]

A stronger inverse-sensitive ceiling in Boura–Canteaut, Corollary 3.2, is equivalently written in integer form as

\[
 c\le n-\left\lceil\frac{n-t}{e}\right\rceil.
\]

A self-contained proof of this general inequality is provided in `reproduce6/proofs/SECTION16_GENERAL_DEGREE_REVIEW.md`. For a balanced outer permutation, the universal ceiling \(n-1\) also applies. The inverse-sensitive inequality improves that ceiling only when \(n-t>e\). An independently justified **upper** bound on inverse degree may be used conservatively in place of \(e\); a lower bound cannot be used as if it were an upper bound. Equality in any of these upper bounds is not established by the inequality itself.

### 16.4 — Interpretation of the existing Research 21 record

The prior ledger already separates exact individual-round degree, inverse degree intervals, cumulative lower bounds and coordinate ceilings. The existence of general inverse-sensitive composition bounds explains why both forward and inverse degree information can be mathematically relevant. The present record does not settle the exact cumulative two-round degree through such a bound, and the generic inequality provides no automatic attainment argument. No existing lower bound is reclassified as an exact value and no historical coordinate ceiling is interpreted as an attained degree. The evidence statuses of §15 are retained without promotion.

In particular, the two-round saturation conjecture remains open. The previously stated universal ceiling of 2047 remains a ceiling, not a measurement of the cumulative function.

### 16.5 — Degree growth and maximality are logically separate

Boura–Canteaut, Corollary 3.3, gives the general equivalence \(\deg F=n-1\iff\deg F^{-1}=n-1\). It concerns the same bijection in both directions, not a sequence of different bijections. There is no general rule that successive compositions preserve degree or preserve maximality.

As a purely abstract example, let \(A(a,b,c)=(a+bc,b,c)\) and \(B(a,b,c)=(a,b+ac,c)\) over \(\mathbb F_2\). Both have degree two and are involutions. The pair \(A,A\) composes to degree one, while \(A,B\) (with \(B\) applied second) composes to degree two. Identical individual forward and inverse degrees therefore need not determine the composed degree. This example is not a model of Krakken and proves no property of the pinned implementation.

### 16.6 — Exact abstract sanity checks

The new standalone Python checker uses XOR Möbius transforms of three-bit truth tables. All 40,320 three-bit permutations passed the balance ceiling and forward/inverse maximal-degree equivalence tests. The checker evaluated 161,280 compositions with four fixed scalar outer functions, then 768 additional compositions with three fixed toy permutations and every scalar truth table (these test families overlap). All relevant elementary and inverse-sensitive inequalities passed. The two explicit involution examples also passed.

These are small-domain consistency checks of general mathematical statements, not an exhaustive check over all large-domain permutations and not a substitute for their proofs. Neither the scalar construction nor its historical certificate scripts was executed in §16. See `reproduce6/experiments/section16/check_generic_degree.py` and `reproduce6/logs/SECTION16_GENERIC_CHECKS.txt`.

### 16.7 — Evidence classification and continuation

| Item | Classification |
|---|---|
| Input ledger and historical manifests | Fresh provenance and integrity verification |
| Elementary and inverse-sensitive degree inequalities | General mathematical derivation; primary literature checked |
| Forward/inverse maximality equivalence | Published general result; finite sanity check |
| Nonmonotonicity example | Explicit general counterexample; exactly checked |
| Previous construction-specific results | Unchanged evidence status from §15 |
| Exact cumulative degree and persistence | Unresolved |

Section 17 remains the next unused section. Its proposed scope is an assessment of the saturation conjecture and its evidentiary status; Section 18 is reserved for the logically separate persistence question. Neither is begun here. An unresolved result is acceptable. No bit-security inference or external peer review is claimed.

### 16.8 — Reproducibility closeout

The public-facing supporting records are listed in `reproduce6/SECTION16_MANIFEST.sha256`; source and historical manifests remain unchanged. The §16 ledger hash is recorded separately in `reproduce6/logs/SECTION16_LEDGER_SHA256.txt`. The baseline audit preserves the original byte count and all original file fingerprints; the private local handoff document is outside the public evidence manifest.

**Result of §16:** a verified general-mathematics review, an independently written derivation of the inverse-sensitive ceiling, explicit nonmonotonicity examples and exact toy-domain consistency checks. No new Krakken-specific bound, saturation proof, or security-strength claim is established.

*End of Research 21 §16. Continue at §17.*


---

## 17. Assessment of the two-round saturation conjecture

**Date:** 2026-12-26 (America/Toronto). **Status:** Evidence assessment and general mathematical illustration complete; exact cumulative degree remains open.

### 17.1 — Scope and verified starting point

The §16 delivery is the starting archive `research21-workspace-section-16-completed.tar.gz`. Its active ledger has 64,150 bytes and SHA-256 `a15193f8d16a1244102c20097f155f6a4c7a3fb1ab96632fea28c44ee11770c6`. The 29 historical source/evidence/reference manifest entries and separate §16 ledger hash passed fresh verification. The §14 and §15 ledger checkpoints are preserved as exact prefixes. The author also reported a successful local execution of the §16 generic checker; a separate execution in the current workspace produced byte-identical output to its archived log. The private handoff is updated separately and remains excluded from public evidence.

### 17.2 — Exact question and evidence required

Retain the notation of §1: \(P_2=R_2\circ R_1\) and \(D_2=\deg(P_2)\). The depth-two part of the conjecture asserts \(D_2=2047\). Since \(P_2\) is a permutation, the universal ceiling established in §4 applies. The missing logical obligation is attainment of this ceiling, not another derivation of the ceiling. A proof of a smaller unrestricted upper bound would disprove the conjecture; an inconclusive result establishes neither truth nor falsity. The separate persistence assertion concerns depths three through eight and does not follow automatically from the depth-two claim.

### 17.3 — Assessment of the existing record

| Existing fact | What it establishes | What it does not establish |
|---|---|---|
| Exact individual-round maximum, §13 and §15 | Degree of each indexed round | Degree of their composition |
| Cumulative lower bound, §14 B08 and §15 | Historical lower bound 29; quick replay scope | Attainment of 2047 |
| Coordinate and mask floors, §14 B09–B10 | Historical lower bounds with stronger quantifiers | Exact maximum |
| Intermediate checkpoint, §14 B11 | A historical intermediate lower bound | The same bound at the endpoint without additional justification |
| Coordinate ceilings, §14.3 and §15 | Upper bounds for the reported classes | Actual degrees of the unexcluded coordinates |
| General composition inequalities, §16 | Bounds under their stated hypotheses | Attainment of an upper bound |

No entry in this table is promoted to a stronger evidence class. The existing unrestricted maximum interval remains 29–2047, with the historical lower-bound replay limitation explicitly retained. The exact unrestricted inverse indexed-round degree remains open and is not the inverse degree of the cumulative two-round permutation. Section 16's forward/inverse maximal-degree equivalence does not establish either direction of maximality in the absence of an attainment proof for the composite function. Degree values cannot be interpreted as security bits.

### 17.4 — A separate abstract counting result

Let \(F\) be a fixed non-affine permutation on three binary variables. There are \(8!=40,320\) permutations in this domain; the affine group has \(8(8-1)(8-2)(8-4)=1,344\) elements. The remaining 38,976 permutations are of maximum degree two. The mapping \(G\mapsto G\circ F\) is a bijection on the set of permutations. A composite is affine exactly when \(G=H\circ F^{-1}\) for an affine permutation \(H\). Every such \(G\) is non-affine, because otherwise \(F=G^{-1}\circ H\) would be affine. Hence, among the 38,976 maximal-degree choices for the outer permutation, exactly 1,344 give a degree-one composite and 37,632 give a maximal-degree composite. An affine outer permutation always preserves non-affinity of the composite.

The group argument applies to any fixed nonlinear three-bit inner map; the simplification equating nonlinear and maximal-degree maps is special to dimension three. In larger dimensions, non-affine does not imply maximal degree. This is an abstract counting theorem, not a statement about the pinned construction or a probability estimate for any designed round function. It illustrates that maximal degree of both factors allows either attainment or loss of maximality under composition.

### 17.5 — Fresh finite checks and limitations

A standalone standard-library checker enumerates all 40,320 outer permutations for each of two fixed nonlinear three-bit inner permutations (one an involution and one not). It verifies the stated affine count and degree classifications over 80,640 compositions. All checks passed; see `reproduce6/experiments/section17/check_generic_saturation.py` and `reproduce6/logs/SECTION17_GENERIC_CHECKS.txt`. The general counting argument is separate from these finite tests; no enumeration of all pairs is claimed. The §16 checker also passed a fresh regression with identical output. Neither checker executes Krakken source code or the historical mathematical certificates. No new construction-specific degree bound, witness, counterexample, or large-domain search is reported here.

### 17.6 — Verdict and continuation

The depth-two saturation conjecture is **open**, not disproven and not established. The previous exact individual-round theorem and historical cumulative evidence remain valid at their recorded scopes. The new abstract example strengthens the logical distinction between component maximality and composition maximality, without resolving the conjecture for Krakken. Section 18 remains the next unused section and concerns persistence as a separate mathematical and evidentiary question. No external peer review or general security conclusion is claimed.

### 17.7 — Evidence preservation and reproducibility

The supporting note, checker, actual outputs, evidence register, public input inventory and preservation audit are under `reproduce6/`. The public supporting manifest is `SECTION17_MANIFEST.sha256`; the current ledger checkpoint is in `logs/SECTION17_LEDGER_SHA256.txt`. The previous 64,150-byte ledger is preserved verbatim as a prefix. Historical manifests and all previous public supporting files remain unchanged. Only the active ledger and the private handoff are intentionally updated among existing files. The earlier checkpoint hashes must be checked on their corresponding ledger prefixes, not on the longer current file.

*End of Research 21 §17. Continue at §18.*


---

## 18. Saturation persistence: general mathematical review

**Date:** 2026-12-26 (America/Toronto). **Status:** general review complete; construction-specific persistence remains unresolved.

### 18.1 — Baseline and scope

The previously delivered §17 workspace is the starting point; no new local directory snapshot was supplied. Its ledger is 70,567 bytes, SHA-256 `1b61af721474939c9175511418595b16d5551ee2cb1add11dc026d0e26582b48`. All 37 historical source, evidence and reference manifest entries and the separate §17 ledger checkpoint were verified. The author reported a successful local §17 generic check (80,640 compositions); fresh local regressions in this environment reproduced both §16 and §17 outputs exactly. The present section addresses the general logic of degree persistence, not a new construction-specific computation.

### 18.2 — Attainment versus persistence

The conjecture in §9 has a depth-two assertion and distinct assertions at later depths. The former remains open after §17. Even if attainment at depth two were independently established, persistence would need its own justification. A general result about one bijection and its inverse is not a theorem about a sequence of indexed compositions. The preceding sections' mathematical examples already exclude an unconditional rule of monotonicity. We retain the exact scope and evidence labels of §§13–17, including the quick rather than full replay of the historical cumulative lower-bound archive.

### 18.3 — Affine invariance

For any vectorial Boolean function \(F\), and invertible affine input/output maps \(A,B\) of appropriate dimensions, the degree of \(B\circ F\circ A\) equals that of \(F\). Affine substitution cannot increase the ANF degree, and the inverse affine substitutions give the converse inequality. This standard fact is recorded in Carlet, *Boolean Functions for Cryptography and Coding Theory*, §2.2, p. 57; see the §18 literature record. It is a sufficient preservation condition only under the stated affine hypotheses, not a general rule for nonlinear composition.

### 18.4 — Abstract periodicity of the degrees of powers

For a fixed permutation \(F\) of a finite binary vector space of dimension at least two, let \(m\) be its order and let \(k\) be the smallest positive exponent such that \(F^k\) is affine. Such an exponent exists because \(F^m\) is the identity. The exponents for which a power lies in the affine subgroup form an additive subgroup of the integers, hence are exactly the multiples of \(k\), with \(k\mid m\). Affine invariance yields \(\deg(F^{j+k})=\deg(F^j)\). Since a degree-one permutation is exactly an affine permutation, no smaller positive period is possible (apply the putative period at exponent zero). Thus \(k\) is the least positive period of the degree sequence. In dimension at least three, permanent maximal degree for every sufficiently large exponent of a fixed permutation is impossible because the affine-return powers recur. This is an elementary general observation, not a claim of novelty or a prediction about any finite indexed construction. Its hypotheses concern repeated powers of one fixed map and do not establish loss of maximality within a prescribed number of compositions of different maps.

### 18.5 — Abstract examples and exact finite checks

On eight abstract points, a transposition and a three-cycle have degree two because each is non-affine (their fixed-point counts are six and five, respectively, which cannot be the cardinalities of nonempty affine subspaces) and the universal degree ceiling is two. Their degree sequences for exponents zero through six are, respectively, \(1,2,1,2,1,2,1\) and \(1,2,2,1,2,2,1\). These illustrate both loss of maximality and a finite run of maximality followed by loss.

The independent standard-library checker verifies all 40,320 three-bit permutations and 299,223 permutation/exponent residues over their complete individual power cycles. It checks the affine-return classification and degree periodicity, both explicit examples and 5,376 affine left/right compositions with the examples. The proof is independent of the finite tests; these counts do not imply a probability or an analogous result for a designed permutation. See `reproduce6/experiments/section18/check_generic_persistence.py` and `reproduce6/logs/SECTION18_GENERIC_CHECKS.txt`. No production source or historical certificate was executed in §18.

### 18.6 — Evidence reconciliation and verdict

| Question | Status after §18 |
|---|---|
| General affine degree preservation | Established theorem; proof and source checked |
| Degree periodicity for powers of a fixed finite permutation | Elementary general proof; toy-domain checks passed |
| Exact depth-two degree | Open |
| Persistence of maximality at depths three through eight | Open; not implied by earlier results |
| Historical certificate evidence | Unchanged from §15; quick-replay limitation retained |

No construction-specific upper or lower bound is added, and neither saturation nor its failure is established at any unresolved depth. No bit-security conclusion or external peer review is claimed.

### 18.7 — Reproducibility closeout

The previous ledger and all historical public supporting files remain preserved. The §18 supporting manifest is `reproduce6/SECTION18_MANIFEST.sha256`; the current checkpoint hash is in `reproduce6/logs/SECTION18_LEDGER_SHA256.txt`. The private handoff is updated separately, excluded from public evidence, and must not be published. The next section is §19, evidence reconciliation and verification, followed by §20 final assessment. Earlier whole-ledger hashes identify historical prefixes and should not be checked against the longer current file.

*End of Research 21 §18. Continue at §19.*


---

## 19. Evidence reconciliation and final verification

**Date:** 2026-12-26 (America/Toronto). **Status:** documentary reconciliation and regression checks complete; no change to construction-specific mathematical claims.

### 19.1 — Starting checkpoint and scope

This section uses the previously delivered §18 archive `research21-workspace-section-18-completed.tar.gz`, SHA-256 `c7223f53942c22b31959bfe7081b15331cacebaba7384a8164eb0979cea63408`. No new snapshot of the author's local directory was supplied. The author reported a successful independent §18 generic checker run with the expected 40,320 permutation, 299,223 exponent-residue and 5,376 affine-composition counts. That report is separate from the fresh regression executions documented below. The original §18 ledger is 76,391 bytes, SHA-256 `1227c7ac0449bb12b78bc83768df83f5bbe5e1188fed9d66b827463aca1eb41d`.

### 19.2 — Integrity and historical ledger commitments

All 47 historical source, evidence and reference manifest entries pass. The §14 backup is byte-identical to the first 50,193 bytes of the current ledger. The historical numbered sections 1–18 occur exactly once and in order. All four historical ZIP archives pass fresh CRC checks, without executing their contents. The following five ledger checkpoint commitments were checked directly on the corresponding prefixes:

| Section | Bytes | SHA-256 |
|---|---:|---|
| 14 | 50,193 | `64651cca1e5e42dff2f6fe9630d2417fa12fc19890f10e9492e0110359baeda7` |
| 15 | 56,406 | `703317312cbcc7a5f4bb05d67253d83eb370c6c986358a48a862700aaf74a04f` |
| 16 | 64,150 | `a15193f8d16a1244102c20097f155f6a4c7a3fb1ab96632fea28c44ee11770c6` |
| 17 | 70,567 | `1b61af721474939c9175511418595b16d5551ee2cb1add11dc026d0e26582b48` |
| 18 | 76,391 | `1227c7ac0449bb12b78bc83768df83f5bbe5e1188fed9d66b827463aca1eb41d` |

The §16, §17 and §18 input inventories also pass, respectively 46, 56 and 65 entries, including each ledger at its appropriate historical prefix (167 checks in total, with overlapping paths). These inventories confirm preservation relative to the recorded baselines, not independent authorship or proof correctness. Earlier whole-ledger hash records remain historical and must not be compared directly with the longer file.

### 19.3 — Evidence reconciliation

The consolidated evidence register at `reproduce6/evidence/SECTION19_EVIDENCE_REGISTER.md` retains the quantifiers, domains and replay limitations of §§14–18. Section 15's three complete supplied replays and one quick replay remain the governing reproduction record. The quick replay is not a full fresh 28D/29D or common-depth 27D enumeration; the nested prior degree-871 archive and the separate historical eight-round parity-floor evidence were not independently replayed in this campaign. A recorded exact restricted degree is not an exact unrestricted degree. The reported coordinate ceilings are upper bounds, not attained degrees, and the historical intermediate lower bound is not substituted for an endpoint lower bound. The documentary counts 528 + 1232 + 288 = 2048 and 528 + 1232 = 1760 were checked arithmetically only.

The §16–18 general arguments and finite checks have abstract mathematical scope; they cannot settle the exact cumulative Krakken degree. No change to the conjecture status, no new construction-specific degree bound, and no security-strength conclusion are claimed in §19.

### 19.4 — Fresh regressions and reproducibility

The new standard-library `reproduce6/experiments/section19/check_evidence.py` checks the historical manifests, five prefixes, original backup, prior inventories, section sequence, ZIP CRCs and documentary arithmetic. It passes; its actual output is in `logs/SECTION19_EVIDENCE_CHECKS.txt` relative to reproduce6. Separate fresh executions of the generic §16, §17 and §18 checkers returned status zero, with byte-identical outputs relative to their respective archived reference logs. The new regression transcripts are stored separately. No production source or historical certificate program was executed, no external literature was rechecked and no external peer review occurred in this section.

### 19.5 — Publication-readiness issues

The §14 README is an immutable historical scaffold, including the previous path `~/research/`. The current path is `~/research21/`; the §19 verification guide and private handoff supply the current commands. The §15 execution summary contains relative transcript links that should be corrected in a separately identified editorial publication copy if desired. Its actual logs are present. The two §15 evidence documents have identical tables and body text but different headings, so they must not count as independent corroboration. Intermediate historical end markers remain intentional. These minor editorial issues do not cause checksum failures and are not silently repaired in the hashed record.

The full private workspace must not be published as-is: it contains RESTORE.md and a local backup. Historical input inventories include the backup, so public packaging needs an explicit verification-scope note or separate public verifier. A publication-only editorial copy, if requested, must be clearly distinguished from this preserved raw ledger. The official local archive and remote repository are not modified here.

### 19.6 — Closeout and continuation

The evidence reconciliation is complete within the supplied workspace. All previous non-handoff files except the active ledger are unchanged, and the previous ledger is an exact prefix. The new evidence manifest and separate current ledger hash identify this checkpoint. The private RESTORE.md is updated separately and excluded from the new evidence manifest. Section 20 remains the final planned mathematical assessment and publication-readiness review. The exact cumulative degree and saturation persistence may remain unresolved at the close of this campaign.

*End of Research 21 §19. Continue at §20.*


---

## 20. Final mathematical assessment and research closeout

**Date:** 2026-12-26 (America/Toronto). **Status:** completed research campaign; open conjectures explicitly retained. **Scope:** pinned scalar Krakken-2048 Abyssal v1, unrestricted permutation degree unless otherwise stated. This section consolidates recorded results and verifies the archival record; it performs no new construction-specific experiment, certificate replay, or external peer review.

### 20.1 — Provenance and final scope

The input is the previously delivered `research21-workspace-section-19-completed.tar.gz`, SHA-256 `6a04e3dd8bcbe1def8c89510b9bbfb77e9fc3c81f94f9f8cf95d2ee705b56a71`. The input ledger has 82,386 bytes, SHA-256 `900be5a825290e8f2e373840232c63999e8f2f686e46417e8e019926c7d944ac`. The author reported a successful local §19 checker run; the supplied output agrees with the archived scope and counts. A fresh verification of the input source, historical evidence and reference manifests (57 entries), §19 ledger fingerprint and §19 documentary checker also passed here. No additional snapshot of the author's local directory was supplied. The official archive and remote repository have not been modified.

### 20.2 — Governing mathematical conclusions

The principal exact theorem recorded by this research is the indexed individual-round vectorial degree

\[
\deg(R_i)=1443\qquad(i=1,\ldots,8).
\]

This is the computer-assisted theorem documented in §§13 and 15, for the pinned scalar source. The upper bound and attainment are logically distinct obligations; the recorded complete supplied replay supports both. The local CHI and Pressure maxima are respectively 13 and 111. The earlier independent ceiling 1651 remains a valid weaker theorem. None of these assertions says that every output coordinate has degree 1443, or that the degree of any cumulative composition is 1443. The theorem concerns a mathematical property, not a security level. The original coordinate classification includes inherited evidence that was not independently replayed in full.

The cumulative functions are permutations and therefore obey the universal degree ceiling 2047 (§4). The historical cumulative lower bounds and inverse-degree bounds retain their precise domains and evidence qualifications. No new bound is inferred at closeout.

### 20.3 — Final quantitative evidence register

| Recorded property | Result | Governing evidence and qualification |
|---|---|---|
| S-box and CHI maximum degrees | 7 and 13 | Exact local computations; §§3, 12–13 |
| Local Pressure maximum | 111 | Supplied complete certificate replay; §§13,15 |
| Each individual indexed forward round, vectorial maximum | 1443 exactly | Computer-assisted theorem, supplied complete replays; §§13,15 |
| Individual-round coordinates | 1936 historical exact labels, 112 ceiling-only labels; at least eight attain 1443 | Table regenerated; inherited degree-871 archive not separately replayed; not a new complete coordinate classification |
| Individual indexed inverse-round maximum | 573–882 | Complete supplied replays recorded in §15; exact unrestricted value open |
| Cumulative two-round vectorial maximum | 29–2047 | Historical lower bound with §15 quick replay; universal upper bound §4 |
| All cumulative two-round coordinates / nonzero masks | At least 28 / 26 | Historical floors, §15 quick replay only |
| Intermediate second-round checkpoint | At least 207 | Historical intermediate lower bound, not an endpoint bound |
| Common-depth maximum floor | At least 27 | Historical result; no full fresh large enumeration |
| Every nonzero eight-round output parity, forward / inverse | At least 20 / 16 | Historical R02/R20 evidence outside §15 replay scope |
| Two-round coordinate upper-bound classes | 528 at ceiling 2045, 1232 at ceiling 2046, 288 at ceiling 2047 | Supplied duality replay, §15; ceilings rather than attained values |
| Universal cumulative ceiling | 2047 | Mathematical derivation, §4 |

The detailed reconciled register is §19 and `reproduce6/evidence/SECTION19_EVIDENCE_REGISTER.md`. The table above is a summary of the record, not a new independent validation of its mathematical claims. Section 15 documents three complete supplied replays and one quick replay. A quick replay of archived data and smaller controls is not a fresh enumeration of the large historical input families. Historical exact restricted inverse values must not be presented as exact unrestricted degrees.

### 20.4 — Conclusions of the general mathematical review

Sections 16–18 establish or review general degree-composition inequalities, the forward/inverse maximal-degree equivalence, affine invariance, an exact counting result in dimension three, and a periodicity observation for powers of a fixed finite permutation. The mathematical proofs and finite checks serve different purposes: the proofs justify their stated general propositions; the exhaustive small-domain checks illustrate and test those propositions in their finite scope. Neither the small-domain examples nor the literature alone determines the cumulative degrees of this construction. No claim of novelty of the general observations is made. Sections 19–20 add documentary audit evidence, not new algebraic-degree results.

### 20.5 — Disposition of the conjectures

The hypothesis in §9 remains open, including both attainment at depth two and persistence at depths three through eight. These are separate mathematical assertions. The available record neither proves nor disproves either assertion. The exact unrestricted indexed inverse-round maximum, full coordinate/mask classification, and exact cumulative degrees beyond depth one are also unresolved. An unfinished conjecture is a scientifically legitimate result of the inquiry; completion of the ledger is an administrative and evidentiary milestone, not its resolution. No inference about a number of security bits, collision resistance, encryption security, or a general security proof follows from the degree record alone.

### 20.6 — Reproducibility and archive integrity

The final checker `reproduce6/experiments/section20/check_closeout.py` extends the earlier documentary audit to the §19 checkpoint and input inventory, all 20 ordered section headings, the complete final ledger hash and the final end marker. It checks the §20 input inventory at the prior ledger prefix, preserving the historical byte record. Its output and the §19 regression transcript are preserved under `reproduce6/logs/`. The prior manifests are unchanged; the final evidence manifest is `reproduce6/SECTION20_MANIFEST.sha256`. The final ledger hash is stored separately in `reproduce6/logs/SECTION20_LEDGER_SHA256.txt` to avoid self-referential hashing. The §20 manifest is verified separately after generation. The private handoff is not part of the public evidence manifest.

Checksum and CRC checks establish identity relative to commitments, not external authenticity or theorem correctness. The previous replays and their limitations are retained as recorded; no historical certificate program or production implementation was executed in §20. The final audit is reproducible with Python's standard library and the original workspace files. See the closeout guide for commands and the scope of each verification.

### 20.7 — Publication readiness and preservation decision

The preserved ledger and evidence are ready for the author's final editorial and publication review, with the limitations above. The older end markers, obsolete scaffold instructions, duplicated historical evidence text and relative transcript link issues identified in §19 are intentionally retained to preserve prior hashes. The final marker below is the definitive end of the append-only ledger. A new editorial version, if wanted, must have its own identity and preserve the raw original separately. The full working archive is private, not a public release package. `RESTORE.md` must be excluded from public distribution. The original §14 backup is required by historical inventory verification, so an eventual reduced public package must either retain that historical snapshot explicitly or document its different verification scope. No publication or upload has been performed.

### 20.8 — Final verdict

Research 21 is complete as the planned twenty-section research and reproducibility record. Its principal exact result is the individual-round maximum degree 1443 for the pinned scalar construction, supported by the recorded supplied certificate reproductions; its central cumulative saturation question remains open. The final record separates exact results, bounds, restricted results, historical evidence, general mathematical arguments, documentary integrity and conjectures. No unresolved result is silently promoted, and no external peer review or broader security assurance is claimed.

**END OF KRAKKEN RESEARCH 21**
