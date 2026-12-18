import json,math
from pathlib import Path
import numpy as np
from scipy.stats import binom,beta
N=16384; W=json.loads(Path('winners.json').read_text());results={};hw=math.sqrt(math.log(2*16/.01)/(2*N))
for model,ww in W.items():
 rows=[]
 for j,w in enumerate(ww):
  x=np.fromfile(f'{"ideal_valid" if model=="ideal" else "valid"}_{j:02}.bin',np.uint8);assert len(x)==N
  if w['kind']=='parity':ok=np.array([(((v&w['mask']).bit_count() % 2)==w['predict']) for v in range(256)])
  else:ok=np.isin(np.arange(256),w['accepted']);assert sum(ok)==128
  count=int(ok[x].sum());p=float(binom.sf(count-1,N,.5));lo=float(beta.ppf(.025,count,N-count+1)) if count else 0;hi=float(beta.ppf(.975,count+1,N-count)) if count<N else 1
  rows.append(dict(**w,heldout_success=count,rate=count/N,p=p,flag=p<=.01/16,cp95=[lo,hi],simultaneous99=[max(0,count/N-hw),min(1,count/N+hw)]))
  print(model,w['round'],w['kind'],w['train_success'],count,f'{count/N:.6f}',f'{p:.6g}',p<=.01/16)
 results[model]=rows
results['simultaneous_half_width']=hw;results['threshold']=.01/16
Path('results.json').write_text(json.dumps(results,indent=2));print('halfwidth',hw)
