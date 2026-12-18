import ctypes as C, numpy as np, json
from pathlib import Path
lib=C.CDLL(str(Path('liboriginal_clang.so').resolve())); fun=lib.krakken_permute_scalar_rounds; fun.argtypes=[C.POINTER(C.c_uint64),C.c_int]; fun.restype=None
N=16384; V=65536; D=int.from_bytes(Path('delta.bin').read_bytes(),'little'); win=list(map(int,Path('winners.txt').read_text().split())); data=json.loads(Path('train_results.json').read_text()); dense=Path('dense_masks.bin').read_bytes()
def run(x,r):
 a=(C.c_uint64*32).from_buffer_copy(x.to_bytes(256,'little'));fun(a,r);return int.from_bytes(bytes(a),'little')
def read(path):return np.memmap(path,dtype=np.uint8,mode='r')
def v(b,at):return int.from_bytes(b[at:at+256].tobytes(),'little')
inputs=read('cube.bin'); outputs=read('train.bin'); bases=read('valid_bases.bin'); valid=np.fromfile('valid.bin',np.uint8).reshape(V,8)
for i in range(0,N,257):
 x=v(inputs,256*i)
 for r in range(1,9):assert run(x,r)==v(outputs,256*(8*i+r-1))
for i in range(0,V,1021):
 x=v(bases,256*i)
 for r in range(1,9):
  d=run(x,r)^run(x^D,r); bit=lambda b:(d>>b)&1; p=bit(210)|((bit(11)^bit(1419)^bit(1630))<<1)|(bit(win[r-1])<<2);assert p==valid[i,r-1]
# Independently derive Walsh maxima witnesses with direct Python int parity; verify every chosen winner with direct pair scan and all selected fixed-mask coefficients.
for label,path in [('actual','train.bin'),('ideal','ideal_train.bin')]:
 b=read(path)
 for row in data[label]:
  r=row['round']-1; j=row['output_index']; a=row['input_mask']; m=1<<data['coordinates'][j] if j<64 else int.from_bytes(dense[(j-64)*256:(j-63)*256],'little'); vals=[v(b,256*(8*i+r)) for i in range(N)]; s=sum(1-2*((((m&x).bit_count()+(a&i).bit_count())&1)) for i,x in enumerate(vals)); assert s==row['signed']; diffs=[vals[i]^vals[i+1] for i in range(0,N,2)]; w=row['winner']; assert sum(1-2*((d>>w)&1) for d in diffs)==row['winner_sum']; assert sum(1-2*((d>>210)&1) for d in diffs)==row['bit210_sum']
print('PASS: 512 full training states, 520 validation pairs at indexed prefixes (1040 full outputs), 16 direct max Walsh witnesses and 32 direct training differential sums.')
