set -eu
d=$(mktemp -d)
cp -r experiments evidence krakken.[ch] "$d/"
out="$PWD/logs/11"
mkdir -p "$out"
cd "$d"
echo "$d" >"$out/path"
run(){
 f=$1; shift
 if "$@" >"$out/$f" 2>"$out/$f.err";then
 if cmp -s "$out/$f" "evidence/$f.txt";then echo "$f matched";else echo "$f inspect";fi
 else echo "$f failed";fi
}
( run 07-replay bash experiments/07-replay.sh; run 07-distance bash experiments/07-distance.sh ) &
( run 05-replay bash experiments/05.sh; run 05-fibers bash experiments/05-fibers.sh ) &
( run check bash experiments/run.sh; run 02-final bash experiments/02.sh; run 03-ranks bash experiments/03.sh; run 03-review bash experiments/03-review.sh ) &
( clang -O3 -pthread experiments/09.c -o union && ./union stream && run 09 python3 experiments/09.py stream; run 10 python3 experiments/10.py; run 08-math python3 experiments/08-math.py; run 04-audit python3 experiments/04-audit.py ) &
wait
