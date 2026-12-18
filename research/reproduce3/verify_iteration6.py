"""Verify degree bounds by exact Boolean coefficients of affine restrictions."""
import ctypes as ct
import hashlib
from pathlib import Path
import subprocess
import tempfile

Word = ct.c_uint64
State = Word * 32


def rank(values):
    pivots = {}
    for x in values:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def words(values):
    return (Word * (32*len(values)))(*[
        (v >> (64*i)) & ((1<<64)-1) for v in values for i in range(32)])


def direction(trial, j):
    seed = f'Krakken degree audit 6/{trial}/{j}'.encode()
    return int.from_bytes(hashlib.shake_256(seed).digest(159),'little')


with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp)/'verify.so'
    subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c',
                    'verify_iteration6.c','-o',str(lib)],check=True)
    audit = ct.CDLL(str(lib)).degree_coefficient
    audit.argtypes = [ct.POINTER(Word),ct.POINTER(Word),ct.c_uint,ct.c_int]
    audit.restype = ct.c_uint32
    base = words([0x86<<1272])
    for depth,d in [(1,13),(2,14)]:
        rows = []
        for t in range(48):
            dirs = [direction(t,j) for j in range(d)]
            assert rank(dirs)==d
            rows.append(audit(base,words(dirs),d,depth))
            if rank(rows)==32:
                break
        print('degree certificate',depth,d,len(rows),rank(rows))
        print(' '.join(f'{v:08x}' for v in rows))
    for r in range(1,9):
        v = audit(base,words([1<<j for j in range(14)]),14,r)
        print('H159',r,f'{v:08x}')
        if r in (1,2,8):
            assert v=={1:0,2:0x6e7aae4b,8:0xc5c81bc4}[r]
    # Decode the full cell truth table from the actual packed chi routine.
    c = ct.CDLL(str(lib))
    inverse = [None]*65536
    for a in range(256):
        for start in range(0,256,8):
            s = State()
            s[0] = a*0x0101010101010101
            for j in range(8):
                s[4] |= (start+j) << (8*((j+4)%8))
            c.chi_scalar(s)
            for j in range(8):
                A = (s[0] >> (8*j)) & 255
                B = (s[4] >> (8*((j+4)%8))) & 255
                assert inverse[A+256*B] is None
                inverse[A+256*B] = a+256*(start+j)
    for j in range(16):
        bit = 1<<j
        for x in range(65536):
            if x & bit:
                inverse[x] ^= inverse[x^bit]
    degree = max(x.bit_count() for x,v in enumerate(inverse) if v)
    print('inverse cell degree, leading coefficient rank',degree,
          rank(v for x,v in enumerate(inverse) if x.bit_count()==degree))
