import ctypes as C, pathlib as P, numpy as np
W=C.c_uint64*32
lib=C.CDLL('./libprefix.so');lib.krakken_permute_scalar_rounds.argtypes=[C.POINTER(C.c_uint64),C.c_int]
b=P.Path('bases.bin').read_bytes();d=int.from_bytes(P.Path('delta.bin').read_bytes(),'little');a=np.fromfile('defects.bin',dtype='u1').reshape(2,4096,8,256)
for p in range(2):
 for i in range(32):
  j=p*4096+i;x=int.from_bytes(b[j*159:(j+1)*159],'little')|(0x86<<1272)
  for r in range(1,9):
   u=W.from_buffer_copy(x.to_bytes(256,'little'));v=W.from_buffer_copy((x^d).to_bytes(256,'little'));lib.krakken_permute_scalar_rounds(u,r);lib.krakken_permute_scalar_rounds(v,r)
   assert bytes(q^s for q,s in zip(bytes(u),bytes(v)))==a[p,i,r-1].tobytes()
print('PASS: 512 defects reproduced through original public reduced-round API (1024 direct calls).')
for f,typ,size in [('defects.bin','u1',256),('activity.bin','<u2',1)]:
 a=np.fromfile(f,dtype=typ).reshape(2,4096,8,size);b=np.fromfile('clang_check/'+f,dtype=typ).reshape(2,32,8,size);assert np.array_equal(a[:,:32],b)
print('PASS: 512 full-state defects and 512 active-call counts match GCC/Clang.')
