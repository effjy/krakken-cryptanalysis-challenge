import json, numpy as np, csv
from pathlib import Path
r=json.loads(Path('results.json').read_text()); N=r['N'];
a={(x['panel']+'.bin',x['s'],x['r']):x['rank'] for x in r['rows']}
b={(p,int(s),int(d)):int(v) for p,s,d,v in csv.reader(open('rank_audit.csv'))}
assert a==b and len(a)==128
for panel in ['actual','ideal']:
 p=np.fromfile(panel+'.bin',np.uint8).reshape(8,N,8,256)
 c=np.fromfile('clang_check/'+panel+'.bin',np.uint8).reshape(8,8,8,256)
 assert np.array_equal(p[:,:8],c)
 print(panel,'512 compiler defect matches')
a=np.fromfile('inputs.bin',np.uint8).reshape(8,N,2,256)
c=np.fromfile('clang_check/inputs.bin',np.uint8).reshape(8,8,2,256)
assert np.array_equal(a[:,:8],c)
print('128 independent low-pivot C++ rank matches; 128 compiler input matches')
for d in range(1,9):
 for panel in ['actual','ideal']:
  a=[x for x in r['rows'] if x['panel']==panel and x['r']==d]; print(d,panel,'weight',min(x['weight'] for x in a),max(x['weight'] for x in a),'flags',sum(x['flags'] for x in a),'min p',min(min(x['p_weight'],x['min_p_coordinate']) for x in a))
