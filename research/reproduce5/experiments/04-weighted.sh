set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc -O3 -pthread experiments/04-prefix.c -o "$d/prefix"
python3 -u experiments/04-weighted.py "$d/prefix"
