"""Production sponge recurrence checks and exhaustive finite-model checks."""
import ctypes as ct
from fractions import Fraction
import hashlib
from itertools import permutations, product
from pathlib import Path
import subprocess
import tempfile

R = 160
State = ct.c_uint64 * 32
Byte = ct.c_uint8


def finite_models():
    # Two rate bits, one capacity bit. Enumerate every underlying permutation.
    rate, states = 4, 8
    for p in permutations(range(states)):
        counts = [[0,0] for _ in range(2)]
        for x,y in enumerate(p):
            counts[x//rate][y//rate] += 1
        assert all(sum(row)==rate for row in counts)
        assert all(sum(row[j] for row in counts)==rate for j in range(2))
        actual = [0]*states
        for a,b in product(range(rate),repeat=2):
            actual[p[p[a]^b]] += 1
        assert all(actual[y]==counts[0][x//rate] for x,y in enumerate(p))

    # Fix the padded input x. Aggregate the first two squeeze blocks over
    # all uniform permutations without ever drawing an independent second map.
    hist = [[0]*rate for _ in range(rate)]
    x = 2
    for p in permutations(range(states)):
        y = p[x]
        hist[y%rate][p[y]%rate] += 1
    for i,j in product(range(rate),repeat=2):
        hits = 2-int(i==x%rate)
        available = 2-int(i==j)
        prob = Fraction(hits*available,states*(states-1))
        if i==j==x%rate:
            prob += Fraction(1,states)
        assert prob == Fraction(hist[i][j],40320)
    print('finite-model occupancy and two-block squeeze laws verified')


def run_reference(c):
    c.krakken_hash_scalar.argtypes = [ct.POINTER(Byte),ct.c_size_t,ct.POINTER(Byte),ct.c_size_t]
    c.krakken_permute_scalar.argtypes = [ct.POINTER(ct.c_uint64)]
    public_calls = model_calls = comparisons = 0

    def step(state,block=None):
        nonlocal model_calls
        raw = bytearray(state)
        if block is not None:
            assert len(block)==R
            raw[:R] = bytes(a^b for a,b in zip(raw,block))
        s = State.from_buffer_copy(raw)
        c.krakken_permute_scalar(s)
        model_calls += 1
        return bytes(s)

    def compare(msg,lengths):
        nonlocal public_calls,comparisons
        full,rem = divmod(len(msg),R)
        s = bytes(256)
        for k in range(full):
            s = step(s,msg[k*R:(k+1)*R])
        tail = bytearray(R)
        tail[:rem] = msg[full*R:]
        tail[rem] ^= 6
        tail[-1] ^= 128
        s = step(s,tail)
        final = s
        stream = bytearray(s[:R])
        while len(stream)<max(lengths):
            s = step(s)
            stream.extend(s[:R])
        data = (Byte*len(msg)).from_buffer_copy(msg)
        for d in lengths:
            out = (Byte*(d+2))()
            out[0] = out[-1] = 0xa7
            ptr = ct.cast(ct.byref(out,1),ct.POINTER(Byte))
            c.krakken_hash_scalar(ptr,d,data,len(msg))
            assert out[0]==out[-1]==0xa7
            assert bytes(out)[1:-1] == stream[:d]
            comparisons += 1
            public_calls += full+(d+R-1)//R if d else 0
        return final

    for full,rem in product((0,1,2,7,64),range(R)):
        m = hashlib.shake_256(f'11/{full}/{rem}'.encode()).digest(full*R+rem)
        compare(m,(32,161,1281))
    for full,rem in ((255,159),(256,0),(257,1)):
        # Repeated data and zero blocks exercise the same transition many times.
        m = (bytes(R)+bytes([0xff])*R)*((full+1)//2)
        compare(m[:full*R]+bytes(rem),(0,1,40959,40960,40961))
    prefix = bytes(range(R))*3
    suffix = bytes([0x86])*(5*R+159)
    states = [compare(prefix+bytes([j])*R+suffix,(160,321)) for j in range(16)]
    for _ in range(17):
        assert len(set(states))==16
        states = [step(s) for s in states]
    assert len(set(states))==16
    # Same block-aligned prefix, every possible residual length.
    final_states = [compare(prefix + bytes([0x06])*n,(32,)) for n in range(R)]
    assert len(set(final_states))==R
    assert (comparisons,public_calls,model_calls)==(2607,51494,21683)
    print('public comparisons, derived public P calls, counted model P calls',
          comparisons,public_calls,model_calls)


def main():
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    expected = {'krakken.c':'4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6',
                'krakken.h':'83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c'}
    assert all(hashlib.sha256(Path(k).read_bytes()).hexdigest()==v for k,v in expected.items())
    finite_models()
    with tempfile.TemporaryDirectory() as tmp:
        so = Path(tmp)/'scalar.so'
        subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c','-o',str(so)],check=True)
        run_reference(ct.CDLL(str(so)))


if __name__=='__main__':
    main()
