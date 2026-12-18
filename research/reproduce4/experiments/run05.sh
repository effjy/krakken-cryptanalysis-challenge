set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -O3 -std=c11 -shared -fPIC -pthread experiments/model04.c krakken.c -o experiments/check05.so
python3 experiments/algebra05.py > evidence/algebra05.txt
python3 experiments/carry05.py > evidence/carry05.txt
python3 experiments/domain05.py > evidence/domain05.txt
wc -l evidence/list05.txt
sha256sum -c SOURCE_MANIFEST.sha256
