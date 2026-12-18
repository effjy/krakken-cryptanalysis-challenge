set -eu
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
set -x
gcc -O2 -shared -fPIC -pthread krakken.c -o experiments/scalar.so
python3 experiments/study.py > evidence/results.txt
sha256sum -c SOURCE_MANIFEST.sha256
