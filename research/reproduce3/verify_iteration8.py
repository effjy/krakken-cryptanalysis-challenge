"""Independent coefficient checks. Run from the directory holding krakken.c."""
import ctypes as ct
import itertools
from pathlib import Path
import subprocess
import sys
import tempfile

Word = ct.c_uint64
State = Word * 32
MASK = (1 << 64) - 1


def echelon_add(pivots, x):
    while x:
        bit = x & -x
        if bit not in pivots:
            pivots[bit] = x
            return True
        x ^= pivots[bit]
    return False


def rank(vectors):
    pivots = {}
    return sum(echelon_add(pivots, v) for v in vectors)


def direct_coefficient(table, mask):
    value = 0
    subset = mask
    while subset:
        value ^= table[subset]
        subset = (subset-1) & mask
    return value ^ table[0]


def local_coefficients(c):
    table = []
    for b in range(256):
        for start in range(0,256,8):
            s = State()
            s[4] = b*0x0101010101010101
            s[0] = sum((start+j) << (8*j) for j in range(8))
            c.chi_scalar(s)
            for j in range(8):
                A = (s[0] >> (8*j)) & 255
                B = (s[4] >> (8*((j+4)%8))) & 255
                table.append(A | B<<8)
    assert len(set(table)) == 65536
    subst = [w&255 for w in table[:256]]
    inv = [subst.index(x) for x in range(256)]
    for byte_table in (subst,inv):
        assert direct_coefficient(byte_table,255)==0
        assert rank(direct_coefficient(byte_table,255^(1<<j)) for j in range(8))==8
    for x,v in enumerate(table):
        A,B = v&255,v>>8
        b = inv[B]^A
        assert x == ((inv[A]^b) | b<<8)
    pivots = {}
    chosen = []
    for size in range(16,12,-1):
        for indices in itertools.combinations(range(16),size):
            mask = sum(1<<j for j in indices)
            v = direct_coefficient(table,mask)
            if size>13:
                assert v==0
            else:
                assert v%256==0
                if echelon_add(pivots,v):
                    chosen.append((mask,v>>8))
    assert len(chosen)==8
    return chosen


def butterfly_entry(src,dst,w):
    for k,n in enumerate((13,23,37,41,53)):
        if dst & (1<<k):
            rotated = ((w<<n)|(w>>(64-n))) & MASK
            w = rotated ^ (w if src & (1<<k) else 0)
    return w


def certify(c):
    chosen = local_coefficients(c)
    cells = []
    for src in reversed(range(32)):
        if not src & 4:
            continue
        for shift in range(0,64,8):
            block = []
            for monomial,v in chosen:
                s = State()
                s[src] = v<<shift
                c.butterfly_diffusion_scalar(s)
                expected = [butterfly_entry(src,dst,v<<shift) for dst in range(32)]
                assert list(s)==expected
                block.append(expected)
            cells.append(block)
    for i in range(32):
        if i%4>=2:
            continue
        pivots = {}
        columns = []
        for block in cells:
            for s in block:
                a,b = s[i],s[i+2]
                t = b^(b>>17)
                # Row order: a0, t0, a1+t1, ..., a62+t62.
                col = (a&1) | ((t&1)<<1) | (((a^t)<<1)&(MASK-3))
                if echelon_add(pivots,col):
                    columns.append(col)
                    break
            if len(columns)==64:
                break
        assert len(columns)==64
        rows = [sum(((v>>j)&1)<<k for k,v in enumerate(columns)) for j in range(64)]
        assert rank(rows)==64
    print('16 maximal determinants and all their row-prefix ranks certified')


def check_history(c):
    lines = Path('iteration6_evidence.txt').read_text().splitlines()
    for i,n in [(1,35),(3,33)]:
        row = [int(v,16) for v in lines[i].split()]
        assert len(row)==n and rank(row)==32
    assert sys.byteorder=='little'
    message = (ct.c_uint8*159)()
    out = (ct.c_uint8*32)()
    parity = 0
    for x in range(16384):
        message[0],message[1] = x&255,x>>8
        c.krakken_hash_scalar(out,ct.c_size_t(32),message,ct.c_size_t(159))
        parity ^= int.from_bytes(bytes(out),'little')
    line, = [line for line in Path('iteration5_evidence.txt').read_text().splitlines()
             if line.startswith('H159 8 ')]
    assert parity == int(line.split()[2],16) % (1<<256)
    print('H159 public digest XOR',f'{parity:064x}')


with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp)/'scalar.so'
    subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c','-o',str(lib)],check=True)
    c = ct.CDLL(str(lib))
    certify(c)
    check_history(c)
