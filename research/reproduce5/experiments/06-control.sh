set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang --version | head -1
clang -O3 -pthread experiments/06-control.c -o "$d/control"
"$d/control"
