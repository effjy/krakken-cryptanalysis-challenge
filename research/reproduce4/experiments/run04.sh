set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -std=c11 -O3 -fPIC -shared -pthread experiments/model04.c krakken.c -o experiments/check04.so
python3 experiments/field04.py > evidence/field04.txt
python3 experiments/domain04.py > evidence/domain04.txt
python3 -u experiments/check04.py > evidence/check04.txt
sha256sum -c SOURCE_MANIFEST.sha256
