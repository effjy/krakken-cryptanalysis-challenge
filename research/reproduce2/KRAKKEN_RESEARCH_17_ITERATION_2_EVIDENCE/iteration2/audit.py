import ctypes as C, pathlib, struct, json
p=pathlib.Path('.')
l=C.CDLL(str(p.resolve()/'liboriginal.so')); F=l.krakken_permute_scalar_rounds; F.argtypes=[C.POINTER(C.c_uint64),C.c_int]; F.restype=None
W=C.c_uint64*32
def perm(b,r):
 a=W.from_buffer_copy(b);F(a,r);return bytes(a)
def rotate(b):return b''.join(b[i+4:i+8]+b[i:i+4] for i in range(0,256,8))
# Independent direct prefix API, not the layer-step runner.
bs=p.joinpath('cube_bases.bin').read_bytes(); sums=p.joinpath('cube_sums.bin').read_bytes()
for r in range(1,9):
 b=bytearray(bs[:256]); z=0
 for j in range(4096):
  b[0]=j&255;b[1]=(b[1]&240)|(j>>8);z^=int.from_bytes(perm(b,r),'little')
 assert z.to_bytes(256,'little')==sums[(r-1)*256:r*256]
# Independent gamma calculation from original constants and Ink formula.
l.rc_get.argtypes=[C.c_int];l.rc_get.restype=C.POINTER(C.c_uint64);l.init_rc_vectors()
raw=p.joinpath('rx_bases.bin').read_bytes();out=p.joinpath('rx_defects.bin').read_bytes(); mask=(1<<64)-1
for r in range(1,9):
 c=l.rc_get(r-1);g=[0]*32
 for w in range(32):
  v=c[w];v^=((v<<32)|(v>>32))&mask;g[(w*7)&31]=((v<<11)|(v>>53))&mask
 gamma=int.from_bytes(struct.pack('<32Q',*g),'little')
 for i in range(32):
  x=raw[i*256:(i+1)*256];z=int.from_bytes(perm(rotate(x),r),'little')^int.from_bytes(rotate(perm(x,r)),'little')^gamma
  assert z.to_bytes(256,'little')==out[(i*8+r-1)*256:(i*8+r)*256]
# Independently recount all primary bits using integer shifts.
res=json.loads(p.joinpath('results.json').read_text()); checks=0
for key,file,n,cols in [('cube','cube_sums.bin',32,[11,907,1374]),('rx','rx_defects.bin',16384,[25]),('cube_ref','cube_ref.bin',32,[11,907,1374]),('rx_ref','rx_ref.bin',16384,[25])]:
 b=p.joinpath(file).read_bytes()
 for r in range(8):
  counts=[sum((b[(i*8+r)*256+j//8]>>(j%8))&1 for i in range(n)) for j in cols];assert counts==res[key][r]['ones'];checks+=len(cols)
print('PASS: 8 complete cube prefix API replays; 256 RX defect prefix API replays; '+str(checks)+' primary count checks')
