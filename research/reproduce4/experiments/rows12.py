src=open('experiments/shift11.py').read().split('\nfor y in range(4):')[0]
exec(src.replace('activity11.so','check12.so'))
for y in [0,2,3,1]:
 cap=3 if y==1 else 5
 vals=rows(y,5,cap)
 print('row',y,'cap',cap,'images',len(vals),'hist',collections.Counter(counts(v)[2] for v in vals))
 a=set(map(mask,vals))
 for j in range(1,5):
  b={mask(shift(v,j)) for v in vals}
  print('pair',j,len(a),sum((k|h).bit_count()<=cap for k in a for h in b))
