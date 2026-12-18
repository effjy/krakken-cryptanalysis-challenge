from pathlib import Path
import os
N=65536
b=os.urandom(N*159)
assert len({b[i:i+159] for i in range(0,len(b),159)})==N
Path('messages.bin').write_bytes(b)
Path('ideal_y.bin').write_bytes(os.urandom(N*8*16))
