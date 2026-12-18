exec(open('experiments/slice10.py').read().split('\nfor y in range(4):')[0].replace('post(row(y,1<<i))','post(row(y,1<<((i-8)%64)))'))
for y in (0,3):
 vals=rows(y,4,6)
 b=collections.defaultdict(list)
 for v in vals:b[mask(shift(v,1))].append(shift(v,1))
 print('adjacent min',y,min(counts(u^v)[2] for u in vals for key in [mask(u)] for k in b if (key|k).bit_count()<=6 for v in b[k]))
