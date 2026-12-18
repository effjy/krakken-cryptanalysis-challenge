exec(open('experiments/stability06.py').read().split('def byte')[0])
import itertools
m=(1<<64)-1
def v(a,b):
 u=(a+(b^(b>>17)))&m
 z=(b+(u^((u<<31)&m)))&m
 assert z==apply(a|(b<<128),'pressure_arx_scalar')>>128&m
 return z
def result(a,b,x,y,k):return (v(a,b)^v(a^x,b^y))%(1<<k)
for k in [2,3]:
 R=range(1<<(k-1))
 pairs=[(a,b|(t<<17)) for a,b,t in itertools.product(R,repeat=3)]
 ok=[(x,y) for x,y in pairs if len({result(a,b,x,y,k) for a,b in pairs})==1]
 print('k',k,'constant projections',ok)
for h in range(2,63):
 for p,q,r in itertools.product(range(2),repeat=3):
  if not (p or q or r) or (h>=17 and q) or (h>=47 and r):continue
  x=p<<h;y=(q<<h)|((q^r)<<(h+17))
  seen={}
  for a,b in itertools.product([0,1,(1<<h)-1,1<<h,2<<h],[0,1,(1<<h)-1,1<<h,2<<h,1|(1<<17),1|(1<<h),1|(1<<(h+17)) if h<47 else 1]):
   z=result(a,b,x,y,h+2)>>(h+1)
   seen.setdefault(z,(a,b))
   if len(seen)==2:break
  assert len(seen)==2,(h,p,q,r)
  print(h,x,y,*seen[0],*seen[1])
print('shift witness',v(1,0),v(1,0)%(1<<31))
