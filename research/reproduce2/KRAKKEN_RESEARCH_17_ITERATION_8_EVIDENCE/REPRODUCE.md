# Replay iteration 8
Little-endian x86-64; GCC, G++, Clang, Python 3, NumPy and SciPy. Work in a fresh copy of this directory. Do not run generate.py if reproducing the saved experiment: it replaces the random inputs.

```
sha256sum -c SHA256SUMS
sha256sum -c PRE_RUN.sha256
cp profiles.bin profiles.expected.bin
cp results.json results.expected.json
gcc -O3 -march=native run.c krakken.c -pthread -o run
./run
cmp profiles.bin profiles.expected.bin
python3 analyze.py
diff -u results.expected.json results.json
g++ -O3 -march=native rank_audit.cpp -o rank_audit
./rank_audit > rank_audit.log
gcc -O3 -shared -fPIC krakken.c -pthread -o liboriginal.so
mkdir -p clang_check
cp run.c krakken.c krakken.h clang_check/
head -c $((256*159)) messages.bin > clang_check/messages.bin
(cd clang_check && clang -O3 -march=native run.c krakken.c -pthread -o run && ./run 256)
python3 verify.py
```

Floating p-values can vary slightly with SciPy versions; integer profiles and ranks must match. Ideal projection bytes were drawn directly; no full permutation table is claimed. PRIOR_LEDGER.sha256 identifies the input ledger snapshot (absolute path recorded when run); verify separately against that snapshot, not against the appended ledger.
