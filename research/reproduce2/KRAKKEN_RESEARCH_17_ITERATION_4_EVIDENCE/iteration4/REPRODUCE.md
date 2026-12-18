# Reproduction (Linux x86-64 little-endian, Python 3 + NumPy + SciPy, GCC/Clang)
All recorded draws are retained. Do not execute generate.py on this evidence directory: it creates new random samples and overwrites historical inputs. Work in a copy. Verify `sha256sum -c SHA256SUMS` before running.
```
gcc -O3 -pthread run.c krakken.c -o run
./run delta > delta.replay.bin
cmp delta.bin delta.replay.bin
./run train
sha256sum -c FREEZE.sha256
python train_analysis.py
sha256sum -c FREEZE.sha256
./run 65536
python valid_analysis.py
clang -O3 -shared -fPIC -pthread krakken.c -o liboriginal_clang.so
python audit.py
python rank_audit.py
```
`valid_analysis.py` reuses the retained ideal validation parity stream when present. Its generation branch draws independent bits for distinct coordinates and respects shared-mask parity dependencies. `rank_audit.py` was a post-hoc exact certificate, not a predeclared statistical test. The raw ideal training tables and actual full outputs are retained; there is no need to draw new references. PRE_RUN records the design and original C/H before generating any random data; FREEZE records the training evidence and winners before generating held-out base data. Local write order only, no third-party timestamp. Compilers, libraries and machine endian may affect performance; not tested on other architectures. `run.c` calls unchanged source layers with original round index; the independent Clang direct public prefix API replay validates sampled outputs. Warnings in `build.log` concern pointer vs array parameter declaration and compact statement indentation, not a failed build. No production code changed.
