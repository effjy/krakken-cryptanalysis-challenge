# Iteration 02 | Exact rate reachability and a conditional one-round differential

## Executive summary

For a nonzero rate-only XOR before round one, the separate attained minima at chi are **six input bytes, four paired cells and five active byte substitutions**. Exactly eight differences attain four cells. Six survive equal-length final padding at length 159. Conditioning five first-substitution inputs gives a two-query prediction of 60 individual output XOR bits in the rate after one round. The prediction fails on a recorded pair at two and eight rounds. No full hash break follows.

All results concern valid initialized scalar execution, little-endian byte layout, XOR differences, zero-based indices and positive requested digest length. Use K01-01 for layer definitions and K01-02 for the all-minors property. The independent Python prefix and butterfly agree with the compiled source on every one of 2048 binary basis vectors each. Both maps are binary linear by their definitions. The source is unchanged. The reduced experiment calls the rounds API and explicitly takes the first 160 bytes when modeling reduced output.

## K02-01 | Analytical theorem on input domains

Write L for theta, M, rho, pi in execution order. A raw input byte is one nonzero byte of L(delta). A cell consists of byte k in an even column and byte k XOR 36 in its following odd column, using flat byte offsets. A cell is active if either byte differs. An operation is active when its actual S input differs. By S bijectivity its output then differs too, so the number of active operations equals the byte weight immediately after chi. Every active cell costs at least one operation.

* With unrestricted state choice L is invertible. One raw byte and one cell are attainable simultaneously. One operation is attainable by setting both aligned differences equal and nonzero, which cancels the first S input. These are separate minima.
* With an identical preceding state, arbitrary full 160-byte blocks realize exactly all rate differences (capacity bytes 160–255 zero). The first full block qualifies even though a later padding block is compulsory. For final remainders of equal length n from 0 through 159 the possible differences are exactly those supported at offsets below n. Distinct messages of length zero are impossible.
* For different final lengths n<m<160, bytes before n are arbitrary, byte n is 06 XOR an arbitrary byte, subsequent bytes below m are arbitrary, byte m is 06 and later bytes are zero. For m=159 this uses 80 XOR 86. Thus unequal final lengths impose a highest nonzero byte equal to 06. These claims follow directly from krakken.c lines 335–350 and apply after any common full-block prefix. With different preceding states the capacity XOR survives absorption and this reduction need not apply.

These are exact support statements with linear-time block construction. They do not imply arbitrary control of the base state after a prefix.

## K02-02 | Analytical reduction and exact finite proof of minima

Let U be the rate difference, T=theta(U), Z=M T before rotations. A slice fixes one byte offset across the eight columns of a row. Each nonzero slice coming from k possible source columns has at least 9−k nonzero lanes by K01-02. A lane means one word. Rho and pi preserve lane activity but can split a byte. The following arguments count active rows of Z.

1. If any row vanishes, its T row vanishes. Theta adds a common word per column to all rows. In capacity columns 5,6,7 that word must therefore vanish. Every row of T is then supported in columns 0–4. Every active row has at least four lanes and two cells.
2. For one active row, column parity is unchanged by theta. Since U is zero outside the rate, the common words in columns 5 and 7 are respectively the rotated parity of column 4 and parity of column 0. Both must vanish. Thus only columns 1,2,3 of T are available. Conversely every such T works by taking U=theta(T). Each nonzero slice costs at least six lanes. Multiple slices can merge into the same output byte, handled separately below.
3. In any row a cell containing two active lanes from the same original slice requires the two rotations to differ by 32 modulo 64 within seven bits. The possible within-byte source bit positions differ by at most seven. In post-pi pair order the even-minus-odd rotation differences modulo 64 are

       y0   60  3 42 16
       y1   37 48 25 35
       y2   45 49 63 47
       y3   23  6 22 45

   Only row 1 can pack two such lanes. With two active rows and at most four cells each row must have exactly four lanes and two cells. For multiple slices in a row each slice must occupy all four lanes, but the paired bits in the same slice must then land in those same two cells. This is impossible for the row other than 1. Three rows cost at least six cells.
4. If all four rows are active, four cells require one per row. The XOR of two Z rows is M applied to a rate-supported row because theta's common terms cancel. If unequal, their difference needs four lanes in one slice, forcing two disjoint pairs in that slice, impossible by step 3. Thus all four rows coincide before rotations. Their parity is zero, giving T=U, which requires four lanes per nonzero row, a contradiction. For fewer than six raw bytes at least three rows have just one byte. These three coincide by the same row-difference bound. In fact even one such row is impossible here since T column 6 is always zero (both adjacent U parities vanish), whereas the inverse M of a single nonzero lane has all eight lanes nonzero by the minors property.

### Multiple slices in the one-row case

For at most four cells there are at most eight byte slots, two per cell. Each nonzero source slice needs six distinct lanes. Two slices must therefore share at least four lanes. A shared lane can fit both in one byte only for adjacent cyclic slices. The following exact support enumeration includes all possible splitting and merging. See the supplementary computation below for the pruning and results.

One rotated byte intersects at most two original slices. Eight slots cover at most 16 lane-slice incidences, excluding three slices. Two nonadjacent slices require at least 12 slots. For adjacent slices we may use offsets 0 and 1 by cyclic byte translation of T through M, rho and pi. This does not require theta to commute with M.

For each row, make 48 binary columns L(theta(T)) for unit bits in those two slices at columns 1–3. Enumerate all four-element subsets of possible cell keys, zero the allowed slots in each binary column and find dependencies by highest-bit XOR elimination tracking source coefficients. This kernel is exactly the feasible source space for the support. Smaller supports are included by extension. Row key counts are 21,16,20,18. Of 5985,1820,4845,3060 masks respectively, only two in row 1 have nonzero kernels, both dimension one and each confined to one slice. Thus no merging exception survives. logs/adjacent.txt records the exhaustive check. The single-slice search in evidence/rate.txt independently finds no support of size three and one dimension-one support of size four in row 1 at offset zero.

Define D(t,y,j) by placing the three little-endian bytes of hexadecimal t in columns 1,2,3 at row y byte j of T, then applying theta. The complete four-cell list is D(adb46a,1,j) for j=0 through 7. Each has seven raw bytes. Their required prefix lengths in bytes are 160,154,155,156,157,158,159,160. Thus 154 is the shortest equal final length permitting four cells. For unequal lengths use the highest-byte test of K02-01. Neither length-160 case fits final padding (highest bytes 80 and 56 hex). D(40414,2,0) attains six raw bytes with two 153-byte messages, one zero and one the truncated difference. D(adb46a,1,2) attains four cells with two 155-byte messages constructed likewise.

### Operation count

For aligned byte differences p,q and base first input u, first S difference h=S(u) XOR S(u XOR p XOR q). The second S is inactive exactly when h=q. At j=0 the four-cell list gives decimal (110,4),(0,90),(5,32),(16,3). Exhaustion of u gives 0,2,0,2 choices for h=q. All first inputs differ. Byte translation preserves these counts. Thus four cells force at least six operations, and five or more cells force at least five.

For D(64bda0,1,0) all five cells have two choices each for h=q and p differs from q throughout. Choose the least u in each. The linear map from 153 message bytes to these five u bytes has rank 40. Solve for the target XOR the padding contribution. The first 8/5/5 witness in evidence/rate.txt records both the base and XOR in hex. The unchanged C chi confirms five operations. Hence all three separate minima are attained for rate blocks and in the union of valid final-message pairs. They also hold at equal length 159 by extending the first two witnesses with zeros and using the recorded 159-byte operation witness. No claim of simultaneous attainment is intended.

For support enumeration the dominant adjacent check takes 15,710 masks with at most 48² XOR reductions each on 2048-bit vectors, streaming one mask at a time. Single-slice searches also explore five cells, with 24 source bits, and the five-column two-cell control uses 40. Five-cell enumeration was limited to single slices and is not a classification. The first pilot allocated only 129 bytes for the six-byte example and failed serialization because theta populates all four rows in column 4. logs/pilot02.txt records the partial sweep. logs/pilot02b.txt records the corrected exploratory run.

## K02-03 | Analytical one-round subspace test and exact controls

Take D(adb46a,1,2) with any base, including a padded 155-byte message. Use the 32-bit K01-04 projection on full outputs. Project the 64 unit bits of the four possible post-chi cells through the independent butterfly and the low-bit formulas of K01-04. The resulting rank is 26. The basis is recorded as “four projected basis”. Every output XOR must pass membership because the two modular additions are linear at their low bits. Two chosen queries succeed with certainty, versus (2^2042−1)/(2^2048−1) for a uniform permutation. Preprocessing uses 64 butterfly evaluations and binary elimination on 32-bit vectors. Store 26 words. The rank is an upper bound on the actual difference span. For bases encoding integers 0–255 little-endian in 155 bytes, observed ranks were 9,32,32 at rounds 1,2,8. The latter two exclude any universal homogeneous parity in this projection for that family. This is a full-state observation, not a digest test.

## K02-04 | Analytical conditional differential with finite certificates

The strongest reduced result uses D(64bda0,1,5) with 158- or 159-byte messages. The five least-u conditions above translate to this slice and have rank 40 at both lengths. For length n the chosen affine family contains 2^(8n−40) bases by rank-nullity. For each, XOR D into the message to obtain its partner. All five second S inputs are unchanged. The post-chi XOR is exactly q at each even byte and zero elsewhere. The final two 8/5/5 witness lines give concrete message pairs. An arbitrary common prefix would require adjusting for the chaining state.

Propagate this fixed XOR through the butterfly. For a pressure pair write A,B for its word differences, F=B XOR (B >> 17), D'=A XOR F. Up to and including the lowest set bit of A OR F, the updated first difference equals D' because carry into every such bit agrees. If both vanish use all 64 bits. For the second addition truncate that known prefix further through the lowest set bit of B OR D' OR (D' << 31), with the same zero convention. In this prefix the result is B XOR D' XOR (D' << 31). Unknown higher bits cannot affect lower ones. Rotate and route these known bits as in K01-01. Round constants cancel. This gives 90 fixed positions, 60 within the first 1280 bits. The “fixed bits” line gives mask and expected XOR value as little-endian state integers. Truncate both to the observed length and accept exactly when masked output XOR equals the value.

With the saved pair and masks, preprocessing is constant, storage under 2 KiB and two queries suffice. Regeneration uses at most 1272 prefix columns and elimination against 40 pivots with source bitsets, plus one butterfly and word scan. Success is certain for the one-round variant. For an ideal random permutation observed through the rate, acceptance is 2^1988/(2^2048−1), or 2^1958/(2^2048−1) for the full 90-bit check, since the specified pattern includes a one in the rate. Independent random strings give 2^−60 and 2^−90. The mask was selected from the model before testing an oracle. No inference about eight-round security follows.

The script checks full one-round differences for the 159-byte base and each of 1232 individual kernel directions. The proof covers their combinations. It also compares every saved message's actual 160-byte scalar hash to the eight-round padded-state computation. For the saved 159-byte pair, 30 of 60 predictions fail after two rounds and 22 after eight. The 24-entry scan evaluates formal carry masks for three candidate patterns and eight translations, including some that require full blocks. It does not prove optimality or feasibility of every scan entry.

## Assessment and ranked unresolved questions

K01-Q1 is resolved for the three first-round minima under rate-only control. K01-Q2 now has a conditional one-round extension and specific counterexamples. K01-Q4 received limited padding checks. K01-Q3 remains open. No correction to Iteration 01 is required. No collision, preimage shortcut or eight-round distinguisher was established.

1. K02-Q1. Can a constrained first-round output family retain a provable relation through a second chi?
2. K02-Q2. What are the minimum activities for shorter equal final lengths and unequal lengths separately?
3. K02-Q3. Can a complete five-cell classification or additional carry constraints improve the observed rate prediction?
4. K02-Q4. Resolve the outstanding S representation and independent cross-platform hash checks.

## Reproduction, inventory and isolation

From the workspace root with assertions enabled run

    { time bash experiments/run02.sh; } > logs/replay02.txt 2>&1
    { time python3 experiments/adjacent.py; } > logs/replay-adjacent.txt 2>&1

The first rebuilds experiments/rate.so from the original with GCC 13.3.0 -O2 -shared -fPIC -pthread and runs experiments/rate.py under Python 3.12.3. The second uses that library and the function definitions in the same script. Recorded wall times were 11.680 and 1.718 seconds. Peak RSS was not measured. No randomness, solver, timeout or heuristic termination. All final finite loops completed. New outputs are evidence/rate.txt, logs/run02.txt, logs/adjacent.txt and the two pilot files named above. The remaining new files are this report and the three scripts named in the reproduction instructions or description. RESEARCH_LEDGER.md and RESEARCH_MAP.md were extended.

Original SHA-256 values checked against SOURCE_MANIFEST.sha256 before and after research

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

Only explicit source filenames and this investigation's artifacts were used. All generated files and compiler temporary storage stayed in the workspace. No external information, directory search or service was accessed. No new isolation incident occurred. Iteration 01's broader filename glob remains a historical limitation. No unauthorized content was visible then, but additional matches could not be excluded.
