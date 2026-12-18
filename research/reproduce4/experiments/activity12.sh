set -eu
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
# check12.so must already be built by run12.sh
gcc -O3 -c krakken.c -o experiments/scalar12.o
for n in triples unions finalpair;do
 g++ -O3 -mpopcnt -pthread experiments/${n}12.cpp experiments/scalar12.o -o experiments/${n}12
 time experiments/${n}12 >evidence/${n}12.txt
done
for n in rows ends residual witness;do
 time python3 -Bu experiments/${n}12.py >evidence/${n}12.txt
done
sha256sum -c SOURCE_MANIFEST.sha256
