import os
from pathlib import Path
N=2304
b=Path('bases.bin').read_bytes()
pad=bytes([6])+bytes(158)+bytes([128])+bytes(96)
def xor(a,b):return bytes(x^y for x,y in zip(a,b))
with open('ideal.bin','wb') as f:
 for r in range(8):
  mp={};used=set()
  def p(x):
   if x not in mp:
    y=os.urandom(256)
    while y in used:y=os.urandom(256)
    mp[x]=y;used.add(y)
   return mp[x]
  for i in range(2*N):
   s=p(b[i*160:(i+1)*160]+bytes(96));t=p(bytes(160)+s[160:]);u=p(xor(t,pad));f.write(s+t+u)
  print(r+1,len(mp),flush=True)
