exec(open('experiments/base08.py').read())
for s in (2,3,4):
 w0=L(6<<(256*s))
 best=200
 for i,j in it.combinations(range(s),2):
  # byte table
  def spread(x,k):return sum(x<<(256*k+64*y) for y in range(4))
  left=[L(spread(x,i)) for x in range(256)]
  D=[L(spread(x,j)) for x in range(256)]
  for x,z in enumerate(left):
   for y,v in enumerate(D):
    r=len(keys(w0^z^v))
    if r<best:
     best=r;arg=(6<<(256*s))|spread(x,i)|spread(y,j)
 for t in range(8):
  d=arg<<(8*t)
  assert d>>(256*s+8*t)==6 and score(d)==best
 print(s,best,hex(arg),flush=True)
