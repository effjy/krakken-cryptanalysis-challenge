# Same alternate packing, index pivot rows by bit number and eliminate eight columns at once.
def blockadd(p,v):
 while v:
  j=((v&-v).bit_length()-1)//8
  block=p.setdefault(j,{0:0})
  b=(v>>(8*j))&255
  if b in block:
   v^=block[b]
  else:
   block.update({k^b:t^v for k,t in block.items()})
   return
def size(p):return sum(len(b).bit_length()-1 for b in p.values())
src=open('experiments/dual12.py').read().replace('  add(p,','  blockadd(p,').replace('len(p)','size(p)')
exec(src)
