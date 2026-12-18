set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
uname -m
python3 --version
for cc in gcc clang; do
 "$cc" --version | head -1
 "$cc" -O3 -pthread experiments/check.c -o "$d/check"
 python3 experiments/check.py "$d/check"
done
