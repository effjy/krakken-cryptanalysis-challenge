# KGMAS 03 | What the outer layers force

## Assessment and inherited premises

The main result is a restriction on how a putative capacity label must be represented **inside** the permutation. We also give an exact test involving the six intervening rounds and the two partial rounds. No proof of global expansion was obtained.

Write a state as (w,v), with R=2^1280 possible rates and C=2^768 capacities. P is the scalar eight-round composition, π retains words 20–31, and K(v,d)=#{w:πP(w,v)=d}/R. Functions use uniform normalized squared norms unless stated. The support graph uses all rates. Its probability interpretation for repeated data absorption uses fresh independent uniform full blocks. Padding and chosen inputs need separate laws.

Review against the [inventory](../RESEARCH_MAP.md), [first report](ITERATION_01.md) and [second report](ITERATION_02.md) gave the following dependencies.

* G01-01 supplies bijectivity, hence uniform stationarity by counting output fibers. G01-02/03 supply a zero-row witness floor of 65536 and a full-state support floor of 2^1296 after at least two data blocks. G01-04 gives a zero class of size ≥65537 and period ≤2^752. These bounds do not imply communication with every vertex.
* G01-05 bounds individual Walsh columns. G02-01/02 identify the unresolved common-function and overlap tests. G02-03 locally reproduces the orbit and graph ranks of Research 19 K09/K12, whence the linear centralizer and invariant linear subspace consequences. G02-04 and G02-05 are examined below.
* Research 01–03, 07–12 and 14–16 supply local, restricted, activity and degree results. A cut over arbitrary capacity sets is outside those quantifiers. Research 04–06, 13 and 17 include finite implementation or statistical controls that cannot quantify every cut. Research 18's kernel arguments have been rederived. Its H159 independence results concern individual 16-bit cells, not the word pairs below. The Research 02 WORK 033 degree certificate and Research 19 inverse degree certificate remain unreplayed. In particular the codimension-20 whole-partition exclusion remains conditional. Neither that exclusion nor a degree floor alone excludes an arbitrary nonlinear set.

## G03-01 | Exact first-boundary classification

Let L be Theta followed by circulant MDS, Rho and Pi. Let E=Chi ∘ L and Z=E(w,v). Number 128-bit pairs by i=4p+y, with words 8p+y and 8p+y+4 for p,y=0,...,3. Each serial Chi pair is a permutation on its own two words (G01-01). This makes complete pair projections amenable to exact linear rank checks before substitution, without any assumption of independent substitutions.

For **each fixed capacity v** and a uniform rate, every projection to k complete pairs for k≤3 is uniform. Of 1820 four-pair choices, 1816 are uniform. The only exceptions are

    Q_y = {y,4+y,8+y,12+y},   y=0,1,2,3.

Each has rank 448 before Chi and exactly 2^448 equiprobable values after Chi. Separately the ten pairs 0 through 9 have joint rank 1280. These are words 0–17,20,21, not a contiguous rate prefix. Consequently U=Z restricted to those ten pairs is a bijective coordinate for w at every v. Write Z=Z(u,v) using this inverse. Recover w by undoing the ten pair substitutions, removing the L contribution of v, and solving the nonsingular rate matrix. U is uniform independent of v even for an arbitrary incoming capacity law with fresh uniform rate.

**Proof and certificate.** For fixed v each projected linear image is a translate of the restricted rate image, each point having 2^(1280−rank) preimages. A coordinatewise bijection preserves those counts. The [rank record](../evidence/03-ranks.txt) uses basis evaluation of the actual prefix, followed by exact binary elimination. The checker covers subsets of already proved independent sets by heredity, explicitly ranks failures and accounts for every subset of sizes 1–4. This is a finite computational theorem on all inputs by linearity.

**Explicit information in the exceptions.** Write x_cy for the entering words, p_c for their column XOR. Undo the four complete Chi pairs in Q_y. Pi only translates columns within y, Rho is wordwise invertible and MDS is invertible separately for each y. Thus the observation is equivalent to the eight Theta output words at y. Word 6 there (column index 6) is exactly

    s_y(v) = x_6y XOR rotr64(p_5,1) XOR p_7.

All three columns are capacity. Fixing s_y leaves precisely 448 free bits in these eight words, and rank 448 proves they range uniformly over that entire slice. Thus no other information about v is present in this projection under uniform rate. Under uniform v this is exactly 64 bits, since varying x_6y alone sweeps the word. This is an internal observation, not a digest readout.

For any capacity observable g, represent it at this boundary by G(z)=g(πE⁻¹z). With uniform full state, conditional expectation onto any independent projection above equals the mean of g. Onto Q_y it equals E[g(v)|s_y(v)]. In particular G can be a function of Q_y alone iff g factors through s_y, and it can be a function of any one of the other tested projections alone only if constant. For centered g all Fourier coefficients supported inside any independent projection vanish, including those on arbitrary subsets of the ten pairs. The assertion extends by linearity to orthogonality against sums of such functions. It is a constraint on representation, not an exclusion of g itself.

## G03-02 | Exact final-boundary coordinates

Write P=D ∘ M ∘ E. M runs from just after first Chi through first Butterfly, Pressure, constants and shuffle, six full middle rounds and last Theta, MDS, Rho, Pi and Chi. D is the last Butterfly, Pressure, indexed constant XOR and shuffle. Let Y be the input of D and b=B Y the last Butterfly output. At the Pressure output, before the constant, the visible word indices are exactly

    3,4,8,9,12,13,17,18,22,26,27,31.

Indeed the shuffle sends i to 7i mod 32 with an 11-bit rotation. Undoing those rotations and the corresponding known constant bytes is a bijection of the observed words. All inner constants remain fixed parts of M. They are not independent randomness.

The visible indices occupy twelve distinct Pressure chains (partners i XOR 2). The eight untouched words are 0,2,5,7,21,23,28,30. In one chain with lower and upper inputs a,c, undo any final output rotations and write

    A = a + (c XOR (c >> 17))
    D' = c + (A XOR (A << 31))

in 64-bit arithmetic. Given c and either visible word, A is known directly or recovered from D'−c by inverting the triangular binary map t ↦ t XOR (t << 31). Then a follows by subtraction. Hence the eight untouched inputs and the twelve c inputs form 1280 bits H such that Y ↔ (H,d), d=πD(Y), is bijective. Under uniform Y, H and d are independent uniform. Every output label is therefore orthogonal after centering to every function of H. The unseen chain inputs alone also have no influence on d when the other 24 inputs are fixed.

A separate rank test gives 1792 for the 1536 bits of b in touched chains jointly with the 256 bits of Y in Chi pairs 13 and 15. Thus **conditional on any fixed output capacity**, these two pairs are jointly uniform for uniform Y in the fiber. This follows because they are independent of all touched inputs and d is a function of those inputs. The same holds just before last Chi by pairwise inversion. No analogous independence under a fixed entering capacity was assumed.

## G03-03 | A sufficient rank test and an exact residual test

These are conditional convergence tools. They do not certify a gap for P. Put

    F(u,v)=πD(M(Z(u,v))),   N(u,d)=#{v:F(u,v)=d}.

The coordinate change from (u,v) to (H,d) is bijective. For uniform full state V and U are independent. If a centered output f has ||Kf||=||f||, then f(F(u,v))=g(v) for all u,v by G02-02. Thus the conditional mean of f(d) given U vanishes. More quantitatively, let T=N/C acting from functions on capacities to functions on the R possible u. Conditional expectations onto centered U and V spaces are orthogonal, so

    ||Kf||² + ||Tf||² ≤ ||f||².

If N has real column rank C, its minimum normalized gain τ on centered functions is positive and σ(K on centered functions) ≤ sqrt(1−τ²). Here τ² is the minimum centered Rayleigh quotient of NᵀN/(RC). An exact finite sufficient certificate would be a nonsingular C-row minor, even modulo an odd prime. Modulo two full rank is impossible since each row sums to even C. None of these large rank premises has been verified. One can also use the reverse test conditioning on H and applying K transpose, or stack orthogonality constraints from G03-01 without summing squared gains for overlapping spaces.

For an exact test form a matrix with rows e_{F(u,v)}−e_{F(0,v)} over all u,v, with e_d standard coordinate vectors. Real rank C−1 is equivalent to strict one-step contraction since its kernel consists precisely of the row-constant output labels. For irreducibility replace the second term by e_v. For phase λ test f(F(u,v))=λf(v) over the complex numbers. Global irreducibility plus absence of nontrivial phases gives convergence by G02-02. A disconnected one-step overlap graph still permits a connected power. For powers use fresh u at every step, not repeated P without resets. A lower bound on a centered singular loss for one such power gives the TV estimate in G02-02. A finite family of selected u values could suffice if the induced edges connect **all** capacities. No such family has been proved.

**Why the sufficient test can fail.** For two-bit v and uniform two-bit u set d=(v_2,u_1), H=(v_1,u_2). This is a bijection. Two steps mix exactly although N has repeated columns. More strongly, d=v XOR u with H=u mixes immediately and N has rank one. Conversely d=v with H=u preserves every label. For the actual fixed outer layers one can realize either example of immediate mixing or complete stasis at full width by using the first 768 bits of u for the XOR or leaving v unchanged, then solving for an abstract middle bijection via the two boundary coordinates. These replacements do not preserve the six specified middle rounds. They show why the outer rank and independence arguments alone cannot decide the actual cut. Proving that the true middle fails to transport a nonconstant label between the two constrained spaces remains the central difficulty.

## Review of restricted contraction

G02-04 is valid with uniform reference capacity and any real or complex centered observable in one fixed tested window. For width k and minimum count m the squared gain is ≤1−m 2^k/(RC), since row zero dominates that fraction times C of the window uniform law and contributes weight 1/C to the average variance. Equivalently the same upper bound applies to squared singular gain of the Walsh submatrix with those columns and all capacity rows. For a noncentered observable subtract its uniform mean first. Powers retain the bound once by nonexpansion. It does not iterate geometrically unless the orbit stays in a space with a uniform gap. A sum over different windows can have cross terms. The block averaging example of G02-04 already separates individual column and global contraction.

For any starting law μ and such centered f, the expectation after t≥1 is bounded in absolute value by ||Cμ−1|| times the restricted gain bound's square root times ||f||. This is just duality against K^t f and can be vacuous from a point. It controls a projected output marginal, not full forward contraction of every density supported on those input frequencies. With a different reference law neither the uniform norm nor the orthogonal projections in G03-03 transfer automatically. The fresh block hypothesis remains essential to interpreting powers.

## Independent audit of G02-05

The original claim survives within its stated scope. The [Clang replay](../evidence/03-review.txt) rebuilds both color sets independently and checks every directed edge against their disjoint union. The 69698 listed transitions include repeats. The graph harness's extra integer inputs after the unit vectors have zero capacity. All three stream hashes match the prior evidence. This checks partial coloring, not the coloring of the full construction.

* Since sampled edges come from a permutation, repeated inputs agree and different inputs cannot compete for one output. A reserved unseen fiber leaves equal free slot counts on the two large sides. In the alternating case complete each color to C/2 capacities, reserving an affine basis on each side first. At most 70000 sampled vertices and a few thousand basis choices cannot exhaust the complement of a proper affine flat. Matching edges in each direction then leave equal residual slot counts separately. A Hamiltonian cycle plus a two-cycle forces period exactly two there. A cycle plus a loop in the unrestricted case forces period one. The capacities can reuse vertices since the added edges take separate rate slots.
* For each direction the 2048 cubes take 2^31 slots. Even adding both directions, prior samples and cycle reservations leaves more than half of each large-side fiber free. In a fixed fiber the number of disjoint candidate cubes is 2^1260, so occupied points cannot block all choices. The last output on each cube can avoid the translate of the span of previous sums because the eligible states affinely span the ambient space. The same reasoning on inverse slots does not overwrite forward prescriptions. Full rank of cube XORs implies the claimed lower degree floors, and a final free swap within one destination fiber preserves all those witnesses while adjusting sign. This does not verify the historical degree certificates for P.
* The completions need not reproduce exact ANF spectra, intermediate transitions, indexed-round relationships, actual constant schedule effects, or hash-interface observations outside the frozen list. They can even retain the particular outer maps E and D of this report by defining the intervening bijection as D⁻¹ ∘ P_alternative ∘ E⁻¹. This does not make that bijection the scalar middle. No correction to G02-05 was required.

## Verification, limits and decision

Run bash experiments/03.sh and bash experiments/03-review.sh at project root with assertions enabled on little-endian x86-64. The first uses the pinned scalar basis images and exact integer elimination. The second uses the earlier C generators with a different compiler and a separate set-based audit. The preliminary evidence/03.txt stops at the first deficient quartet. The complete census is evidence/03-ranks.txt. Both are internal checks. No historical source or previous evidence was rewritten. A preliminary progress note called the ten pairs the first 20 words. The certified index list in G03-01 corrects that description.

The remaining dependence on M is substantial. Even forming all entries of N by direct counting uses 2^2048 inputs. The issue is also mathematical since the sufficient rank condition can fail for a mixing permutation. No convergence rate, cryptographic work factor or conclusion about adaptive selection follows. The [readiness assessment](../PROOF_OBLIGATIONS.md) recommends moving next to dependence-aware differential mathematics, returning to capacity when a structural method for the middle is available.
