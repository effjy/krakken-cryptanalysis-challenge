# Reproduce iteration 11
Linux little-endian, GCC/Clang, Python 3, NumPy/SciPy. Files are raw binary except JSON/text. The C/H are exact original sources. Verify SHA256SUMS before rerun. Frozen design hashes PRE_DESIGN.sha256; training draws PRE_RUN.sha256; winners and training outputs FREEZE.sha256; held-out draws VALIDATION_INPUTS.sha256. Prior ledger hash is of pre-append cumulative ledger. The random draws are retained; do NOT regenerate to reproduce these counts. `generate.py train` and `generate.py valid` are for a new experiment, in that order with training/search in between.

```
gcc -O3 run.c krakken.c -o run
./run train
python search.py
sha256sum -c FREEZE.sha256
python validate.py
python analyze.py
clang -O3 run.c krakken.c -o clang_check
python validate.py ./clang_check 64 clang
python audit.py
```

Data layout: directions.bin 24*256 bytes; train_bases 24*512*256, train and ideal_train 24*512*8*256 in direction, base, depth, byte order. Each valid_base file 16384*256, valid/ideal_valid one byte per trial. Each candidate file index is 2*(r-1)+class (0 parity, 1 table). Reference winners independently selected. Training uses direct layer trajectories with 384 public API comparisons (24 directions * 8 depths * 2 branches); validation uses original public API directly. Clang repeats first 64 held-out pairs per selected actual predictor. Independent Python audit counts every selected predictor using explicit bitwise parity, verifies balance and checks two-sided sensitivity.

Audit trail: initial analyze.py mistakenly compared full popcount with a 0/1 prediction rather than popcount modulo 2. The incorrect script/results are preserved with `initial_bug` suffix; they are INVALID and not evidence. Corrected script uses mod 2, independent audit recomputes using explicit bit loop. No change to frozen winners, data, or primary prospective hypothesis; nonlinear counts unaffected. Two-sided checks are post hoc sensitivity analysis, not the prospective test. Exact p of all-success one-sided R1 is 2^-16384, although float underflows. No external independent verification.
