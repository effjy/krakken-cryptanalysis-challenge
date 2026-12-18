exec(open('experiments/check04.py').read().split('for j in range(2048):')[0].replace('check04.so','check06.so'))
def byte(x):
 return x^((x<<1|x>>7)&255)^((x<<4|x>>4)&255)
tab=bytes(map(byte,range(256)))
def H(x):return N(raw(x).translate(tab))
def M(x):return apply(x,'tentacle_mds_scalar')
def defect(x):return M(H(x))^H(M(x))
def kernel(X,f):
 piv={};Z=[]
 for x in X:
  w=f(x)
  while w:
   t=w&-w
   if t not in piv:piv[t]=(x,w);break
   y,v=piv[t];x^=y;w^=v
  else:Z.append(x)
 return Z
A0=[1<<(256*i+j) for i in range(8) for j in range(8)]
K=kernel(A0,defect)
assert len(K)==22
def compact(x):return hex(N(raw(x)[::32]))
print('kernel',*(compact(x) for x in K))
def chain(X,f):
 n=len(X);dims=[n];Z=X
 while Z:
  W=Z
  def step(x):
   y=f(x)
   for _ in range(len(dims)-1):y=f(y)
   return defect(y)
  Z=kernel(Z,step)
  dims.append(len(Z))
  if len(Z)==len(W):break
 return dims
for name,f in [('H',H),('M',M),('HM',lambda x:H(M(x))),('shift',lambda x:(x>>256)|((x&255)<<1792))]:
 print(name,chain(K,f))
 for x in K:
  if defect(f(x)):
   print('failure',compact(x),compact(f(x)),compact(defect(f(x))));break
print('simultaneous one step',len(kernel(kernel(K,lambda x:defect(H(x))),lambda x:defect(M(x)))))
G=[x<<(64*y+8*j) for x in K for y in range(4) for j in range(8)]
assert all(defect(x)==0 for x in G)
for name,f in [('theta',lambda x:apply(x,'theta_scalar')),('rho',lambda x:apply(x,'rho_scalar')),('pi',lambda x:apply(x,'pi_scalar')),('L',L),('B',F)]:
 print(name,len(kernel(G,lambda x:defect(f(x)))))
print('L chain',chain(G,L))
print('chi zero defect weight',defect(C(0)).bit_count())
for x in G:
 if defect(C(x)^C(0)):
  print('chi diff counterexample',hex(x),defect(C(x)^C(0)).bit_count());break
