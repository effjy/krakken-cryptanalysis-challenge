set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for f in 02 02graph check; do clang -O3 -pthread experiments/$f.c -o "$d/$f"; done
clang --version | head -1
python3 - "$d" <<'PY'
import subprocess,sys,hashlib
assert sys.byteorder=='little'
def read(name,offset,width):
 data=subprocess.check_output([sys.argv[1]+'/'+name])
 print(name,hashlib.sha256(data).hexdigest())
 return [int.from_bytes(data[j:j+width],'little') for j in range(offset,len(data),width)]
orb=read('02',0,256)
extra=read('02graph',0,256)
targets=read('check',512*256,96)
assert (len(orb),len(extra),len(targets))==(2050,2112,65536)
def cap(x):return x>>1280
edges=list(zip(map(cap,[0]+orb),map(cap,orb)))
edges.extend((cap(1<<j if j<2048 else j+10000),cap(x)) for j,x in enumerate(extra))
edges.extend((0,x) for x in targets)
side0={0}|{1<<j for j in range(768)}|set(map(cap,orb[1::2]))
side1=set(targets)|set(map(cap,orb[::2]))|set(map(cap,extra))
assert side0.isdisjoint(side1)
assert all((a in side0 and b in side1) or (a in side1 and b in side0) for a,b in edges)
print('edges including repeats, colour sizes',len(edges),len(side0),len(side1))
PY
