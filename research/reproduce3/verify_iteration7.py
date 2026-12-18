"""Degree certificates from the unchanged scalar layers. Run in the source directory."""
import ctypes as ct
from pathlib import Path
import subprocess
import tempfile

Word = ct.c_uint64
State = Word * 32


def insert(pivots, x):
    while x and x.bit_length() in pivots:
        x ^= pivots[x.bit_length()]
    if x:
        pivots[x.bit_length()] = x
    return bool(x)


def cell_basis(c):
    table = []
    for x in range(65536):
        s = State()
        s[0], s[4] = x & 255, (x >> 8) << 32
        c.chi_scalar(s)
        table.append((s[0]&255) | (((s[4]>>32)&255)<<8))
    inverse = [None]*65536
    for x,v in enumerate(table):
        assert inverse[v] is None
        inverse[v] = x
    for direction,values in [('inverse',inverse),('forward',table)]:
        for j in range(16):
            for i in range(65536):
                if i & (1<<j):
                    values[i] ^= values[i^(1<<j)]
        degree = max(i.bit_count() for i,v in enumerate(values) if v)
        pivots = {}
        basis = [v for i,v in enumerate(values)
                 if i.bit_count()==degree and insert(pivots,v)]
        print(direction,degree,len(basis))
        if direction=='inverse':
            assert (degree,len(basis))==(7,16)
    assert degree==13 and len(basis)==8 and all(v%256==0 for v in basis)
    return basis


def propagated_cells(c,basis):
    cells = []
    for lane in range(32):
        if lane & 4:
            continue
        for j in range(8):
            cols = []
            for v in basis:
                s = State()
                s[lane+4] = (v>>8) << (8*((j+4)%8))
                c.butterfly_diffusion_scalar(s)
                cols.append(tuple(s))
            cells.append(cols)
    return cells


def carry_column(s,i,j):
    a,b = s[i],s[i+2]
    t = b^(b>>17)
    # Factors at bit zero, followed by propagates at bits 1 through j-1.
    return (a&1) | ((t&1)<<1) | (((a^t)&((1<<j)-2))<<1)


with tempfile.TemporaryDirectory() as tmp:
    lib = Path(tmp)/'audit.so'
    subprocess.run(['cc','-O2','-shared','-fPIC','-pthread','krakken.c','-o',str(lib)],check=True)
    c = ct.CDLL(str(lib))
    cells = propagated_cells(c,cell_basis(c))
    for i in range(32):
        if i%4 >= 2:
            continue
        results = []
        for j in range(1,64):
            pivots = {}
            for cell in cells:
                if any(insert(pivots,carry_column(s,i,j)) for s in cell):
                    if len(pivots)==j+1:
                        break
            results.append(len(pivots)==j+1)
        assert all(results)
        print('source lane',i,'certified degrees 26 through 832 in steps of 13')

    import random
    rng = random.Random(7007)
    mask = (1<<64)-1

    def rotate(w,n):
        return ((w<<n)|(w>>(64-n)))&mask

    c.init_rc_vectors()
    for trial in range(32):
        initial = [rng.getrandbits(64) for _ in range(32)]
        for r in range(8):
            s = State(*initial)
            c.krakken_permute_scalar_rounds(s,r)
            for name in ('theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar',
                         'chi_scalar','butterfly_diffusion_scalar'):
                getattr(c,name)(s)
            before = list(s)
            c.pressure_arx_scalar(s)
            for i in range(32):
                if i%4<2:
                    a,b = before[i],before[i+2]
                    A = rotate(s[i],64-7*(i%4))
                    B = rotate(s[i+2],64-19*(i%4))
                    assert A==(a+(b^(b>>17)))&mask
                    assert B==(b+(A^((A<<31)&mask)))&mask
                    recovered = (B-(A^((A<<31)&mask)))&mask
                    assert recovered==b and (A-(recovered^(recovered>>17)))&mask==a
            c.beta_iota_scalar(s,r)
            c.ink_cloud_shuffle(s)
            direct = State(*initial)
            c.krakken_permute_scalar_rounds(direct,r+1)
            assert list(direct)==list(s)
    print('all eight indexed schedules and pair inversions checked on 32 states')
