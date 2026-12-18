# Reproduction
On little-endian x86-64 Linux, GCC, Clang, Python with NumPy/SciPy. Verify SHA256SUMS before running. Preserve draws.bin and ideal.bin (generate.py reuses them); source is unchanged.
```
gcc -O3 -pthread -shared -fPIC run.c krakken.c -o libprefix.so
gcc -O3 -pthread run.c krakken.c -o run
python generate.py
sha256sum -c PRE_RUN.sha256
./run
python analyze.py > analysis.log
mkdir -p clang_check
cp run.c krakken.c krakken.h delta.bin bases.bin clang_check/
(cd clang_check; clang -O3 -pthread run.c krakken.c -o run; ./run 32)
python audit.py > audit.log
```
Analysis writes all per-panel results, with opposite-pivot ranks. Zero p-values underflow and are not literal zero. Files are panel-major, then pair, then depth. Defect words 256 bytes little-endian, activity uint16 little-endian. Ideal data are independent uniform *defects*, not a saved full permutation mapping; see coupling argument in ledger. Do not reroll historical data. To generate new draws, copy to a separate directory and remove draws.bin and ideal.bin. The delta is directly from Research 10 §17.1; only this family is covered. No historical solver campaigns rerun.
