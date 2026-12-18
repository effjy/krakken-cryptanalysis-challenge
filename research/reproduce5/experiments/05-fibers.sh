set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang -O3 -pthread experiments/04-prefix.c -o "$d/prefix"
python3 -u experiments/05-fibers.py "$d/prefix"
