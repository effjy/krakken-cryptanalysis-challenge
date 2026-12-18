# Independent low-pivot rank and direct bit counts on saved observations (all depths optional).
import json,sys
N=4160; W=256
R=json.load(open('results.json'))
for name in ['actual','ideal']:
 with open(name+'.bin','rb') as f:
  for r in R:
   a=f.read(N*2*W); assert len(a)==N*2*W
   d=[int.from_bytes(a[i:i+W],'little') for i in range(0,len(a),2*W)]; e=[int.from_bytes(a[i+W:i+2*W],'little') for i in range(0,len(a),2*W)]
   for k,z in [('D',d),('E',e)]:
    assert sum(x&1 for x in z)==r[name][k+'_bit0_ones'];assert z.count(0)==r[name][k+'_zero']
   if r['depth']!=8 and '--all' not in sys.argv: continue
   basis={}
   for x,y in zip(d,e):
    v=x|(y<<2048)|(1<<4096)
    while v:
     k=v&-v
     if k not in basis: basis[k]=v;break
     v^=basis[k]
   assert len(basis)==r[name]['joint_aug_rank'];print(name,r['depth'],len(basis))
  assert not f.read(1)
