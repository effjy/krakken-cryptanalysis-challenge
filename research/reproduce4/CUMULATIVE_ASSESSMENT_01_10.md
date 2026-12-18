# Independent scalar Krakken assessment through Iteration 10

The following ten findings are ranked by scope and evidential value. The [ledger](RESEARCH_LEDGER.md) connects the proofs and restrictions to each iteration. The [latest report](iterations/ITERATION_10.md) gives the new certificates.

1. **Full permutation structure** (K01-01, K09-02/03, K10-03). All eight rounds compose to an even bijection. The zero orbit spans the state. Only identity commutes linearly and no proper linear subspace is forward invariant.
2. **Full graph exclusions** (K09-04, K10-03). Full affine graph span excludes affine parity equations and invariant coset partitions of codimensions one and two. The 159-byte message graph spans even with three rate outputs.
3. **Two-round relation** (K03-03, K04-05). Two unrestricted inputs yield 26 transformed rate constraints. The difference changes 391 capacity bits. The same pair fails the three- and eight-round tests. This remains the deepest demonstrated positive reduced-round test here.
4. **Conditioned message relation** (K02-04, K03-01/02, K04-04). Conditioning five inputs predicts 60 one-round rate bits. Full affine difference span at later tested depths rules out extending a fixed affine predicate over that entire family.
5. **Activity classification** (K02-02, K05-03/04/05, K06-04, K07-03, K08-06/07, K09-01, K10-01/02). The common-state cell table is complete. Separate rate minima are six raw bytes, four cells and five operations. Actual operation minima now cover 103 positive equal lengths for initial messages. Local solvability alone can underestimate them.
6. **Diffusion and substitution** (K01-02/03, K04-01, K05-01). Byte branch number nine and the affine image of field inversion explain local support and differential restrictions. Paired chi maximum 1/64 assumes uniform pair input.
7. **Arithmetic** (K04-04, K05-06, K06-02, K07-02). Carry criteria give precise universal prefix restrictions and fixed-operand alternatives. Counterexamples limit extrapolation across the shift boundary.
8. **Dependence** (K07-01, K08-01/02, K09-05). The projected one-round point maximum 3/16 under unrestricted uniform bases has only specifically verified restricted extensions. One-byte count two fails for two-byte XOR 257. Joint rank can fail despite uniform marginals.
9. **Sponge population** (K09-06, K10-04). Matching suffixes and compensating rates characterize specified collisions. Two free blocks reach at least 769 times the one-block population. Uniform state marginals cannot make successive rate blocks independent.
10. **Production output degree** (K10-05). Exhaustive two-byte algebra gives least masked degrees 13,12,11,11 at 256,1280,2560,3840 bits. A 256-bit prefix already identifies every message in this small domain.

## Assessment and priorities

Linear structure is substantial. K05-02 and K06-01 separate commutation from preservation. K07-05 and K08-03/04/05 classify linear orders, common spaces and separate commutants. Neither those layer restrictions nor the stronger full-depth certificates settle affine symmetries moving zero, nonlinear partitions, or approximate relations. Full affine span can coexist with very small support. The 768 capacity bits constrain possible continuations without establishing ideal behavior. No efficient eight-round collision, inversion shortcut or practical full-depth distinguisher follows from the evidence. There is no proof of security.

1. Test full-depth nonlinear factors and affine symmetries moving zero. These remain outside the orbit proof.
2. Bound capacity fiber multiplicities and repeated squeeze ambiguity on actual padded populations. Support lower bounds leave substantial distribution uncertainty.
3. Close equal 33–88 and unequal operation gaps with joint base constraints, including very short prefixes and translated states.
4. Quantify biases on independently specified restricted populations with controls for selection and multiple testing. Keep reduced-round findings separate from production claims.

The original Iteration 01 isolation caveat and all earlier corrections remain in the campaign record.
