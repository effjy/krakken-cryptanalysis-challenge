import numpy as np, json, math
from scipy.stats import binomtest
from pathlib import Path
p=Path('.')
result={}
for name,file,n,cols in [('cube','cube_sums.bin',32,[11,907,1374]),('rx','rx_defects.bin',16384,[25]),('cube_ref','cube_ref.bin',32,[11,907,1374]),('rx_ref','rx_ref.bin',16384,[25])]:
 a=np.fromfile(file,dtype=np.uint8).reshape(n,8,256)
 rows=[]
 for r in range(8):
  b=np.unpackbits(a[:,r,:],axis=1,bitorder='little'); c=b.sum(axis=0)
  rows.append(dict(round=r+1,ones=[int(c[i]) for i in cols],p=[float(binomtest(int(c[i]),n).pvalue) for i in cols], log2_p_upper_if_underflow=[math.log2(2*sum(math.comb(n,j) for j in range(min(int(c[i]),n-int(c[i]))+1)))-n if binomtest(int(c[i]),n).pvalue==0 else None for i in cols],constant_coordinates=int(np.sum((c==0)|(c==n))),zero_coordinates=np.where(c==0)[0].tolist(),one_coordinates=np.where(c==n)[0].tolist(),mean_weight=float(c.sum()/n)))
 result[name]=rows
result['primary_bonferroni_threshold']=.01/32
result['primary_flags']=[(k,r['round'],j) for k in ['cube','rx'] for r in result[k] for j,v in enumerate(r['p']) if v<=.01/32]
p.joinpath('results.json').write_text(json.dumps(result,indent=2)+'\n')
for k in ['cube','rx','cube_ref','rx_ref']:
 print(k)
 for r in result[k]:print(r['round'],r['ones'],['%.5g'%v for v in r['p']],r['constant_coordinates'],r['mean_weight'])
print('flags',result['primary_flags'])
