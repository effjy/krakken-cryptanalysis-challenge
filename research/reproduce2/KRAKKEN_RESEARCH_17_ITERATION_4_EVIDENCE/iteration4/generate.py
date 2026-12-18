import os, pathlib as P
D=P.Path('delta.bin').read_bytes(); ds=[int.from_bytes(D,'little')]+[int.from_bytes(os.urandom(256),'little') for _ in range(13)]
piv={}
for x in ds:
 while x and x.bit_length() in piv:x^=piv[x.bit_length()]
 assert x; piv[x.bit_length()]=x
base=os.urandom(256); cube=[int.from_bytes(base,'little')]
for d in ds:cube += [x^d for x in cube]
P.Path('directions.bin').write_bytes(base+b''.join(x.to_bytes(256,'little') for x in ds)); P.Path('cube.bin').write_bytes(b''.join(x.to_bytes(256,'little') for x in cube)); P.Path('dense_masks.bin').write_bytes(os.urandom(32*256)); P.Path('ideal_train.bin').write_bytes(os.urandom(16384*8*256))
