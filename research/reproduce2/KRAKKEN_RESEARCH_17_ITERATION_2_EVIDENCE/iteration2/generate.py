import os
from pathlib import Path
p=Path('.')
bs=[]
for i in range(32):
 b=bytearray(os.urandom(159)+b'\x86'+bytes(96)); b[0]=0;b[1]&=240;bs.append(bytes(b))
assert len(set(bs))==32
p.joinpath('cube_bases.bin').write_bytes(b''.join(bs))
r=os.urandom(16384*256);xs=[r[i:i+256] for i in range(0,len(r),256)]
rot=lambda x:b''.join(x[i+4:i+8]+x[i:i+4] for i in range(0,256,8))
assert len(set(xs+[rot(x) for x in xs]))==32768
p.joinpath('rx_bases.bin').write_bytes(r)
p.joinpath('cube_ref.bin').write_bytes(os.urandom(32*8*256))
p.joinpath('rx_ref.bin').write_bytes(os.urandom(16384*8*256))
