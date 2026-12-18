"""Run python3 verify_iteration3.py in the source directory."""
import ctypes
import subprocess
import tempfile
from pathlib import Path
from functools import reduce
from operator import xor

from verify import State, header, linear, source, table

S = table(header, 'ABYSSAL_SBOX')
rho = table(source, 'rho')
mask = (1 << 64) - 1


def rotate(w, n):
    return ((w << n) | (w >> (64-n))) & mask


def prefix(words):
    parity = [reduce(xor, words[i:i+4]) for i in range(0,32,4)]
    mixed = [w ^ rotate(parity[(i//4-1)%8],63) ^ parity[(i//4+1)%8]
             for i,w in enumerate(words)]
    out = [0]*32
    for y in range(4):
        row = [0]*8
        for j in range(8):
            values = linear([(w >> (8*j)) & 255 for w in mixed[y::4]])
            for c,v in enumerate(values):
                row[c] |= v << (8*j)
        for c,w in enumerate(row):
            out[4*((c+3*y)%8)+y] = rotate(w,rho[4*c+y])
    return out


def binary_rank(columns):
    pivots = {}
    for x in columns:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def pack(words):
    return sum(w << (64*i) for i,w in enumerate(words))


def walsh(values):
    scores = list(values)
    step = 1
    while step < len(scores):
        for start in range(0,len(scores),2*step):
            for i in range(start,start+step):
                a,b = scores[i],scores[i+step]
                scores[i],scores[i+step] = a+b,a-b
        step *= 2
    return scores


def byte_tables():
    inverse = [S.index(i) for i in range(256)]
    ddt, bic, lat, autocorrelation = [], [], [], []
    for a in range(256):
        row = [0]*256
        for x in range(256):
            row[S[x]^S[x^a]] += 1
        ddt.append(row)
        autocorrelation.append(walsh(row))
        lat.append(walsh([(-1)**((a&v).bit_count()%2) for v in S]))
        bic.append([sum((inverse[S[x]^b]^inverse[S[x^a]^b]) == a
                        for x in range(256)) for b in range(256)])
    for name, matrix in [('DDT',ddt),('BCT',bic),('Walsh',lat),('DL',autocorrelation)]:
        print(name, max(abs(v) for row in matrix[1:] for v in row[1:]))
    assert all(sum(row)==256 for row in ddt)
    assert all(sum(v*v for v in row)==65536 for row in lat)


def flag_difference(v,k):
    for _ in range(k):
        v ^= (v >> 256) | ((v & ((1<<256)-1)) << 1792)
    return v


with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/'scalar.so'
    subprocess.run(['cc','-shared','-fPIC','-O2','-pthread','krakken.c',
                    '-o',str(path)],check=True)
    c = ctypes.CDLL(str(path))
    columns = []
    for j in range(2048):
        s = State()
        s[j//64] = 1 << (j%64)
        col = prefix(list(s))
        for name in ('theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar'):
            getattr(c,name)(s)
        assert col == list(s)
        columns.append(pack(col))
    assert binary_rank(columns)==2048
    for k in range(1,9):
        dims = [m-binary_rank(flag_difference(v,k) for v in columns[:m])
                for m in (1272,1280,2048)]
        print('prefix image intersection U',k,dims)
    for k in range(1,9):
        basis = [flag_difference(1 << j,8-k) for j in range(256*k)]
        images = []
        for v in basis:
            image = 0
            while v:
                bit = v & -v
                image ^= columns[bit.bit_length()-1]
                v ^= bit
            images.append(image)
        assert binary_rank(images) == 256*k
        print('flag transport',k,[len(images)-binary_rank(
            flag_difference(v,h) for v in images) for h in range(1,9)])
    # Pack all possible paired bytes into one chosen C cell, eight at a time.
    for a in range(256):
        for start in range(0,256,8):
            s = State()
            s[0] = a*0x0101010101010101
            b = sum((start+j) << (8*j) for j in range(8))
            s[4] = rotate(b,32)
            c.chi_scalar(s)
            A = [S[a^(start+j)] for j in range(8)]
            B = [S[(start+j)^v] for j,v in enumerate(A)]
            assert s[0] == sum(v << (8*j) for j,v in enumerate(A))
            assert rotate(s[4],32) == sum(v << (8*j) for j,v in enumerate(B))
byte_tables()

coefficients = []
for x in range(65536):
    a,b = x & 255,x >> 8
    A = S[a^b]
    coefficients.append(A | (S[b^A] << 8))
for j in range(16):
    bit = 1 << j
    for x in range(65536):
        if x & bit:
            coefficients[x] ^= coefficients[x^bit]
print('coordinate degrees', [max(x.bit_count() for x,v in enumerate(coefficients)
                                  if v & (1 << j)) for j in range(16)])
