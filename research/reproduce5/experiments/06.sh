set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc --version | head -1
python3 --version
gcc -O3 -pthread experiments/06.c -o "$d/basis"
python3 -u experiments/06.py "$d/basis"
