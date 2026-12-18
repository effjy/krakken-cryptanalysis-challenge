set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 --version
gcc -O3 -shared -fPIC -pthread experiments/model04.c krakken.c -o experiments/check07.so
gcc -O3 -pthread experiments/bound07.c krakken.c -o experiments/bound07
./experiments/bound07 > evidence/bound07.txt
for name in composition prob arith domain ops witness; do
 python3 "experiments/${name}07.py" > "evidence/${name}07.txt"
done
sha256sum -c SOURCE_MANIFEST.sha256
