# Iteration 06 | Structural stability and falsification

## Executive summary

The 22-dimensional commutation space from K05-02 is not invariant under either of its defining maps. On the full 2048-bit state the only member that remains in the corresponding space through the linear prefix is zero. The K05-06 universal pressure-prefix classification extends to 64 bits, although its original three-addend formula fails above bit 30. The first-chi cell minimum is now determined for every nonempty equal final length. Several unequal-length intervals remain open.

All statements use zero-based bit and lane indices, with low bit first, on little-endian scalar execution. Hash domains use positive output length, valid buffers and the same state before the compared blocks. The evidence below concerns XOR differences unless specifically stated otherwise. The rank calculations are binary.

## K06-01 | Exact finite stability and counterexamples

On one 64-bit slice consisting of one byte offset in all eight columns of one row, let H apply D(x)=x XOR rotl8(x,1) XOR rotl8(x,4) bytewise and let M be the scalar circulant. Put J=MH+HM and K=ker J. Construct the matrix on 64 unit vectors using the original scalar M. Least-bit elimination with tracked input vectors recovers the 22 independent basis elements in evidence/stability06.txt, packed by increasing column. K is closed under binary linear combinations because J is linear. Membership says only that the two compositions agree at that input.

For a linear map T, the following sequences give the dimensions of the spaces of x for which x,Tx,…,T^j x are all in K, starting at j=0.

| T | Dimensions |
|---|---|
| H | 22, 13, 4, 3, 2, 1, 0 |
| M | 22, 6, 2, 0 |
| HM | 22, 5, 2, 1, 0 |
| One-column cyclic shift | 22, 22 |

At each step restrict the previous basis to the kernel of J T^j. Equality at successive steps implies invariance of the surviving space, since applying T drops only the first condition. Zero terminal dimension excludes every nonzero invariant subspace contained in K for that T. The cyclic shift commutes with both maps. Requiring only Hx and Mx simultaneously in K leaves dimension four. This does not imply stability under all longer words. For example packed 0x12 lies in K and H sends it to 0x17 outside K. The vector 0x01 fails preservation under M and HM. Nonzero defect values are recorded alongside the witnesses.

On 32 independent slices let G be the direct sum of K, dimension 704. For each indicated map T the dimension of G intersected with the inverse image of G is

| T | Dimension |
|---|---:|
| theta | 576 |
| rho | 64 |
| pi | 704 |
| Complete linear prefix L through pi | 0 |
| Butterfly | 112 |

Each test starts freshly from G. In particular, multiplying survival fractions or adding codimensions would be unjustified. The full-prefix test applies the independent Iteration 04 linear model, previously verified against the source on all unit vectors. The defect uses the original M. Pi shifts each row cyclically, explaining preservation. For chi, the state C(0) has defect weight 768. For differences, C(1) XOR C(0) has defect weight 21 although 1 is in G. These are separate counterexamples, not a nonlinear preimage count.

The script uses at most quadratic many vector XORs in the starting dimension per restriction, plus layer evaluations and basis storage. This excludes a specific proposed propagation argument. Neither departure from G nor failure of invariance excludes return at a later stage or invariants of a complete round.

## K06-02 | Analytical reduction and finite scalar certificates for all prefix widths

Use the unrotated even pair of krakken.c lines 257–275. The odd pair has the same arithmetic before final rotations. For 64-bit words set f(b)=b XOR (b>>17), u=a+f(b), v=b+(u XOR (u<<31)), with modular addition. Fix masks α,β for a,b and put φ=f(β). The question asks whether the low k bits of the XOR of the two v values are **constant over all base pairs**. The complete answer is

* k=1 always.
* k=2 exactly when the bottom bits of α,β,φ are equal.
* 3≤k≤64 exactly when all three masks vanish in positions 0 through k−2.

At k=64 this permits only β=0 and α either zero or 2^63. Indeed β below bit 63 is zero and φ at bit 46 forces the remaining β bit to vanish. This is not a classification of isolated parity relations, conditioned bases or differential probabilities.

**Sufficiency.** When masks vanish below the highest observed bit, lower operands and incoming carries agree. The shift can import no altered lower bit there. The prefix XOR is the truncated XOR of the masks. For the exceptional two-bit triple flip the carry from bit zero is the majority of three bits and is complemented, adding an XOR of 2 to that prediction.

**Necessity.** At k=2 and 3 directly enumerate low k−1 mask and base bits of a,b and the bits of b starting at 17 that determine the missing f bits. This provides independent control of the three effective low operands. Fixed flips at the top observed bit cannot change constancy. Only the stated cases survive. For larger k this forces the first nonzero effective mask position h, if any, to be at least two.

Suppose 2≤h≤k−2. Let p,q,r be the respective flips of a,b,f at h. Below h the two computations agree, and bit h of u changes by p XOR r. Thus the XOR of bit h+1 of v depends on the three effective masks at h+1 only via their fixed XOR. The two incoming carry changes are determined entirely by base data and flips through h. Both shifted-u inputs at h and h+1 are unchanged within a pair since their source positions are lower than h. Their **values** can still affect carries, so the verification evaluates the actual shifted operation.

If h≥17 then q=0 because the mask at f position h−17 is zero and β below h is zero. If h≥47 then r=q=0 because h+17 is outside the word. For each remaining nonzero triple choose representatives

    α = p << h
    β = (q << h) XOR ((q XOR r) << (h+17))

with the second term zero when out of range. These realize exactly the required effective masks through h. There are 15×7 + 30×3 + 16×1 = 211 cases. For each, evidence/pressure06.txt contains h, α, β, then two base pairs a,b in decimal yielding opposite changes at bit h+1. Each evaluation compares a Python formula with original scalar pressure. The witnesses continue to differ for every completion of the higher masks by the fixed-XOR argument. Thus every possible lower flip contradicts constancy. Only two witnesses per case are needed, not exhaustive base enumeration. The fixed search uses at most 40 candidate pairs per case.

**Falsification controls.** Omitting the shift predicts 1 at (a,b)=(1,0) whereas the actual v is 2147483649. The same discrepancy occurs in the XOR against zero. Thus the old simplified formula fails already at width 32. Conversely holding b=0 and taking α=1, β=0 gives constant full-word v XOR 0x80000001 on that restricted population, despite failure universally. The preliminary base list failed to find opposite changes at h=2 for (0,1,1). It was enlarged to include b with independently varying shifted bits. The initial failure was a search limitation. logs/probe06.txt preserves its partial output and logs/probe06b.txt the successful pilot.

## K06-03 | Review of K05-03 through K05-05

The previous reduction uses activity **inside one original byte slice** as a lower bound. Separate slices can merge in a rotated output byte but cannot cancel bits, since rotation and pi permute positions. Outside row 1 the two rotations of a paired cell differ from a half-turn by more than seven bits, so two lanes from the same slice cannot enter one cell. Row 1 can use at least ceil(r/2) cells for r lanes, the others at least r. These are lower bounds. The branch property used here is K01-02, not an inference from the matrix name.

If all rows occur, T=theta(U) has column 6 zero for rate-only U, so each row has a slice of at least two lanes and all rows together need at least seven cells. If any row is absent, M invertibility forces the corresponding T row to vanish. The common theta term is zero in any column where this row of U is zero. In particular T is confined to the rate, each active row has a slice of at least four lanes, and two rows cost at least six cells. One row forces T columns 0 and 4 to vanish by parity and the neighboring capacity conditions. For at most five cells only row 1 can work. Two nonadjacent slices would need twelve distinct byte slots when only ten exist. Thus the two-adjacent-slice reduction is complete. It uses translation of T through M and routing, followed by fresh inverse theta.

experiments/review06.py builds the 48 normalized input columns with original scalar calls. It transposes the forbidden output positions into equations, eliminates by low pivot, and generates the orthogonal solution space for each of 4368 five-key supports. All smaller supports occur by extension. The 598 normalized inputs expand to exactly the earlier set of 2392 directions, checked by set equality against evidence/list05.txt. The four-cell entries each have at least two unavoidable double operations. Enumerating first-input choices on five-cell entries recovers 24 possible five-operation directions, each with two choices per cell. Row elimination on the 40 selection equations independently gives rank 40 at each shortest prefix. This verifies the 2^−35 fraction at fixed qualifying direction for uniform unrestricted base bytes within the allowed equal-length prefix. The 24 directions are not equiprobable conditioned events across rounds. None ends with 06 hex.

The computation costs at most 4368 systems of 48 unknowns with 176 forbidden bit rows, plus the finite local checks and 24 rank tests. This review depends on the supplied S table and the earlier branch certificate. No discrepancy requiring a correction was found. The remaining short-support exclusion below uses a separate argument.

## K06-04 | Exact equal-length cell minima and unequal-length bounds

Count active **paired cells at the first chi input**, not raw bytes or substitution operations. For equal remainder length n, U can be any nonzero XOR supported before byte n. For unequal n<m, U has highest nonzero byte 06 at index m. Given such U, choose the shorter message all zero and obtain the longer message from the first m bytes of the shorter padded block XOR U. The byte at m then matches the delimiter, also at m=159. For equal lengths choose zero and the first n bytes of U. Padding and any common state cancel in the difference. These conclusions concern final blocks after a common history. They do not characterize arbitrary pairs with different prior states.

| Equal length n | Attained minimum |
|---|---:|
| 1–8 | 34 |
| 9–24 | 15 |
| 25–40 | 14 |
| 41–72 | 13 |
| 73–88 | 11 |
| 89–120 | 6 |
| 121–153 | 5 |
| 154–159 | 4 |

At n=0 there is no distinct equal pair. The last three ranges are carried forward from K05-04. New thresholds have explicit scalar-checked witnesses in evidence/short06.txt. The same difference extends by zero bytes to each subsequent length within its range.

### Excluding smaller supports

With U confined to the first s whole columns, s=1,2,3, T can occupy at most s+2 columns including the cyclic neighbor. When all four rows are active, K01-02 and the rotation bounds give at least 21,18,14 cells respectively. If a row vanishes, T is confined to the first s columns. Three active rows cost at least 20,18,15 respectively. Theta preserves column parity and is an involution. At s=1,2 a missing row forces parity at both endpoints of the allowed interval to be zero, because theta's outside neighbor terms vanish. Hence T=U. Exactly two active rows must be identical, and one active row is impossible.

For n≤8 only lane zero of U can be nonzero. Isolate any nonzero byte t of that lane. Its T slice has t at column 0 row 0, t at column 7 in all rows and (t>>1) OR (b<<7) in all rows of column 1, where b is the next cyclic byte's bottom bit. Exhausting 255 t for each b gives minima 34 and 41. For t=6 the counts are 39 and 49. Taking only t=8 or t=6 respectively realizes 34 or 39 without spill into another slice.

For s=1,2 and two active identical rows, isolate one nonzero slice. Exhaust its one or two common bytes and every row pair. Counts in pair order 01,02,03,12,13,23 have minima (15,17,17,15,14,17) and (13,15,15,14,13,16). For partially available columns an unavailable row cannot carry a nonzero byte there. Thus before length 25 pair 13 cannot use column 0, and through length 40 no pair can have a nonzero common column 1. This gives the thresholds up to 64.

For s=3 and n≤88 a missing row forces T column 3 zero and thus U column 2 parity zero. Through length 72 only one U word is available there, so the problem reduces to s=2. At length 73–88 a single active row would force T columns 0 and 2 zero and T column 1 nonzero. Inverse theta would populate all four U words of column 2, impossible since lane 11 is absent. With exactly two active rows their T columns 0 and 2 agree by endpoint parity. Per original slice they have forms (a,b,c) and (a,r,c). For each fixed a,c minimize each row's activity independently over its middle byte, omitting zero triples. When a or c is nonzero both rows occur in that slice. If both endpoint columns vanish entirely, take a nonzero slice in each row separately. The minima for that case can also use separate middle bytes. No additivity across slices within a row is assumed. The relaxation gives at least 11 cells, and the equal-row choice (67,96,193) in rows 0,1 at byte offset zero realizes 11. The larger relaxed domain is used only for exclusion.

experiments/three06.c precomputes each byte's routed lane contributions using the original scalar functions. It combines them by XOR before counting aligned byte slots. The main scan examines 4×256³ row triples including the zero skips. evidence/three06.txt records successive improvements as row indices, class, score, a,b,r,c. Classes 0 and 1 respectively fix c zero or nonzero. Class 2 is a supplementary restricted scan with r=b XOR ((2c+h) mod 256), h in {0,1}. No completeness claim relies on class 2. The two-column scan uses six times 65535 possible nonzero slices in addition to the shorter scan.

### Unequal lengths

| Larger remainder m | Cell result |
|---|---|
| 1–7 | Exactly 39 |
| 8–15 | Exactly 16 |
| 16–23 | Exactly 17 |
| 24–31 | Exactly 18 |
| 32–39 | At least 18 |
| 40–47 | Exactly 14 |
| 48–63 | Exactly 15 |
| 64–71 | At least 14 |
| 72–87 | At least 11 |
| 88–119 | At least 8 |
| 120–152 | At least 6 |
| 153–159 | Exactly 5 |

For two identical rows the highest byte 06 fixes the later row and its partner must be earlier. Exhausting that slice gives the listed sharp values through 63 except 32–39, where column 1 has only one available word. The same single-word obstruction applies in column 2 at 64–71. The mandatory nonzero byte makes zero endpoint parity impossible there, forcing all rows active. Witnesses for all new exact unequal lengths through 63 are checked in experiments/short06.py. For m=8–31 set the byte and its earlier partner in column 0 to 06, using partner row 0 for later row 1 and row 1 otherwise. For m=40–63 make the analogous pair in column 1 and copy it into column 0. For m=1–7 use the isolated byte 06. For 72–87 the equal-domain bound at n=m+1 suffices. Later intervals retain K05-04. No cell result alone fixes how many S evaluations have unequal inputs.

## Security assessment and limitations

* The full-rank derivative samples of K04-03 exclude constant affine parities on that specific family at the tested stages. They are not bounds on bias, nonlinear relations or all conditioned subsets.
* K03-03's 26 equations describe a projected support relaxation after reversing visible arithmetic pairs. Rank 486 is not the entropy or necessarily the realizable dimension. Its stored difference changes 391 capacity bits. An identical absorption history cannot inject it. This says nothing conclusive about different histories.
* K04-04's 91 raw constraints and the visible inverse-layer test are not independent evidence. The extra bit 1887 is outside the rate. No complete arithmetic pair at 256 bits rules out only that extraction procedure.
* A public reduced permutation can be evaluated directly. Ideal-reference rates for fixed predicates describe structure, not the work factor for a hash collision or preimage. Low activity before one chi gives neither a multiround trail probability nor a guarantee that later differences remain sparse.
* The strongest established depth remains two rounds with unrestricted inputs, one round for the recorded conditioned padded-message tests. Neither eight-round security nor an eight-round break follows. Implementation agreement on this host does not address other byte orders or constant-time behavior.

## Ranked priorities

1. Close the remaining unequal-length cell gaps, especially when a lone highest word forces all four rows active.
2. Determine attainable operation counts on the short cell-minimizing families.
3. Characterize isolated bit or parity identities above the pressure shift boundary under actual message constraints.
4. Test other invariant candidates without assuming one-step commutation implies closure.

## Reproduction and inventory

Run from the workspace root with Python assertions enabled

    { time bash experiments/run06.sh; } > logs/replay06.txt 2>&1

GCC 13.3.0 and Python 3.12.3. The shared library uses -O3 -shared -fPIC -pthread and the standalone scan uses -O3 -pthread. The driver compiles the unchanged source alongside the separately named Iteration 04 model or the scan driver. Reused definitions are loaded from experiments/check04.py and earlier evidence from evidence/list05.txt. Main run 26.898 seconds wall, 26.732 seconds user and 0.107 seconds system. Peak memory was not measured. No solver, random seed or timeout. The final enumerations terminated at their specified bounds or after finding both required witness values.

New scripts are experiments/run06.sh, experiments/stability06.py, experiments/pressure06.py, experiments/review06.py, experiments/short06.py and experiments/three06.c. Generated binaries are experiments/check06.so and experiments/three06. Evidence files are evidence/stability06.txt, evidence/pressure06.txt, evidence/review06.txt, evidence/short06.txt and evidence/three06.txt. Execution records are logs/run06.txt and the exploratory logs/probe06.txt, logs/probe06b.txt, logs/pairs06.txt and logs/three06.txt. The remaining outputs are this report and appended ledger and map entries.

## Integrity

SHA-256 verified before and after execution against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Explicit authorized filenames and campaign artifacts only. All generated files and temporary compiler storage remained in the workspace. No directory searches, external research services, repositories or connected applications were used. No new isolation incident occurred. The initial Iteration 01 line-count glob remains a historical uncertainty about other possible matches, with no unauthorized content observed. No prior substantive statement required correction. The failed preliminary witness search is retained separately.
