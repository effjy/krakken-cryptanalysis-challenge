# Krakken-2048 scalar permutation

The complete eight-round map is an even permutation on the set of 2048-bit states. This is a global structural restriction with prohibitive black-box verification cost. The byte circulant has optimal single-slice branch number despite its eighth power being a scalar. Neither observation establishes a practical eight-round attack. This review covers the scalar source supplied with the header.

## Round reconstruction

Number lanes by 4c+y, with eight columns c and four rows y. All lane rotations wrap at 64 bits. Each round applies the following operations in order.

1. XOR the four lanes of each column to form P[c]. XOR ROR(P[c−1],1) XOR P[c+1] into each lane of column c, indexing columns modulo eight.
2. In each row and byte position, replace byte c by the sum over i of m[i] times byte c+i, with m=(1,1,4,1,8,5,2,9). Addition is XOR and multiplication reduces modulo 0x11d.
3. Rotate each lane left by its source-indexed rho table entry. Move (c,y) to (c+3y mod 8,y).
4. For consecutive even/odd column pairs in each row compute A=S(a XOR ROL(b,32)), then B=S(b XOR ROL(A,32)). S applies the header table separately to each byte. The packed equality test adds at most 254 within each byte, so no carry crosses a byte boundary. Each selected table value occupies a disjoint byte.
5. At lane-index distances 1,2,4,8,16 pair indices that differ in that bit. Set A=a XOR b and B=b XOR ROL(A,r), respectively using r=13,23,37,41,53.
6. Within each column process row pairs (0,2) and (1,3). For each pair set A=a+(b XOR (b>>17)), then B=b+(A XOR (A<<31)), modulo 2^64. Rotate the outputs of the second pair left by 7 and 19 respectively.
7. XOR round-specific constants into all lanes. On little-endian hosts the generator uses SHAKE128 on the ASCII string `Krakken-2048 Abyssal v1 - Primary ` including its trailing space. It decodes successive eight-byte chunks little-endian and replaces zero by 0xDEADBEEFCAFEBABE.
8. Move lane i to 7i modulo 32 and rotate its value left by 11. The next round starts with the resulting state.

## Full-round sign and invertibility (proof)

Theta preserves each P because it adds the same correction four times. A second application therefore cancels the first. The circulant has rank eight by exact field elimination below. Rho, pi and the final shuffle permute coordinates. The S table contains every byte once. Given A,B, recover b by undoing S on B and XORing ROL(A,32), then recover a analogously. Each butterfly reverses by recovering b first. Undo the ARX rotations and the two additions in reverse order by subtraction. Constant XOR is self-inverse. These inverses prove bijectivity for every round count.

Any permutation gate on k<2048 bits has even sign when extended to the full state. Its action is repeated on 2^(2048−k) disjoint copies. The circulant acts on independent 64-bit slices, chi and ARX on independent pairs, and the butterfly on pairs at each stage. Coordinate swaps, rotations and constant additions by XOR likewise decompose into proper-subset gates. For theta, every invertible binary linear map is a product of coordinate swaps and single-bit XOR additions by Gaussian elimination. Thus every layer and their composition have positive sign. An ideal uniformly sampled permutation has positive sign with probability 1/2 by pairing each permutation with its composition with a fixed transposition. This property holds even for one round. A generic verification by storing all images and counting cycles takes O(N) state operations, N queries and O(N) state records for N=2^2048. The structural proof requires zero oracle queries. No cycle enumeration was performed.

## Circulant power versus byte diffusion (proof and exhaustive computation)

Write the matrix as M=sum m[i]T^i where T shifts by one column. Since T^8=I and the characteristic is two, M^8=(sum m[i])^8 I=3^8 I=0x1c I in the byte field. Thus eight consecutive applications preserve every byte support exactly. The script attempts to falsify the identity on each of eight field basis vectors. The actual rounds interpose other layers, so this identity alone gives no eight-round support relation.

The exact minimum of wt(x)+wt(Mx) over nonzero eight-byte x is nine, counting active bytes. To check every proposed smaller total s, choose k allowed input positions and 8−s+k forced zero outputs. A nonzero solution exists exactly when this submatrix has rank below k. Searching s in increasing order also covers solutions using fewer than k positions. A single input byte attains nine. This rules out a sparse single-slice cancellation below the claimed bound. The search uses at most 2^16 support pairs and O(8^3) field operations per pair, a 256-by-256 multiplication table and O(8^2) elimination workspace. It uses no permutation queries. The power check uses 64 matrix-vector products with eight field elements of working state.

## Reproduction and limits

Run `python3 verify.py` from this directory with Python 3 and a C compiler named cc. Expected output reports rank 8, branch number 9, and passing reference checks. An assertion failure gives a nonzero exit. The script builds the unchanged C source into a temporary shared library.

The empirical checks compare 64 binary input basis vectors of one byte slice to C, apply theta twice on 32 seeded states, and compare explicit layer scheduling against the public C entry point on the same states at all nine prefix lengths. The latter uses 288 public calls and 1,152 manually scheduled rounds, with constant working state. It checks scheduling and shares the C layer implementations. It supplies no independent evidence of randomness. Byte separability and row independence justify the slice basis reduction for the circulant. The sign argument depends on the structural decomposition, not on sampling observable outputs. Practical full-round differential, collision and hash security remain unresolved.

## Iteration 2 — Exact matrix structure and indexed-round counterexamples

**Full-round finding.** At each prefix length 1 through 8, one fixed pair disproves preservation of every nontrivial proper member of the natural M-invariant flag lifted identically to all 32 byte slices. This includes affine-coset preservation in the sense that the output coset would depend only on the input coset. It leaves open unrelated subspaces and restrictions to particular cosets.

### Classification on one byte slice (proof)

Let F be the byte field and u=T+I. The column space is the regular module F[u]/(u^8), since the eight cyclic shifts of a coordinate vector form a basis. In this ring the matrix is multiplication by m(1+u). Its constant coefficient is 03 and its linear coefficient is the XOR of the odd-indexed coefficients, 0c (hexadecimal). Thus D=M+03 I equals u times a unit. The powers 1,D,...,D^7 have distinct lowest degrees and form a basis. Consequently F[M] is the whole ring. Its submodules are its ideals, exactly (u^j) for j=0,...,8, since every nonzero element of least degree j generates (u^j).

Both characteristic and minimal polynomial are (X+03)^8. There is one Jordan block, with ordinary eigenspace the constant columns. Write U_k=ker D^k=(u^(8−k)) for 0≤k≤8. Its dimension is k. Equivalently, the flag can be generated with successive column differences T+I. For any polynomial f, let v be the multiplicity of root 03 capped at eight (take eight for the zero polynomial). Then ker f(M)=U_v and rank f(M)=8−v, by factoring off the unit. All positive powers of M have rank eight. For positive n, M^n+03^n I has v=min(8,2^ord₂(n)), by factoring n into an odd part and a power of two. This explains persistence for consecutive matrix applications, independently of observed diffusion weights.

The scalar 03 has order 51 by direct field multiplication. The factor M/03 is unipotent of order eight because D^4 is nonzero and D^8 vanishes. The factors commute and have coprime orders, giving **ord(M)=408**. The script also checks that a single coordinate byte 01 first returns at step 408 in C and checks every generalized-kernel dimension against C images of the field basis. These are component identities. No ideal full-permutation false-positive rate applies to internal matrix inspection. Verification uses 408 sequential C matrix calls plus 288 calls for the eight basis vectors across powers 0 to 8, small 8-by-8 field matrices, and the inherited 256-by-256 product table. No message or permutation queries are required.

### Which layers preserve constant columns?

Let E be U_1 in every byte slice, dimension 256 over the binary field. For a linear layer L the following are exact dimensions of E intersected with its inverse image under L.

| Layer | Dimension |
|---|---:|
| Theta | 256 |
| M | 256 |
| Rho | 4 |
| Pi | 256 |
| Butterfly | 0 |
| Final shuffle | 256 |

The script applies each unchanged C layer to the 256 binary basis elements of E, subtracts column zero from each other column by XOR, and calculates the nullity of this map. This is exhaustive linear algebra. It costs 256 layer evaluations per row of the table, at most 256 binary pivot reductions per image and at most 256 pivots of 1792 bits. No permutation queries. Theta and M are bijections on E, so the same four-dimensional bound holds at the output of their composition followed by rho for inputs constrained to stay in E there. Those four dimensions are the independent all-zero/all-one words of the four rows immediately before rho. Pi maps E onto itself.

Pressure maps E onto itself because every column executes identical invertible operations, including the carries. Chi already takes zero outside E, yielding repeated bytes a5 and ce in adjacent columns. Each of the eight constant additions takes zero outside E as checked in C, although constant addition cancels in XOR differences. Neither the chi zero witness nor the butterfly rank alone proves a claim about their composition. The table and these witnesses describe exposed components on unrestricted internal states.

### One witness falsifies an entire flag at eight prefix lengths

Compare the all-zero state with the state having word value 1 at indices 0,4,...,28 and zero elsewhere. Their difference is in E. In a single slice U_7=(u) consists exactly of vectors with zero column sum (evaluation at T=1). Hence a nonzero XOR across the eight output words of even one row proves that the output difference lies outside the largest proper lifted flag member. The computed row-zero XORs in prefix order are

```
921573aeb34860d1  ba63ed6af2c82404  8123bbffc0630b1a  24e419a1bb21bb0d
41bb12ea2f80f79b  30ed3e9d89c47507  690219613f955b86  bb57d033aa50d99b
```

These are exact computational counterexamples on unrestricted states, including the original eight-round schedule. By nesting, they rule out even a map from the zero coset of any nonzero lifted flag member into a single coset of any proper lifted member. For a uniform ideal permutation the probability that this pair *passes* the largest-space containment test is (2^1792−1)/(2^2048−1). The observed failure is ordinary under that null. No independence between prefix lengths is assumed. The test uses two states per length, 16 calls totaling 72 rounds, two working states, and no preprocessing. The pair includes capacity-word differences and supplies no first-block hash-message witness.

### Exact limit of sign information (proof)

Set N=2^2048. For any consistent transcript fixing q distinct input-output correspondences, exactly (N−q)! completions exist. If q≤N−2, exchanging the images of two unassigned inputs pairs the even and odd completions. Thus an adaptive classical algorithm with forward and inverse access sees identical transcript distributions for uniform even and uniform unrestricted permutations through N−2 distinct correspondences. This bound concerns information from sign alone. At N−1 forward queries the last image is forced and the parity test accepts the unrestricted ideal with probability 1/2. It needs O(N) stored state records and O(N) state operations by cycle counting, with zero preprocessing. The proof applies to unrestricted permutation access at any positive Krakken round count and to any other known-even construction. It establishes no hash-message test.

### Reproduction, scope and next question

Run `python3 verify_iteration2.py` from this directory. It first runs the retained iteration-one checks and then builds a temporary library from the original source. The compiler, Python, and product-table initialization are the only setup. All iteration-two checks are deterministic.

No positive complete-round distinguisher from the M power identity was established. The counterexamples address the same flag at input and output. They leave open different intermediate spaces, higher-order relations, carry-dependent trails and restrictions of the permutation to reachable sponge states. For iteration 3, the most informative structural question is which subspaces of the full linear prefix are carried to different spaces of the same dimension, and whether serial substitution preserves any of those images. The fixed-flag calculation does not answer that question.

## Iteration 3 — Prefix transport and the serial substitution

The first four layers carry a 40-dimensional part of the 1024-dimensional lifted U₄ back into U₄. The serial substitution then decomposes into 128 independent **16-bit** permutations. Within each permutation the two substitutions share an intermediate byte. The first eight output coordinates have Boolean degree seven and the last eight have degree thirteen. These findings reach internal boundaries of round one.

### Prefix transport (exact binary algebra)

Write P=pi rho M theta, and reuse U_k for the full lifted space. In the script, column j of P is the independently modeled image of bit j, checked against all four original C functions on that bit. Linearity makes these 2048 checks exhaustive. The matrix has rank 2048. For a coordinate projection retaining t different bits, the kernel of the projected unrestricted prefix has dimension 2048−t. This follows from surjectivity and also applies when the selected bits are taken after an invertible linear change of prefix-output coordinates.

The following entries are dim(P(U_k) ∩ U_h), equivalently dim(U_k ∩ P⁻¹(U_h)). Rows and columns are in ascending order from 1 through 8.

```
   4    4    4    4    5    5   11  256
   4    9    9    9   10   12  261  512
   4    9   14   17   23  266  517  768
   4    9   17   40  273  521  772 1024
   5   10   23  273  526  777 1028 1280
   5   12  266  521  777 1033 1284 1536
  11  261  517  772 1028 1284 1540 1792
 256  512  768 1024 1280 1536 1792 2048
```

For verification put D=T+I with T shifting columns. Take the first 256k binary coordinates through D^(8−k). Their independence is checked after transport and they span U_k by iteration 2. The entries are 256k minus the rank after applying D^h P to that basis. As a scale comparison, for an ideal uniform *invertible linear* prefix, the expected count of nonzero points in the middle intersection is (2^1024−1)²/(2^2048−1), by linearity of expectation. The probability of dimension at least 40 is therefore at most that expectation divided by 2^40−1. This is an internal linear-map comparison. It supplies no output test on the ideal full permutation.

### Sponge restriction (exact binary algebra)

On a little-endian host, take V to be differences of the first 160 message bytes with capacity fixed, or differences of exactly 159-byte messages with their final padding byte fixed at 86 hex. For h=1,...,8 the dimensions of P(V) ∩ U_h are respectively

| Input domain | Intersection dimensions |
|---|---|
| Full first rate block, 1280 free bits | 0, 0, 2, 256, 512, 768, 1024, 1280 |
| Padded 159-byte message, 1272 free bits | 0, 0, 0, 248, 504, 760, 1016, 1272 |

The calculation restricts the columns before computing each nullity. At fixed message length, padding translates the input space. Each affine intersection is either empty or a translate of the corresponding linear intersection, while differences always belong to the linear space. In particular, fixing the last byte eliminates *all* the U₃ directions present in the full rate-block case. The first 160-byte block still requires a subsequent padded absorption before a digest exists.

### Exact serial-cell model and spectra

In each paired lane match byte j of the even lane to byte j+4 modulo eight of the odd lane. Call them a and b. The two rotations pair the same bytes in both directions. Each cell implements A=S(a⊕b), B=S(b⊕A). Holding every other cell fixed leaves its outputs fixed, so the minimum nonzero activity measured in **paired cells at this boundary** is one on unrestricted states. This follows from prefix bijectivity and cell bijectivity. Even within the active cell, changing a and b by the same nonzero byte leaves A fixed. No minimum under padding constraints was established.

Define d(i,j) as the number of byte inputs with S(x)⊕S(x⊕i)=j. For input difference (i,j) and output difference (p,q) the exact paired-cell DDT count is

```
d(i⊕j,p) · d(j⊕p,q).
```

Indeed x=a⊕b and y=b⊕S(x) range over all byte pairs exactly once. Once the first difference equals p, the second lookup sees difference j⊕p. Likewise if W(m,n) is the unnormalized signed byte Walsh sum with input mask m and output mask n, the signed cell sum for input masks (i,j) and output masks (p,q) is W(i,p⊕i⊕j) W(i⊕j,q). Substituting a=x⊕y⊕S(x), b=y⊕S(x) separates the exponent. Both formulas are counts over the whole cell. Conditioning a base state on a restricted affine space can change them.

The verifier enumerates complete byte tables. Over nonzero row and column indices, the maximum DDT count is 4, the maximum boomerang connectivity count is 6, the maximum absolute Walsh sum is 32, and the maximum absolute derivative autocorrelation is 32. The latter is the signed sum of an output parity over a fixed input derivative. Dividing Walsh and autocorrelation by 256 gives their correlation normalization. The boomerang count uses both inverse lookups explicitly. These byte maxima do not supply a paired-cell boomerang table.

All 65,536 paired byte inputs were compared against original C chi, eight per call. A binary Möbius transform of that verified truth table yields coordinate degrees (7 repeated eight times, 13 repeated eight times). Thus every eighth derivative of a first-byte coordinate and every fourteenth derivative of a second-byte coordinate vanishes throughout the cell. The exact degrees also falsify the analogous universal identities one order lower. As a component-level example, on any fixed 14-dimensional affine input flat a fixed second-byte coordinate has even parity. For an ideal 16-bit permutation, the exact probability of even parity there is the sum over even j of C(32768,j) C(32768,16384−j) / C(65536,16384), by sampling without replacement.

### Verification costs and boundary of the results

Run `python3 verify_iteration3.py` from the source directory with Python 3 and cc. It reruns the original verifier on import. For this iteration, the prefix takes 2048 modeled and 2048 C basis evaluations. Matrix storage is 2048² bits before runtime overhead. Each intersection costs at most O(2048³) bit operations by binary elimination and O(2048²) working bits. Cell verification takes 8192 C chi calls and the degree calculation takes 16·2^15 coefficient XORs with 2^16 packed coefficients. Byte-table construction uses O(256³) byte operations and O(256²) counters. These are offline source inspections with zero external message or full-permutation queries.

The 40-dimensional overlap is the strongest departure measured here from a random linear prefix. The paired-cell formulas establish exactly how the substitutions depend on one another. Neither gives a verified observable relation after Pressure. No new complete-round distinguisher was demonstrated at R1–R8, and there is no internal-state collision, digest collision, preimage or second-preimage result. The full-round carry interactions, paired-cell boomerang spectrum and minimum activity on padded inputs remain unresolved. For iteration 4, the most informative modeling question is how much the paired-cell spectra change when the base input is restricted to the transported padded-message space. Uniform-cell counts alone cannot answer it.

## Iteration 4 — Carry-free coordinates of the indexed round

**Complete-round result.** There are 32 explicitly indexed output bits of R1 whose Boolean degree in the original 2048 input bits is at most 13. The bound also holds upon restriction to the affine space of correctly padded 159-byte messages. It gives an exact integral relation through the final shuffle. The 40-dimensional overlap is unnecessary for this result.

### Proof and scope of the degree bound

For each Pressure pair let a,b denote its two words before addition, and A,B its outputs before rotation. Bit zero of the first addition gives A₀=a₀⊕b₀⊕b₁₇. Bit zero of the second gives B₀=b₀⊕A₀=a₀⊕b₁₇. These identities hold for every base state, including inputs generating long carries elsewhere. For lane i, set n=(0,7,0,19)[i mod 4]. The selected output bit is bit 11+n of lane 7i mod 32. Round-constant bit n of lane i supplies its known additive constant.

The prefix is binary linear. Every chi output coordinate has degree at most 13 by the exhaustively verified 16-bit truth table in iteration 3. Butterfly is binary linear. The two low-bit formulas therefore prove the claimed degree bound on the original input, even after the constant and the shuffle. Consequently the XOR sum of each selected bit over every 14-dimensional affine flat is zero. Restriction to the affine padded domain cannot raise degree. This is a reduced-round permutation property, including on message-encodable states. The hash interface runs eight rounds.

For one fixed flat and one fixed bit, let N=2^2048 and m=2^14. An ideal permutation passes the even-parity condition with probability (1+C(N/2,m/2)/C(N,m))/2, from the hypergeometric distribution and m divisible by four. This reference uses sampling without replacement. There is no assumption that the 32 observed parities are independent. Evaluating one integral costs m full-state evaluations and a streaming parity accumulator. The proof has no oracle-data requirement. The code checks the stronger pointwise output formulas on 32 deterministic seeded states through the unchanged public one-round entry point, for all 32 coordinates. It does not enumerate a flat or measure a success rate. There was no training or mask selection on sampled outputs.

The bit-serial model in the verifier propagates carry c with c_next=xy⊕(x⊕y)c and output x⊕y⊕c at each bit. Using the actual first sum in the second gives an exact forward model, including the correlated carries. For inverse evaluation subtract A⊕(A<<31) from B to recover b, then subtract b⊕(b>>17) from A, undoing rotations first. Parallel evaluation on a pair of inputs gives an exact differential model without multiplying transition probabilities. The verifier compared 34 entire Pressure states, including zero and all ones, against C. The low bits have no incoming carry. General higher positions require the recurrence. At R2 the input to the next set of degree-13 polynomials already contains modular sums. The R1 proof supplies no degree-13 bound on their composition; depths 2–8 remain unresolved.

### Explicit overlap and its support

U₄ consists of states whose first and second 16 lanes agree. Theta and M preserve this periodicity in both directions, since they are invertible and commute with shifting four columns. Pi also commutes with that shift. Immediately before rho, word i in the first half must therefore equal its partner and be fixed by rotation through rho[i]−rho[i+16]. These fixed words have g_i independent bits repeating periodically, where g_i=gcd(64,rho[i]−rho[i+16]). In lane order the periods are

```
1 2 1 1   1 4 1 1   4 16 1 2   1 1 1 2
```

Their sum explains all 40 dimensions. One basis element repeats a single residue class modulo g_i in both partner words, with other words zero. Inverting M and theta gives the input basis, while applying rho and pi gives the paired output basis. The file iteration4_basis.txt records both, one pair per line in hexadecimal with bit zero at the right. The script independently sends every recovered input through the C prefix and verifies equality and rank.

For nonzero members, **prefix-output active-byte weight ranges from 8 to 256**, inclusive as extrema. A nonzero repeated pattern with period at most eight activates every byte of both lanes. The period-16 lane can activate half of those bytes. Distinct lane pairs have disjoint support after pi. The all-ones choice in every pair attains 256. Exactly 16 basis elements have weight 8 and the other 24 have weight 16. More generally the whole byte-weight distribution, including zero, is given by the coefficients of the product of 15 factors 1+(2^g−1)t^16 for g<16 and one factor (1+255t^8)^2. This counts arbitrary combinations without enumerating 2^40 states. These are byte weights at the prefix boundary. Serial lookup activity can depend on the base and intermediate difference. Exact extrema for that activity and overlap-specific carry suppression remain open.

The projection of the 40 input vectors onto bits 1272 and above has rank 40. Hence H159 admits no nonzero overlap difference, and each affine translate of the overlap contains at most one padded message state. The much larger 248-dimensional value in iteration 3 imposed only the output U₄ condition. These are component calculations with zero permutation queries.

### Exact H159 populations before chi

With little-endian serialization the affine image is P(0x86 shifted left by 1272 bits) plus the span of the first 1272 prefix columns. Enumerating all 128 individual cell projections gives rank 16 in every case. **Every one of the 8128 distinct cell pairs has rank 32.** Thus each prescribed single value has exactly 2^1256 preimages and each prescribed pair has 2^1240. For a fixed valid message difference, single-cell transition probabilities equal the unrestricted formulas. For two distinct cells the probabilities multiply exactly, even if the within-cell transitions are dependent. H159 alone cannot increase either probability relative to uniform unrestricted bases.

In the verifier's order (ascending even-column lane, then byte), the first 8, 16, 32 and 64 cells have ranks 128, 256, 512 and 1024. The first 80 already have rank 1272. A reachable 80-cell assignment therefore has exactly one message preimage and probability 2^−1272, a factor of 256 above its unrestricted probability. Most such assignments are unreachable. This is an input-population effect. An increase for a specified multi-cell output differential requires counting the allowed points satisfying that event. Generally, a projection of rank r gives probability |event ∩ affine image|/2^r. Solving for a compatible base assignment is a linear-system cost, distinct from random sampling at rate 2^−r. These statements concern pre-substitution message populations and carry no full-permutation false-positive estimate.

### Reproduction and limits

Run `python3 verify_iteration4.py` from this directory. The command checks the saved basis, runs the inherited iteration-one checks and compiles the unmodified C in a temporary directory. One local run used 1.53 seconds and 32,228 KiB peak RSS including compilation. Basis construction uses 40 inversions of M via 407 forward applications each. H159 characterization evaluates 1272 prefix columns and stores 2048 rows of 1272 bits before interpreter overhead. Each projected binary elimination on t rows takes at most O(t²·1272) bit operations. The component calculations use no external oracle data. The C cross-check uses 32 additional R1 evaluations. None of these results implies a digest collision or a preimage advantage.

For iteration 5, the outstanding mathematical question is the actual algebraic degree of these same indexed coordinates after a second round. The first-round result establishes only an upper bound at R1. Resolving which monomials survive the next prefix and serial cells would decide whether the present degree argument extends.

## Iteration 5 — Joint integral, degree witnesses and four-cell independence

### Exact joint ideal probability

For a fixed list of m=16384 distinct inputs and k independent output masks fixed before observing outputs, write N=2^2048 and Q=C(N/2,m/2)/C(N,m). The probability that all k XOR sums vanish under a uniform ideal permutation is exactly

```
2^(−k) + (1−2^(−k)) Q.
```

Proof. Expand the indicator of the zero k-bit vector as the mean of its binary characters. The trivial character contributes one. Each nontrivial character is balanced on the full output population. Its expected product on a uniformly sampled m-subset is the coefficient of x^m in (1−x²)^(N/2), divided by C(N,m). Here m/2 is even. Furthermore Q is the product of (m−2j−1)/(N−2j−1) for 0≤j<m/2, so Q≤((m−1)/(N−1))^(m/2). This counts sampling without replacement exactly. For the 32 established coordinates the probability is effectively 2^−32. The first four output lanes expose four of the masks, at bit positions 11, 30, 11, 18 respectively within those lanes. Their corresponding joint probability is effectively 1/16 in a one-round 256-bit readout. The shipped digest uses eight rounds. Exhaustive enumeration with N=16 and m=4 checks the formula for all four possible nonzero projection ranks.

### Executed scalar integrals and exact counterexamples

Number state bits from the least significant bit of lane zero. Vary bits 0 through 13 freely, with the other bits zero, for the unrestricted flat. For the H159 flat add the fixed padding byte 86 hex at byte 159. Each computation XORed the complete scalar outputs. The central entries below pack the selected bit for source lane i at bit i. The adjacent weights count ones in the entire 2048-bit sum.

| Indexed depth | Unrestricted mask sum | Full weight | H159 mask sum | Full weight |
|---|---|---:|---|---:|
| 1 | 00000000 | 1026 | 00000000 | 979 |
| 2 | b613532d | 1001 | 6e7aae4b | 1022 |
| 8 | 023aef73 | 1051 | c5c81bc4 | 1049 |

The unrestricted sum on a coordinate flat through zero is exactly the vector ANF coefficient of x₀⋯x₁₃, by Boolean Möbius inversion. Thus each one in the unrestricted row is a degree-at-least-14 certificate for that particular coordinate at that depth. For example, at R2 lane zero bit 11 has this monomial (bit zero of b613532d is one). This falsifies the uniform extension of the earlier degree bound. H159 gives the same interpretation in the restricted message polynomial. Zeros outside the proven masks on these two flats establish no universal extra masks. There was no statistical selection of masks or independence assumption between flats.

### Bounds for the entire round

An invertible map on 128 binary variables has balanced coordinate functions of degree at most 127, since each has even truth-table weight. Each Pressure pair is such a map. Its inputs have degree at most 13 in original state coordinates. Therefore **every forward output has degree at most 1651**, with an observed vectorial lower bound of 14. For the first sum at position j before rotations the stronger bound is 13(j+1). In the addition recurrence the carry into bit j has degree at most j+1 in the two operand words by induction, and the operands of the first sum are linear in the pair. The degree-13 bound at j=0 also holds for the second sum by iteration 4. The sequential second addition cannot be modeled with fresh independent variables when claiming exact degrees.

In the inverse round the constant and shuffle are affine, the inverse pair has degree at most 127, inverse Butterfly is linear, and each inverse serial cell is a permutation on 16 bits of degree at most 15. The remaining inverse prefix is linear. This gives an inverse vectorial upper bound of 1905. These composition bounds survive cancellation as upper bounds only. Neither an exact maximum nor an exact minimum over nonzero output masks was obtained.

An immediate counting consequence for an unrestricted internal affine flat of dimension 1906 is that the XOR of its inverse images through the first round and the XOR of its forward images through the second indexed round both vanish. Sum each coordinate polynomial over the flat; each restricted polynomial has degree below its dimension. This **theoretical two-round zero-sum** requires 2^1906 distinct states per side, O(2^1906) round operations, and constant streaming state. It was not executed. Its inputs depend on the known first round and need not form an affine flat or valid messages. For a fixed resulting input list held independent of the ideal permutation, the all-output ideal probability is the joint formula above with k=2048 and m=2^1906 (again divisible by four). An experiment that constructs inputs adaptively from the ideal permutation itself would require a different baseline. The degree bounds give no comparable nontrivial flat dimension after another round of composition.

### Exact independence on padded inputs

Every three-cell and every four-cell projection has full binary rank (48 and 64) on H159. Each prescribed quartet value has exactly 2^1208 message preimages, and each triple value has 2^1224. Iteration 4's single-cell transition formula therefore multiplies for up to four distinct cells with a fixed valid differential. This is an internal affine population result.

The verifier splits the cells into eight consecutive groups of 16 in iteration 4 order. Of the 70 unions of four groups, 68 have full row rank. Any quartet occupying at most three groups fits in one of those 68. For four occupied groups in either exceptional union, recursively halve the largest remaining group and test both subcases. A full-rank union certifies all descendants by row independence. Exhaustive refinement finds zero deficient quartets. This supersedes a failed shortcut that assumed a single subdivision of each exceptional group sufficed.

In the same zero-based cell order, cells 15,42,44,75,76,77,104,110,111 together have rank 143 of 144. Greedy deletion from the first exceptional union gave this inclusion-minimal support. It proves a dual relation on nine cells. Thus the minimum dual cell support lies between five and nine inclusive. Half of the nine-cell assignments are impossible and each reachable assignment has 2^1129 preimages. No output differential advantage follows from rank alone.

### Reproduction and remaining limits

Run `python3 verify_iteration5.py` on a little-endian host with Python 3 and cc. The script imports the previous component verifier, including its checks against the unchanged scalar prefix. The six new integrals use 98,304 scalar calls totaling 360,448 indexed rounds. Each flat requires 16,384 inputs, zero oracle preprocessing, and one 256-byte accumulator plus a working state. The joint probability proof requires no queries. The covering calculation reuses the 2048-by-1272 binary row matrix. Each rank check on t rows costs at most O(t²·1272) bit operations, with O(t·1272) pivot bits. One measured end-to-end run took 8.67 seconds and 32,100 KiB peak RSS. The six full integrals and the deficient support are retained in iteration5_evidence.txt.

The executed distinguisher reaches one round. The two-round zero-sum is a degree consequence at prohibitive cost. No eight-round hash advantage or practical full-round distinguisher emerged. The negative result at R8 concerns these flats and masks only. A smaller universal integral, sharper exact coordinate degrees and the gap in dual minimum support remain open. For iteration 6, classifying degree-13 coefficient vectors of the 32 known projections would determine how many linear combinations cancel their top degree, without extrapolating from accidental zeros on a few flats.

## Iteration 6 — Exact degrees in the 32-dimensional projection space

### The cancellation question has a negative answer

Let F_r denote the vector of the 32 output coordinates specified in iteration 4, after r complete indexed rounds starting from round zero. For **every nonzero binary mask** u on those 32 coordinates, u·F₁ has degree **exactly 13**. For every such u, u·F₂ has degree **at least 14**. Both statements hold on the 1272 independent message bits of H159, with byte 159 fixed to 86 hex and capacity zero. They also hold on unrestricted permutation inputs. In particular no nonzero combination in this space has a universal zero parity on all 13-dimensional H159 flats at R1, or on all 14-dimensional H159 flats at R2.

**Proof by coefficient certificate.** Restrict the vector output to an affine embedding of d binary variables. The XOR of all 2^d output vectors equals the coefficient of their degree-d product, by Boolean Möbius inversion. Form a matrix with one such 32-bit coefficient per row. Any mask of global degree less than d annihilates every row, since affine substitution cannot raise degree. The saved R1 matrix has 35 rows and rank 32 for d=13. The R2 matrix has 33 rows and rank 32 for d=14. Therefore both annihilators are trivial. Iteration 4 provides the matching R1 upper bound through the two carry-free low bits and the degree-13 serial cell. A lower bound on the H159 restriction also lower-bounds the unrestricted degree. The upper bound for unrestricted inputs applies to H159 by restriction. This proof makes no distributional assumption about the rows, including the stopping rule at full rank.

The earlier suggestion of cancelling the leading degree in an output combination is thus disproved **within the specified mask space**. This certificate does not classify masks outside that space or preclude smaller integrals confined to particular directions. At R2 the record certifies a lower bound, not an exact degree.

### Independent verification across indexed depths

The new C harness uses Gray-code traversal, scalar XOR accumulators and the public rounds entry point. The iteration 5 harness used ordinary binary enumeration and Python accumulation. On its fixed 14-dimensional H159 flat (the first 14 bits free, remaining message bits zero), the new calculation reproduced the saved R1, R2 and R8 mask sums exactly. The sums at depths 1 through 8, in order, were

```
00000000  6e7aae4b  ba53ecf0  d3183b80  ed63c598  e0b8fa59  faae89e9  c5c81bc4
```

Thus **every tested depth from two through eight has a counterexample** to the original joint zero identity on valid padded states. Each set bit identifies a specific degree-at-least-14 coordinate on that domain. A single nonzero vector does not establish a lower bound for every mask; only depths one and two have the full-rank certificates above. These are exact evaluations on specified inputs. No statistical conclusions about other flats or the eight-round digest follow.

### Inverse substitution has lower degree than forward substitution

For one 16-bit cell, write S⁻¹ for the inverse byte lookup. Given output bytes A,B, the inputs are b=S⁻¹(B)⊕A and a=S⁻¹(A)⊕b. Both inverse lookups take original output bytes directly. As a result their degrees do not multiply. The verifier obtains the inverse truth table by enumerating **all 65,536 forward pairs against C**, checks uniqueness, and applies the Boolean Möbius transform. This supplies an independent check on the algebra, including byte alignment across the 32-bit lane rotations.

The resulting inverse-cell degree is seven. Consequently each inverse round coordinate on unrestricted states has degree at most **889**: inverse Pressure has degree at most 127 on each bijective 128-bit pair, inverse Butterfly is linear, the inverse cell has degree seven, and the remaining inverse layers are linear. This replaces the previous upper bound of 1905. It does not claim an exact degree of 889. Combined with the retained forward bound of 1651, the iteration 5 inside-out counting argument now suffices at internal dimension **1652**, costing 2^1652 unrestricted states per side. This is a theorem about two indexed rounds, computationally unevaluated and lacking a padded-message construction. It gives no exploitable eight-round consequence.

### Reproduction and costs

Run `python3 verify_iteration6.py` from the source directory using Python 3 and a GCC- or Clang-compatible C compiler. It builds verify_iteration6.c alongside the unchanged krakken.c in a temporary directory. SHAKE256 of the explicit ASCII trial and direction labels in the script supplies reproducible 159-byte directions. The script checks their independence and fixes the same H159 padding for every flat. iteration6_evidence.txt preserves all packed coefficient rows so that the two ranks can also be checked without rerunning the permutation.

The degree certificates use 35·8192 one-round calls and 33·16384 two-round calls. The depth comparison adds 16384 calls at each of eight depths, giving 958,464 calls and 1,957,888 indexed rounds in total. Each flat uses at most 14 direction states and constant streaming state, plus at most 48 coefficient words across trials for a rank calculation. The inverse-cell computation uses 8192 packed C chi calls, 65,536 coefficient words and 16·2^15 coefficient XORs. All inputs are generated locally. No eight-round attack or digest prediction was established. The exact forward and inverse *whole-round* degrees, the exact second-round degrees within the mask space, and the behavior of other output masks remain unresolved.

The exhaustive inverse-cell degree-seven coefficient vectors have rank 16, so all 65,535 nonzero inverse-cell output combinations have degree exactly seven on the full 16-bit cell domain, by the same annihilator argument. One complete verifier run including compilation used 29.00 seconds and 32,008 KiB peak RSS on this host.

## Iteration 7 — Exact first-sum degrees and a cancellation in Pressure

### Exact degrees of half the output coordinates

For each of the eight possible indexed rounds considered as a **single map on unrestricted entering states**, 1,024 individual output coordinates now have exact degrees. For source lane i with i mod 4 equal to 0 or 1, and j from 0 through 63, the degree is **13(j+1)** at output lane 7i mod 32, bit (j+11+7(i mod 4)) mod 64. In particular all 16 top sum bits have degree 832. The j=0 case was proved in iteration 6. The 1,008 remaining cases have new coefficient certificates. This establishes a whole-round vectorial lower bound of 832.

**Upper bound.** Work in coordinates just before chi. The preceding invertible linear prefix preserves degrees on the unrestricted state space in both directions. Let a,b be a pair after Butterfly, t=b⊕(b>>17), and A=a+t modulo 2^64. For j≥1 the carry into position j has a unique term of highest factor count in the generate-and-propagate expansion:

```
a₀ t₀ ∏_{k=1}^{j−1} (a_k ⊕ t_k).
```

Each later carry-generation position contributes fewer than j+1 factors. Each factor has degree at most 13 after substituting the actual chi and Butterfly. Thus the other terms, including the linear summands of A_j, cannot contribute at degree 13(j+1).

**Lower bound and cancellation check.** The 128 chi cells have disjoint input variables. For each cell obtain actual degree-13 monomial coefficient vectors from its truth table and propagate them through Butterfly into the j+1 factors displayed above. Choose one monomial from each of j+1 *different* cells. The coefficient of their product equals the determinant over GF(2) of the matrix of their factor coefficients. To supply degree 13(j+1), every factor must supply degree 13. Each factor is a sum of single-cell polynomials, so every chosen cell must be used exactly once. Summing over the assignments gives the permanent, equal to the determinant in characteristic two. The verifier retains actual monomial columns when they increase rank and permits at most one column per cell. It reaches rank j+1 in every reported case. This proves that at least one monomial of the claimed degree survives. No independence model, sampling of monomials, or enumeration of a flat of dimension 832 is needed. Addition of the indexed constant and the fixed output rearrangement preserve this degree.

**Boundary of the result.** On H159, affine restriction retains each upper bound. The determinant argument uses independent variables in separate cells of the unrestricted prefix image. It gives no matching H159 lower bound for j≥1. Iteration 6 already establishes exact degree 13 there for j=0. The distinction between one indexed map and a composition is also material: the input to a later indexed round is a nonlinear function of the original input. The degree table cannot be copied to prefixes of depth two through eight.

### The general 127 bound is unattainable for the Pressure pair in either direction

Ignore word rotations, which only reindex bits. Write h(b)=b⊕(b>>17), g(A)=A⊕(A<<31), with 64-bit truncation. Use (A,b) as unrestricted independent 128-bit intermediate coordinates. Original inputs are (A−h(b), b), and outputs are (A, b+g(A)). Consider the parity, over all states, of the product of any *one input bit* X and *one output bit* Y. In these coordinates every input or output bit has degree at most 64: each needs at most one addition or subtraction of affine words. A degree-128 product could arise only from the degree-64 parts of bit 63 of the subtraction and bit 63 of the addition. Both parts contain the variable A₀ as a factor. In the subtraction, the longest borrow term starts with (1⊕A₀)h₀, whose quadratic part contains A₀. In the addition the longest carry starts with b₀g(A)₀=b₀A₀. Accordingly even the product of these two parts has degree at most 127, since A₀²=A₀. The full parity of XY is zero for every pair of bits.

For a coordinate Y of a permutation on 128 bits, the ANF coefficient missing exactly variable X is the sum of Y over X=0, equivalently the full parity of (1⊕X)Y. The parity of Y alone is zero by bijectivity. The product parity just proved therefore kills **every** degree-127 coefficient. Bijectivity also kills the degree-128 coefficient. For the inverse, exchanging the roles of X and Y transposes the same product-parity matrix, so the identical conclusion holds. The proof uses the order of the two operations, the directions of the shifts, and g(A)₀=A₀. It gives an upper bound of **126**, without establishing that degree 126 occurs.

### Whole-round bounds and the significance of inverse degree seven

Multiplying the revised pair bound by the serial-cell degrees gives the following unconditional unrestricted one-round bounds. Invertible affine maps outside the nonlinear layers preserve vectorial degree.

| Map | Established lower bound | Established upper bound |
|---|---:|---:|
| Forward indexed round | 832 | 1638 = 13·126 |
| Inverse indexed round | 5 | 882 = 7·126 |

For the inverse lower bound, composing the inverse round with the forward linear prefix, chi, and Butterfly recovers the inverse Pressure outputs up to affine reindexing on the argument. This composition has degree at most 13 times the inverse-round degree. The recovered b=B−g(A) has a bit of degree exactly 64: g is an invertible linear change of A, and in independent operand coordinates the longest borrow product has degree 64 with a nonzero monomial. Hence the inverse-round degree is at least ceil(64/13)=5. This lower bound is weak. The verifier independently recomputes the inverse cell's complete ANF directly from C and confirms degree seven with leading coefficient rank 16. Inverse degree seven describes one cell; the inverse round applies it to outputs of nonlinear word subtractions. A coordinatewise degree-seven conclusion for the complete inverse has no justification from the cell calculation.

The two-round counting consequence from iteration 6 now suffices at internal dimension 1639, since 1639 exceeds both upper bounds. Its 2^1639 unrestricted states per side remain computationally inaccessible. The new lower bound also rules out reducing the universal forward vectorial bound below 832. Nothing in this calculation identifies the exact remaining 1,024 forward-coordinate degrees as a group, the exact inverse vectorial degree, or a padded-message version of the two-round construction.

### Verification and limits

Run `python3 verify_iteration7.py` in the source directory with Python 3 and cc. The standalone verifier compiles the unchanged scalar source in a temporary directory. It checks all 65,536 cell inputs, performs two 16-variable Möbius transforms (16·2^15 vector XORs each), and performs 1,024 C Butterfly evaluations for the coefficient columns. The 1,008 determinant checks each inspect at most 1,024 columns of at most 64 bits and need at most 64 pivot words. The truth tables use O(2^16) words. The pair-bound proof requires zero oracle queries.

Separately, on 32 fixed-seed states and all eight indices, the verifier compares C Pressure to both forward addition identities and checks recovery by subtraction. It compares the assembled last round following a C prefix with the public scalar entry point. These 256 schedule checks are empirical implementation checks; the degree claims follow from coefficient certificates and algebra. iteration7_evidence.txt records the run. One local execution took 1.73 seconds and 32,240 KiB peak RSS including compilation.

For the original eight-round permutation, the new facts constrain its constituent rounds and sharpen a theoretical two-round result. They establish neither an eight-round distinguisher nor a digest collision or preimage advantage. The degree of the complete eight-round map and its inverse, cancellation across round boundaries, and the extent to which the unrestricted high-degree witnesses survive message padding remain unresolved.

## Iteration 8 — Independent audit of the degree certificates

### What the maximal determinants actually certify

The first-addition degree table from iteration 7 passed an independent calculation. For each of the 16 source lanes, **one nonsingular 64-by-64 matrix is sufficient** to certify all 63 positive carry positions. Its rows in order are the coefficients of a₀, t₀, and aₖ⊕tₖ for k=1,…,62, with t=b⊕(b>>17). Its columns come from actual degree-13 monomials in distinct serial cells. Every prefix of j+1 rows has rank j+1, hence has a nonsingular square column minor. Those columns still refer to distinct cells. The determinant therefore gives a nonzero coefficient for the top carry product at bit j by the argument in iteration 7. This reasoning requires independence of rows over GF(2), not independence of random variables.

The new verifier takes direct XOR sums over Boolean submasks in place of the previous Möbius transform. It checks every cell coefficient of degrees 13 through 16. It reverses the lane traversal used to select witnesses, selects columns using lowest-bit pivots, and separately checks the rank of the transposed square matrix. To check placement and propagation, it calculates each Butterfly input-to-output lane entry from the five stage matrices. At stage k, an output index bit of zero gives the identity; an output index bit of one gives rotation Rₖ for a source bit of zero and I+Rₖ otherwise. The factors multiply because each stage acts on a different lane-index bit and their word rotations commute. All 1,024 propagated columns agreed at all 32 lanes with the unchanged C Butterfly. Sixteen full ranks were obtained. This is a reconstruction from the scalar functions and the algebra, independent of iteration 7's generated columns.

**Coverage clarification.** The unrestricted exact-degree count from iterations 6 and 7 together is **1,040 distinct individual output coordinates** per single indexed map: 1,024 first-sum positions and 16 second-sum low bits. The first-sum low bits were already included in the 32-coordinate result. The other 1,008 positions are the higher second-sum bits. The earlier heading describing half the output refers just to the first sums. On H159, the established exact-degree count from these certificates is 32 for R1. The invertible prefix argument used for the other positions changes unrestricted coordinates; it does not preserve independence of all cell variables on the 1,272-dimensional padded domain.

### Complete classification of scalar projections of one cell

Let a forward output mask select u·A⊕v·B, with u,v eight-bit masks. **For v≠0 its degree is exactly 13; for v=0 and u≠0 it is exactly seven.** The audit found that all degree-13 coefficient vectors have zero A part and their B parts span eight dimensions. Higher coefficients all vanish. When only A is selected, A=S(a⊕b), and every nonzero byte projection of S has degree seven. The eight degree-seven coefficients of the byte table have rank eight and its degree-eight coefficient vanishes. Thus 65,280 nonzero forward masks have degree 13 and 255 have degree seven.

For the inverse, write its input as (A,B). A mask on recovered (a,b) gives u·S⁻¹(A)⊕(u⊕v)·S⁻¹(B)⊕(u⊕v)·A. The verifier recovers S from C, checks the inverse equations on all 65,536 cell entries, and checks the eight degree-seven coefficients of S⁻¹ directly. They have rank eight. For any nonzero (u,v), at least one inverse lookup contributes degree seven, and the two lookup terms use disjoint input bytes. Hence all 65,535 nonzero inverse projections have degree exactly seven. This independently explains the rank-16 conclusion of iteration 6 using only eight-variable coefficient checks. These classifications quantify over the full cell domain. Neither establishes a corresponding degree distribution after word addition.

### Replay, domain check and eight-round evidence

The complete output of verify_iteration6.py compared byte-for-byte equal with the preserved evidence. Independently reducing the two saved coefficient matrices gave rank 32 for the 35 one-round rows and rank 32 for the 33 two-round rows. The replay uses the original harness; the new rank check uses separate code. The earlier verifier printed some rank and degree results without asserting their expected values, so a successful process exit alone was an incomplete regression check. The evidence comparison and new assertions address that gap. No coefficient contradiction was found.

For an independent end-to-end padding and observability check, the audit called the **public scalar hash** with 32 output bytes on each of the 16,384 distinct 159-byte messages in the previously fixed coordinate flat. It did not construct a padded permutation state. The XOR of the outputs, displayed as a little-endian integer, was

```
b78773594b5b85764e9852b266a247ff48c52041feb53fe8f9bdf23ef68960ed
```

This agrees with the low 256 bits of the saved full-state eight-round XOR. Its weight is 139. Consequently **139 specific digest bits contain the monomial x₀⋯x₁₃ in their H159 message polynomials**: all other message variables were fixed to zero, and binary Möbius inversion gives this coefficient exactly. They have degree at least 14 on this message domain. A zero coefficient at another bit gives no upper bound on that bit's degree. This finite enumeration proves a specific coefficient statement, without estimating a distribution or implying a digest advantage. The test and its byte interpretation apply to the little-endian scalar path.

### Bounds, open questions and reproduction

The unrestricted vectorial intervals for a single indexed round remain [832,1638] forward and [5,882] inverse. The lower endpoint 832 is attained by named coordinates; the vectorial maximum may be larger. The upper endpoints rely on the all-state product-parity proof for Pressure, followed by degree composition. They are not maximal-rank certificates for the complete round. The inverse lower bound follows from recovering a degree-64 subtraction coordinate as in iteration 7. Inverse degree in this statement is a function of unrestricted output-state bits. A hash digest alone does not specify a 2,048-bit inverse input. All indexed rounds differ only by an output translation for this single-map analysis; applying two or more of them introduces a nonlinear substitution of the intermediate variables.

Run `python3 verify_iteration8.py` on a little-endian host with Python 3 and cc. To replay the earlier evidence, run `python3 verify_iteration6.py > /tmp/krakken6-replay.txt` and compare with `diff iteration6_evidence.txt /tmp/krakken6-replay.txt`. The new verifier uses 8,192 packed C chi calls, one 65,536-entry table, 697 direct submask sums for degrees 13–16, 1,024 C Butterfly calls, and 16,384 public hash calls (131,072 indexed rounds). The linear checks use at most 64 pivots per matrix. A measured new-verifier run took 3.19 seconds and 31,976 KiB peak RSS including compilation. The iteration 6 replay and comparison took 25.96 seconds and 32,248 KiB. iteration8_evidence.txt contains the new verifier's output.

The evidence establishes exact single-round degree structure and a counterexample to persistence of the original joint integral at eight rounds. The existing two-round internal zero-sum is a theoretical unrestricted-state result at prohibitive cost. The exact full-permutation and inverse degrees, most output-mask degrees on H159, and cancellations across nonlinear round boundaries remain unresolved. Neither the high single-round degree nor the observed digest coefficient establishes security or a practical weakness of the eight-round construction.

## Iteration 9 — Sponge framing, reachability and the ideal-permutation model

### What follows for the production permutation

Let P denote the complete eight-round scalar permutation. The sponge starts at zero, uses a 160-byte rate and a 96-byte capacity, and XORs message blocks into the rate before applying P. For a message of L bytes, append byte 06 and enough zero bytes to reach the next 160-byte boundary (including the 06), then set the high bit of the last byte. Thus a remainder of 159 ends in 86 hex; an exact multiple of 160 receives a whole additional block. This description is a byte encoding of the observed C branches.

**Padding is injective and ends in a nonzero block.** Given a valid padded string, clear its last byte's high bit. In the final block the rightmost nonzero byte is now the appended 06. Removing it and its successors recovers the original message, even if its data ends in delimiter-like bytes or zeroes. The proof applies to the byte-message interface. Padded encodings can be prefixes of longer encodings: an entire padded string may itself occur as message data. Decodability and the nonzero last block are the properties used below.

**Full-state injectivity for short messages.** For all byte strings of lengths 0 through 159 the post-absorption state is P(pad(M) || 0^768), writing the rate first. Hence distinct messages in this union always have distinct complete states. The union contains (256^160−1)/255 messages, including 2^1272 H159 messages. This proves an unconditional statement about reachable states of production Krakken; a repeated 256-bit digest remains possible. More generally, with a fixed state immediately before absorbing the last block, distinct final blocks produce distinct post-absorption states. With different previous states the reasoning fails: bijectivity compares the entire rate-XORed inputs and alone cannot exclude equality of those inputs. Nor can a second squeeze block be modeled as a fresh independent hash. Its rate is read from P applied to the previous full state.

**Output length.** For fixed M, every shorter requested digest is a prefix of each longer one. With positive output length D in bytes the exact number of calls to P is floor(L/160)+ceil(D/160); requesting zero output returns before absorption. Thus the appropriate ideal output interface assigns one random stream per distinct message and truncates on request. Treating (M,32) and (M,64) as independent random-oracle keys would produce a spurious distinguishing result.

### Exact ideal reference for one padded block

Replace P by one uniformly sampled permutation on B=2^2048 states. Fix q distinct one-block messages independently of that permutation, and read the first n bits only, 1≤n≤1280 (the C API exposes whole bytes). Their full outputs are a uniform sample without replacement. Write K=2^n and s=B/K. For q≤K, the exact no-collision probability for the truncated outputs is

```
C(K,q) s^q / C(B,q).
```

Choose the occupied output buckets and one state per bucket; all q-element image sets are equiprobable. For q>K the probability is zero. For two fixed distinct messages the collision probability is (s−1)/(B−1). This differs from 1/K for independent random streams, though the difference is tiny here. The same calculation works for fixed H159 messages, which occupy a smaller input domain. It does not assert that real Krakken averages over permutations, cover multi-block paths that reuse P, or give a collision or preimage method. Substituting a *uniform even* permutation gives the identical one-block law here, since all permitted message sets leave at least two images unassigned and swapping them pairs opposite-sign completions. Knowing Krakken has even sign does not make its distribution uniform even.

### Scope of the generic sponge argument

The byte padding just proved satisfies the injectivity and nonzero-final-block hypotheses of the classical padded-sponge construction. In the random-permutation experiment a distinguisher can access both sponge and primitive, including the inverse. Its comparison system offers a prefix-consistent random oracle and a simulator for the primitive interfaces. Cost N counts direct primitive queries plus the primitive calls induced by the sponge queries. In that model the generic indifferentiability advantage has a bound of order N(N+1)/2^c, with capacity c=768 here. Theorem 2 gives the finite product for N<2^c. This is a bound on a difference between experiments, **not the probability that this particular algorithm is secure**. Long messages and long squeezes consume the budget even if counted as one API request. The theorem's classical oracle setting does not address implementation leakage, quantum access, or a multi-stage protocol without a corresponding composition argument. [Bertoni et al., *On the Indifferentiability of the Sponge Construction*, §§3.3–3.5 and Theorem 2](https://keccak.team/files/SpongeIndifferentiability.pdf)

For the fixed production function, anyone can evaluate P from its specification. The Keccak-based generation of public round constants introduces no hidden draw of P from the theorem's distribution. Turning the generic comparison into a claim about Krakken would require a separate argument about structure-specific behavior in the relevant access model. Neither bijectivity, optimal byte branch number, high coordinate degrees, nor the measured absence of one reduced-round integral at round eight supplies that argument. Conversely, the reduced-round integral and the theoretical unrestricted two-round zero-sum do not by themselves distinguish the eight-round digest stream. The general sponge proof was the sole external research reference for this iteration. All Krakken-specific conclusions use the local source and prior in-workspace evidence.

### Reproduction and evidence limits

Run `python3 verify_iteration9.py` from the source directory with Python 3 and cc. The verifier rejects disabled assertions. It builds the unchanged C in a temporary directory, independently implements the byte framing and squeeze schedule, and deliberately shares the production permutation with the public hash. For each message length 0 through 479, it asserts padding round-trip and compares public output to the independent stream at lengths 0, 1, 32, 159, 160, 161, 320 and 321 bytes. This covers every remainder at three absorption depths and crosses two squeeze boundaries. It also checks an output-buffer sentinel. The verifier asserts the expected comparison count and workload. The call count is derived from the schedule, not obtained by instrumenting C.

All 3,840 comparisons passed. The combined public and model workload was 10,560 eight-round calls. One run took 1.54 seconds and 32,140 KiB peak RSS including compilation. Framing work is linear in the input and output lengths; the verifier retains one modeled output of 321 bytes per test case. These cases check implementation agreement, not all message contents or all platforms. An exhaustive small-population check compares the subset formula to enumeration for B=16, four truncation widths and q=2 through 5, requiring at most C(16,5) subsets per case. The general formula and padding results are proofs; none of the comparisons is a statistical security test.

### Assessment after nine iterations

The production scalar construction is a bijective permutation used in an injectively framed sponge, with exact single-block full-state separation and prefix-consistent squeezing. These facts narrow the ways an observable weakness could arise. The audit establishes neither a practical eight-round digest weakness nor a concrete collision, preimage or second-preimage security level.

The most important open question is whether a structure-specific relation persists across all eight indexed rounds on reachable states **and remains observable after rate projection**. A separate gap concerns how capacity and rate become jointly constrained along multi-block absorption and squeezing paths; the one-block sampling law cannot be reused at each step. Exact forward and inverse whole-round degrees remain open mathematical questions, but resolving them alone would not settle either sponge question.

## Iteration 10 — Final assessment of the eight-round scalar construction

The strongest production result is an exact one: for all byte messages of lengths 0–159, the post-absorption **full state** uniquely determines the message. The strongest executed structural distinguisher reaches **one indexed round**. The strongest positive result spanning two indexed rounds requires an internal flat of dimension 1639 and unrestricted states. No practical eight-round permutation distinguisher, digest collision construction, or preimage advantage was established. These statements concern different objects and can all hold simultaneously.

### Evidence from the nine investigations

| Scope | What the evidence establishes | Limit of the conclusion |
|---|---|---|
| Eight-round permutation, all states | The layer inverses compose to give a bijection. Decomposition into proper-subset reversible gates proves even sign. Among uniform permutations, sign alone supplies no information through 2^2048−2 assigned input-output pairs. | Knowing the sign of one fixed map supplies no uniformity assumption. |
| Byte mixing and linear prefix | Exact field algebra and elimination give branch number 9, matrix order 408, and a single Jordan block with eigenvalue 03. The 40-dimensional overlap in the transported middle flag is explained by repeated rotation periods. | One fixed pair refutes preservation of the natural lifted flag at every complete prefix length 1–8. It does not classify all other subspaces. |
| Nonlinear cells and padded inputs | Exhaustive cell tables and independent coefficient checks establish the forward projection degrees 7 or 13 and inverse projection degree 7. Every projection onto up to four distinct cells before substitution is uniform for uniformly sampled H159. A nine-cell projection has rank 143 of 144. | These probabilities describe the first prefix on a specified message population. They cannot be multiplied across arbitrary cells or successive rounds. |
| One indexed round, unrestricted states | Exact degrees are known for 1,040 individual output bits. The vectorial degree lies in [832,1638] forward and [5,882] inverse. Distinct-cell determinant certificates verify degree 832 at 16 specific positions. | The intervals describe a single map with an unrestricted entering state. The high-degree certificates do not carry through H159 restriction or round composition by themselves. |
| H159, reduced rounds | Every nonzero mask on the 32 carry-free coordinates has degree exactly 13 at R1 and at least 14 at R2. Finite full-rank coefficient matrices prove the statements for the entire mask space. | On a fixed 14-flat the joint zero parity gives an R1 test with ideal acceptance essentially 2^−32 for full-state access. Only four of those parities are visible in a 256-bit reduced-round readout. |
| Two indexed rounds | Degree bounds in opposite directions imply simultaneous zero sums about an internal flat, at 2^1639 states per side. | Unexecuted, computationally prohibitive, and without a valid-message realization. It supplies no production digest test. |
| Production digest | On the fixed 14-dimensional H159 flat, the actual hash API confirms a nonzero coefficient for 139 of the 256 output bits. The R1 joint identity has counterexamples at every prefix depth 2–8. | A nonzero coefficient gives a degree lower bound. A zero coefficient on one flat gives no degree upper bound. Neither observation estimates a security probability. |

The matrix ranks, ANF coefficients and enumerated counterexamples above are finite certificates with universal consequences where the accompanying proofs warrant them. The sampled schedule and inverse checks are implementation agreement tests. No randomness-test score or absence of a sampled collision is used to support a security claim.

### Production sponge: what injectivity buys after truncation

There are D=2^1272 H159 messages. Injective padding into the 160-byte rate, fixed zero capacity, and bijectivity of all eight rounds give D distinct post-absorption states. Let m_y count the messages yielding each 256-bit digest y. The only unconditional average is D/2^256=2^1016 messages per possible digest, counting empty buckets. For two **distinct uniformly chosen H159 messages**, the concrete digest-collision probability is exactly Σ_y m_y(m_y−1)/(D(D−1)). This is at least (2^1016−1)/(2^1272−1): moving one item from a larger bucket to a smaller bucket reduces the numerator until all buckets are equal. The bound is a counting consequence. It neither measures actual bucket imbalance nor identifies a colliding pair, and it gives no lower bound on the number of preimages of a *specified* digest. Full-state separation and unavoidable truncated collisions are compatible.

For comparison, for two fixed distinct one-block messages and a **uniformly drawn permutation** of B=2^2048 states, the first n output bits collide with probability (B/2^n−1)/(B−1), for n≤1280. Here the randomness is in the primitive draw. In the preceding paragraph it is in message sampling with Krakken fixed. The iteration 9 exact multiple-message law applies only to a single permutation call from distinct predetermined inputs. Subsequent squeeze blocks depend on the same permutation. In particular a longer requested digest extends the shorter one, and the appropriate ideal interface must also be prefix-consistent.

### Classical benchmarks and the ideal-permutation theorem

For an ideal random output stream per message, q distinct candidate messages and a fixed n-bit output length, write K=2^n. The probability of at least one collision is 1−∏_{i=0}^{q−1}(1−i/K) for q≤K, and is one for q>K. The probability of hitting a fixed independent target is 1−(1−1/K)^q. The latter also describes fresh, distinct alternatives to one given message in the random-oracle second-preimage experiment. Domain size, multiple targets, preprocessing, and message-length constraints change the experiment. These formulas compare ideal draws; they do not calculate Krakken probabilities.

For the ideal **sponge**, the classical single-stage comparison offers the sponge and a uniform public permutation with forward and inverse interfaces, versus a random stream oracle with a simulator for the primitive. Let N count the underlying calls induced by the entire experiment, including direct primitive queries and verification. A positive D-byte hash query on L bytes costs floor(L/160)+ceil(D/160) primitive calls. With r=1280 and c=768, Theorem 2 bounds distinguishing advantage for N<2^c by the finite-product bound f_P(N) (equivalently, by every epsilon greater than it). Its factors in 1−f_P(N) are (1−(i+1)/2^c)/(1−i/2^(r+c)) for i=0,…,N−1. Each is at least 1−(i+1)/2^c, so the union bound gives f_P(N)≤min(1,N(N+1)/2^(c+1)). For a transferred event one must account for the ideal experiment's own success probability as well as the distinguishing term. [Bertoni et al., *On the Indifferentiability of the Sponge Construction*, §§3–5](https://keccak.team/files/SpongeIndifferentiability.pdf)

| Output length | Random-stream collision scale | Random-stream fixed-target scale | Comparison with the capacity term |
|---|---:|---:|---|
| 256 bits | 2^128 | 2^256 | Both scales lie below 2^384 for short, constant-cost queries. |
| 512 bits | 2^256 | 2^512 | The generic comparison loses force before the random-stream target scale. |
| 1024 bits | 2^512 | 2^1024 | The comparison loses force before either random-stream scale. |

The scales give orders of classical work for constant success in the specified random-stream experiments. The capacity term becomes appreciable around **2^384 primitive calls**. This is a limit on what this theorem transfers; it does not establish an attack at that cost for every task. For an n-bit digest the usual conservative comparison exponents are min(n/2,c/2) for collisions and min(n,c/2) for a fixed target, with efficient short queries and the stated idealization. They are not a concrete security rating for this fixed permutation. The 2048-bit width, the SHAKE-generated public constants, and longer squeezing do not supply additional independent random primitives. Only the general sponge theorem was consulted externally; no external Krakken research ledger was used.

### Reproduction and coverage audit

From this directory run `python3 verify_iteration10.py` on a little-endian host with a C compiler supporting the existing GNU-style source and pthreads. The driver uses Python's standard library. It runs the nine original verification entry points with assertions enabled, checks every retained iteration 5 evidence line, compares the complete iteration 6–8 transcripts byte for byte, and asserts the iteration 9 case and workload counts. Iteration 4 checks its existing basis file during replay. The driver fingerprints the original source, header, prior basis and evidence before and after. It also independently regenerates the 2,048-byte SHAKE128 output with Python and checks every one of the 256 indexed C words, including round order and the trailing space in the domain string. None of those words triggers the zero-word fallback.

All nine entry points passed. On Python 3.12.3 with GCC 13.3.0 the complete replay took **61.94 seconds** and **32,308 KiB** peak RSS as reported by GNU time. The 3,840 public framing comparisons, 65,536-cell truth-table enumerations and complete integral evaluations are included through their respective scripts. Repeated imports rerun some checks; aggregate runtime does not represent that many independent experiments. The driver and results apply to these exact source snapshots:

```
4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6  krakken.c
83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c  krakken.h
```

Coverage includes the scalar public entry points, the independently modeled linear prefix, full local cell tables, selected carries and coordinate certificates, repeated padding boundaries, and multi-block squeezing. Several tests deliberately call the same scalar permutation used by the public hash; they isolate framing errors but cannot expose an error shared by both primitive calls. The round constants have a separate library reference. This review does not certify every implementation on every target, side-channel behavior, a header-declared AVX2 implementation, or correctness for every compiler and host byte order.

### Final assessment and outstanding questions

The strongest evidence identifies exactly where some mathematical relations hold and provides concrete counterexamples where proposed extensions fail. The primary unresolved security question is whether the complete eight-round schedule has a usable structure-specific deviation on reachable states that survives rate projection. The next is whether dependencies between rate and capacity on repeated absorption or squeezing yield an observable advantage that a one-block analysis misses. The degree of the complete permutation and inverse, the remaining H159 projection structure, and the exact single-round degrees are open mathematical problems; those numbers alone would not answer the security questions.

The accumulated record supports the stated algebra, the scalar framing, and the reproducibility of the reduced-round findings. It supplies neither a practical break of the production sponge nor a proof that its concrete collision, preimage or second-preimage resistance meets an ideal benchmark.

## Iteration 11 — Repeated absorption and extended squeezing

**Multi-block reachability has an exact description under a specified message distribution.** For any fixed production permutation, absorbing a fresh independent uniform 160-byte data block makes the rate uniform immediately before the permutation, while preserving the incoming capacity distribution. Successive capacities then obey a finite Markov chain determined by that same fixed permutation. No ideal-permutation assumption is required. This identifies precisely the missing quantity in a distributional assessment of multi-block absorption: the transition probabilities of the capacity under a uniform rate.

### Full-state separation for variable-length messages

Write a state as (u,v), with rate u of 1280 bits and capacity v of 768 bits. Let P be the actual eight-round scalar map. For a fixed block b, absorption is the bijection T_b(u,v)=P(u⊕b,v). A fixed sequence of blocks is consequently a bijection on entering states. Three production conclusions follow.

1. Fix a block-aligned message prefix of any length. Appending any byte string of length 0 through 159 gives distinct final **full states** across the entire family. The prefix determines the common entering state. The variable tails, including tails of different lengths, have distinct padded final blocks by the iteration 9 decoding proof. XOR into that common state and P both preserve their distinctness. This extends the short-message guarantee beyond the zero initial state.
2. Fix all data except one aligned full block at a predetermined position, with any fixed common prefix and aligned continuation after that block. Varying that block over all values gives exactly 2^1280 distinct final states. The varied inputs separate at that block; the common remaining absorption operations, including correct final padding, preserve separation. This also holds at every **equal squeeze index** when comparing full states, since each further application of P is bijective. The rate projection can hide a full-state difference.
3. These proofs concern equal continuations in the *padded block schedule*. Extending a raw message can replace its previous padding and change the schedule. The hash API starts each call from zero. A finalized state is not the intermediate state after absorbing just the raw bytes. For arbitrary changes in multiple blocks, bijectivity of each fixed continuation supplies no universal separation theorem. Indeed, at any fixed byte length L>256, more messages exist than 2048-bit final states, so some messages yield identical full states and identical streams at every requested length. This existence claim gives neither a pair nor a search cost.

### Exact capacity transition for a fixed P

Set R=2^1280 and C=2^768, counting rate and capacity values. Let μ(v) be the capacity distribution of an entering state S. Give S any distribution, and take a full data block U uniformly and independently of S. Conditional on S, its new rate u⊕U is uniform; therefore it is also independent of v. For every rate value w and capacity v,

```
Pr[S_next = P(w,v)] = μ(v)/R.
K[v,d] = #{w : capacity(P(w,v)) = d} / R.
μ_next = μ K.
```

Each row of K sums to one. Each column also sums to one: the target capacity d occurs in exactly R full outputs and P uses each exactly once. With k independent uniform full data blocks from zero, the capacity law is δ₀ K^k. This is one fixed matrix reused at all steps. Uniform capacity is stationary. Bijectivity alone gives neither convergence from δ₀ nor a mixing time. For example the identity permutation on the same state space has K equal to the identity. This is a counterexample to a proposed deduction from bijectivity, not an observation about the actual K.

Two useful consequences need no entries of K to be measured. The Shannon entropy of S_next is exactly 1280+H(μ) bits, because the distribution consists of R copies of μ(v)/R for each v. For two independent draws from this full-state distribution the equality probability is exactly Σ_v μ(v)²/R. Both statements remain true after any fixed padded continuation or fixed number of squeezes **at the full-state level**, by bijectivity. The capacity collision probability itself cannot increase at a fresh uniform block: by convexity, (Σ_v K[v,d]μ(v))²≤Σ_v K[v,d]μ(v)², and summing over d proves the claim. Equality is possible. No numerical value for Krakken's multi-block capacity collision probability was obtained.

The model covers, for example, a fixed number of uniform data blocks followed by a fixed residual tail and its padding. For a variable-length population one must specify the length distribution and conditional message law before combining final-state distributions. A partially variable padded final block, a chosen block dependent on the current path, a repeated data block, and a squeeze step do not satisfy the fresh-uniform-data hypothesis. In particular, K is not a transition rule for squeezing. Exhaustively constructing it directly would require 2^2048 evaluations and a dense table of 2^1536 counts. The proofs above use zero such evaluations.

### Squeezing under one fixed map and under one ideal draw

After absorption ends in state s, squeeze block t, indexed from zero, is rate(P^t(s)). For every actual s the full-state orbit is periodic from the start, with period at most 2^2048; the projected block sequence has period dividing that period. This describes the mathematical continuation of the stream irrespective of the API's finite size arguments. Equal output prefixes need not determine equal full states. The proof supplies no period estimate for reachable Krakken states and no claim of an observable repeat.

For a more discriminating ideal-model check, fix **one single-padded-block message** independently of a uniformly drawn permutation, and let x be its known pre-permutation state. Its first two full squeeze states are Y=P(x) and Z=P(Y). Write B=RC and h=rate(x). For fixed rate values i,j the exact joint law is

```
Pr[rate(Y)=i, rate(Z)=j]
  = 1[i=j=h]/B + (C−1[i=h])(C−1[i=j]) / (B(B−1)).
```

To prove it, separate the fixed-point case Y=x, which forces Z=x. Otherwise there are C−1[i=h] eligible first states of rate i; given one of them, Z is uniform over the B−1 as-yet-unused images. Exactly C−1[i=j] have rate j. In particular the probability that the first two rate blocks agree is exactly 1/R, although their joint law is different from independent uniform blocks. That single equality statistic cannot validate an independence assumption. This calculation concerns a single uniformly drawn permutation, not probabilities for a fixed message under the production function.

For a longer ideal transcript, an already queried permutation input has its recorded image. A fresh input has a uniform image among unused outputs, conditional on the full revealed transcript. Conditioning only on visible digest bytes generally leaves a mixture over many transcripts. The classical ideal-sponge comparison reviewed in iterations 9–10 already accounts for adaptive reuse, absorption length, squeeze length, and direct primitive queries. Replacing each call by a new independent permutation changes the experiment. The theorem does not require an i.i.d. model for successive rate blocks and supplies no concrete Krakken mixing estimate. [Bertoni et al., *On the Indifferentiability of the Sponge Construction*](https://keccak.team/files/SpongeIndifferentiability.pdf)

### Verification, cost and handoff to iteration 12

Run `python3 verify_iteration11.py` in the source directory with Python 3 and cc. It rejects disabled assertions and checks the iteration 10 SHA-256 fingerprints of krakken.c and krakken.h. It compiles the unchanged scalar implementation in a temporary directory. The independently assembled model shares the public permutation and compares its byte stream with the public hash. This isolates framing and schedule errors; agreement cannot expose an error common to the shared primitive.

The verifier asserts exact outputs, output-buffer sentinels, separation on selected full-state families, and the expected workload. It covers all 160 residual lengths after 0, 1, 2, 7 and 64 data blocks; selected inputs around 256 full blocks with zero and repeated bytes; and output lengths around 256 rate blocks, up to 40,961 bytes. One family varies a middle block while fixing the remaining message, and checks full-state separation through 17 additional squeeze transitions. A second family checks all 160 distinct tail lengths after the same three-block prefix. In the separate finite model the verifier enumerates all 8! permutations with four rate values and two capacity values. For each permutation it enumerates all 16 two-data-block messages to verify occupancy counts, and in another pass counts the exact two-squeeze joint law. These are exhaustive checks on the small model and finite test cases for C. The general state-space results follow from the proofs.

All **2,607 public API comparisons** passed. The public calls account for 51,494 eight-round evaluations by the proven schedule; the model counted 21,683 actual calls. One end-to-end run took **8.16 seconds** and **32,112 KiB** peak RSS including compilation. The verifier uses O(L+D) bytes for a tested message and retained output stream, plus a fixed number of states for separation checks. The outcome is recorded in iteration11_evidence.txt. No external Krakken research ledger was used.

| Question for the final assessment | Settled by iteration 11 | Still open |
|---|---|---|
| When does multi-block absorption preserve separation? | All fixed common continuations, including squeezing at equal offsets, preserve distinct full states. A single freely varied aligned block after a fixed prefix gives an injective family. | Separation for particular multi-block classes outside these hypotheses; collision-finding cost after digest projection. |
| What does repeated use of P imply for random messages? | A fresh independent uniform data block induces the exact capacity kernel K for the actual P. Uniform capacity is stationary. | The transition counts, convergence from reachable capacities, and applicability to any particular nonuniform message source. |
| What does extended output reveal? | It is a deterministic projected orbit. The first two ideal squeeze blocks already have an exactly computable dependence. | Periods and observable dependencies for actual reachable states, and any useful difference from the classical ideal-sponge reference. |

For iteration 12, the full reproducibility sequence is `python3 verify_iteration10.py` followed by `python3 verify_iteration11.py`. The prior driver covers iterations 1–9; this iteration ran the new suite. The evidence now distinguishes exact transition laws, ideal-model probability calculations and public-API conformance checks. None establishes production collision or preimage resistance.
