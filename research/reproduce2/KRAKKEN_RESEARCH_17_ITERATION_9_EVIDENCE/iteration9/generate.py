import os
from pathlib import Path
N=2304
for name,n in [('bases.bin',8*N*256),('ideal_pairs.bin',8*N*8*512)]:
    if Path(name).exists(): raise RuntimeError(name+' exists')
    Path(name).write_bytes(os.urandom(n))
