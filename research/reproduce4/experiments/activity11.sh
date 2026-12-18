set -eu
export TMPDIR="$PWD"
gcc -O3 -shared -fPIC -pthread experiments/model04.c experiments/inverse10.c krakken.c -o experiments/activity11.so
g++ --version|head -1
gcc -O3 -c krakken.c -o experiments/scalar11.o
g++ -O3 -mpopcnt -pthread experiments/two11.cpp experiments/scalar11.o -o experiments/two11
time experiments/two11 >evidence/two11.txt
time python3 -Bu experiments/shift11.py >evidence/shift11.txt
