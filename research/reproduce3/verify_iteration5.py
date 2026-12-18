"""Run from the source directory. Uses the prior audit's C-derived cell rows."""
import ctypes
import itertools
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from verify_iteration4 import State, cells, packed, rank

# Cover arbitrary projections by testing unions of four groups of sixteen.
groups = [sum(cells[i:i+16], []) for i in range(0,128,16)]
bad = []
for indices in itertools.combinations(range(8),4):
    rows = [r for i in indices for r in groups[i]]
    if rank(rows) != len(rows):
        bad.append(indices)
print('deficient covering groups:', bad)

# Exhaustively check the probability identity on a small ideal population.
for k in range(1,5):
    count = 0
    for subset in itertools.combinations(range(16),4):
        a,b,c,d = subset
        count += ((a^b^c^d) & ((1<<k)-1)) == 0
    assert count*(1<<k) == math.comb(16,4)+((1<<k)-1)*math.comb(8,2)

def selected(value):
    return sum(((value >> (64*((7*i)%32)+11+(0,7,0,19)[i%4]))&1)<<i
               for i in range(32))

assert sys.byteorder == 'little'
with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp)/'scalar.so'
    subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c','-o',str(lib)],check=True)
    c = ctypes.CDLL(str(lib))
    for label,base in [('unrestricted',0),('H159',0x86<<1272)]:
        for depth in (1,2,8):
            total = 0
            for v in range(1<<14):
                s = State.from_buffer_copy((base^v).to_bytes(256,'little'))
                c.krakken_permute_scalar_rounds(s,depth)
                total ^= packed(s)
            print(label,depth,f'{total:0512x}',f'{selected(total):08x}',total.bit_count())
            if depth==1:
                assert selected(total)==0

# Refine the two exceptional covers. Fewer than four occupied groups
# already fit in a full-rank cover by choosing an extra group.
def certify(parts):
    indices = [j for part in parts for j in part]
    if rank([r for j in indices for r in cells[j]]) == 16*len(indices):
        return 0
    width = max(map(len,parts))
    if width == 1:
        return 1
    i = next(i for i,p in enumerate(parts) if len(p)==width)
    part = parts[i]
    return sum(certify(parts[:i]+[half]+parts[i+1:])
               for half in (part[:width//2],part[width//2:]))


exceptions = sum(certify([list(range(16*i,16*i+16)) for i in ids]) for ids in bad)
print('deficient quartets',exceptions)
support = [j for j in range(128) if (j//16)%2==0]
for j in support.copy():
    trial = [k for k in support if k!=j]
    if rank([r for k in trial for r in cells[k]]) < 16*len(trial):
        support = trial
print('inclusion-minimal deficient support',support,rank([r for k in support for r in cells[k]]))
