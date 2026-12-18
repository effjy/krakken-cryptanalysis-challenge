set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc -O3 -pthread experiments/06-grid.c krakken.c -o "$d/grid"
awk '$1=="cap"{print $2}' evidence/06-caps.txt | "$d/grid" "$d/raw"
sha256sum <"$d/raw"
