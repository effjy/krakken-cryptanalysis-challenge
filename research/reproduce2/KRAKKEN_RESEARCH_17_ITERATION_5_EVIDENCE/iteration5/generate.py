import os,struct
open('bases.bin','wb').write(os.urandom(2304*256))
with open('rot_bases.bin','wb') as f:
 for _ in range(1024):
  for c in range(8):f.write(struct.pack('<QQQQ',int.from_bytes(os.urandom(3),'little'),int.from_bytes(os.urandom(3),'little'),0,0))
