"""Exact linear-algebra checks against the scalar source. Run from repo root."""
import ctypes
import subprocess
import tempfile
from pathlib import Path

from verify import State, coeff, linear, product, rank

def binary_rank(values):
    pivots = {}
    for v in values:
        while v:
            bit = v.bit_length()
            if bit not in pivots:
                pivots[bit] = v
                break
            v ^= pivots[bit]
    return len(pivots)


def pack(words):
    return sum(int(w) << (64*i) for i, w in enumerate(words))


def defect(layer, c):
    images = []
    for y in range(4):
        for bit in range(64):
            s = State()
            for col in range(8):
                s[4*col+y] = 1 << bit
            getattr(c, layer)(s)
            images.append(pack([s[i] ^ s[i%4] for i in range(4,32)]))
    return binary_rank(images)


def scalar_order(x):
    v = x
    count = 1
    while v != 1:
        v = product[v][x]
        count += 1
    return count


print('order(03)', scalar_order(3))
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / 'scalar.so'
    subprocess.run(['cc','-shared','-fPIC','-O2','-pthread','krakken.c',
                    '-o',str(path)], check=True)
    c = ctypes.CDLL(str(path))
    cols = [[int(i==j) for i in range(8)] for j in range(8)]
    for k in range(9):
        assert rank(cols) == 8-k
        for j, col in enumerate(cols):
            s = State()
            s[4*j] = 1
            for _ in range(k):
                prev = list(s)
                c.tentacle_mds_scalar(s)
                for i in range(32):
                    s[i] ^= product[3][prev[i]]
            assert list(s)[::4] == col
        cols = [[a ^ product[3][b] for a,b in zip(linear(v),v)] for v in cols]
    for layer in ('theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar',
                  'butterfly_diffusion_scalar','ink_cloud_shuffle'):
        print(layer, 'dimension retained from column-constant space',
              256-defect(layer,c))
    s = State()
    c.chi_scalar(s)
    print('chi(0), first lanes of columns 0 and 1', hex(s[0]), hex(s[4]))
    assert s[0] != s[4]
    c.init_rc_vectors()
    for r in range(8):
        s = State()
        c.beta_iota_scalar(s,r)
        assert any(s[i] != s[i%4] for i in range(4,32))
    s = State(1)
    initial = list(s)
    for exponent in range(1,409):
        c.tentacle_mds_scalar(s)
        assert (list(s) == initial) == (exponent == 408)
    from functools import reduce
    from operator import xor
    for r in range(1,9):
        a = State()
        b = State(*(int(i%4 == 0) for i in range(32)))
        c.krakken_permute_scalar_rounds(a,r)
        c.krakken_permute_scalar_rounds(b,r)
        sums = [reduce(xor,(a[i]^b[i] for i in range(y,32,4))) for y in range(4)]
        assert any(sums)
        print(r, 'row 0 column XOR of output difference', hex(sums[0]))
