# Use the same independently verified prefix functions, without running the larger sweep.
exec(open('experiments/rate.py').read().split('for i in range(2048):')[0])
for y in range(4):
 cols=[prefix(delta(1<<b,y,j)) for j in (0,1) for b in range(24)]
 keys=sorted(cells(reduce(int.__or__,cols)))
 hist=collections.Counter()
 for sub in it.combinations(keys,4):
  mask=sum(255<<(8*j) for k in sub for j in (k,k^36))
  basis=kernel([v&~mask for v in cols])
  hist[len(basis)]+=1
  union=reduce(int.__or__,basis,0)
  assert not (union>>24 and union&0xffffff),(y,sub,basis)
 print(y,len(keys),hist)
