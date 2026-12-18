"""Deterministic component audit. Run from the directory containing krakken.c."""
from collections import Counter
import ctypes
from itertools import combinations
from math import gcd
from pathlib import Path
import subprocess
import tempfile

from verify import State, source, table


def packed(s):
    return int.from_bytes(b''.join(w.to_bytes(8,'little') for w in s),'little')


def rank(rows):
    pivots = {}
    for v in rows:
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)


def prefix(c,s):
    for name in ('theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar'):
        getattr(c,name)(s)


rho = table(source,'rho')
periods = [gcd(64,rho[i]-rho[i+16]) for i in range(16)]
with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp)/'scalar.so'
    subprocess.run(['cc','-shared','-fPIC','-O2','-pthread','krakken.c','-o',str(lib)],check=True)
    c = ctypes.CDLL(str(lib))
    inputs, outputs = [], []
    for i,g in enumerate(periods):
        for j in range(g):
            z = State()
            z[i] = z[i+16] = sum(1<<k for k in range(j,64,g))
            x = State(*z)
            for _ in range(407):
                c.tentacle_mds_scalar(x)
            c.theta_scalar(x)
            inputs.append(packed(x))
            prefix(c,x)
            c.rho_scalar(z)
            c.pi_scalar(z)
            assert list(x)==list(z)
            outputs.append(packed(x))
    assert rank(inputs)==rank(outputs)==40
    print('periods',periods)
    print('basis activity', Counter(sum(b!=0 for b in v.to_bytes(256,'little')) for v in outputs))
    print('H159 overlap',40-rank(v>>1272 for v in inputs))
    evidence = ''.join(f'{a:0512x} {b:0512x}\n' for a,b in zip(inputs,outputs))
    path = Path('iteration4_basis.txt')
    if path.exists():
        assert path.read_text()==evidence
    else:
        path.write_text(evidence)
    rows = [0]*2048
    for j in range(1272):
        s = State()
        s[j//64] = 1<<(j%64)
        prefix(c,s)
        v = packed(s)
        while v:
            bit = v & -v
            rows[bit.bit_length()-1] |= 1<<j
            v ^= bit
    cells = []
    for lane in range(32):
        if lane & 4:
            continue
        for j in range(8):
            a = 64*lane+8*j
            b = 64*(lane+4)+8*((j+4)%8)
            cells.append(rows[a:a+8]+rows[b:b+8])
    print('single ranks',Counter(rank(g) for g in cells))
    print('pair ranks',Counter(rank(a+b) for a,b in combinations(cells,2)))
    print('group ranks',[(n,rank(sum(cells[:n],[]))) for n in (8,16,32,64,80,128)])
    # Independent bit-serial addition model, including the terminal carry discard.
    import random
    rng = random.Random(404)
    mask = (1<<64)-1

    def add(x,y):
        carry = result = 0
        for i in range(64):
            a,b = (x>>i)&1,(y>>i)&1
            result |= (a^b^carry)<<i
            carry = (a&b)^((a^b)&carry)
        return result

    for trial in range(34):
        words = [rng.getrandbits(64) for _ in range(32)]
        if trial < 2:
            words = [trial*mask]*32
        expected = list(words)
        for i in range(0,32,4):
            for row in (0,1):
                a,b = words[i+row],words[i+row+2]
                A = add(a,b^(b>>17))
                B = add(b,(A^(A<<31))&mask)
                assert ((A^a^b^(b>>17))&1)==0
                assert ((B^a^(b>>17))&1)==0
                for offset,w,n in ((row,A,7*row),(row+2,B,19*row)):
                    expected[i+offset] = ((w<<n)|(w>>(64-n)))&mask
        s = State(*words)
        c.pressure_arx_scalar(s)
        assert list(s)==expected
    c.rc_get.restype = ctypes.POINTER(ctypes.c_uint64)
    c.init_rc_vectors()
    for trial in range(32):
        words = [rng.getrandbits(64) for _ in range(32)]
        s,t = State(*words),State(*words)
        prefix(c,s)
        c.chi_scalar(s)
        c.butterfly_diffusion_scalar(s)
        c.krakken_permute_scalar_rounds(t,1)
        for i in range(32):
            row = i%4
            n = (0,7,0,19)[row]
            a,b = s[i-row+(row%2)],s[i-row+(row%2)+2]
            expected = a^(b>>17)^(b if row<2 else 0)
            output_bit = (t[(7*i)%32]>>((11+n)%64))&1
            assert output_bit == ((expected^(c.rc_get(0)[i]>>n))&1)
