set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc -O3 -pthread experiments/06.c -o "$d/basis"
g++ -O3 experiments/06-four.cpp -o "$d/verify"
"$d/basis" > "$d/data"
"$d/verify" < "$d/data"
