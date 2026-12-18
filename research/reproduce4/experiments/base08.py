exec(open('experiments/check04.py').read().split('for j in range(2048):')[0].replace('check04.so','check08.so'))
import itertools as it,collections
def row(y,v):
 return sum(b<<(256*i+64*y) for i,b in enumerate(raw(v,8)))
def post(t):return apply(t,'tentacle_mds_scalar','rho_scalar','pi_scalar')
def keys(x):
 a=raw(x)
 return [k for k in range(256) if k&32==0 and (a[k] or a[k^36])]
def theta(x):return apply(x,'theta_scalar')
def score(d):
 w=L(d)
 assert w==apply(d,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
 return len(keys(w))
