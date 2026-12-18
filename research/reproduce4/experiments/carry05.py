exec(open('experiments/domain05.py').read().split('def cells')[0])
import itertools as it
def f(b):return b^(b>>17)
def out(a,b):return apply(a|(b<<128),'pressure_arx_scalar')>>128&((1<<64)-1)
def vectors(k):
 r=range(1<<(k-1))
 for a,b,c0 in it.product(r,repeat=3):
  yield a,b|((b^c0)<<17)
for k in [2,3]:
 V=list(vectors(k))
 ok=[]
 for da,db in V:
  vals={(out(a,b)^out(a^da,b^db))%(1<<k) for a,b in V}
  if len(vals)==1:ok.append((da,db%(1<<(k-1)),f(db)%(1<<(k-1))))
 print('prefix',k,ok)
for h in range(1,30):
 for da,db,df in list(it.product(range(2),repeat=3))[1:]:
  vals=set()
  for u,v,w,t in it.product(range(2),repeat=4):
   b=1|(v<<h)|((v^w)<<(h+17))
   if h==1:b|=1<<17
   q=(b%(1<<h))+(f(b)%(1<<h))
   assert 0<q<1<<h
   a=(u<<h)+(t*((1<<h)-q))
   # Evaluate the carry from independent toggles, not necessarily a feasible difference triple
   n=u+v+w+t
   m=(u^da)+(v^db)+(w^df)+t
   vals.add((n//2^m//2)&1)
   assert (out(a,b)>>(h+1)&1)==(((a+b+f(b))>>(h+1))&1)
  assert len(vals)==2
print('all 29 levels x 7 nonempty flip sets give both carry differences')
