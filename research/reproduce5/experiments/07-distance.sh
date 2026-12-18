set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang --version | head -1
clang -O3 -pthread experiments/06-graph.c krakken.c -o "$d/graph"
g++ -O3 experiments/07-distance.cpp -o "$d/distance"
python3 -u experiments/07-distance.py "$d/graph" "$d/distance"
