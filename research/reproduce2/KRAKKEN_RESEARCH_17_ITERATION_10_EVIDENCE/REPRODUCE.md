# Reproduction (little-endian Linux, GCC/Clang, Python NumPy/SciPy)
Run in extracted directory. `sha256sum -c SHA256SUMS` first. The original source is unchanged. Keep raw inputs and oracle transcript for exact reproduction; do not rerun generate.py or ideal.py unless intentionally starting a fresh random experiment.

```
sha256sum -c PRE_RUN.sha256
gcc -O3 -march=native -pthread run.c krakken.c -o run
./run 2304 replay.bin
cmp actual.bin replay.bin
python analyze.py
g++ -O3 -march=native audit.cpp -o audit
./audit
gcc -O3 -pthread boundary.c krakken.c -o boundary
./boundary
clang -O3 -pthread run.c krakken.c -o clang_run
./clang_run 32 clang_replay.bin
cmp clang.bin clang_replay.bin
python verify.py
```
The reference uses independently random draws; its retained full output stream plus initial blocks permit exact reconstruction of the forward transcript by analyze.py. Fresh random experiments will not yield identical statistics. The rank and statistical calculations concern the fixed data. No external verification claimed.
