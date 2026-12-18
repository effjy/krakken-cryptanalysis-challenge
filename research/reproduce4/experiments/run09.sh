set -eux
export TMPDIR="$PWD"
sha256sum -c SOURCE_MANIFEST.sha256
gcc --version | head -1
g++ --version | head -1
python3 --version
gcc -O3 -fPIC -c krakken.c -o experiments/src09.o
gcc -O3 -pthread -shared -fPIC experiments/model04.c experiments/src09.o -o experiments/check09.so
g++ -O3 -std=c++17 -pthread experiments/slice09.cpp experiments/src09.o -o experiments/slice09
for r in 3 131; do
 for s in 3 4 5; do
  case $s in
   3) set -- 8 6 8 8 ;;
   4) set -- 6 4 6 6 ;;
   5) set -- 4 3 4 4 ;;
  esac
  ./experiments/slice09 "$s" "$r" "$@" > "evidence/slice09-$s-$r.txt"
  ./experiments/slice09 "$s" "$r" "$(($1-1))" "$2" "$3" "$4" > "logs/alternate09-$s-$r.txt"
  python3 - "$s" "$r" <<'PY'
import sys
s,r=sys.argv[1:]
def candidates(path):
 return sorted(l for l in open(path) if l.startswith('candidate'))
assert candidates(f'evidence/slice09-{s}-{r}.txt')==candidates(f'logs/alternate09-{s}-{r}.txt')
PY
 done
done
python3 -u experiments/extend09.py > evidence/extend09.txt
python3 -u experiments/global09.py > evidence/global09.txt
sha256sum -c SOURCE_MANIFEST.sha256
