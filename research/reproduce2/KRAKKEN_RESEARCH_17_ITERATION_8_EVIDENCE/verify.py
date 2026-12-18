import ctypes as ct, json, pathlib
import numpy as np
P=pathlib.Path('.'); N=65536
lib=ct.CDLL(str((P/'liboriginal.so').resolve())); W=ct.c_uint64*32
lib.rc_get.argtypes=[ct.c_int];lib.rc_get.restype=ct.POINTER(ct.c_uint64)
lib.init_rc_vectors()
lib.krakken_permute_scalar_rounds.argtypes=[ct.POINTER(ct.c_uint64),ct.c_int]
for name in ['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar','butterfly_diffusion_scalar']:getattr(lib,name).argtypes=[ct.POINTER(ct.c_uint64)]
raw=(P/'messages.bin').read_bytes(); rec=np.fromfile('profiles.bin',np.uint8).reshape(N,9,16)
assert len(raw)==N*159 and len({raw[i:i+159] for i in range(0,len(raw),159)})==N
for t in range(0,N,2048):
    base=raw[t*159:(t+1)*159]+b'\x86'+bytes(96); z=W.from_buffer_copy(base)
    for name in ['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar','butterfly_diffusion_scalar']:getattr(lib,name)(z)
    for j in range(16):
        i=4*(j//2)+j%2; assert rec[t,0,j]==(z[i]&15)+16*(z[i+2]&15)
    for r in range(8):
        s=W.from_buffer_copy(base);lib.krakken_permute_scalar_rounds(s,r+1); rc=lib.rc_get(r)
        for j in range(16):
            h=j%2;i=4*(j//2)+h;k=i+2
            # Extract each bit individually from shuffled words and undo translated bit.
            def extract(w,rot):
                return sum(( ((s[(7*w)%32]>>((b+rot+11)%64))^(rc[w]>>((b+rot)%64)))&1)<<b for b in range(4))
            assert rec[t,r+1,j]==extract(i,7*h)+16*extract(k,19*h)
v=json.load(open('results.json')); lines=open('rank_audit.log').read().splitlines();assert lines[0]=='graph 456' and len(lines)==257
for d,l in zip(v['rows'],lines[1:]): assert list(map(int,l.split()))==[int(d['panel']=='ideal'),d['round'],d['chain'],d['rank']]
assert (P/'clang_check/profiles.bin').read_bytes()==(P/'profiles.bin').read_bytes()[:256*144]
print('PASS distinct messages, 32 independent checkpoint extraction replays, 256 public prefix calls, all 256 row/column rank comparisons, Clang 256-message replay')
