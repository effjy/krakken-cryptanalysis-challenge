set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc --version | head -1
python3 --version
for f in check 02 02graph; do gcc -O3 -pthread experiments/$f.c -o "$d/$f"; done
python3 -u experiments/02.py "$d/02" "$d/check" "$d/02graph" "$@"
