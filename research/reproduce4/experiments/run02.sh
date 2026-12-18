set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -O2 -shared -fPIC -pthread krakken.c -o experiments/rate.so
python3 experiments/rate.py > evidence/rate.txt
sha256sum -c SOURCE_MANIFEST.sha256
