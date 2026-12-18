set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -O3 -shared -fPIC -pthread experiments/model04.c krakken.c -o experiments/check06.so
gcc -O3 -pthread experiments/three06.c krakken.c -o experiments/three06
python3 experiments/stability06.py > evidence/stability06.txt
python3 experiments/pressure06.py > evidence/pressure06.txt
python3 experiments/review06.py > evidence/review06.txt
python3 experiments/short06.py > evidence/short06.txt
./experiments/three06 > evidence/three06.txt
sha256sum -c SOURCE_MANIFEST.sha256
