"""Run with python3 verify.py from the source directory."""
import ctypes as ct
import itertools
import random
import re
import subprocess
import tempfile
from pathlib import Path

source = Path('krakken.c').read_text()
header = Path('krakken.h').read_text()


def table(source, name):
    body = re.search(r'\b' + name + r'\[\d+\]\s*=\s*\{([^}]+)', source)[1]
    return [int(x.strip(), 0) for x in body.split(',')]


def multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a = (a << 1) ^ (0x11d if a & 128 else 0)
        b >>= 1
    return result


product = [[multiply(a, b) for b in range(256)] for a in range(256)]
inv = [0] + [row.index(1) for row in product[1:]]


def rank(rows):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [product[inv[x]][y] for y in row]
                break
            row = [a ^ product[x][b] for a, b in zip(row, pivots[i])]
    return len(pivots)


# A support of size k can produce output weight <= t iff some
# restriction to 8-t output equations has column rank below k.
coeff = table(source, 'mds_coeffs')
matrix = [[coeff[(j-i) % 8] for j in range(8)] for i in range(8)]
print('circulant rank', rank(matrix))
def branch():
    for total in range(1, 10):
        for k in range(1, min(total, 8) + 1):
            for cols in itertools.combinations(range(8), k):
                for zeros in itertools.combinations(range(8), 8-total+k):
                    if rank([[matrix[i][j] for j in cols] for i in zeros]) < k:
                        return total, cols, zeros


print('branch number, allowed inputs, zero outputs', branch())
assert len(set(table(header, 'ABYSSAL_SBOX'))) == 256
Word = ct.c_uint64
State = Word * 32
rng = random.Random(2048)
with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp) / 'ref.so'
    subprocess.run(['cc', '-shared', '-fPIC', '-O2', '-pthread', 'krakken.c',
                    '-o', str(lib)], check=True)
    c = ct.CDLL(str(lib))
    for trial in range(32):
        x = [rng.getrandbits(64) for _ in range(32)]
        s = State(*x)
        c.theta_scalar(s)
        c.theta_scalar(s)
        assert list(s) == x
        for r in range(9):
            a, b = State(*x), State(*x)
            for ir in range(r):
                for name in ('theta_scalar','tentacle_mds_scalar','rho_scalar',
                             'pi_scalar','chi_scalar','butterfly_diffusion_scalar',
                             'pressure_arx_scalar'):
                    getattr(c, name)(a)
                c.init_rc_vectors()
                c.beta_iota_scalar(a, ir)
                c.ink_cloud_shuffle(a)
            c.krakken_permute_scalar_rounds(b, r)
            assert list(a) == list(b)
    for j in range(8):
        for bit in range(8):
            s = State()
            s[4*j] = 1 << bit
            c.tentacle_mds_scalar(s)
            assert list(s) == [product[matrix[i//4][j]][1 << bit]
                               if i % 4 == 0 else 0 for i in range(32)]
print('reference checks passed')

def linear(row):
    from functools import reduce
    from operator import xor
    return [reduce(xor, (product[a][b] for a, b in zip(m, row))) for m in matrix]


for j in range(8):
    x = [int(i == j) for i in range(8)]
    for _ in range(8):
        x = linear(x)
    assert x == [int(i == j) * 0x1c for i in range(8)]
