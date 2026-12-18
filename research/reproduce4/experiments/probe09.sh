export TMPDIR="$PWD"
g++ -O3 experiments/slice09.cpp experiments/src09.o -pthread -o experiments/slice09
for r in 3 131;do
./experiments/slice09 3 $r 8 6 8 8
./experiments/slice09 4 $r 6 4 6 6
./experiments/slice09 5 $r 4 3 4 4
done
