# Final mathematical assessment of scalar Krakken-2048

## Independent conclusion

The strongest evidence concerns the actual eight-round permutation. Its structure rules out several exact algebraic shortcuts. The strongest constructive differential relations established here concern reduced rounds, with decisive input and observation restrictions. The campaign establishes neither an efficient attack on the production hash nor a security guarantee. I would not assign a concrete bit level from these results.

### What carries the most weight

1. **Two-sided degree and partitions.** Six independently specified coordinate cubes give degree at least 15 for every nonzero masked output of F and its inverse. Three pooled cubes per direction are essential to this conclusion. The argument excludes mapping any two parallel-coset systems to each other at codimensions 1–15. It says little about how close degree is to its upper bound 2047.
2. **Whole-state rigidity.** The zero orbit alone proves the linear centralizer is identity and every forward-invariant binary linear space is the whole space. Full affine graph dimension excludes any exact parity equation. The additional quadratic certificate tests all linear terms plus products within one input and one output word. It cannot exclude other polynomial identities or biases.
3. **Reachability versus formal trails.** A direction with few active input bytes can activate more substitutions than a different direction with more bytes. Even attainable local cancellations can conflict at the message level. The campaign resolved all common-state final-block cell minima and all equal-length substitution minima from zero. For arbitrary common states 1–8 bytes remain open. Unequal-length substitution minima still have gaps.
4. **Reduced-depth relations.** The five-target conditioned family predicts 512 transformed bits after one round with 160 output bytes. A separate unrestricted two-round construction gives 26 constraints over a transformed rate observation. Its difference changes 391 capacity bits, preventing a common-state rate realization. These are the sharpest constructive scope tests here.
5. **Dependence.** Capacity history counts give exact full-state multiplicities. Arbitrarily many squeezed blocks together contain at most the initial state entropy. High graph rank, high coordinate degrees and the ability to recover a small input from a short prefix can coexist.

## Design and composition

The scalar source specifies a 2048-bit permutation with 1280-bit rate and 768-bit capacity. Layer inversion is explicit, including the reversal of sequential modular additions. The 8-by-8 diffusion matrix has byte branch number nine. The S table equals field inversion modulo 0x11d with zero fixed by inversion, then the XOR of the identity and byte rotations by one and four, followed by XOR a5 hex. This gives a tractable differential structure. The maximum S differential count is four. Paired chi reaches probability 1/64 for uniform pair inputs and a fixed nonzero difference.

The byte-linear part of S and M commute on a 22-dimensional kernel per 64-bit slice. The corresponding 704-dimensional space has trivial intersection with its inverse image under the full linear prefix. There are exactly nine common binary invariant spaces of L and B and 256 simultaneous linear endomorphisms, of which eight survive separate commutation with chi and one with pressure. The orders of L and BL are respectively 64(2^113−1)(2^137−1) and 32(2^250−1). These numbers describe linear layers. For the complete map, separate proof comes from the orbit and graph, independent of the linear classification.

For the second unrotated pressure output, write input masks α,β and φ=β XOR (β shifted right 17). Universal constancy of its low k XOR bits for 3≤k≤64 requires and suffices that all three masks vanish below position k−1. At two bits equal bottom bits suffice and are necessary. At one bit constancy is automatic. The shift-free arithmetic expression itself fails at width 32 even though the universal criterion persists. Fixing operands can change the criterion. Layer-local sign is positive on the full state because local permutations are replicated on even numbers of fibers. All eight rounds are even. Their relative maps generate a 128-element translation group. Constants cancel in a same-round XOR but alter later bases.

## What attempts at falsification established

* The projected rank-nine one-round sweep reaches rank 32 at two and eight rounds. The conditioned 159-byte family reaches full affine difference dimension after second chi and at two and eight rounds. This excludes a universal affine continuation on those families. The unrestricted two-round witness also fails its tested three- and eight-round continuation.
* The sharp projected one-round maximum 3/16 assumes unrestricted uniform bases. A maximizing difference changes 107 capacity bits. Restricted extensions require rank checks. Uniform marginals can have deficient joint rank. A one-byte derivative histogram with maximum count two fails to generalize to two bytes at XOR 257.
* Coordinate degree is unreliable as a proxy for minimum masked degree. On one-byte messages each of 3840 output bits has degree at least six, but the first 259 bits span every Boolean truth table. On two-byte messages the least masked degree at 256 bits is 13. The same 256 bits identify all 65536 messages. Both are small-domain facts.
* Full affine graph rank alone cannot rule out all nonlinear quotient actions. High degree alone cannot rule out implicit low-degree graph equations. In the last quadratic tests even a square sample suggested one equation in each domain, eliminated by additional evaluations.

## Sponge and implementation

The [cumulative synthesis](CUMULATIVE_ASSESSMENT_01_12.md) derives the transition counts, entropy formulas and activity bounds. Padding injectively encodes a message as a block transcript. Absorption from the same incoming state is injective on distinct final blocks. Across histories, full-state collisions have an exact suffix-class description. Truncation can merge distinct states. Output requests are prefix consistent, so different lengths do not provide independent domain separation. Under uniform unrestricted starting state each squeeze block is uniform yet successive blocks share at least 512 bits of mutual information. This is an information constraint, with no efficient prediction method established for actual hash inputs.

The scalar code agreed with the independent model in boundary and inverse checks, including the special 159-byte delimiter and mandatory extra block after exact multiples. The earlier sanitizer run covered specific paths. Native lane byte order, compiler extensions, valid pointers, initialization and threading assumptions remain relevant. The model shares the supplied table or equivalent field formula and conventions. There was no exhaustive software verification, side-channel evaluation or independent platform survey.

## Decision boundary

The strongest statements use exact finite ranks reaching their algebraic ceilings, constructive inversion and explicit witnesses with complete support exclusions. The weakest extrapolations would be to treat local probability exponents as multiround costs, treat state-space size as effective entropy, or assume ideal behavior from the absence of a discovered attack. No such extrapolation is part of this assessment. No external comparison was performed.

[Audit by finding](THEOREM_INDEX.md) · [Remaining questions](OPEN_PROBLEMS.md) · [Reproducibility](REPRODUCIBILITY.md)
