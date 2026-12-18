set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -O2 -shared -fPIC -pthread krakken.c -o experiments/third.so
python3 experiments/two03.py > evidence/two03.txt
python3 experiments/continue03.py > evidence/continue03.txt
sha256sum -c SOURCE_MANIFEST.sha256
