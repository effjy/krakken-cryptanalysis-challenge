# Research 20 · KGMAS compared with Research 01–19

## Reading the comparison

The owner confirms that historical certificates exist and were previously verified. Historical results are accepted at their recorded scope, including corrections, model assumptions and statistical qualifications. A KGMAS reproduction is an additional check. “New” below means relative to the reviewed Research 01–19 record only. A related reference gives the closest prior question, even when it supplies no matching theorem. No worldwide priority claim is intended.

Each row has one primary class. A dash means no secondary class assigned. A identifies historical reconstruction, B a strengthened historical result, C a complementary construction-specific result, D a mathematical conclusion new relative to the record, E a general theorem or assurance framework, F verification or clarification, and G a counterexample or impossibility of an inference. C emphasizes additional measured or structural properties of this construction. D emphasizes a new deduction or exact characterization. Secondary codes indicate overlap. A includes reconstruction during earlier KGMAS iterations. See the [register](VERIFICATION_REGISTER.md) for method independence. Its audit codes have a different purpose.

Rnn denotes research ledger nn, not round count. P is the original eight-round permutation. H159 uses uniform 159-byte messages unless reweighted, zero IV and production padding. H is its first 256 output bits. A full-state observation need not be available through H. R=2^1280, C=2^768, B=RC. K is the capacity transition for fresh independent uniform full data blocks. Walsh correlations are normalized sign expectations. J and F are the nested 14- and 18-dimensional H159 grids and W11 the 11-dimensional translation subspace in Iteration 05. V8 and V10 are the selected first-round output-mask spaces in Iteration 06. Each ID locates the exact proof in its numbered iteration. Historical locators refer to KRAKKEN_RESEARCH_NN.md.

## Finding-by-finding crosswalk

|ID|Primary|Secondary|Historical reference and prior result|KGMAS result, domain and assurance significance|
|---|---|---|---|---|
|G01-01|A|F|R01, R02, R18–19 established bijectivity and local tables.|Layer inverses, strided binary rank and nonzero byte differential count maximum four reconstructed. Supports counting on P.|
|G01-02|B|C|R19 K10-04 obtained ≥769 capacity values by affine span.|Zero capacity gives 65536 distinct nonzero successors. Every nonzero capacity parity has ≥81 rate witnesses per sign. Improves support and quantitative variation.|
|G01-03|B|E|R18 §11 and R19 K10-04/K11-04 gave entropy recurrence and ≥769R states after two blocks.|At every data depth ≥2 from zero support ≥65536R. Majorization also gives entropy and collision inequalities, with no uniformity assumption on reached capacities.|
|G01-04|D|E|R18 §11 gave stationarity and raised convergence.|Balanced cuts imply a zero class ≥65537 and period ≤2^752. Common successors characterize squared-norm equality. These do not prove a single class.|
|G01-05|C|D|R19 K12-03 graph ranks excluded perfect affine relations.|For each nonzero capacity output mask under uniform full state, capacity-input squared column mass ≤1−[1−(1−162/R)^2]/C. Quantifies projection loss.|
|G02-01|E|D|R18–19 capacity counts and invariant-space questions.|Closed sets lift exactly to invariant rate-saturated sets. Projected group orbits and edge phases characterize classes and peripheral functions. Reduces the nonlinear obstruction to a precise test.|
|G02-02|E|F|R18 §11 distinguished stationarity from convergence.|For finite doubly stochastic K, connected overlap for some power, strict centered contraction for a power, strict entropy gain for every nonuniform law at a common power and uniform convergence are equivalent. Supplies conditional rate tools.|
|G02-03|A|F|R19 K09/K12-03 orbit span and graph dimensions, R02 WORK 033 degree 20, R19 K12-01 partition exclusion through 15.|Rebuilt ranks 2048,4096,1536. Balanced quotient argument links forward degree 20 to whole partition exclusion through 20. Local degree premise later supplied by G11-01.|
|G02-04|C|D|R18 kernel and R19 affine tests did not give this window norm.|For centered functions of any one nonwrapping 12-bit capacity window, squared gain ≤1−4096/B. Controls combinations within that window.|
|G02-05|G|D|R02/R19 ranks, degree, orbit and sign constrain candidate permutations.|Abstract completions preserve listed constraints and sampled transitions while permitting reducibility, period two or mixing. Actual intervening rounds are not preserved.|
|G03-01|C|D|R18 first-cut byte projections and R19 cell classifications addressed other observation units.|Every fixed capacity with uniform rate gives joint uniformity through three complete first-Chi word pairs, four deficient quartets of rank 448 and a bijective ten-pair coordinate. Identifies exactly what the tested projections reveal.|
|G03-02|C|D|R18–19 inversion and boundary analyses.|A 1280-bit final complement is explicit. Two specified last-Chi word pairs are uniform given any output capacity under uniform full state by rank 1792. Gives a reverse boundary constraint.|
|G03-03|D|G|R18 §11 left global mixing open.|Orthogonal projections give ‖Kf‖²+‖Tf‖²≤‖f‖² for centered f. Positive auxiliary gain suffices but is unnecessary. Boundary-preserving examples separate mixing from stasis.|
|G04-01|E|G|R03 and R08 separated specified traces from endpoints.|The disjoint history sum and involution example explain complete recombination. A cut bound controls a required trace, not automatically a hull.|
|G04-02|A|F|R08 NOTE-002, R19 K01-03 local and unrestricted single-byte results.|Reconstructed serial-cell peak 1/64 and sharp unrestricted first-Chi peak 2^-322 across 65280 single-byte directions.|
|G04-03|A|F|R15 §§13–14, R16 §§4,13–14 established restricted derivative results.|Replayed R8 peaks 2^-13 on J and 2^-17 on F for W11. Commuting translations recover ≤2^-11 on all F directions. Only those populations.|
|G04-04|F|A|R01–02, R07, R11–12, R16 established activity exclusions including [6,1].|Corrected the early KGMAS inventory. Recount gives ≥16 unrestricted, ≥20 H159, ≥22 when first count five. Five abstract sequences at 20 need not occur.|
|G04-05|F|A|R15 §§9,12 panel confidence and R16 §8 direction packing.|Verified false-pass caps .008984 and .0078 and ≤16 directions reaching peak 1/16 per stated W coset under the statistical premise. No worst-direction bound.|
|G04-06|B|C|R08 NOTE-003 gave ≤2^-310 for prescribed first post-Chi XOR.|Weighted rank comparison gives ≤2^-315 for every one of 40545 H159 single-byte directions. Sharpness unknown.|
|G05-01|E|G|R08 affine comparison and R15 §4 subset conditioning.|Domination passes through a shared kernel and rescales by reference/actual branch mass. Affine completion gives the needed joint model. Marginal comparison alone fails.|
|G05-02|C|D|R08 single-byte first-cut support and probability analysis.|Maximum H159 active-cell rank 915. Each attainable first-Chi XOR leaves ≥2^358 bases, unrestricted ≥2^1096. Gives lower population bounds at fixed directions.|
|G05-03|D|G|R18–19 full-state injectivity and R08 checkpoint probabilities.|Under the same uniform conditional laws every later injective state has atom ≤2^-358 or ≤2^-1096 respectively. An inverse suffix defeats XOR transfer.|
|G05-04|D|E|R15–16 uniform pair-optimal grids and R14 §8 reweighting of a different injective grid.|For any base law on a pair-optimal grid, derivative peak equals the heaviest translated pair mass. Quantifies filtering exactly.|
|G06-01|A|F|R02 WORK 034, R08 and R18 byte, cell and carry-free coordinate results.|Normalized byte and cell maxima 1/8. Sharp one-indexed-round peak 2^-360 among 32 individual coordinates, attained at 395 and 907.|
|G06-02|A|F|R01 LIN-RATE-005 and R03 NOTE-014 selected H159 correlations.|Rebuilt all-input-frequency one-round caps for bits 11,139, their XOR and bits 11–14 nibble parities. Supplies quantitative affine restrictions.|
|G06-03|B|C|R08 NOTE-012 V8 and V10 squared sums <2^-586 and <2^-440.|Unrestricted one-round V8 threshold retained. V10 <2^-446 via clique certificates. Improves joint observation bounds.|
|G06-04|B|E|R08 NOTE-012 selected first-cut R8 hull bounds <2^-293 and <2^-220.|V8 unchanged and V10 <2^-223 for every unrestricted mask pair. All suffix masks summed, first-cut complement omitted.|
|G06-05|B|C|R19 K12-03 full affine dimension excludes perfect relations.|Four disjoint full-rank batches give absolute correlation ≤1−8/2^n on uniform n=2048 or 1272 input domains. Later strengthened by G07-04.|
|G06-06|C|F|R16 §13 studied J derivatives and degrees, R08 selected masks in another experiment.|Exact R8 maxima on J over input characters are 704/16384 for nonzero first-byte masks and 756/16384 for internal V10. Restricted spectra only.|
|G06-07|A|F|R01 LIN-CHI and R18 small aligned-cell projections.|Exhaustive H159 rank 16t through t=4, sharp checkpoint peak 2^(-3t) for exactly t active cells. Compression cannot create rank.|
|G07-01|G|E|R08 restricted hull through selected first-cut masks.|For a proper centered selection the omitted operator has norm one. V10 leaves >1−2^-446 row energy. Small selected energy is insufficient.|
|G07-02|E|G|R08 signed sum limitations.|Exact residual alignment interval needed for a given complete cap. Constructive and cancelling sums separate magnitudes from signs.|
|G07-03|D|C|R01 nibble coefficients and R08 unrestricted selected sums.|H159 formal nibble partial sum <2^-428 and actual conditional projection norm <2^-428 for nonzero input parity. Uses the actual nibble Gram matrix.|
|G07-04|B|C|R19 K12-03 ruled out perfect relations. G06-05 supplied four witnesses per sign.|Parity-check distance gives ≥20 per sign, absolute ceiling 1−40/2^n on both uniform domains. Weak but simultaneous.|
|G07-05|G|D|R19 graph exclusions and R16 finite grids.|Freeze the campaign graph and grid images and actual first round. A replacement suffix still permits matched correlations ≥1−4·46784/2^n. Shows finite evidence cannot close the hull.|
|G08-01|A|F|R02 WORK 021, R18 and R19 framing, full-state separation and API counts.|Rechecked zero IV, padding, indexed schedule and positive-output cost floor(l/160)+ceil(d/160) for byte lengths. Truncation limits separation.|
|G08-02|E|F|R17 §65 and R18 §§9–10 random-stream birthday law.|Exact classical ideal collision curve and certified first integer reaching one half. Clarifies the benchmark and success threshold.|
|G08-03|D|E|R18 ideal one-block law and sponge comparison.|Additional direct lazy-permutation collision bound with adaptive forward and inverse access. Separate simulator accounting for the published comparison.|
|G08-04|E|F|R14–15 output mass and R18 multiplicity identities.|Distinct-pair correction, entropy and TV comparisons distinguish IID from dependent draws. No work lower bound.|
|G08-05|B|F|R15 §§1–3 joint coverage >99.188% for H159 collision and peak ceilings.|One all-pass decision gives >99.3829% coverage under the same four-wise design. No change to observed sample or thresholds.|
|G08-06|B|C|R19 K10-05 two-byte digest injectivity and R16 restricted differential tests.|First 48 bits injective separately on lengths 0–2 and F. Excludes zero digest derivative within F even outside W11.|
|G09-01|E|F|R18 random-stream target law.|Classical fresh-name geometric law, finite exhaustion, conditional mean and exact integer median distinguish existence from waiting time.|
|G09-02|E|G|R18 independent fixed and alternative targets.|Optimal hidden generated-target law includes top-q source mass. Joint conditioning and table-first image sampling yield different laws.|
|G09-03|D|E|R18 public sponge and ideal restricted sampling.|Charged simulator transfer for several challenge laws and one-block reserved-state formulas. Existence conditioning can amplify error.|
|G09-04|E|C|R15 mass estimates and R18 fresh-rate reset.|Generated blind mean equals positive support. Capacity TV is preserved in full state by fresh absorption and fixed suffix and bounds digest TV.|
|G09-05|C|B|R19 two-byte domain and R16 F were separate populations.|Cross-family check establishes first-48-bit injectivity on 327937 inputs jointly. Unique generated witness and no second preimage within this union.|
|G10-01|E|G|R14–15 restricted selectors and subset conditioning.|Posterior TV and likelihood transfer, L-leaf average guessing factor L. Rare branches can still reveal everything.|
|G10-02|B|D|R01 parity-query leaves and R14 §11 different restricted adaptive games.|One-round H159 interleaved message parities and nibble questions. Residual parity control through codimension 425 and coverage before nibble filtering through 426. Extends R01 access model.|
|G10-03|D|C|R15–16 uniform derivative certificates.|Exact posterior optimum over allowed directions and targets on J or F/W11. Sharp average min(1,2L/N) for arbitrary L-leaf partitions of a uniform hidden base.|
|G10-04|B|F|R14 §§6,11 confidence arithmetic and joint branch reporting.|Verified binomial reasoning. Single all-pass rule for §11 gives error <2.288·10^-6. No change to branch thresholds.|
|G11-01|B|A|R02 WORK 031/033 degree floors 19 digest and 20 unrestricted, R19 K12-01 quotient through 15.|Different padded cube proves ≥20 for every H159 full-state parity and recovers unrestricted ≥20. Quotient through 20 follows already from R02's forward premise.|
|G11-02|B|A|R19 K12-01 unrestricted eight-round inverse parity degree ≥15.|New 20-variable restriction gives rank 2048 at degree 16. Strengthens every nonzero inverse output parity floor.|
|G11-03|B|A|R19 K12-02 quadratic windows 64+64, arbitrary affine terms for full and message-to-rate graphs.|72+72 windows and full-state affine outputs for both domains. Wider exact equation exclusion, no bias estimate.|

## Primary totals

|A reconstruction|B strengthened|C complementary|D new relative result|E general|F clarification|G negative|Total|
|---:|---:|---:|---:|---:|---:|---:|---:|
|8|14|7|8|11|2|3|53|

Each primary is counted once. For example G06-03 improves a one-round certificate and G06-04 propagates it to a partial sum. The two entries share evidence. Neither the counts nor numeric factors represent independent security gains.

## Strongest changes and retained benchmarks

Ratios compare displayed bounds on the same quantity. A factor describes a better certificate, without claiming that an underlying probability changed. A dash in the comparison column indicates that division is inappropriate.

|Quantity and common scope|Research 01–19 baseline|Research 20 conclusion|Comparison|
|---|---|---|---|
|Full-state support from zero, two fresh full blocks|≥769·2^1280|≥65536·2^1280=2^1296, also all later data depths|65536/769 ≈85.22 times the floor at depth two|
|Zero capacity class and period|Stationary kernel, ≥769 successors|≥65537 communicating capacities, period ≤2^752|New count and phase consequences|
|Capacity convergence|Stationarity, entropy recurrence|Exact power/overlap equivalence, strict gain loss for one window, conditional auxiliary rank test|No established global rate|
|First-Chi prescribed difference, uniform H159 single-byte offset|≤2^-310|≤2^-315|32-fold lower ceiling|
|Same cut, unrestricted single-byte offset|Sharp 2^-322|Sharp 2^-322|Unchanged, different domain from H159|
|Condition on an attainable single-byte first-Chi XOR|Local count and affine support methods|≥2^358 H159 or ≥2^1096 unrestricted bases. At least 358 or 1096 bits of conditional min-entropy for a subsequent injective full state under those uniform laws|New floor, no digest entropy implication|
|V10 one-round squared envelope, unrestricted|<2^-440|<2^-446|64-fold|
|V10 one-round absolute correlation and first-cut R8 partial contribution|<2^-220|<2^-223|8-fold for each, no residual claim|
|TV of rank-256 input observation and selected ten one-round bits versus independent uniform, unrestricted|<2^-93|<2^-96|8-fold. V8 stays <2^-166|
|R8 uniform J, F/W11 and F/all derivative peaks|2^-13, 2^-17, ≤2^-11|Same. Exact posterior pair formula on first two families and zero excluded on all F|Reproduction plus enlarged selection scope|
|Nontrivial joint graph parities, n=2048 or 1272|No perfect parity, hence at least one witness per sign|≥20 per sign and absolute correlation ≤1−40/2^n|20 times the elementary one-witness deficit from one, not a factor on correlation|
|R8 forward minimum masked degree|Unrestricted ≥20, H159 digest ≥19|Unrestricted ≥20, H159 full state and digest ≥20|Digest floor +1, wider output domain|
|R8 inverse minimum masked degree|≥15|≥16|+1 degree|
|Quadratic features, first input/output window|64+64, 8128 products|72+72, 10296 products, full H159 state affine terms|2168 additional products|
|Whole binary coset partitions|R19 explicit through 15. R02 degree already sufficient through 20|Explicit deduction and new local certificate through 20|+5 versus explicit R19 range, no gain over combined logical consequence|
|Finite injectivity|R19 all 65536 two-byte messages, first 256 bits|First 48 bits suffice on all lengths 0–2 and F together, 327937 messages|Strict extension of that domain. R02's separate 2^22-point 64-bit family remains larger and incomparable|
|Adaptive observations|R01 parity-only tree, R14 special branches|Interleaved nibble questions and parities, and separately sharp grid leaf bound|Different observations and objectives|
|R15 joint all-pass coverage|>99.188%|>99.3829%|Displayed floor +0.1949 percentage points|
|R14 §11 joint false-issuance cap|<2.38·10^-6|<2.288·10^-6|Displayed ceiling lower by 9.2·10^-8|

For V10 the observation inequality is TV ≤½√((2^256−1)Σκ²), so the squared improvement yields exactly the stated change in the power-of-two threshold. For H159 conditional entropy the random variable is the full state of one branch, not the XOR after continuation. For the graph test the earlier exclusion alone yields |correlation|≤1−2/2^n by counting. The table does not claim that this was the strongest possible inference from every other historical property.
