# Archive verification and reproduction

Work from the root of a separate copy of the sealed campaign. Preserve the archive before regeneration because historical runners can overwrite evidence or binaries. The final manifest covers both sources, the original fingerprint manifest, named campaign documents and all archived files in the four campaign directories. It excludes itself. Hashes establish byte consistency against this snapshot, without independent authentication.

    sha256sum -c SOURCE_MANIFEST.sha256
    sha256sum -c FINAL_MANIFEST.sha256
    python3 -B experiments/archive12.py

The last command checks the fixed filename inventory, finding IDs, evidence links and hashes. Its optional --seal mode is for constructing a new snapshot only. See [the audit table](THEOREM_INDEX.md) for every finding, proof location, calculation and evidence. Some results share one certificate. In particular the proof of an analytical identity is the report argument, even when a finite test is also listed.

## Environment and costs

Little-endian Linux x86, GCC and G++ 13.3.0, Python 3.12.3, Bash, coreutils, pthreads and Python standard library including ctypes and hashlib. Use POPCNT for the optimized activity drivers and a compiler with unsigned 128-bit integers. The earlier order search uses factor with its version in logs/run08.txt. No solver result or external seed is required. Retain Python assertions and exact filenames because some scripts load prefixes of earlier definitions. Set TMPDIR to the workspace and disable bytecode generation. Timing figures are observed elapsed seconds for the named run, excluding separate controls unless specified. No systematic peak RSS measurements. Stored binaries are host-specific.

    export TMPDIR="$PWD"
    export PYTHONDONTWRITEBYTECODE=1

### Iteration 12 replay

    bash experiments/run12.sh
    python3 -Bu experiments/cubes12.py
    python3 -Bu experiments/fast12.py
    bash experiments/activity12.sh
    python3 -B experiments/index12.py
    sha256sum -c SOURCE_MANIFEST.sha256

The runner uses GCC -O3 -shared -fPIC -pthread on model04.c, inverse10.c and unchanged krakken.c. It creates check12.so, then runs replay12 and quad12. Compare stdout of the next two calculations with evidence/cubes12.txt and evidence/fast12.txt. fast12 uses the dual12 source with a different elimination kernel. For each eight-bit pivot interval it stores every XOR combination in a dictionary indexed by that byte. A new byte outside the existing span doubles the dictionary. Each nonzero row either increases its rank or clears that byte and advances to a later interval. The sum of log2 dictionary sizes is the rank. This uses more memory than one pivot per column. The slower direct path is python3 -Bu experiments/dual12.py. The index generator checks the 60 IDs and presence of its inputs. Rebuilding may change bytes including binary build IDs or timing logs.

**Actually executed in Iteration 12.** replay12 ran the body of verify10 with the fresh library and the column tests from decoder11. This directly rechecks orbit, graph, inverse controls, constant rank and single-byte truth ranks. cubes12 independently recomputed the low 18-bit forward result of extend11, plus five new restrictions. It uses model04 and inverse10 with sparse scalar consistency checks. quad12 performs the new scalar graph calculation. The alternate model calculation uses reordered features and reversed samples. Timings are in logs/run12.txt, cubes12.txt, dual12.txt and fast12.txt. Seven additional computations ran through experiments/early12.py in 32.813 seconds. study used the new check12.so in place of scalar.so. field04, algebra05, carry05, pressure06, arith07 and composition07 ran from their existing sources, with stages 05–07 using archived libraries where needed. Run python3 -B experiments/early12.py after building the dependencies to compare their complete stdout bytewise with archived evidence. evidence/early12.txt records lengths, hashes and equality checks. Individual elapsed times vary. No historical runner was executed wholesale. All other earlier results were reviewed at statement, proof-scope and artifact level, with no claim of an independent reproof of every enumeration. The historical K11-06 sanitizer suite was not rerun.

### Historical reproduction order

Run the main scripts in order. The table names each script under experiments/ and additional commands by script basename. Run auxiliary Python files via python3 -B experiments/NAME after the matching runner. Auxiliary output is ordinarily stdout. Compare to the corresponding evidence file or log. Refer to the relevant iteration report for exact witness encodings and individual control costs.

|Stage|Main Bash runner|Main seconds|Additional controls and dependencies|
|---|---|---:|---|
|01|run.sh|2.056|study.py on scalar.so|
|02|run02.sh|11.680|adjacent.py, 1.718 s|
|03|run03.sh|24.157|rate.txt from 02, exploratory test03.py|
|04|run04.sh|23.378|carry04.py, domain04 also emits dual04|
|05|run05.sh|9.199|count05.py after domain05 produces list05|
|06|run06.sh|26.898|list05, transposed support review and C scan|
|07|run07.sh|19.461|bound07 and fixed-direction witness controls|
|08|run08.sh|36.541|wrap08.py for the corrected incoming bit|
|09|run09.sh|59.946|controls09.py 3.499 s, sponge09.py 1.671 s, six slice files and six alternate logs|
|10|run10.sh|about 19|verify10.py 7.486 s, degree10.py 25.236 s, final shorter witness n=8|
|11|run11.sh and activity11.sh|individual timings|degree 77.026, assurance 19.320, decoder 0.442, extend 58.325, two 10.958, shift 6.430|
|12|run12.sh|7.426 and 35.152|cubes12.py 43.134 s and second quadratic elimination as above|

GCC shared builds use -shared -fPIC -pthread. Stages 01–03 use -O2, 04–10 generally -O3 with -std=c11 at 04–05, stage 09 C++ uses -std=c++17. Stage 11 assurance uses -O2 -fsanitize=undefined -fno-sanitize-recover=all. Standalone scans use -O3 with -mpopcnt where specified by their runners. The archived build scripts are authoritative for each individual command. Stage 11 timings were collected separately rather than as one main log.

## Completeness limits

The inventory retains pilots, intermediate reports, controls and failed-search logs. Historical pilots may refer to then-current definitions. In particular probe09.sh now invokes the final search and pilot09.inc preserves earlier pruning logic. Replaying a pilot is not a requirement for a theorem. A recorded checksum of a coefficient table plus its generator permits regeneration without storing the full table. The archive does not capture transient overwritten development versions or unrecorded console output. The initial Iteration 01 line-count glob could have matched additional names. No unauthorized information was visible. Later isolation was maintained. No external literature or external research environment was used to validate these claims.

### Final activity addendum and execution records

K12-04 was run in individual commands using the stage 11 scalar object compiled by GCC -O3 -c and the freshly compiled check12.so. activity12.sh rebuilds that object under a fresh name. Drivers use G++ -O3 -mpopcnt -pthread. The archived compilation warning comes from renaming the included two11.cpp main to oldmain. That function is never called. The new drivers use their own main. The Python programs reuse definitions from shift11.py, min10.py and slice10.py. The activity proof in logs/activityproof12.txt is incorporated in the final iteration report.

|Program stem|Wall seconds|Certificate|
|---|---:|---|
|rows12|32.157|Baseline mask union census|
|ends12|13.068|Joint exterior-word relaxation|
|residual12|2.921|Two exceptional keys|
|triples12|6.247|Preliminary nonzero endpoint scan|
|unions12|9.763|All ordinary and special mask pairs|
|finalpair12|9.105|Adjacent value exclusions|
|witness12|0.349|Full rank 56 and scalar 73-byte pair|

For each stem use the corresponding .txt under evidence/ and logs/. The runners were assembled from the executed commands. A second complete end-to-end replay of all historical runners was not performed. The two alternate quadratic outputs match each other exactly. Direct and grouped low-pivot timings were 608.334 and 74.686 seconds. These are redundant controls on the high-pivot result. The first forward cube coefficient hash matches evidence/extend11.txt. The archive checker compares replay12 to the concatenated verify10 and decoder11 evidence and verifies both alternate quadratic outputs.
