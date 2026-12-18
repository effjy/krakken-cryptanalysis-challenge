set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang --version | head -1
python3 --version
clang -O3 -pthread experiments/04.c krakken.c -o "$d/grid"
"$d/grid" "$d/digests"
head -c 524288 "$d/digests" | sha256sum
sha256sum <"$d/digests"
python3 experiments/04-audit.py
clang -O3 -pthread experiments/04-prefix.c -o "$d/prefix"
python3 -u experiments/04-fast.py "$d/prefix"
