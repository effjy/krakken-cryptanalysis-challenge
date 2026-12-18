set -eu
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
python3 -V
gcc -O3 -shared -fPIC -pthread experiments/model04.c experiments/inverse10.c krakken.c -o experiments/check10.so
gcc -O3 -mpopcnt -pthread experiments/oneword10.c krakken.c -o experiments/oneword10
gcc -O3 -pthread krakken.c experiments/parity10.c -o experiments/parity10
for task in oneword10 parity10;do time ./experiments/$task >evidence/$task.txt;done
for task in attain10 pair10 opt10 min10 unequal10;do echo "$task";time python3 -B experiments/$task.py >evidence/$task.txt;done
sha256sum -c SOURCE_MANIFEST.sha256
