# Reproduce iteration 9
Use little-endian x86-64 Linux, GCC/G++, Clang, Python 3 with NumPy and SciPy. Raw input draws and reference outputs are retained. No RNG is required for replay. `generate.py` is only for a new independent experiment (will refuse to overwrite raw inputs). Original C/H are unchanged.

```
sha256sum -c SHA256SUMS
sha256sum -c PRE_RUN.sha256
gcc -O3 -pthread run.c krakken.c -o run
./run > run.out 2> run.log
python analyze.py > analysis.log
g++ -O3 rank_audit.cpp -o rank_audit
./rank_audit > rank_audit.csv
mkdir -p clang_check
(cd clang_check; ln -sf ../bases.bin .; ln -sf ../ideal_pairs.bin .; clang -O3 -pthread ../run.c ../krakken.c -o run; ./run 8 > run.out 2>run.log)
python audit.py > audit.log
```

Raw order: `bases.bin` [s,t,256 bytes]; `inputs.bin` [s,t,2,256]; `ideal_pairs.bin` [s,t,r,2,256]; `actual.bin` and `ideal.bin` [s,t,r,256]. All s=0..7, t=0..2303, r=0..7 (depth r+1). In the ideal pair, first output is for x, second for R_s(x). GCC/Clang logs are included, as are independent rank CSV and JSON counts. Clang sample has t=0..7 per s. The frozen design hashes establish file identity, not proof of random entropy. `PRIOR_LEDGER.sha256` records the exact prior ledger prefix; its absolute path intentionally refers to the original workspace. `ITERATION_9.md` records claims and limitations, and the full ledger is separately delivered. Verify SHA256SUMS before rerunning. All binary outputs are reproducible from retained raw draws. Do not run the generator to reproduce this sample.
