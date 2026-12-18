set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc --version | head -1
python3 --version
gcc -O3 -pthread experiments/03.c -o "$d/check"
python3 -u experiments/03.py "$d/check"
