# Iteration 05 | Substitution, message support and arithmetic identities

## Executive summary

The complete rate-only list with at most five active first-chi cells contains eight four-cell and 2,384 five-cell differences. For equal final lengths the cell minimum is six at 89–120 bytes, five at 121–153 and four at 154–159. For unequal lengths it is five when the longer remainder has 153–159 bytes. Exactly 24 full-rate directions can attain five active substitutions. The aligned substitution inputs give exact population counts for these directions. The arithmetic identity from K04-04 is the exceptional two-bit case of a prefix classification through 31 bits. The substitution's binary linear map has a 22-dimensional commuting subspace with one diffusion slice.

These results concern specific components or the entrance to the first nonlinear layer. They establish no attack on the eight-round hash. All indices start at zero. XOR is addition of binary vectors. The implementation controls use little-endian scalar execution, positive output length and valid buffers. See krakken.c lines 154–275 and 335–351 and the table in krakken.h.

## K05-01 | Analytical inverse and exact differential characterization

Write R for cyclic byte rotation left by one, D=Id+R+R^4, and I for inversion with I(0)=0 in the polynomial field modulo 0x11d. K04-01 gives S(x)=a5 hex XOR D(I(x)). Squaring D under composition cancels the cross terms and gives D²=R² because R^8=Id. Thus D has order eight, D⁻¹=R⁶D, and

    S⁻¹(y) = I(R⁶ D(y XOR 0xa5)).

This is a functional inverse, without a claim about the cycle order of S. The script verifies every inverse entry. For nonzero input difference a and output b put c=D⁻¹(b). The ordered derivative count is zero for c=0. Otherwise let q=1/(ac). The count equals

    2 [Tr(q)=0] + 2 [q=1],

where Tr sums the eight binary conjugates. Away from x=0,a the equation reduces to t²+t=q with t=x/a. This binary linear map has kernel {0,1}, and its image lies in the trace kernel by telescoping. Trace is nonzero as its defining nonzero polynomial has degree 128 below 256, so the two spaces both have dimension seven. Since q is nonzero the two excluded t values cannot solve that quadratic. The two exceptional inputs contribute precisely at q=1. Direct enumeration agrees on all 65,280 nonzero-input difference entries, about 16.7 million ordered tests. This gives the exact component transition criterion, with no multiplication of successive-round probabilities.

## K05-02 | Exact finite characterization of diffusion interaction

On a fixed row and byte offset let M be the eight-byte circulant with M[i,j]=m[(j−i) mod 8], m=(1,1,4,1,8,5,2,9). Let H apply D to each byte. Then rank over GF(2) of HM+MH is 42. Consequently exactly 2^22 vectors in this 64-bit slice satisfy H(Mv)=M(Hv). This is equality of the two compositions on a subspace. Invariance of that subspace under either transformation is not asserted. Across all 32 disjoint slices the analogous commuting equation has dimension 704.

For scalar multiplication T_k the ranks of DT_k+T_kD are 0,2,4,6,8 for respectively 2,6,24,96,128 values of k. Only 0 and 1 give rank zero as in K04-01. The failure of a general commutation rule matters even though both layers use the same field. In particular M^8=0x1c Id in field notation, and H M^8+M^8 H has rank 64. The only agreement there is at zero. The powers here omit every intervening round operation.

The script forms columns from all binary unit vectors and eliminates over GF(2). It builds the first commutator both by scalar blocks and by direct composition in the 8×8 powers table. For further checks the table reports ranks for M^i and H^j with 1≤i,j≤8. Complexity is 256 eight-dimensional eliminations and 65 eliminations in dimension 64 plus the indicated layer evaluations. Results apply to D alone. Neither the affine translation nor inversion nor rho is absorbed into H.

## K05-03 | Complete classification through five active cells

Fix any common prior state and XOR two different absorbed blocks, giving nonzero U confined to the first 160 bytes. Set T=theta(U), Z=MT. L denotes theta through pi. A raw active byte is a nonzero byte of L(U). A cell pairs even-column byte k with odd-column byte k XOR 36 in flat offsets. One cell can contain two raw active bytes. An operation is active if its actual S input differs. These three metrics are distinct.

### Reduction

The following proof uses the branch property of K01-02 and rechecks the role of rotation alignment from K02-02.

* In a fixed row and original byte slice, s available columns in T require at least 9−s nonzero Z lanes if the slice is nonzero. After rho and pi, bits from two lanes in that slice can occupy one paired cell only if the two rotation offsets differ by 32 within seven modulo 64. For rows 0,1,2,3 the four even-minus-odd differences modulo 64 are (60,3,42,16), (37,48,25,35), (45,49,63,47), (23,6,22,45). Only row 1 can merge lanes of the same slice. Thus a single slice with r active lanes requires at least r cells outside row 1 and at least ceil(r/2) inside it. Other slices cannot cancel those bits because rotations permute bit positions.
* T column 6 vanishes since U columns 5–7 vanish. Every active row therefore has a slice with at least two lanes. If all rows are active, their cell cost is at least 2+1+2+2=7. If a row is absent, its entire T row is zero by invertibility of M. Theta adds identical words across a column, so T is zero in all three capacity columns. Now each active row has a slice with at least four lanes. Two rows would cost at least 2+4=6.
* With just one row, parity preservation by theta and the zero common words at columns 5 and 7 force T columns 4 and 0 to vanish. Conversely any single row supported on columns 1,2,3 works via U=theta(T). A nonzero slice has at least six lanes, hence only row 1 can attain five or fewer cells.
* At most five cells provide at most ten raw byte slots. Two cyclically nonadjacent original slices require at least twelve slots since a rotated byte intersects at most two adjacent original slices. Any three distinct slices on the eight-cycle contain a nonadjacent pair. Thus only one or two adjacent slices are possible. Cyclic byte translation of T suffices to place them at offsets 0 and 1. This uses commutation with M, rho and pi and a fresh application of theta to recover U. No byte-translation symmetry of theta is required.

### Exhaustive certificate

Generate the 48 binary columns for two adjacent slices in row 1 at columns 1–3. There are 16 possible cell keys. For every one of C(16,5)=4368 masks, delete its allowed cell bits from these columns. Dependencies form exactly the input kernel with output confined to that mask. Enumerate all kernel combinations, including smaller supports by extension. Nullity frequencies for dimensions 0 through 7 are 4300,40,12,6,4,2,2,2. Deduplication gives 598 nonzero normalized inputs. Translating by all eight offsets and deduplicating gives **2392 distinct rate differences**, eight with four cells and 2384 with five. All were compared individually against the original C prefix. The 48-column search uses at most 48² pivot XORs per mask plus up to 128 kernel vectors per mask. evidence/list05.txt stores cell count, required prefix length in bytes, highest nonzero byte in decimal, local operation cost and the full XOR as a hexadecimal integer. The separate shorter-prefix entries described below are included too.

## K05-04 | Analytical padding reduction and attained cell minima

At a common state, equal final lengths n permit every XOR confined to the first n bytes. For n<m, exactly the differences with highest nonzero byte 06 at index m occur. This follows from XORing the 06 delimiter and final 80 bit, also when the last byte is 86. Given a qualifying XOR, choose the shorter message all zero and form the longer message by taking the first m bytes of the XOR with the shorter padded block. For equal lengths take the zero message and the first n bytes of U. These are explicit witness rules for any listed entry. Lengths refer to final remainders in 0–159, after an identical history. Different prior states are outside the proof.

For support confined to at most 120 bytes, column 4 of U is absent. If any row vanishes then T also vanishes at column 4 by the common-word argument. At least two active rows then require at least 3+5=8 cells. With all four active, the bound seven above can be strengthened here. Each XOR of two distinct Z rows is M applied to the corresponding U row XOR since theta's common words cancel. Such a nonzero slice requires at least five lanes. At seven cells the three rows other than row 1 must have two cells each, hence at most two lanes per slice. Row 1 has one cell, hence also at most two lanes per slice. Every row pair must coincide before rotation. Then parity vanishes and T=U, contradicting the five-lane slice bound and those small supports.

In the one-row case U column 4 vanishes, forcing T column 3 to vanish by theta's right rotation of column 3 parity. U lane 15 is zero at this length. Column 3 of U is entirely the common rotated word from T column 2, so T column 2 also vanishes. Only T column 1 remains. Each slice then occupies eight lanes, requiring row 1 for seven or fewer cells. Two nonadjacent slices would need sixteen slots, exceeding fourteen. Exhaust all 65535 nonzero two-byte values and translate as before. The resulting 32 differences are eight six-cell and 24 seven-cell entries, all C-checked. Their required lengths are 89–96. Their highest bytes are 40 hex for six cells and 01,08,10 hex for seven. This search costs 65535 prefix evaluations and bounded storage for the small surviving set.

| Equal final length n | Minimum active cells |
|---|---|
| 0 | No distinct pair |
| 1–88 | At least 8 |
| 89–120 | Exactly 6 |
| 121–153 | Exactly 5 |
| 154–159 | Exactly 4 |

For equal lengths, examples at each attained threshold extend by zeros. In the notation of the script, the six-cell witness is inp(0x80,1,0). For the five-cell case use the unique list entry with five cells and required length 121. For four cells take the entry with required length 154. The complete count by required length is recorded in evidence/domain05.txt.

| Unequal final lengths n<m | Minimum active cells |
|---|---|
| m=1–119 | At least 8 |
| m=120–152 | At least 6 |
| m=153–159 | Exactly 5 |

There is exactly one five-cell direction with highest byte 06 at each required length 154 through 160. None of the four-cell directions qualifies. These conclusions apply to every shorter n for a given m. Lower bounds in the tables are not assertions of attainment.

## K05-05 | Active substitution bounds and exact populations

For aligned cell differences p,q and first S base input u, the first operation is active if p differs from q. The second is inactive precisely when S(u) XOR S(u XOR p XOR q)=q. Every active cell costs one operation plus one if p differs from q and this equation is insoluble. More precisely this is the minimum over independent local bases, hence a necessary lower bound on actual jointly realizable cost. The verifier enumerates all 256 u values where needed.

All four-cell directions cost at least six. Among five-cell directions exactly 24 have local cost five. Each has five distinct cells with p unequal to q and exactly two solutions per cell. The linear map from message bits to the five u bytes has rank 40 even at the shortest available prefix for each direction, verified with original C unit inputs in experiments/count05.py. Longer prefixes preserve rank. Fixed padding and an identical prior state only translate targets. Hence all 32 target combinations are attainable. Each direction has exactly 2^(8n−35) ordered bases for n free bytes. This is a fraction 2^−35 for uniform bases conditional on that direction, without any independence assumption across rounds. It counts both orientations. K02-04's fixed single target used only one of the 32 combinations.

For equal final n=153 through 159, exactly 3(n−152) directions attain five operations. For complete unconstrained 160-byte blocks there are 24. Multiply these direction counts by 2^(8n−35) for total ordered pairs. For unequal final lengths the seven eligible five-cell directions instead have local cost seven. Thus no unequal final pair attains five operations. A six-cell direction could still cost six.

| Equal n | Active substitution minimum |
|---|---|
| 1–120 | At least 8 |
| 121 | At least 6 |
| 122–152 | Exactly 6 |
| 153–159 | Exactly 5 |

The bound through 120 uses the local costs of 11 or 12 for all listed six- and seven-cell short directions. For n=122 the script solves five first-input equations with rank 40, choosing a cancelling input wherever possible. The saved base and XOR give six operations under C chi. The same target remains solvable for all longer lengths by rank monotonicity, not necessarily with the same base. The script also checks an explicit 153-byte five-operation pair. Operation count is verified by counting nonzero output bytes immediately after chi, valid by bijectivity of S. For unequal lengths the lower bounds are eight at m≤119 and six thereafter. The 24 rank checks cost at most 24×1280 prefix calls and elimination in 40 dimensions.

## K05-06 | Analytical classification of pressure output prefixes

Consider one unrotated pair a,b at the input of pressure. Set f=b XOR (b>>17), u=a+f, v=b+(u XOR (u<<31)), with word addition modulo 2^64. Fix any input XOR masks α,β and let φ=β XOR (β>>17). Quantify over all 128-bit base pairs. For k≤31, v modulo 2^k equals a+b+f modulo 2^k. The following conditions are necessary and sufficient for the low k bits of the v XOR to be constant over every base.

* k=1 always works by parity.
* k=2 works precisely when the low bits of α,β,φ are all equal.
* For 3≤k≤31 all three masks must vanish below bit k−1.

When lower masks vanish, the constant is the XOR of the three masks truncated to k bits. In the exceptional two-bit case with three low flips, the carry into bit 1 is the majority of three bits. Complementation flips majority, so XOR an additional 2 into that prediction. K04-04 had all three residues equal to 3, giving constant XOR 1 modulo four. The general majority identity holds without assumptions on how the three operands were generated.

**Necessity.** For k=2 and 3, the low k−1 bits of b and f can be independently specified using b's shifted bits, and a is free. The top-bit mask contributions are fixed and cannot remove variation below or entering the top bit. Exhausting the 8 or 64 low-mask triples against all 8 or 64 bases gives only the patterns in evidence/carry05.txt. These are direct calls to scalar pressure. In particular for k≥3 the bottom two mask bits must vanish.

Suppose the lowest nonzero mask bit among the three is h with 2≤h≤k−2. The carry into h is shared by both sums. At bit h write the three base bits as u₀,v₀,w₀ and the incoming carry as t. The next carry parity is floor((u₀+v₀+w₀+t)/2) modulo two. For each nonempty flip subset, its XOR change takes both values as the bits and t range over 0,1. The script checks this finite truth table. Feasibility matters since f depends on b. Choose b with low bit set, bit h equal to v₀ and bit h+17 equal to v₀ XOR w₀, all other bits zero. The sum q of b and f residues below h satisfies 0<q<2^h. Choose a's low h bits zero or 2^h−q for t=0 or 1, and set bit h freely. These choices realize the entire table, including when h≥17. The varying carry parity changes output bit h+1 despite its fixed operand flips, a contradiction. The code checks these choices at every h through 29 and additionally h=1 with adjusted b. This is a constant-size truth table per level, not enumeration of full states.

The classification is before the odd-pair rotation and final routing. It is universal over pressure bases only. Restricted message families may forbid counterexamples. No necessity claim extends above bit 30 where the shift term enters. In particular it does not rule out isolated higher-bit equalities or parity relations.

## Verification, reproduction and inventory

Run from the workspace root with Python assertions enabled

    { time bash experiments/run05.sh; } > logs/replay05.txt 2>&1
    { time python3 experiments/count05.py > evidence/replay-count05.txt; } > logs/replay-count05.txt 2>&1

GCC 13.3.0 -O3 -std=c11 -shared -fPIC -pthread, Python 3.12.3. The main run took 9.199 s wall, 9.098 s user, 0.077 s system. The count supplement took 0.498 s wall. No random seeds, solver, timeouts or incomplete searches. All loops have fixed bounds. Peak RSS was not measured. The programs load selected existing definitions from experiments/field04.py and experiments/check04.py and compile experiments/model04.c alongside the unchanged scalar source. The experimental model and original are separate functions. The earlier branch proof is used as a premise. The small-support classification independently recovers the four-cell count and the predicted exceptional substitution counts. No earlier result required correction.

New files are experiments/run05.sh, experiments/check05.so, experiments/algebra05.py, experiments/domain05.py, experiments/carry05.py, experiments/count05.py, evidence/algebra05.txt, evidence/domain05.txt, evidence/list05.txt, evidence/carry05.txt, evidence/count05.txt, logs/run05.txt, logs/count05.txt and this report. RESEARCH_LEDGER.md and RESEARCH_MAP.md are extended. Negative findings include the absence of five-operation unequal pairs, the failure of general commutation and the failure of nontrivial low-flip prefix identities at three bits.

## Assessment and priorities for Iteration 06

1. Determine whether the remaining short and unequal cell bounds are attainable, particularly at the 120/121-byte boundary.
2. Determine which of the exact five-operation targets retain useful restrictions in later layers under common-state absorption.
3. Classify higher pressure prefixes with the left shift active and distinguish selected-bit relations from whole-prefix constancy.
4. Test whether the 22-dimensional commutation kernel has any stability under actual neighboring layers.

These are open questions. The component results and exact populations do not extend the earlier two-round unrestricted observation to valid padded messages.

## Source integrity and isolation

Original source SHA-256 values verified before and after execution against SOURCE_MANIFEST.sha256

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only explicit authorized filenames and campaign artifacts were used. Compiler temporary storage and generated files stayed in the workspace. No outside research, connected services or directory searches were used. No new isolation incident occurred. The original Iteration 01 line-count glob remains a historical uncertainty about possible additional matches, with no unauthorized information observed.
