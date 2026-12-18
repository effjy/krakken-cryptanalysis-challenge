# Iteration 01 | Scalar construction and chosen differences

## Executive summary

For one complete round, two chosen states suffice to test 23 independent parity constraints on output differences. This holds for every base state along a particular eight-dimensional input space. On the zero-based space the same projected differences span all 32 dimensions after two and eight rounds. The paired nonlinear layer also admits exact single-substitution differentials. Neither result establishes a weakness of the eight-round hash.

## K01-01 | Analytical theorem with finite computational checks

On 32 unsigned 64-bit lanes, every scalar round and thus every implemented round count is bijective. Assume valid state storage and initialized constants. Counts clamp to 0 through 8. Here is the forward specification and inverse argument in source order (krakken.c lines 129–314).

* Lane 4c+y has column c modulo 8 and row y from 0 through 3. Theta XORs into every lane of c the previous column parity rotated right one XOR the next parity. Four copies cancel in each parity, so theta is self-inverse.
* At fixed row and byte offset, multiply by M with entry m[(j−i) mod 8] at row i, column j, m=(1,1,4,1,8,5,2,9). Arithmetic uses binary polynomials modulo 0x11d. Doubling masks byte crossings and reduces each high bit separately. Multiplying the spaced flags by 0x1d cannot carry across bytes. Every nonzero element has an inverse by exhaustive table check. M is a polynomial in a cyclic shift P with P^8=I. In characteristic two, M^8=(XOR m)^8 I=3^8 I=0x1c I in this field. Hence invert by M^7 divided by 0x1c.
* Rotate lanes left by the source rho vector (lines 44–49), then send c to c+3y. Undo in reverse order.
* Pair even and following odd columns within each row. With odd bytes aligned by a 32-bit rotation, each byte pair maps (a,b) to y=S(a XOR b), z=S(b XOR y). S is the header table. The packed comparison adds at most 254 per byte and flags exactly zero differences. Spaced flags times an entry occupy disjoint bytes. S enumerates 0 through 255 once each. Recover b=S⁻¹(z) XOR y then a=S⁻¹(y) XOR b.
* For stages k=0..4 pair lane indices differing in bit k, lower first. XOR second into first, then XOR updated first rotated left by (13,23,37,41,53)[k] into second. Reverse stages and XOR operations.
* In each column pair rows (0,2) and (1,3). Update A by adding B XOR (B >> 17), then B by adding updated A XOR (A << 31), modulo 2^64. Rotate the odd pair left by 7 and 19 respectively. Undo rotations then subtract in reverse order.
* XOR round constants and send lane i to 7i mod 32 with left rotation 11. The multiplier is odd and invertible. On this little-endian run all 2048 constant bytes matched Python SHAKE128 over ASCII `Krakken-2048 Abyssal v1 - Primary ` including the trailing space. The source decodes little-endian and substitutes 0xDEADBEEFCAFEBABE for zero words.

The scalar hash (lines 316–362) starts at zero, XORs 160-byte blocks into native state bytes and permutes after each. Capacity is 96 bytes. Always append a final block with remainder followed by 06, zeros and final 80 (hex), combining to 86 for remainder length 159. Read up to 160 bytes per squeeze and permute between chunks. Positive output lengths therefore share prefixes. Native byte layout also affects constant generation. Cross-endian equivalence remains untested. Header AVX2 declarations lack definitions in the supplied C file. The theorem excludes structural state loss through a round, with no claim of hash injectivity or pseudorandomness.

## K01-02 | Exact finite computational proof

M has byte branch number 9 over this field. For k=1..8 all 12,869 nonempty square minors are nonsingular. The script enumerates all k-column subsets and row subsets from size 8 down to k−1, reduces by field elimination and records deficient counts and kernel examples. Any nonzero input supported on k positions cannot vanish on k output rows. A unit vector attains equality. The original C layer agrees on all 64 binary basis vectors of row zero, byte zero. Identical row loops and independent bytes extend this check. Work per submatrix is O(8³), with a 256² product table. This excludes low branch number within one slice only.

## K01-03 | Exact finite computational proof and analytical theorem

For S, define D(e,f) as the number of bytes x with S(x) XOR S(x XOR e)=f. For e nonzero, counts 0,2,4 occur 32895,32130,255 times respectively. Each row has its unique 4 at S(e) XOR S(0), as checked by the pole search (the histogram and two automatic solutions x=0,e alone would not suffice). All 255 nonzero Boolean output components have degree 7 and the maximum absolute unnormalized Walsh coefficient is 32. The script enumerates ordered pairs, applies binary Möbius and signed Hadamard transforms and tests all translations for the count-4 relation. Work O(256² log 256) with O(256²) storage.

For every paired input difference (p,q) and output difference (h,k), the exact ordered count is

    D(p XOR q,h) × D(q XOR h,k).

Indeed u=a XOR b and v=b XOR S(u) are independent uniform bytes under uniform input by triangular inversion. Once the first condition holds the second input difference is q XOR h. Both factors cannot be 256 for nonzero input difference. Thus the maximum probability is 1/64, attained for decimal (38,217) → (217,0). The second substitution sees zero difference. Direct enumeration gives 1024 of 65536 and all aligned input pairs agree with C in the tested byte positions. For all 128 independent pairs together the same maximum holds for uniform full-state input by taking only one active pair. This applies through the invertible linear prefix and butterfly. Modular carries prevent assuming the same full output difference probability.

## K01-04 | Analytical theorem with exact finite computational proof

Let L be theta through pi. For any state X and nonzero byte t compare one round on X and X XOR L⁻¹(t e₀), where e₀ places the byte at lane zero's low end. Pack output bit (11+r[i mod 4]) of lane 7i mod 32 into bit i, r=(0,7,0,19), numbering from zero. The projected XOR belongs to a fixed rank-9 binary space in 32 bits. Its hexadecimal basis is

    105 200000 a10 50000 500000 55000000 a000 10500000 20000

Only two bytes can change after chi, lane zero low and lane four at offset 32. Butterfly is binary linear. After undoing the output routing in the projection, constants cancel and only low addition bits matter. Write A,B for butterfly words in one arithmetic pair. Updated low bits are A₀ XOR B₀ XOR B₁₇ and A₀ XOR B₁₇ because the second addition cancels B₀. Thus the projection of differences is linear in the 16 possible changed bits. Applying the C butterfly to their unit vectors and binary elimination gives the displayed basis. All 256 inputs at X=0 attain span rank 9 collectively, so no smaller universal linear space works. The script verifies L on each generated state and compares predicted and actual projections. The serialized t=1 difference is in evidence/results.txt.

A uniform random permutation on 2048 bits passes this fixed two-query membership test with probability (2^2025−1)/(2^2048−1), by counting nonzero differences. The test requires unrestricted state choice. Its witness changes capacity bytes, so direct first-block absorption cannot implement it.

## K01-05 | Exact finite computational exclusion

At X=0 for each of 2 and 8 rounds, all 255 differences against t=0 span rank 32 under that same projection. Thus no nonzero fixed linear parity on these 32 bits is constant on this particular family. This failed extension says nothing about correlations, other projections or other input spaces. K01-04/05 together use 768 scalar calls and 16 butterfly basis calls plus prefix checks, with at most 256 projected values per sweep.

## Reproduction and verification

From the workspace root run `{ time bash experiments/run.sh; } >logs/replay.txt 2>&1` in Bash. This rebuilds the shared library and regenerates evidence/results.txt. Use little-endian Linux with GCC 13.3.0 and Python 3.12.3, assertions enabled. Flags are -O2 -shared -fPIC -pthread. No solver or randomness. Fixed loops terminate on exhaustion or fail on assertions. Recorded wall time 2.056 s, user 2.025 s, system 0.031 s. Peak memory was not measured. The experimental Python model isolates components and selects reduced counts through the original API. No round operations were changed. Two preliminary assertions failed during model development. Inverse rho must precede inverse M, and the second low bit must cancel B₀. Both corrections are included and checked. The C butterfly is shared with the model, so that stage lacks an independent implementation.

Original SHA-256 before and after matched.

    4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
    83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h

## Ranked unresolved questions

1. K01-Q1. Which low-activity chi inputs are reachable using only the 160-byte rate? Compute binary support restrictions under L.
2. K01-Q2. Can other input spaces preserve projected parities through two rounds? Include carry dependencies and independent butterfly verification.
3. K01-Q3. Does the count-4 relation admit an explicit affine inversion representation, and does it interact with the diffusion field?
4. K01-Q4. Do independent hash implementations agree at padding and squeeze boundaries and across byte orders?

## Inventory and isolation

SOURCE_MANIFEST.sha256 holds initial hashes. RESEARCH_LEDGER.md and RESEARCH_MAP.md index findings and open work. experiments/study.py, experiments/run.sh and experiments/scalar.so are the model, runner and compiled original. evidence/results.txt contains exhaustive summaries and witnesses. logs/run.txt records the successful run. iterations/ITERATION_01.md is this report.

Only the two supplied files informed this investigation. No external service, repository, parent or sibling directory was consulted. All generated artifacts and compiler temporary storage stayed in the workspace. One initial line-count command used a broader filename glob than intended (krakken.*[ch]) with output filtered to the two authorized names. No unauthorized information became visible. The filter cannot certify that no additional matching file was counted, so strict input isolation for that command cannot be independently confirmed. Subsequent source reads used explicit filenames.
