import os
from pathlib import Path
N=2304
b=os.urandom(N*320)
assert len(set(b[i:i+160] for i in range(0,len(b),160)))==2*N
Path('bases.bin').write_bytes(b)
