# Reproduction
Check SHA256SUMS and PRE_RUN.sha256 before running. Original C/H hashes match Research 17 §17.2. On little-endian x86-64 Linux with GCC, Clang, Python 3, NumPy and SciPy:
```
gcc -O3 -pthread run.c krakken.c -o run
./run >run.out 2>run.log
python analyze.py >analysis.log
```
Keep bases.bin, rot_bases.bin, ideal_transcript.bin, ideal_boom.bin and ideal_rot.bin unchanged to reproduce the historical results. `generate.py` generates NEW random inputs, not historical inputs. `analyze.py` creates new references only if reference files are absent; it verifies all recorded oracle query pairs, forward/inverse consistency, recomputes every rank with both pivot orders, and verifies support counts. Original forward evaluation checks every inverse query target during the main experiment. Cross-compiler subset: copy C/H, run.c, inverse.h, bases.bin and rot_bases.bin into a separate directory, compile with Clang and run `./run 32`; run `python audit.py` from the main directory against those outputs in clang_check/. The complete supplied archive includes those subset outputs. Do not replace the historical data in place when generating a fresh reference. The data demonstrate replayability, not external independent verification.
