# Reproduction
Files `refs17.bin` (32 consecutive 131072-byte arrays) and `refs22.bin` (one 4194304-byte array) were drawn from `/dev/urandom` and retained verbatim. They are 8-bit projected random-function controls, not full-state permutation codebooks. The ideal-permutation interpretation and approximation bound are in the ledger. `DESIGN.md` preceded the first draw; `DESIGN_22.md` preceded the second draw but followed the first panel's results.

On Linux with g++, OpenMP, Python 3, numpy and scipy:

```sh
g++ -O3 -march=native -fopenmp ddt.cpp -o ddt
OMP_NUM_THREADS=4 ./ddt refs17.bin 17 > replay17.csv
OMP_NUM_THREADS=4 ./ddt refs22.bin 22 > replay22.csv
cmp replay17.csv refs17.csv
cmp replay22.csv refs22.csv
python audit.py > replay_summary.json
cmp replay_summary.json summary.json
sha256sum -c SHA256SUMS
```
The 22D run uses about 2.2 GiB RAM; 17D much less. The two original exit status files contain 0, and stderr logs are empty. `audit.py` independently checks six direct histograms per reference (including three extrema witnesses, and fixed directions 1,3,last); this is not a second full DDT algorithm. No Krakken C/H or original projected datasets were supplied here, so the original results are inherited from Research 02 and not re-evaluated. `LEDGER_INPUTS.sha256` fingerprints all 16 supplied ledger files; run its check in a directory containing those originals. The references are retained so replay requires no randomness.
