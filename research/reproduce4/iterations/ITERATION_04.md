# Iteration 04 | Independent verification and domain characterization

## Executive summary

The restricted 159-byte family of K03-02 has **exact first-round affine difference dimension 1957**. The missing constraint is equality of output bit 1887, outside the rate. All 91 independent equations are coordinate equations. The later full-rank certificates and the unrestricted two-round rank-486 support calculation reproduce independently. The latter also yields six constraints when only 144 output bytes are available. The byte substitution is exactly inversion in the diffusion field followed by a circulant binary map and translation. No result establishes a full hash break.

Throughout, bits, bytes and lanes are numbered from zero, low bit first. Hash statements assume the supplied scalar code on a little-endian host with valid buffers, positive output lengths and common prior state where specified. L, C, B denote the prefix through pi, paired chi and butterfly, respectively. Round numbers in prose start at one. See krakken.c lines 154–362. All reduced observations are modeled with the rounds entry point. Production absorption and squeezing always use eight rounds.

## K04-01 | Exact finite substitution certificate and analytical classification

Use GF(256) modulo 0x11d, with the coefficient of degree zero in bit zero. Write I(0)=0 and I(x)=1/x otherwise. With 8-bit left rotation R, define D=1+R+R^4 over the binary vector space. Then for every byte

    S(x) = 0xa5 XOR D(I(x)).

experiments/field04.py constructs inverses by exhaustive multiplication and verifies the equality on all 256 entries of krakken.h. The basis images of D in decimal are 19,38,76,152,49,98,196,137. D is invertible since both S and I permute the bytes. Equivalently its polynomial is coprime to (X+1)^8 since it evaluates to one at 1. No field scalar realizes D. The only field multipliers commuting with D are zero and one, by testing all 256 scalars on all bytes. In particular the inverse field coincides with that of M, but moving D through arbitrary M coefficients is invalid.

For reproducibility the search also used F=S XOR S(0) and G=F inverse. For nonzero distinct x,y, G(F(x) XOR F(x XOR y)) XOR x equals x²/y under the certified formula. Set the exceptional x=0 and x=y values directly to 0 and y for y nonzero. This recovers squaring at y=1 and allows multiplication via square roots and reciprocals. Testing power bases from roots of the field modulus produced eight passing representations. This search is auxiliary. The direct table comparison is decisive and no classification of all possible affine equivalences is claimed.

For any nonzero input XOR a, output XOR D(I(a)) is attained at 0,a and at x=at with t²+t+1=0. To see this, the derivative away from 0,a is D(a/(x(x+a))). The quadratic has two roots in this field (the nonidentity cube roots of unity since 3 divides 255). Every other output has at most two preimages by the same quadratic argument. This explains the exceptional count-four structure in K01-03. The script also checks all 255 exceptional counts. Cost is O(256²) byte operations for the principal table checks, excluding constant-width bit loops. This is a local algebraic representation, with no implied differential across rounds.

## K04-02 | Analytical domains, conditional four-cell classification and finite padding controls

Unrestricted pairs can have any nonzero 2048-bit difference. At a common absorption state a pair of complete blocks realizes exactly the nonzero differences supported below bit 1280. An arbitrary such block still requires a later final block. Write P_n(m) for a 160-byte block initialized with n message bytes followed by zeros, with 06 XORed at n and 80 at 159, for 0≤n≤159. These combine to 86 at n=159.

* At equal n, P_n(m) XOR P_n(m') ranges over the first n bytes freely. Every fixed nonzero allowed difference has 256^n ordered realizations. At n=0 none are nonzero.
* For n<m, positions below m are arbitrary, position m must equal 06, later positions vanish. Each such difference has 256^n realizations in that orientation. Choose the shorter message freely. The lower m bytes then uniquely determine the longer one, including the byte aligned with the shorter delimiter. This includes m=159.
* Thus the union of final-block differences at common state consists of all vectors with last rate byte 00 or 06 and zero capacity. For nonzero vectors its size is 2·256^159−1. The equal-length and unequal-length sets overlap. For different histories, the capacity difference is inherited from the prior states and these counts no longer describe the input pair.

Conditional on K02-02's exhaustive four-cell classification, no unequal final lengths reach four cells. For the eight differences D(adb46a,1,j) in that report, independently applying scalar theta and the new L model gives highest nonzero byte 80 hex at index 159 for j=0 and 56 hex at index 152+j for j=1..7. Neither is 06. All eight activate exactly four cells. Consequently the number of four-cell differences at equal n is max(0,n−153) for n≤159. For unequal lengths or equal lengths below 154, every distinct final pair has at least five cells. Attainment of five for each such length is unresolved. This calculation verifies the list's padding properties, without repeating the earlier completeness proof.

As an implementation control, for each length 0 through 319 one message of sequential bytes modulo 256 was independently blocked and padded, using the original scalar permutation as a primitive. All 161 output bytes agreed with krakken_hash_scalar, including the first byte after a squeeze boundary. This is a finite observation on 320 messages, not universal equivalence. Work is linear in the number of tested blocks. The domain formulas follow from the code independently of the controls.

## K04-03 | Exact independent affine-rank verification

Fix the last 159-byte 8/5/5 witness in evidence/rate.txt and its XOR d. On padded messages impose exactly the same five first S input bytes as the witness at the cells touched by L(d). The map extracts five aligned byte XORs. Its restriction to the first 1272 bits has rank 40. The verifier constructs 1232 independent kernel directions, each with a distinct newest input bit, and checks each direction maps to zero. Thus the family has 2^1232 bases. The partners are obtained by XOR d and need not obey the same base equations.

For each base, form the output XOR with its partner at a fixed stage. Affine dimension means the binary rank of these vectors after XORing one reference vector into every vector. A rank of 2048 rules out **every nonzero constant parity of the difference over the whole specified family** at that stage. It says nothing about nonlinear equations, parity biases, proper subfamilies, or uniformity. The sample need not cover the family to certify full dimension.

| Stage | Independent centered rank on 2304 bases | Fixed coordinates on those bases |
|---|---:|---:|
| Round one | 1942 | 106 |
| Second chi input | 1942 | 0 |
| Second chi output | 2048 | 0 |
| Round two | 2048 | 0 |
| Round eight | 2048 | 0 |

The original 16,384-base first-round result also reproduced at rank 1955 with 92 fixed coordinates. The final first-round dimension is established below. These are simultaneous observations on the same bases, with separate marginal ranks. No joint rank is inferred.

**Independent method.** experiments/model04.c implements the layers anew using polynomial long reduction, direct byte indexing for S from the header, a distributed circulant product and separate tracing. It uses Python SHAKE128 constants for the source domain with its trailing space. This model changes the evaluation strategy and exposes intermediate values, with no intended change to the mapping. It is not a constant-time implementation. L and B agree with the original on all 2048 basis vectors each. Every eight-round model output for the first 2304 pairs was also compared to the unchanged scalar implementation. The model shares the original table, not its lookup implementation.

The Python verifier pivots on the least significant bit, in contrast to the previous highest-bit procedure. Greedy selection in the same input-column order gives the same independent columns. Each dependent column has a unique expression in the preceding selected columns. SHAKE128 of each four-byte little-endian index supplies 154 coefficient bytes as in K03-02. This deterministic generation is for replay, with no random-independence premise. The rank sweep uses incremental elimination and later checks membership via the orthogonal complement of a fixed earlier span before adding pivots. It takes at most 2048 vector eliminations per sample plus the model evaluations, retaining a pivot basis, coefficient tables and five stage spans rather than all outputs.

## K04-04 | Exact first-round affine hull

The extended index range 0 through 262143 gives additional independent centered vectors at zero-based indices 22785 and 46628. Their addition raises rank to 1957. The 91 remaining fixed positions are universal by the following argument.

First, the aligned first S inputs are fixed. For each active cell the first S output XOR equals its aligned odd input XOR, so the second S input difference vanishes. The recorded z=C(L(x)) XOR C(L(x XOR d)) is therefore constant. For the original 90-bit mask, experiments/carry04.py independently tests each bit's lower operand positions for equality before each addition, propagates the known prefixes and checks exact equality with the saved mask and value. Incoming carries agree when all lower operand bits agree.

For pressure lanes 25 and 27 let the actual operands be a,b and f=b XOR (b>>17). From B(z) their respective differences are

    Δa = 4093072054220503
    Δb = 902a110281a04983
    Δf = 902a591789210953

All three low pairs of bits are complemented. The second updated word modulo four is s=b+a+f modulo four because the shift by 31 contributes zero there. Its partner has residue 9−s ≡ 1−s modulo four. This exchanges residues 0 and 1, and 2 and 3. Bit one is therefore identical. All 64 triples of residues were also checked independently. The rotations by 19 and 11 and lane map 7·27 modulo 32 send that bit to 64·29+31=1887. Constants cancel. This bit is absent from the old mask.

Consequently 91 independent coordinate constraints bound dimension above by 1957, matching the witnessed lower bound. **The affine hull equals the entire coordinate flat defined by these 91 bits.** This does not mean that all vectors in the flat occur. The family has far fewer elements. By projection the 256-bit and 1280-bit raw difference hulls have exact dimensions 240 and 1220, respectively. No further independent affine test of these raw differences is available on the entire family. The new bit is outside the rate. K03-Q3 is closed without revising K03's earlier bounds.

## K04-05 | Visibility, independent dual certificate and shorter observations

For pre-pressure rows i,i+2 with i mod 4 below two, output lanes are 7i and 7(i+2) modulo 32. Both are needed for direct pair inversion. Undo the output rotation and constant, undo any pressure rotations, subtract the updated first-word shift expression from the second word and then subtract the recovered second-word shift expression from the first. This is bijective on each complete pair. With 256 bits there are no complete pairs. With 1280 bits the four starts are 0,5,21,28, corresponding to visible lanes (0,14),(3,17),(19,1),(4,18). This does not exclude partial information from incomplete pairs.

For the K03-03 stored base and XOR, the independent model verifies first chi outputs zero and h, B(h) equal to the top bit of lane 28, and the recorded second chi input XOR w. The same transition holds on the entire frozen family by cell locality and the top-bit addition identity in K03-03. There are 72 frozen first cells and 36 active second cells. The stored input XOR has 391 active capacity bits. This excludes common-history block injection. No claim is made about arbitrary differing histories.

Allow all 576 bits of the 36 second cells. This is a support relaxation. Apply B and retain only complete visible pre-pressure pairs. The new verifier transposes the resulting binary matrix and ranks its rows. At 160 bytes it also generates 26 orthogonal checks by column elimination, each annihilating every column. Each check has its own distinct free coordinate. evidence/dual04.txt contains these masks in hexadecimal with the selected words packed low to high in pair-start order. For the recorded pair there are 0, 12 and 14 violated equations after 2, 3 and 8 rounds respectively, undoing the applicable last constants. These last two are specific counterexamples.

| Whole bytes observed | Complete starts | Selected bits | Rank | Constraints |
|---|---|---:|---:|---:|
|32|none|0|0|0|
|120|0|128|128|0|
|144|0,5|256|250|6|
|152|0,5,28|384|378|6|
|160|0,5,21,28|512|486|26|

The rows reflect whole-pair thresholds. Between thresholds the same test ignores extra bytes. The full-state support has rank 576 by invertibility. Rank of this relaxation does not establish the exact affine dimension of the realizable two-round family.

### Test protocols and ideal references

All tests below use two chosen queries. For the **two-round unrestricted** test take the saved base and partner from evidence/two03.txt. Equivalently invert L and C at zero and at B inverse of the top bit in lane 28. Recover the complete pairs from both responses and test the transformed XOR for membership in the projected support. Success is certain. For c constraints in the table the uniform permutation probability is (2^(2048−c)−1)/(2^2048−1) by counting nonidentical outputs through the partial bijection. Independent strings give 2^−c. For full visibility use c=1472. No such constraint follows at 256 bits by this method. Preprocessing uses 576 butterfly basis evaluations and elimination on up to 512 selected bits for rate observations. Retain at most 512 packed 512-bit rows (32 KiB), or just the 26 dual masks at 160 bytes. Online cost is at most eight pair inversions and 26 parity tests with those masks. The full-state version can simply invert B after reversing pressure.

For the **one-round padded** test take the saved K03-02 pair. Regeneration uses the 40-row system on 1272 variables. Raw masks give 16, 60 and 91 predicted bits for 256, 1280 and 2048 bits respectively. The masked XOR is nonzero in each case. For k such bits ideal permutation acceptance is 2^(2048−k)/(2^2048−1), or 2^−k for independent strings. Success is certain. The verifier also recovers the exact saved nonzero 512-bit transformed XOR from the two rate outputs, giving the same formula at k=512. At full state the entire transformed XOR B(z) is known, k=2048. This requires one butterfly preprocessing, a few KiB of storage and linear work in the observed words. Raw and transformed tests are not independent. Longer modeled outputs can ignore all bytes after 160. No production eight-round digest claim follows.

## Reproduction, logs and limitations

Run from the workspace root with assertions enabled

    { time bash experiments/run04.sh; } > logs/replay04.txt 2>&1
    { time python3 experiments/carry04.py > evidence/replay-carry04.txt; } > logs/replay-carry04.txt 2>&1

Python 3.12.3, GCC 13.3.0, flags -std=c11 -O3 -fPIC -shared -pthread. Main run 23.378 s wall, 23.262 s user, 0.082 s system. Supplement 0.057 s wall. Peak RSS was not measured. No solver, external data, randomized seed or time limit. The extended sweep exhausted its preset 262144 indices. A pilot asserted that every vector outside the old span must also enlarge the updated span. That is false after a new pivot. The corrected test discards dependent vectors against the updated basis. The failed log and partial output are retained. No failed execution is used for exclusion.

New files are experiments/run04.sh, experiments/model04.c, experiments/check04.so, experiments/check04.py, experiments/domain04.py, experiments/field04.py, experiments/carry04.py, evidence/check04.txt, evidence/domain04.txt, evidence/dual04.txt, evidence/field04.txt, evidence/carry04.txt, evidence/pilot04.txt, logs/pilot04.txt, logs/run04.txt, logs/carry04.txt and this report. RESEARCH_LEDGER.md and RESEARCH_MAP.md are extended. The scripts reuse the saved inputs in evidence/rate.txt and evidence/two03.txt. The earlier scan of alternative unrestricted lanes and all 33 demonstration pairs was not rerun. The selected certificate and its algebraic generalization were checked.

## Assessment and ranked questions

1. Can any analogous sparse transition occur for a common-state rate difference? The unrestricted witness cannot.
2. What exact restrictions do incomplete pressure pairs impose at 256 bits? The absence of complete pairs is only a limit of this extraction.
3. Where is the five-cell lower bound attained for unequal or short equal final lengths?
4. Does the explicit inversion formula yield useful constraints across multiple layers despite the noncommuting binary map?

The independently verified two-round result still concerns unrestricted input. The original scalar hash remains outside that result. No evidence here establishes security or a full-round break.

## Source integrity and isolation

Initial and concluding SHA-256 values match SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only authorized scalar files and campaign artifacts were used. Explicit source paths, workspace-local compiler temporary storage and local execution were used throughout. No external services, repositories, unrelated research environments or directory searches were used. No new isolation incident occurred. The Iteration 01 line-count glob remains a historical uncertainty about additional possible matches. No unauthorized content was observed.
