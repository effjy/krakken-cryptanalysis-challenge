# Iteration 09 — Classical preimage assurance

**Decision.** The intended 256-bit preimage work factor remains unproved for fixed scalar Krakken. The benchmark concerns a fresh independent target and enough distinct candidates. Even the ideal answer changes with the challenge law. The findings below are internal results. The evidence index in the Iteration 09 addition to RESEARCH_MAP.md is part of this audit.

## Experiment contract

Fix a public admissible set D of M distinct byte strings with length limit L and valid scalar call sizes. Specify any narrower source separately. For the ideal infinite experiment allow arbitrarily many fresh names. Write K=2^256 and h for the first 32 output bytes. Choose the world once (fixed implementation, random function, or one random public permutation used throughout). Before the challenge allow charged preprocessing. After the challenge the algorithm returns a single candidate. The verifier checks membership, any required inequality and recomputed equality h(candidate)=Y. Reject invalid outputs. Success averages over world randomness where present, source, challenge and algorithm coins. For fixed h and fixed y only randomized procedures contribute randomness.

|Game|Challenge and extra rules|
|---|---|
|Independent|Reveal Y uniform over K independently of everything else. Empty fibers lose.|
|External|Reveal specified y. State whether known before preprocessing. Ideal independent-target results require selection independently of the sampled oracle. A target chosen from its transcript needs another law.|
|Generated|Privately draw X from known μ on D independently of the world and algorithm, reveal only h(X). Any valid match wins, including X. No timing, length or generation transcript leaks.|
|Promised|Specify a sampler. Two cases below condition the joint independent game on existence or first sample h then draw uniformly from its image on D. A bare promise supports a worst-case question without specifying average success.|
|Second|Draw X as in generated, reveal X and h(X), require a different member of D. An adversary choosing X after queries changes this experiment.|

For concrete bounds take the supremum over a specified classical machine class at budget R. Freeze instruction set, word size, description and advice limits, offline and online operations, storage and peak working bits, data movement, primitive directions, lengths, number of instances and amortization. Charge equivalent inlined computation. Record challenger and verification work separately and include both in reduction budgets. Restrict advice provenance and charge producing instance-specific tables, including prior runs. For ideal fresh worlds no correlated initial information is allowed. A fixed known reachable y admits a program containing one witness. Even a random post-preparation challenge can be answered on a stored dictionary's coverage. Counting only online API calls cannot exclude either possibility. A meaningful fixed-instance claim needs explicit quantifiers over allowed algorithms and auxiliary information, a success threshold and a lower bound on total resources at that threshold. Quantum superposition access, reversible evaluation, gates, depth, qubits, memory and advice require separate games. All bounds here concern classical queries.

## G09-01 — Independent-target law and exact median

For an ideal random function define a=1−1/K and p(q)=1−a^q. With q distinct admissible evaluations including final verification, q≤M, optimal independent or oracle-independent fixed-target success is exactly p(q)≤q/K. Grant preprocessing queries after challenge for an upper bound. Conditional on any past misses, the next fresh entry is independent uniform. Repeats add nothing. Testing any q different names attains equality. Charge an untested final answer as another evaluation. The same formula applies to q≤M−1 distinct alternatives in the second game by conditioning on X and its entry.

For unlimited fresh names first success T has tail a^q, mean K by geometric summation and median ceil(log(2)/(−log a)). At K evaluations success is exactly 1−(1−1/K)^K, approaching 1−exp(−1) ≈ 0.632121 as K grows. The median is about 0.693147 K. For threshold t in (0,1) the least count is ceil(log(1−t)/log a), if available. Thus 256 describes the classical constant-success scale.

For M candidates, absence probability a^M and expected image size K p(M) follow by indicators. Stopping on success or exhaustion costs K p(M) in expectation. Conditional mean on existence is K−M a^M/p(M) by subtracting the exhaustion term and dividing by p(M). Unconditional time to actual success is infinite if failures count as infinity.

The exact median is **80260960185991308862233904206310070533990667611589946606122867505419956976172**. The checker encloses log 2 by the first 100 terms of twice atanh(1/3), bounding the tail by 9/8 times the next term. For −log a it keeps the first two terms and bounds the remainder by 1/(3K²(K−1)) by geometric summation. Rational ratio endpoints have the same floor and the lower endpoint exceeds it.

## G09-02 — Source mass and image conditioning

For generated targets let w(q) sum the q largest μ atoms. Optimal ideal success under the same distinct-test convention is

    1 − a^q (1−w(q)).

Draw Y uniform and an independent baseline table, then overwrite entry X with Y. This has exactly the generated joint law. Extend baseline testing to q distinct candidates. On a baseline miss, the entire tested set S is independent of X, even conditional on that miss. Planted failure then has conditional probability 1−μ(S), at least 1−w(q). A fixed top-mass list attains equality. Uniform source gives w=q/M. With a point source one test suffices even though Y averaged over tables is uniform. Revealing X while excluding it removes the planted opportunity.

Joint conditioning gives optimal p(q)/p(M) since success implies existence. Drawing the table first and then a uniform occupied label instead gives E[I_q/I_M], where I_j counts distinct labels in the first j entries. Indeed for each table a fixed list covers that fraction. Adaptive testing has the same law because conditional on Y and the revealed entries all remaining indices are exchangeable under this sampler. Extend early stops and use the same argument at each step. Joint conditioning weights tables by I_M, while the latter sampler preserves the prior. For K=3,M=4,q=1 these probabilities are 27/65 and 4/9 respectively. Generated success with weights (4,3,2,1)/10 is 3/5. For a single fixed table both uniform image conventions coincide, whereas generated labels weight fibers by source mass.

## G09-03 — Conditional public-permutation transfer

Apply [Bertoni et al., On the Indifferentiability of the Sponge Construction, §§3.3–3.5, equation (5), Algorithm 3 and Theorem 2](https://keccak.team/files/SpongeIndifferentiability.pdf) as in G08-03. Use a single uniform permutation of B=2^2048 states, capacity C=2^768, rate 1280, zero start, with forward and inverse interfaces. Serialize padded bytes low bit first and remove the last one bit (the final bit). Simple one-bit delimiter padding restores the original blocks. This preprocessing is injective by decoding the restored nonzero final block. The ideal counterpart provides independent prefix-consistent streams and a simulator. Use one classical distinguisher including all phases, arbitrary distinguisher time, simulator time O(N²) in the paper's model, worst-case N<C primitive calls. Charge both directions, preprocessing, private generation, search and verification. A positive d-byte output for l bytes costs floor(l/160)+ceil(d/160) calls. For every error strictly above the following value the theorem applies, hence by taking the limit use

    f(N)=1−Π_{i=0}^{N−1} (1−(i+1)/C)/(1−i/B) ≤ min(1,N(N+1)/(2C)).

Dropping denominators and union bounding gives the inequality. Count distinct candidate streams exposed even indirectly. Algorithm 3 can consult at most one stream per new rooted forward assignment and none on inverse calls. Grant the entire stream at first touch. Thus a conservative Q counts positive-output hash calls including verification plus direct forward calls, excluding the private generation call alone, Q≤N. Include simulator-only touches. Unrelated names outside D supply independent randomness in the ideal world. Put q=min(Q,M), or min(Q,M−1) for alternatives. Private generation must leave no visible access log or state, and subsequent access to the planted input counts even if its stream already exists.

Run the verifier as the distinguishing bit. Upper bounds clipped to one are p(q)+f(N) for independent, external independent and second games, and 1−a^q(1−w(q))+f(N) for generated. In the latter game the ideal simulator's stream reads can be included in the planting proof because pre-challenge reads are charged and the private challenge reveals only Y. In the second game additional bits of X's stream beyond its digest supply independent coins. These are upper bounds. The capacity comparison becomes substantial near 2^384 calls. At N=K the union term is 2^-257(1+2^-256), and long messages can make N much larger than q.

For joint conditioning divide the unconditional independent upper bound by a positive lower bound on real-world existence. One such bound is p(j)−f(N_j) from a separate comparison testing j fixed distinct admissible messages with its own budget N_j. No assumption of cheap full enumeration is needed. For uniform image after drawing P, if every image size is at least m>0, multiply the independent bound by K/m by reweighting at each P. This can be vacuous. Otherwise a specific charged sampler and its ideal law need analysis. Conditioning can amplify error. No generic additive transfer for an unspecified promise follows.

### Direct check for a narrower ideal interface

For distinct one-block padded inputs and digest-only access, ideal P samples states without replacement. Each bucket has s=B/K states. Independent miss probability is Π_{i<q}(B−s−i)/(B−i). For second preimages replace the denominator by B−1−i since one target state is reserved. For generated targets multiply this latter product by 1−w(q) for optimal miss probability. Conditional on X outside the tested indices and its target, remaining states are sampled without replacement. Equivalently generate the miss path from random non-target states independently of X, and require its list to avoid X. This justifies adaptive testing and top-mass attainment. These formulas exclude direct primitive information and multiblock dependencies.

## G09-04 — Fixed-map target laws and capacity transport

Write m_y for fiber size and p_y for μ-mass of that fiber. Uniform input gives p_y=m_y/M. Independent uniform target existence is I/K for I occupied labels. Generated existence is certain and expected multiplicity under uniform input is Σm_y²/M, versus M/K for independent uniform targets. A target-independent list covering labels A succeeds with |A|/K or Σ_A p_y respectively. The latter is at most min(1,|A| max p_y,√(|A|J)) by Cauchy–Schwarz, J=Σp_y². With b positive atoms, 1/b≤J≤max p_y≤√J. Negative base-two logs of J and the maximum give collision and min-entropy. Support alone gives only upper entropy ceilings.

Independent μ trials against y succeed with 1−(1−p_y)^q. Against a generated target average this over p_y, obtaining at most qJ by union bound. Mean waiting time in that generated experiment is exactly Σ_{p_y>0} p_y/p_y=b. Zero-mass external targets never succeed by this procedure. None of these blind procedures bounds optimal target-dependent computation. A projection onto the first 256 input bits is perfectly balanced and has an immediate right inverse.

For a fresh independent uniform full block, XOR replaces the rate by uniform independent of incoming capacity. Hence total variation from uniform full state after permutation and any fixed suffix of XOR/permutation steps equals incoming capacity distance δ from uniform, by product and bijective invariance. Truncation contracts this to at most δ. Generated and independent target success for the same fixed-h algorithm seeing only Y and independent coins then differ by at most δ by testing a [0,1]-valued function of Y. This requires the specified message law. No small δ from zero has been established.

## G09-05 — Exact union census

G08-01 uses a zero 32-word state, 20 rate words and 12 capacity words of 64 bits, XOR absorption and rounds 0 through 7 per call. Append 06 and zero fill with final high bit set (86 if merged), including an extra block on exact boundaries. Read the first 32 bytes. For lengths 0–159 full states separate. Inverting one full state gives a unique candidate padded state to validate. A digest instead describes s complete states. The H159 fiber is the intersection of their inverse set with the padded H159 input set. Its mean over labels is 2^1272/K=2^1016 including zeros. Neither membership for every target nor the cost of finding a member follows. Identity as the permutation already makes the one-block digest a projection for H159. Full-state invertibility and truncation alone settle neither direction of computational difficulty.

The union of all strings of lengths 0–2 and G08's 159-byte grid F has **327,937 distinct first six bytes of digest** across 327,937 inputs. F uses indices 0 through 2^18−1, bit j placed at bit j of byte (0,19,39,59,79,99,119,158)[j] for j=0…7, bits 8–15 in byte 70 and 16–17 in byte 71, other bits zero. This adds the cross-population test. On this union independent uniform existence is exactly 327937/K, every generated target has a unique witness and second-preimage success is impossible within the union. Uniform source induces uniform image. No extrapolation to other messages follows.

### Reproduction and limits

Run from the repository root on the tested little-endian host with assertions enabled.

    gcc -O3 experiments/09.c -o /tmp/kg09 -pthread
    /tmp/kg09 /tmp/kg09.bin
    python3 experiments/09.py /tmp/kg09.bin | diff -u evidence/09.txt -

The harness reuses 08.c including its 640 framing controls and appends short inputs in increasing length then little-endian integer order. Both component SHA-256 commitments match evidence/08-scalar.txt and evidence/08-short.txt. Exact byte sets determine uniqueness. The checker also enumerates all 81 four-entry ternary tables and all 720 six-state permutations in three equal buckets for fixed lists. These validate reduced formulas, with adaptivity addressed analytically. This is internal scalar replay without external peer review. Original manifests passed before and after (logs/09-start and logs/09-end).

## Closeout

The strongest fixed-function conclusions here are exact restricted existence and uniqueness, full-state separation under stated framing conditions, and distribution-specific identities. For a concrete transfer it would suffice to prove for every allowed algorithm a comparator with explicit overhead in the corresponding ideal public game and success loss at most η. Add η to G09-03 at the enlarged budgets. Such a one-sided reduction remains absent. Unrestricted interface indistinguishability would itself fail since a tester can compare a public implementation value against a fresh oracle. A missing proof establishes no practical compromise.

The six-objective register and adaptive handoff are in PROOF_OBLIGATIONS.md. Close this foundations iteration with the fixed-function question open. No subsequent investigation has begun.
