set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc --version | head -1
gcc -O3 -pthread experiments/04.c krakken.c -o "$d/grid"
"$d/grid" "$d/digests"
head -c 524288 "$d/digests" | sha256sum
sha256sum <"$d/digests"
