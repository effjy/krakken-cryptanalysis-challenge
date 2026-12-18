# KGMAS 06 | Linear foundations and historical assurance audit

## Decision and scope

The selected one-round certificates can be reconstructed from the supplied sources. The ten-dimensional family admits a stronger **upper bound** than the numerical threshold in Research 08. The complete eight-round hull outside any selected intermediate family remains uncontrolled in magnitude except for weak general constraints. The [evidence register](../RESEARCH_MAP.md) and [obligations](../PROOF_OBLIGATIONS.md) form part of this report.

Use little-endian scalar word and bit indices from zero. R_r is one indexed round, r=0,…,7. P=R_7∘…∘R_0. For H159 the input embedding is x=Jm+t with m uniform on 1272 bits, J inserting bytes 0–158 and t the fixed 86 hex byte at index 159 with remaining bits zero. H is the first 256 bits of P(x) from this zero-start framing. Internal output coordinates outside those bits are full-state observations. All results below use the fixed scalar schedule. No ideal-permutation hypothesis enters the proofs.

## Mathematical foundations

For binary vectors set χ_a(x)=(−1)^(a·x). Averaging χ_aχ_b over uniform x gives one for a=b and zero otherwise by pairing x with x XOR e_i at any differing bit. These 2^n orthonormal functions form a basis. For real f, f̂(a)=E fχ_a, f=sum_a f̂(a)χ_a and sum_a f̂(a)^2=E f². An unnormalized transform W=2^n f̂ has sum of squares 2^(2n) for a sign function.

For F on n input bits define C_F(a,b)=E χ_a(X)χ_b(F(X)), the normalized correlation. Equality of the two parities has probability (1+C)/2. Its signed bias from one half is C/2. A chosen constant flip can give (1+|C|)/2. For example a sign agreeing on three of four inputs gives correlation 1/2 and bias 1/4. A sign correlation of zero rules out bias for that test only. For a permutation both rows and columns of C are orthonormal because composing characters with a permutation preserves uniform inner products. For arbitrary F each column still has unit norm. The Gram entry of columns b,c equals E χ_(b XOR c)(F(X)), which need not vanish for a restricted input law.

Expanding the outer character gives C_(G∘F)(a,b)=sum_u C_F(a,u) C_G(u,b), including the constant character. The outer table is computed on its full formal input space. This is pointwise Fourier substitution even if actual F outputs are nonuniform. Multiplication of entries is valid for a specified path in the expanded sum. A complete endpoint coefficient sums **all paths with signs**. No probabilistic independence assumption is needed. Intermediate translations change signs and cannot generally be discarded in a hull. For fixed endpoints a direct complete-domain evaluation already includes every path. A worst-case guarantee requires uniform control over the stated endpoints.

For an injective affine embedding J and offset t, a physical output mask b (zero-extended for the digest) satisfies

    C_restricted(α,b) = sum_{a:Jᵀa=α} χ_a(t) C_P(a,b).

This follows by expanding in full-state characters and using message orthogonality. H159 has 2^776 aliases per α. A uniform bound ε on that whole fiber gives min(1,2^776 ε) by triangle inequality. Cauchy–Schwarz gives 2^388 times the square root of fiber energy, capped at one. Normalization uses 2^-1272 for H159. The zero message mask is required to measure output balance. For a general event E of positive probability, conditional sign expectation equals E[1_E f]/Pr(E). A small E[f] alone cannot control the numerator. For example F(x,y)=(x,y), with output parity x XOR y against input x, has correlation zero on the full space and ±1 on y=0 or 1. Even all full-space coefficients can be small while a restriction is constant. The permutation (x,y,z)↦(x,y,z XOR x·y) for k-bit x,y has last-bit correlations of magnitude 2^-k for input masks including z and zero otherwise, by summing over y. Fixing x=0 gives perfect agreement with z.

## G06-01 | Local spectra and 32 sharp individual maxima

Let W(i,p)=sum_a χ_i(a)χ_p(S(a)) for the scalar byte table S. Exact integer transforms give max |W|=32 for nonzero output mask, normalized 1/8. For an aligned serial cell write x=a XOR b, y=b XOR S(x). Outputs are S(x),S(y). Inverting gives a=x XOR y XOR S(x), b=y XOR S(x). Hence input masks i,j and output masks p,q give the unnormalized sum

    W(i,p XOR i XOR j) W(i XOR j,q).

With t=i XOR j, maximizing its absolute value means taking max_t max_i |W(i,p XOR t)| |W(t,q)|. The two free input masks make this exact. Over nonzero (p,q) the maximum is 8192/65536=1/8 after normalization. When q=0 only x is needed and the raw eight-bit optimum is the cell optimum divided by 256. This reconstructs the local part of Research 01, 02, 08, 10, 13 and 18. G04's derivative maximum 1/64 measures a different statistic.

The linear prefix L before Chi is invertible by G01-01. Uniform unrestricted inputs give independent 16-bit cells. A fixed post-Chi parity pulls through the cells with a product of local maxima, attained since Lᵀ is bijective on input masks. In a Pressure chain with inputs a,c the low bits before final rotations are a₀ XOR c₀ XOR c₁₇ and a₀ XOR c₁₇. For word i the physical coordinate is 64(7i mod 32)+11+ρ_i where ρ repeats 0,7,0,19. Pull these forms through Butterfly transpose, then apply the product. Constants change only the final sign. All 32 exact maxima are recorded as numerator divided by a power of two in the [certificate](../evidence/06-caps.txt). The maximum over the 32 individual choices and every unrestricted input mask is 2^-360, attained precisely at coordinates 395 and 907 among them, for every indexed round. This verifies WORK-LIN-R1-CARRYFREE-034. A linear combination of those output bits is a distinct character and needs its own analysis.

## G06-02 | Affine-domain certificates

Suppose the local effective input coordinates are z=Am+t of width N and rank r. Keep x alone in first-only cells and x,b in second-masked cells. If the formal sign function factors on those disjoint blocks with raw Walsh maxima M_i, at most 2^(N−r) coefficients contribute to a given message frequency. Each has magnitude ≤2^-N product M_i, hence the cap min(1,2^-r product M_i). No independence under the message law is assumed. Rank and triangle estimates are upper bounds unless equality is separately shown.

For all 1272-bit input masks and fixed entering offset, the R1 certificates below use the 1272 columns of L and the same local maxima. Indices refer to physical state bits. These check the main envelopes of Research 10 §8.

|Output parity|N|r|Absolute cap|
|---|---:|---:|---:|
|11|1152|1152|2^-432|
|139|1376|1272|466948881 / 2^400|
|11 XOR 139|1600|1272|2401 / 2^268|

Bit 11 has zero mean sign because the effective inputs are jointly uniform and a nonzero local output character is balanced. Writing the latter two caps as g,h, respectively, the four joint masses differ from 1/4 by at most (g+h)/4. The joint TV is at most max(g,h)/2 by summing the two absolute combinations. This recovers the stronger bit-139 statement over Research 03 NOTE-014.

For physical bits 11–14 use the first Pressure nibble u=(a+(z XOR h)) mod 16 with a,z low nibbles and h the second word's bits 17–20. Expand each of the 15 nonzero nibble signs by integer transform on 4096 inputs. Pull every supported mask through Butterfly transpose and apply the rank bound. The recorded L1 norm L_s and maximum term cap give ≤L_s 2^-432, L_s≤5, sum L_s=53 and sum L_s²=209. This verifies Research 01 LIN-RATE-005 for all input masks and every offset. It is a complete one-round restricted-domain sum. It does not cover the next round.

## G06-03 | Reconstructed mask families and a sharper ten-dimensional bound

Use the aligned Pressure coordinates after undoing Ink and the final odd-word rotations. A compact hexadecimal M places nibble j in the low four aligned bits of word 2j, least significant first. Its physical mask reads those bits starting at bit 11 of word 14j mod 32. V8 is the span of the eight printed compact masks in Research 08 NOTE-011. V10 was rebuilt as follows to identify the same space without its archived basis.

The NOTE-011 output difference at bits 93 and 1233 corresponds to toggling the high bit of Pressure input word 21. Adding 2^63 toggles that bit in both chain outputs and the left shift by 31 removes it from the shifted term. Bijectivity therefore fixes the inverse difference. Apply B⁻¹ for Butterfly B to obtain the post-Chi difference. For each active first output byte, the inverse substitution difference varies in an eight-bit direction space in the first input byte. For each active second output byte it varies in the diagonal of both input bytes, by the inverse cell formula. These spaces suffice as a relaxation. To identify the historical affine span exactly one can check that nonzero inverse-S derivatives have full eight-bit affine span (see verification below). The base output bytes are independent variables on the unrestricted state. Pull the 448 directions through L⁻¹ and project to all 128 aligned low-four positions. Rank 118 leaves ten annihilators. All use even words only. The program checks that V8 has rank eight and lies in V10. The alignment offsets of the predecessor constraints are irrelevant to the absolute linear bounds.

For each nonzero mask, enumerate the eight even Pressure chains independently as **formal Fourier variables**. Their low nibbles are u as above and v=(z+u) mod 16. Their full sign expansions have product normalized L1 norm L_q. Enclose each local support in its binary affine hull by choosing one supported term and spanning the differences. Pull the product hull through Bᵀ. This is a superset of actual characters. An impossible zero-cell constraint in that superset guarantees a nonzero cell in every term.

The checker writes each cell-zero system with bit zero as the affine constant and remaining bits as variables. Highest-pivot elimination yielding the constant one certifies inconsistency. Among individually feasible cells join two if the combined system is inconsistent. In a clique at most one cell can vanish. Greedily partition the feasible cells twice, choosing maximum or minimum induced degree within the current candidate set and intersecting with the selected vertex's neighbors at each step. Either partition with c cliques gives at least K=128−c active cells, including individually impossible zeros. Taking the better certificate is valid. No optimality is presumed.

Each character then has absolute correlation ≤8^-K by G06-01. Summing with the exact L1 weight gives κ_q=L_q 8^-K. The [per-mask file](../evidence/06-caps.txt) records compact mask, V8 membership, L_q and K. The [rational aggregation](../evidence/06-sum.txt) proves

|Space excluding zero|Count|K range|Sum of κ_q²|Each absolute one-round correlation|
|---|---:|---:|---:|---:|
|V8|255|104–126|<2^-586|<2^-293|
|V10|1023|83–126|<2^-446|<2^-223|

Uniform unrestricted base, every input mask and every single indexed round are essential. Research 08 NOTE-012 reported K ranges 104–126 and 82–126, squared sums <2^-586 and <2^-440 and corresponding bounds <2^-293 and <2^-220. The new clique partitions verify both headline thresholds and strengthen the V10 certificate by three exponent bits. These are ceilings, not attained correlations. The historical per-label numbers have not been replayed byte for byte.

For a rank-k linear input observation and d selected output bits spanning either space, both marginals are uniform. Parseval on the joint law relative to uniform and Cauchy–Schwarz give TV ≤½ sqrt((2^k−1) sum κ_q²) because only mixed characters remain. At k=256 the V8 and V10 bounds are respectively <2^-166 and <2^-96, for this one-round experiment. This validates the Research 08 joint-observation argument and improves its ten-bit numerical consequence.

## G06-04 | Partial hulls and omitted contributions

For any full-state endpoints a,b cut the eight rounds after R_0. Let u be row a of its correlation matrix and v column b of the seven-round suffix. Let S be one of the physical nonzero mask sets in G06-03. The partial sum H_S includes every suffix path after that restriction. With p=||u_S||₂ and q=||v_S||₂,

    |H_S| ≤ pq
    |C_P(a,b)−H_S| ≤ sqrt(1−p²) sqrt(1−q²).

The new certificates give p<2^-293 or p<2^-223 respectively. Thus the same ceilings hold for these **partial** eight-round sums for every a,b. The suffix column has unit norm by Parseval. No estimate here forces q near one. Indeed a small p leaves most forward energy outside S. Even knowing both norms gives a total bound pq+sqrt((1−p²)(1−q²)) that reaches one when p=q. A useful omitted-energy estimate, a signed cancellation proof, or a direct endpoint calculation would be needed. The proof works for any suffix length on the same full space. Affine input restriction requires separate alias control.

For an explicit check use the three-bit involution (x,y,z)↦(x,y,z XOR xy). In sign form its z character expands as χ_z(1+χ_x+χ_y−χ_(x XOR y))/2. The four intermediate coefficients have magnitude 1/2. Composing the map with itself gives z-to-z correlation one via four contributions +1/4. The z-to-(z XOR x) sum is zero via two positive and two negative contributions. Keeping one term gives the wrong magnitude for both. Parallel copies give arbitrarily small individual contributions while the full diagonal remains one. The identity permutation already shows that orthogonality allows a unit entry. Triangle inequality gives at most the sum of absolute trail weights, potentially vacuous even when each is tiny. These examples test proposed implications, not the actual P.

## G06-05 | Full graph and message graph witnesses

Four disjoint batches per domain were generated deterministically by SHAKE256 using the seed in [the checker](../experiments/06-graph.py). Distinct inputs within each domain are checked explicitly. Unrestricted batches contain 4200 states each. H159 batches contain 3400 messages each, and the C harness verifies the first 160 output bytes against the scalar hash API on every one. For every batch the augmented binary rows (1,x,P(x)) or (1,m,P(Jm+t)) have ranks 4097 and 3321 respectively. Thus the affine dimensions are 4096 and 3320, reproducing the corresponding Research 02 and 19 conclusions. Column restriction gives affine dimensions 2552 for the message-to-first-rate graph and 1528 for the message-to-digest graph.

For any nonzero joint mask, each parity value occurs at least once in each batch. Otherwise a nonzero augmented column combination vanishes. For an n-bit uniform input, taking the less frequent sign gives the simultaneous bound

    |C| ≤ 1−8/2^n

for every nontrivial joint mask, with n=2048 for P and n=1272 for the H159 final state or digest. These are exact witness-based upper bounds, overwhelmingly close to one. They do not quantify typical correlation or certify a useful global small-bias threshold. No probabilistic assumption about the witness generator is needed. A high Boolean degree alone is likewise insufficient. The AND of n bits has degree n and sign mean 1−2/2^n. Even a permutation can add that AND into a spare bit, giving the same near-perfect input/output correlation.

## G06-06 | Exact restricted eight-round spectra

Use the G04-03 grid J of 16384 zero-start H159 messages. Here J denotes the grid, distinct from the earlier embedding matrix. Index bits 0–7 toggle bit j of byte (0,19,39,59,79,99,119,158)[j]. Bits 8–13 fill the low six bits of byte 70. All other message bits vanish. The ordered digest SHA-256 again matches Research 16. For each output parity compute every normalized coefficient over the 14 index bits, including input mask zero. Integer transforms check Parseval and a direct recount checks each peak.

|Output family after eight rounds|Nonzero masks|Maximum absolute correlation|One attaining index mask and output mask|
|---|---:|---:|---|
|First digest byte|255|704/16384 = 11/256|11894, hex 9e|
|Physical V10 internal state masks|1023|756/16384 = 189/4096|11869, compact hex 797ce7c50d3ce6d2|

Both displayed witnesses have positive sign. These are complete correlations on this grid, with exact extrema over the indicated tests. The second family requires internal state access. The population is only 2^-1258 of H159 and the round count differs from G06-03. The comparisons imply neither a general upper bound for the full domain nor a statistical anomaly. No significance test was run.

## Integration with prior findings

* G01-05 gives a strict squared-mass deficit on each capacity-only Walsh column after projecting to capacity inputs, with uniform full state. G02-04 bounds all combinations in one contiguous output window via conditional variance. Strict column deficits need not imply a subspace gap. The closed-block example of G02-04 remains decisive. Combining windows requires cross terms.
* G03-01 gives uniformity at fixed capacity for the specified first-Chi groups including the ten pairs. In the uniform full-state experiment, centered input-capacity labels pulled to that boundary are orthogonal to functions of each certified group. The four exceptional quartets retain their syndromes. G03-02 similarly gives orthogonality of centered output-capacity labels against the hidden coordinate and the certified pair projection under uniform full state. Neither controls arbitrary transported masks.
* G03-03 remains conditional on a minimum gain for the auxiliary operator. G06-03 concerns a single indexed round and does not prove that premise. G04/G05 concern paired differences and conditional populations. A derivative sign expectation is an autocorrelation, a sum of squared Walsh coefficients weighted by characters of the offset. It does not specify the signs needed for a hull. Exact grid differential optimality alone did not produce G06-06. Direct spectral evaluation was required.

## Reproduction and scientific limits

At the project root use little-endian x86-64 with Python assertions enabled. Run in this order. The scripts compile in temporary directories. The initial and basis-only transcripts are development checkpoints. The complete result is the caps file.

|Command|Output|
|---|---|
|python3 experiments/06-local.py|[Inverse derivative spans](../evidence/06-local.txt)|
|bash experiments/06-control.sh|[Clang alignment checks](../evidence/06-control.txt)|
|bash experiments/06.sh > /tmp/kgmas06-caps.txt then cmp /tmp/kgmas06-caps.txt evidence/06-caps.txt|[Basis hash, exact products, nibble and clique certificates](../evidence/06-caps.txt)|
|python3 experiments/06-sum.py evidence/06-caps.txt|[Exact fraction inequalities](../evidence/06-sum.txt)|
|bash experiments/06-graph.sh|[Rank records](../evidence/06-graph.txt)|
|bash experiments/06-grid.sh|[Grid extrema and digest commitment](../evidence/06-grid.txt)|

The main program obtains L and B from scalar basis images. It verifies both inverses on the full binary bases. All mask support calculations and rank tests use integers. Decimal logs in the summary are for orientation only. The Clang harness checks 32768 aligned cells and 8192 low nibbles across 256 state-round controls. These finite controls complement the algebra. They do not constitute external peer review or exhaustive implementation equivalence. The mask certificates were rebuilt locally without the historical producer archives. The selected-mask results leave global linear assurance unresolved.

## G06-07 | Exhaustive H159 sparse checkpoint audit

To check Research 01 LIN-CHI-001/002 and the four-cell rank premise in Research 18, [the verifier](../experiments/06-four.cpp) maps the 1272-bit rows of the input projection to 128 bits by a fixed binary linear map generated with MT19937-64 seed 606. This is a compact proof of rank, not probabilistic rank inference. A linear image cannot increase rank. The program traverses increasing cell subsets, adding the 16 projected rows of each new cell to a pivot basis. It changes only vacant pivots, then removes those additions on return. Any dependence aborts the check. Run bash experiments/06-four.sh with assertions enabled for [the counts](../evidence/06-four.txt).

All 128 singles, 8128 pairs, 341376 triples and 10668000 quartets attain rank 16t. Thus pre-Chi inputs on those t cells are jointly uniform. Any message mask outside the transposed image gives zero by cancellation over the kernel. Inside the image the frequency is unique, and the normalized local factors multiply. Choosing attaining local masks and pulling their input frequencies back gives equality in the maximum 2^(-3t) for each t=1,…,4 over all input masks and output masks active on exactly t cells. These are aligned **byte pairs** at the first Chi checkpoint. G03-01 dealt with 128-bit word pairs and the full rate, so the four exceptional word quartets there do not contradict this result.
