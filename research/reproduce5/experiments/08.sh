set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
gcc --version | head -1
python3 --version
gcc -O3 -pthread experiments/08.c -o "$d/check"
"$d/check" "$d/grid"
python3 - "$d/grid" <<'PY'
import hashlib,sys
raw=open(sys.argv[1],'rb').read()
h=hashlib.sha256(raw).hexdigest()
print('digest stream SHA256',h)
assert len(raw)==32*2**18 and h=='23e6450f921b61cc040961c286597f9ce411fd1992d94dfb072d3ce0063dabd7'
for w in (6,8,32):
 print('bytes, distinct',w,len(set(raw[i:i+w] for i in range(0,len(raw),32))))
PY
