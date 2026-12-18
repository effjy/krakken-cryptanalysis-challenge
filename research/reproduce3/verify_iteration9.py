"""Check the scalar sponge framing and exact single-block ideal reference law."""
import ctypes as ct
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import subprocess
import tempfile

RATE = 160
State = ct.c_uint64 * 32
Byte = ct.c_uint8


def pad(message):
    result = bytearray(message)
    result.extend(bytes(RATE - len(message) % RATE))
    result[len(message)] = 6
    result[-1] |= 128
    return bytes(result)


def decode(padded):
    assert padded and len(padded) % RATE == 0 and padded[-1] & 128
    final = bytearray(padded[-RATE:])
    final[-1] ^= 128
    marker = len(final.rstrip(b'\0')) - 1
    assert marker >= 0 and final[marker] == 6
    return padded[:-RATE] + final[:marker]


def ideal_check():
    # Ordered samples of distinct images induce a uniform unordered subset.
    for bits in (1,2,3,4):
        buckets = 1 << bits
        size = 16 // buckets
        for q in (2,3,4,5):
            count = sum(len({v% buckets for v in subset}) == q
                        for subset in combinations(range(16),q))
            exact = Fraction(comb(buckets,q)*size**q,comb(16,q))
            assert Fraction(count,comb(16,q)) == exact
            if q == 2:
                assert 1-exact == Fraction(size-1,15)


def model(c, message, length):
    if not length:
        return b'',0
    state = bytearray(256)
    padded = pad(message)
    count = 0
    for offset in range(0,len(padded),RATE):
        for i,v in enumerate(padded[offset:offset+RATE]):
            state[i] ^= v
        c.krakken_permute_scalar(State.from_buffer(state))
        count += 1
    out = bytearray(state[:RATE])
    while len(out) < length:
        c.krakken_permute_scalar(State.from_buffer(state))
        count += 1
        out.extend(state[:RATE])
    return bytes(out[:length]),count


def main():
    if not __debug__:
        raise RuntimeError("run without -O")
    ideal_check()
    lengths = (0,1,32,159,160,161,320,321)
    cases = calls = 0
    with tempfile.TemporaryDirectory() as tmp:
        so = Path(tmp)/'scalar.so'
        subprocess.run(['cc','-O2','-pthread','-shared','-fPIC','krakken.c','-o',str(so)],check=True)
        c = ct.CDLL(str(so))
        c.krakken_hash_scalar.argtypes = [ct.POINTER(Byte),ct.c_size_t,ct.POINTER(Byte),ct.c_size_t]
        c.krakken_permute_scalar.argtypes = [ct.POINTER(ct.c_uint64)]
        for n in range(3*RATE):
            # Includes delimiter-like bytes, embedded zeroes and arbitrary values.
            m = bytes((0,6,128,134,(j+31*n)&255)[j%5] for j in range(n))
            assert decode(pad(m)) == m
            buf = (Byte*n).from_buffer_copy(m)
            longest, n_calls = model(c,m,max(lengths))
            calls += n_calls
            for length in lengths:
                out = (Byte*(length+1))()
                out[length] = 0xa7
                c.krakken_hash_scalar(out,length,buf,n)
                assert out[length] == 0xa7 and bytes(out[:length]) == longest[:length]
                cases += 1
                calls += (n//RATE+(length+RATE-1)//RATE) if length else 0
    assert (cases,calls)==(3840,10560)
    print('public comparisons', cases, 'total derived public and model permutation calls', calls)


if __name__ == '__main__':
    main()
