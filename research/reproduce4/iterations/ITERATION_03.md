# Iteration 03 | Two-round support test and conditioned-family exclusions

## Executive summary

Two chosen unrestricted inputs give a deterministic **two-round** test with 26 constraints using just the first 160 output bytes. Its fixed input difference has 391 nonzero capacity bits. It cannot be injected by changing a block after an identical history. For actual padded inputs the K02-04 construction gives a stronger **one-round** test by reversing four visible arithmetic pairs. Its second chi differences have full affine span, excluding every universal affine parity on those differences. Neither result breaks the eight-round hash.

Use zero-based, little-endian lane and byte indices. All XORs below are binary. L is the linear prefix, C is paired chi, B the butterfly, P pressure including rotations, and R the final routing including the 11-bit rotation. Round r is R(P(B(C(L(x)))) XOR rc[r]), starting at r=0. See krakken.c lines 154–314 and K01-01. The hash always uses eight rounds. Shorter observations here are experimental prefixes of reduced permutation outputs. For a single padded block these coincide with the first squeeze block of a model replacing eight rounds by the specified count. No later squeeze is modeled.

## K03-01 | Analytical theorem and finite verification of output access

For a visible lane 7j mod 32, undo rotation 11, XOR rc[r][j], then undo rotation (0,7,0,19)[j mod 4]. For i mod 4 in {0,1}, let u,v be the resulting words for i,i+2. Recover the original second word b=v−(u XOR (u<<31)), then the first a=u−(b XOR (b>>17)), modulo 2^64. Only these two visible lanes are needed. For the first 20 lanes the ordered list of recoverable pairs is

| pre-pressure indices | output lanes | minimum whole-byte prefix |
|---|---|---|
| 0,2 | 0,14 | 120 |
| 5,7 | 3,17 | 144 |
| 21,23 | 19,1 | 160 |
| 28,30 | 4,18 | 152 |

This follows by enumerating 16 pairs. Write E for selecting those eight pre-pressure words in table order. The observed transformation on the selected 512 bits is bijective. The proof does not require independence among internal words.

For the K02-04 shift-five family, the old raw XOR mask redistributes as follows. Counts are cumulative, with the last column counting predicted ones.

| bits available | fixed | ones |
|---:|---:|---:|
|128|11|2|
|224|16|4|
|256|16|4|
|384|18|6|
|512|27|7|
|1280|60|15|
|2048|90|27|

The mask and value recomputed from the saved 159-byte pair agree exactly with evidence/rate.txt. For any other byte length truncate to the first min(length,160) bytes. For a nonempty mask of k bits with a predicted one, the old test accepts a uniform permutation with probability 2^(2048−k)/(2^2048−1). If all predicted bits are zero subtract one from the numerator. For independent strings the probability is 2^−k.

**Improved one-round test.** Use the last “witness 8 5 5” message and XOR in evidence/rate.txt, or any 159-byte base with the same five first S inputs, then apply the same XOR. Padding uses 86 in the last byte. K02-04 fixes the post-chi XOR z. Thus the recovered XOR is exactly E(B(z)), recorded in evidence/two03.txt as “one round predicted”. Compare all 512 bits with two queries. Success is certain. The predicted vector is nonzero so ideal permutation acceptance is 2^1536/(2^2048−1), or 2^−512 for independent strings. With full visibility reversing all pairs gives the entire nonzero B(z), hence probability 1/(2^2048−1). These are transformed-output tests and cannot be added to the raw mask as independent evidence. At 256 bits no complete pair is visible. The old 16-bit test remains applicable there.

The stored-pair test needs only two messages, the expected XOR, public constants and two outputs, a few KiB and four pair inversions per output. Regeneration uses the rank-40 solve of K02-04 on 1272 variables, leaving 2^1232 bases with density 2^−40, followed by one butterfly. No waiting for a rare random pair is needed. The script verifies the recovered words for both messages against the original C layers. The new test exploits the last arithmetic layer's local invertibility. It gives no capacity recovery from a digest.

## K03-02 | Exact finite exclusion of affine continuations

Fix precisely the 159-byte affine family above. For every nonzero 2048-bit mask, the parity of the masked pair XOR is nonconstant on that family at each of three locations separately: immediately after second chi, after two complete rounds, and after eight complete rounds. This includes every nonempty parity of a 256-bit or rate prefix at those round outputs.

**Certificate procedure.** Select the five aligned a XOR b bytes from L of the padded base. Compute the kernel of that selection on message bits by tracking dependencies in increasing unit-bit order. Use the saved base translated by kernel combinations indexed by SHAKE128 of the four-byte little-endian integer i, taking 154 bytes as a little-endian coefficient vector. SHAKE is only deterministic sample enumeration. The 1232-vector kernel keeps every sample in the family. For i=0 through 2303 subtract the first observed XOR by XORing it into each sample XOR and eliminate by highest set bit. All three claimed ranks are 2048. A constant parity would annihilate the centered vectors, which span the ambient space. Full rank on a subset proves the universal exclusion for this family, regardless of sampling bias. No result about nonconstant biases, nonlinear tests, or stricter subfamilies follows.

| location | centered rank | constant coordinates on 2304 samples |
|---|---:|---:|
| after round one |1942|106|
| before second chi |1942|0|
| after second chi |2048|0|
| after round two |2048|0|
| after round eight |2048|0|

L preserves rank while dispersing coordinate restrictions into parities. The nonlinear step destroys every remaining common affine equality on this sample. The mechanism is consistent with the dependence of S derivatives on the two base bytes in each cell. The rank proof needs no independence model. Extending just round one through i=16383 raised rank to 1955 and reduced constant coordinates to 92. Therefore 14 of 16 apparently extra fixed bits were sampling artifacts. The true first-round affine dimension lies in [1955,1958] by the 90 proven positions. Up to three further constraints remain unresolved. The pilot also samples abstract pressure inputs, which do not establish message reachability.

The script uses original scalar round calls and direct C prefix and chi calls. Independent Python prefix and pressure cross-checks cover the first eight bases, with pressure checked on both partners. With N samples and dimension b=2048, elimination takes at most O(Nb) vector XORs, here with dependency tags up to N bits. The implementation stores sample vectors and tags. The longer sweep adds only first-round queries. This is a proof by finite witnesses, not a claim of exhaustive sampling.

## K03-03 | Analytical two-round construction and finite rank certificate

This family uses **unrestricted permutation inputs**. Define t as the high bit of lane 28 and h=B⁻¹(t). Freeze to zero the 72 paired cells in the support of h in a chosen first chi output g. All other cells may vary freely. Query

    X = L⁻¹(C⁻¹(g))
    X' = L⁻¹(C⁻¹(g XOR h)).

Taking g=0 suffices. Since C acts cellwise the input XOR is independent of all 56 free cells. This gives 2^896 bases, a fraction 2^−1152 of all states, directly constructible. The frozen condition is sufficient. If a fixed input XOR is unnecessary the same formula works for arbitrary g with no freezing. The fixed difference has capacity weight 391, ruling out injection after any common state. Nothing here establishes reachability after different histories.

Undo butterfly stages in reverse by undoing the rotated XOR then the first XOR. For aligned outputs y,z recover b=S⁻¹(z) XOR y, a=S⁻¹(y) XOR b. Undo pi and rho, apply M^7 divided by field element 0x1c, then theta (K01-01). The calculated base, input XOR and h appear in evidence/two03.txt. These inverses select inputs without evaluating or inverting a full round.

The first pressure input XOR is exactly t. Toggling the top bit equals adding 2^63 modulo 2^64, so the first addition preserves it exactly. The left shift by 31 discards that difference. The second addition therefore also toggles only its top bit. No independence or carry assumption enters. The even pair has no additional rotations. After R the two changed bits are bit 10 in lanes 4 and 18. Hence second chi input XOR w=L(R(t XOR (t<<128))) is fixed. There are 36 active paired cells. For each aligned p,q the first S output may differ only if p differs from q. Allow both output bytes in every active cell here, giving 72 slots. All other cells are exactly unchanged. This is a necessary support bound, not an assertion that every pattern occurs.

Let W be the span of the 576 unit bits of those slots. After the second butterfly every possible difference belongs to B(W). With full state visibility reverse the final arithmetic as in K03-01, then check membership. Dimension is 576 by invertibility, giving ideal acceptance (2^576−1)/(2^2048−1). With rate visibility the necessary test is membership in E(B(W)). Binary elimination of the 576 projected columns gives rank **486**, leaving **26 independent constraints**. This is the rank of the relaxation. The actual family might admit additional constraints.

**Two-query rate distinguisher.** Use the recorded g=0 input pair or generate one as above. For both 160-byte observations recover the eight words using constant index 1. Reduce their XOR against the projected basis, accepting exactly for zero remainder. Success is one. The ideal random permutation probability is

    (2^(1536+486) − 1) / (2^2048 − 1).

Indeed the visible transformation is bijective on 512 bits and every allowed transformed value has 2^1536 completions, excluding the identical output. Independent strings give 2^−26. At 256 bits this test has no complete pair. For longer outputs use only the first rate block. No result is claimed for a production digest from these inputs.

Preprocessing takes two inverse prefixes and chi inversions, one inverse butterfly, one forward prefix and 576 butterfly evaluations with at most 512 pivot reductions per column. A packed basis takes 486 × 64 = 31,104 bytes plus indices. Online work is eight pair inversions and at most 512 vector reductions. Full-state membership can use inverse butterfly and a support mask. The full-state test removes more public layers, so the partial observation result is the more informative continuation.

### Adversarial checks and failed extensions

The deterministic scan tried one top-bit difference in each of eight even first-operand lanes. Projected support ranks in lane order 0,4,…,28 were 492,510,489,503,507,510,510,486. All eight K01 low-bit support ranks were 32. That simpler relaxation yields no parity. Lane 28 was selected by model rank before oracle checks. The ideal calculation concerns that one fixed test. No claim of global optimality follows.

The C checks cover g=0 and 32 SHAKE128-generated 256-byte states indexed by single bytes 1 through 32 with frozen cells cleared. They verify both constructed chi outputs, independent first pressure and routing, the second prefix XOR, the recovered visible words against the direct second butterfly, and final membership. For g=0 the same membership rule fails at three and eight rounds even with the appropriate last constant. This is a counterexample to those direct extensions. The fixed support argument ends at second chi and does not force the same support a round later.

## Assessment and priorities

K02-Q1 has an affine exclusion on the original family and a successful alternative two-round construction with a different input domain. K02-Q3 gains the visible arithmetic inversion and a three-dimension residual gap. K02-Q2 and Q4 remain open. The strongest depth reached here is two rounds for unrestricted inputs, one for the supplied valid padded family. The full-rank exclusions cannot establish eight-round security. No prior result required correction.

1. K03-Q1. Can a different first pressure transition with restricted second support be reached by common-state rate differences?
2. K03-Q2. Can partially observed arithmetic pairs constrain a 256-bit two-round observation?
3. K03-Q3. Which of the remaining three first-round affine dimensions can be witnessed or excluded by carry analysis?
4. K03-Q4. Continue the shorter padding, five-cell and substitution classification questions from Iteration 02.

## Reproduction and inventory

From the workspace root on little-endian Linux, with Python assertions enabled, run

    { time bash experiments/run03.sh; } > logs/replay03.txt 2>&1
    python3 experiments/test03.py > evidence/replay-pilot03.txt

The runner builds experiments/third.so from unchanged krakken.c with GCC 13.3.0 -O2 -shared -fPIC -pthread. Python 3.12.3 runs experiments/two03.py and experiments/continue03.py. These load explicitly selected definitions from experiments/rate.py and the saved evidence/rate.txt. The pilot experiments/test03.py uses the same definitions. New evidence files are evidence/two03.txt (hex witnesses, basis checksum and scan), evidence/continue03.txt (ordered ranks, visibility and sample control), and evidence/pilot03.txt (exploratory masks and ranks). logs/run03.txt records the main run, 24.157 s wall, 24.019 s user and 0.104 s system. The pilot was run separately without an internal timer. No solver, random seed, timeout or unfinished search. All loops have fixed bounds. Peak memory was not measured. This report, RESEARCH_LEDGER.md and RESEARCH_MAP.md complete the record.

## Integrity and isolation

SHA-256 verified before and after against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only explicit authorized filenames and investigation artifacts were used. Compiler temporary storage and generated files stayed in the workspace. No external sources, directory searches or connected applications were used. No new isolation incident occurred. Iteration 01's initial line-count glob remains a historical uncertainty about additional possible matches, with no unauthorized information observed.
