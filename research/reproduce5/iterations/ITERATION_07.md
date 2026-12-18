# KGMAS 07 | Complete linear hulls and assurance closeout

## Decision

Provisionally close the dedicated linear phase. There are rigorous selected-mask results, bounds on projected contributions and exact restricted correlations. No useful uniform small-correlation guarantee has been proved for all eight-round input/output masks on either principal domain. The obstruction is the signed contribution outside the certified projection. A weak simultaneous bound excluding near-exact agreement at a few more points is documented separately below.

Use C_F(a,b)=E χ_a(X)χ_b(F(X)), with χ_a(x)=(−1)^(a·x) over GF(2). A signed bias from probability one half is C/2. Use zero-based little-endian coordinates. P comprises the eight original indexed rounds, R the first and G the remaining seven, P=G∘R. H159 embeds the uniform 1272-bit message m as Jm XOR t, with byte 159 equal to hex 86 and capacity zero. H is the first 256 bits of P on that input. In the unrestricted experiment X is uniform on 2048 bits. A nontrivial approximation normally has nonzero output mask. Include zero message mask when auditing digest bias.

## Review of all seven G06 findings

[Previous derivations](ITERATION_06.md), [previous evidence register](../RESEARCH_MAP.md) and [replay](../evidence/07-replay.txt) give the evidence chain. Re-executing the earlier programs checks reproducibility. The new graph checker uses a separate elimination procedure. This is internal work. No material correction to the previous seven statements was needed.

|Finding|Review and assurance status|
|---|---|
|G06-01|Unnormalized maxima 32 on 256 byte bases and 8192 on 65536 aligned-cell bases both normalize to 1/8 for nonzero output masks. The 32 individual carry-free coordinates attain an overall maximum 2^-360 at 395 and 907 for uniform unrestricted input to any one indexed round. Pullback through an invertible prefix lets the cell input frequencies be chosen independently. It does not authorize multiplication across rounds.|
|G06-02|For 1272 free bits and any fixed offset, R1 signs for bits 11, 139 and their XOR have absolute caps 2^-432, 466948881/2^400 and 2401/2^268 for all input masks. Bit 11 has zero mean. For the 15 nonconstant parities of bits 11–14 the caps are L_s 2^-432 with sums of L_s and L_s² equal to 53 and 209. These are envelopes. The effective ranks account for fixed coordinates.|
|G06-03|For all input masks, one indexed round and uniform unrestricted bases, V8 and V10 exclude zero and have 255 and 1023 physical masks. Their squared cap sums are strictly below 2^-586 and 2^-446. Thus each absolute entry is below 2^-293 and 2^-223 respectively. These are upper bounds with unknown sharpness.|
|G06-04|The same two root bounds hold for partial eight-round sums restricted just after R, allowing the entire suffix. The full unrestricted suffix column has unit norm. Its unselected entries remain present.|
|G06-05|Every disjoint full-rank batch forces both signs of each nonconstant affine test. Four batches give at least four of each sign on each full domain. See the stronger counting check below.|
|G06-06|On the specified uniform 14-dimensional H159 grid, exhaustive transforms over all 16384 index masks give exact R8 absolute peaks 704/16384 for the 255 nonzero first-byte digest masks and 756/16384 for 1023 internal V10 masks. Positive witnesses have index/output masks (11894, hex 9e) and (11869, compact hex 797ce7c50d3ce6d2). The latter observation requires internal state.|
|G06-07|Every choice of t=1…4 aligned 16-bit cells at first Chi has full input rank 16t on H159. The check covers 10668000 quartets. The maximum over input masks and post-Chi masks active on exactly t cells is sharply 2^(-3t). The projected ranks are lower bounds on the original ranks and already meet row count. This stops before Butterfly.|

For V10, the reconstructed rank-118 space of low-four-bit predecessor directions leaves ten mask dimensions. V8 is the specified subspace of NOTE-011. Compact nibble j selects aligned low bits of word 2j, physically starting at bit 11 of word 14j modulo 32. The affine relaxation contains every actual Pressure frequency. A cell with an inconsistent zero system must be active. Pairwise incompatibility permits at most one zero in each disjoint clique. With K guaranteed nonzero cells and normalized coefficient L1 norm L, triangle inequality gives κ=L/8^K. The replay checks individual systems by binary elimination, then sums rational squares from the saved masks. The V10 K range remains 83–126. The historical Research 08 NOTE-012 values <2^-440 and <2^-220 remain valid with the stronger local verification. No identity with the unavailable original clique choices is claimed. Individual one-round constants only change the sign for a fixed output character. They cannot be omitted from signed composition.

## G07-01 | Exact energy of the omitted matrix

Characters form an orthonormal basis since a nonzero character averages to zero by pairing at a differing coordinate. Expanding the outer character pointwise and taking its inner product gives C_P=C_R C_G. Each table is orthogonal under uniform full-state normalization because composition by a permutation preserves inner products. With more cuts, a specified mask sequence gives a product of entries. Only the sum over all intermediate masks is the complete endpoint coefficient. No independence is invoked.

For nonzero endpoints work in the centered space of dimension D=2^2048−1. Let S be a selected intermediate family of s nonzero masks and Π its diagonal projector. Define

    A=C_R Π C_G,    B=C_R (I−Π) C_G.

These are matrices of signed contributions. ABᵀ=AᵀB=0. The nonzero singular values of each are all one because the outside factors are orthogonal. Their squared Frobenius norms are s and D−s. In particular **no uniform operator-norm contraction of the omitted matrix is possible** for a proper S, even when every entry of A is tiny. This does not imply a large individual entry of B.

Fix input a. Write p²=sum_{u in S} C_R(a,u)². Then

    sum_b A(a,b)² = p²,     sum_b B(a,b)² = 1−p²,
    sum_b A(a,b) B(a,b) = 0.

Thus for the actual V10 selection the omitted row energy exceeds 1−2^-446 for every nonzero a. V8 gives 1−2^-586. Summing over a instead yields selected column energy q²=sum_{u in S} C_G(u,b)². At most s/η² output masks can have q≥η>0, since their energies sum to s. Hence a proposed proof requiring q close to one for **every** output fails by dimension alone. This argument applies to the unrestricted cut. It does not prove poor mixing or any attack.

For the complete row, Parseval implies at most 1/τ² masks with absolute correlation ≥τ. Equivalently a uniform random nonzero output mask has second moment 1/D for any fixed nonzero input. Identity attains one at one output per row. A small average therefore does not settle a chosen-mask maximum.

## G07-02 | Exact complementary term and conditional closure

Fix endpoints and put u=C_R(a,·), v=C_G(·,b). On S write h=⟨u_S,v_S⟩. If both complementary vectors have positive norm let ρ be their normalized real inner product, otherwise set it to zero. With r=sqrt((1−p²)(1−q²)),

    C_P(a,b)=h+rρ,    |h|≤pq,    |ρ|≤1.

For r>0 the exact necessary and sufficient condition for |C_P|≤ε is

    (−ε−h)/r ≤ ρ ≤ (ε−h)/r.

For r=0 it is simply |h|≤ε. A uniform |ρ|≤δ suffices for |C_P|≤pq+rδ. A different sufficient certificate partitions the complement into disjoint blocks T and bounds the omitted magnitude by sum_T ||u_T||₂ ||v_T||₂. Refinement can only decrease this bound by Cauchy–Schwarz. Even singleton refinement loses the signs. Another route is a direct signed calculation. No historical result in the reviewed register supplies the needed uniform alignment or block estimates for the actual seven-round suffix.

**Sharp limitations.** With only norms p,q and a fixed h, parallel or antiparallel complementary vectors achieve the interval endpoints for abstract real unit rows and columns. Each such vector extends to an orthonormal basis. Walsh matrices of permutations have additional constraints, so this sharpness claim is for general orthogonal operators. For a permutation example keep the actual R and choose an abstract suffix R⁻¹. Then v=u for b=a, h=p², and B(a,a)=1−p². Every first-round bound survives while the complete diagonal correlation is one. Appending an output translation flips the entire coefficient when its dot product with b is one. This does not retain the true remaining rounds or the actual graph exclusions.

For cancellation with the same absolute summands use T(x,y,z)=(x,y,z XOR xy). The z character has intermediate coefficients (1,1,1,−1)/2 at z,z+x,z+y,z+x+y. T is its own inverse. In T∘T, the z-to-z terms are four +1/4, whereas z-to-(z+x) has two +1/4 and two −1/4. Parseval, absolute values and trail counts cannot distinguish their sums. Parallel copies make individual products arbitrarily small. In particular the reported Research 02 WORK 046 bounds of 2^-30 on grouped trails and 2^-36 on addition-resolved trails would still require number, weight and sign control on the full expansion even if their missing proof archive were supplied.

## G07-03 | Two distinct projections for padded inputs

For uniform m, output mask b extended by zeros if necessary and physical masks a, Fourier substitution gives

    C_H(α,b)=sum_{a:Jᵀa=α} χ_a(t) C_P(a,b).

The 2^776 signed terms have no additional averaging factor. Insert the full intermediate mask sum into each term to keep the correct phases. Equivalently the row at the first cut is u'(c)=E_m χ_α(m)χ_c(R(Jm XOR t)). It is a sum of 2^776 orthogonal full rows with signs, hence has squared norm 2^776, not one. Its suffix vector still uses the full-domain expansion. The naive triangle transfer of even a hypothetical bound 2^-223 on every alias is vacuous. In (x,y,z)↦(x,y,z XOR xy), the two nonzero unrestricted contributions for the z-to-z frequency on fixing x combine to one or zero depending on the fixed bit (use input parity z on the remaining y,z variables). Equivalently directly average (−1)^(xy) over y. This example shows why sign and normalization matter.

**Formal partial sum.** Let Y be bits 11–14 immediately after R and S_N the 15 nonconstant physical characters supported on this nibble. G06-02 gives

    sum_{s≠0} |E_m χ_α(m)χ_s(Y)|² ≤ 209 · 2^-864.

For any output character of the actual suffix, Cauchy–Schwarz bounds the partial sum selecting S_N by sqrt(209) 2^-432 < 2^-428 for every α. This includes the full affine-frequency sums in the first factor. It does not cover the complement. No analogous direct transfer of the unrestricted V10 cap was assumed.

**Projection under the actual message law.** Put δ=53·2^-432. Inverting the 15 mean-sign bounds shows 16 Pr[Y=y]≥1−δ for every y. Thus the Gram matrix of all 16 nibble characters on message space has minimum eigenvalue ≥1−δ. Indeed a coefficient vector c gives a squared norm at least (1−δ) times the uniform-nibble norm squared, which equals ||c||². For nonzero α let f=χ_α(m). The vector of inner products with these characters has zero constant entry and squared norm ≤209·2^-864. The orthogonal projection Π_Y f=E[f given Y] has squared norm given by the inner-product vector contracted against the inverse Gram matrix. Consequently

    ||Π_Y f||₂ ≤ sqrt(209/(1−δ)) · 2^-432 < 2^-428.

For any output sign g on the same messages, including any actual R8 digest parity,

    C = ⟨Π_Y f,Π_Y g⟩ + ⟨f−Π_Y f,g−Π_Y g⟩.

The first term is below 2^-428 in magnitude. The second is expected conditional covariance, with absolute value at most sqrt((1−||Π_Y f||²)(1−||Π_Y g||²)). This is useful if g is well approximated by a function of Y, or if the conditional covariance is independently controlled. Neither premise is established for arbitrary eight-round signs. If g=f the residual is almost one. The argument excludes α=0 in this conditional-expectation bound. It also bounds every normalized nonlinear predictor using only Y. The projection under the actual message law generally differs from truncating the unrestricted Fourier expansion of the suffix, since on restriction its other frequencies can correlate with Y.

The G04-03 grid and G06-06 spectra have only 14 free coordinates. For fixed output parity one may extend any grid character to the whole message space in many ways. A fixed extension gives a weighted signed sum over translated grids, each with its own phase. The zero translate has weight 2^-1258 in H159. One measured grid alone does not bound the correlations on the other translates. G05-04 concerns derivative reweighting, not a Walsh maximum transfer theorem.

## Conditional versus global evidence

A high-degree sign can agree with a linear one except at very few points. For example adding the AND of k bits to a spare output bit is a permutation and yields correlation 1−2^(1−k) for the corresponding spare-bit test. Conversely balance of each coordinate under uniform unrestricted input follows from bijectivity without certifying small nontrivial correlations. The historical degree floors of Research 02 WORK 031/033 and Research 19 K12 for H159 digest parities, unrestricted forward and inverse parities (19,20,15 respectively) remain dependent on absent coefficient witnesses. The codimension-20 partition deduction remains conditional. Vectorial degree 1443 of an individual round as reported in Research 16 concerns a maximum, not a minimum across parities.

Research 05's sampled unit-mask frequencies, Research 09's derivative parities, Research 13's peeled observables and Research 17's selected predictors are different experiments. Research 17 §22 reports an exact Walsh maximum 668/16384 on its own sampled 14-flat and 96 selected R8 masks. Its significance assessment uses an ideal-reference coupling and a testing protocol. Its raw inputs and frozen analysis remain unavailable here. That maximum and the G06-06 maxima need not coincide. Neither selected observations nor statistical nonrejection imply a worst-case guarantee. Research 04, 06, 07, 11, 12, 14 and 15 provide collision, stream, activity, derivative and prediction evidence as classified in the existing map. Those records provide no uniform upper bound on the complementary signed sum.

G01–G03 establish capacity-column and window restrictions, boundary independence and a conditional contraction route. Their norms and conditional expectations use different projections. None proves cancellation for arbitrary masks through the intervening transformations. The derivative results of G04–G05 include conditional fibers and complete endpoint counts on restricted grids. Autocorrelations contain squared Walsh coefficients and lose signs. Even knowing their magnitudes does not fix a signed composition. The capacity and differential closeouts therefore remain in force.

## G07-04 | Stronger simultaneous exclusions from the existing witnesses

The four batches in each G06-05 domain have disjoint inputs. In one batch let M have rows (1,x,F(x)), with F the complete 2048-bit output state and x either the unrestricted input or the 1272-bit message. For H159, the fixed padding is supplied by the harness, which also compares the 160-byte prefix to the hash API. A graph sign with masks a,b evaluates the binary vector M(0,a,b). Flipping its constant gives M(1,a,b). For (a,b)≠(0,0), both parameter vectors are nonzero. Full column rank makes both evaluation vectors nonzero, giving at least one witness for each sign per batch and recovering G06-05's 1−8/2^n bound.

**Distance test.** Construct a binary matrix H_c whose rows are dependencies among the rows of M, checking each dependency directly. Since H_c M=0, any evaluation vector has zero syndrome under H_c. If the syndromes of every error vector of weight zero, one or two are distinct, there is no nonzero vector of weight ≤4 in this kernel. Indeed split its support into two disjoint sets of size ≤2. Their syndrome equality contradicts distinctness. This is only a lower bound on distance.

The Clang replay matches the prior SHA-256 output commitment. Python elimination appends an identity block to track all dependencies. A C++ sorter compares complete syndrome values in unsigned 128-bit storage, including zero, single columns and all unordered two-column XORs. The deterministic SHAKE input list is checked for distinctness within each domain across the four groups.

|Inputs per batch|Augmented rank|Check rows|Distinct tested syndromes per batch|Batches passing|
|---:|---:|---:|---:|---:|
|4200 unrestricted|4097|103|8822101|4|
|3400 H159|3321|79|5781701|4|

Thus both signs occur at least five times per batch. Across each domain there are at least 20 distinct inputs of each sign, simultaneously for every nontrivial joint mask. For uniform n-bit inputs this gives

    |C| ≤ 1−40/2^n.

Use n=2048 for P and n=1272 for the H159 final state or digest (zero-extend digest masks). The result is deterministic and stronger than G06-05, with no claim of tightness. It is extremely close to one. No sample-to-population concentration assumption is used.

**Unsuccessful check preserved.** The initial attempt took the first 64 dependencies encountered during elimination. Later dependent rows had not been processed when those checks were formed, leaving zero syndrome columns. The uniqueness assertion failed, as recorded in [the partial transcript](../evidence/07-incomplete.txt). That attempt did not demonstrate a short codeword in the full code. The corrected procedure retains all 103 or 79 checks and verifies them explicitly. The original rank inference was valid throughout.

## G07-05 | Limitation even with the exact tested graph and grid values

Let W contain every unrestricted or padded input used for the G06-05 graph and G06-06 grid, so |W|≤4·4200+4·3400+16384=46784. Freeze P on W. On W union P(W) match unused sources to unused destinations arbitrarily, which is possible because P restricted to W is injective. Fix all points outside the union. This defines a permutation Q agreeing with every one of those full output witnesses. It even admits the same actual first round R followed by the abstract bijection Q∘R⁻¹. Hence the first-round certificates, graph distance checks, grid spectra and universal partial-sum deductions all coexist with the following behavior.

For any matched nonzero input/output mask on unrestricted states, at most 2|W| bases can disagree. Correlation is at least 1−4|W|/2^2048. The same argument for a nonzero digest mask and its corresponding message bits gives ≥1−4|W|/2^1272 on H159. This alternative permutation does not preserve the real seven-round suffix, all historical observations, or historical degree claims. The example tests sufficiency of the named evidence and is not a claim about the measured magnitude of any Krakken approximation.

## Reproduction, status and handoff

From the project root run bash experiments/07-replay.sh and bash experiments/07-distance.sh on little-endian x86-64 with assertions enabled. Compare [replay output](../evidence/07-replay.txt) and [distance output](../evidence/07-distance.txt). The first checks byte-identical output, including compiler/version lines in historical records where present. The second regenerates witnesses and verifies the full-state hash against the previous commitment before performing the rank and distance checks. The 07-incomplete files document the abandoned 64-check attempt and are excluded from the final procedure.

The [linear evidence map](../RESEARCH_MAP.md) separates reported and reconstructed bounds. The [obligations and security readiness assessment](../PROOF_OBLIGATIONS.md) distinguish the ideal random digest, ideal public permutation and actual fixed function. The next priority, if authorized, is a precise resource-bounded collision game and a separate statement of each preimage target experiment. No subsequent investigation has begun. No external review or concrete security level is claimed.
