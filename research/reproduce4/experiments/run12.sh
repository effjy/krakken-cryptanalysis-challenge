set -eu
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version|head -1
python3 -V
gcc -O3 -shared -fPIC -pthread experiments/model04.c experiments/inverse10.c krakken.c -o experiments/check12.so
time python3 -Bu experiments/replay12.py >evidence/replay12.txt
time python3 -Bu experiments/quad12.py >evidence/quad12.txt
sha256sum -c SOURCE_MANIFEST.sha256
