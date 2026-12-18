set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc -O3 -pthread experiments/06-graph.c krakken.c -o "$d/graph"
python3 -u experiments/06-graph.py "$d/graph"
