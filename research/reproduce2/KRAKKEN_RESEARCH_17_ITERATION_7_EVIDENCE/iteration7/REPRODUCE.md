# Reproduce iteration 7
Requires little-endian host, GCC, Python 3 with NumPy/SciPy; Clang optional. In this directory:

```
sha256sum -c SHA256SUMS
sha256sum -c PRE_RUN.sha256
gcc -O3 -shared -fPIC -pthread krakken.c -o liboriginal.so
gcc -O3 -pthread run.c krakken.c -o run
./run
python analyze.py
python audit.py
```

Do not rerun generate.py for identical samples; it uses os.urandom and will overwrite saved inputs. For Clang subset: mkdir -p clang_check; cp bases.bin directions.bin clang_check/; clang -O3 -pthread run.c krakken.c -o clang_check/run; (cd clang_check; ./run 2); compare `np.fromfile('actual.bin',np.uint8).reshape(3,2304,8,256)[:,:2]` with `np.fromfile('clang_check/actual.bin',np.uint8).reshape(3,2,8,256)`.

Raw actual/ideal format: uint8, [order=2,3,4][base 0..2303][depth 1..8][256 state bytes], little endian bit order. bases.bin contains 3*2304 consecutive 159-byte messages; directions.bin contains 4 consecutive 159-byte directions. See DESIGN.md and ITERATION_7.md. The reference data are independent output-sum draws, not a full permutation table. All data and results preserved. No old campaigns rerun.
