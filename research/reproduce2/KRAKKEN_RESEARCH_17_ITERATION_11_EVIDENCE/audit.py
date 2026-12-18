import json, math
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
w=json.loads(Path('winners.json').read_text());r=json.loads(Path('results.json').read_text())
for model,file in [('actual','train.bin'),('ideal','ideal_train.bin')]:
 a=np.fromfile(file,np.uint8).reshape(24,512,8,256)
 for j,(c,v) in enumerate(zip(w[model],r[model])):
  t=a[c['direction'],:,c['round']-1,c['byte']];h=np.fromfile(f'{"ideal_valid" if model=="ideal" else "valid"}_{j:02}.bin',np.uint8)
  if c['kind']=='parity':
   def hit(x):return sum((sum((int(u)>>i)&1 for i in range(8) if c['mask']>>i&1)%2)==c['predict'] for u in x)
   assert sum((sum((u>>i)&1 for i in range(8) if c['mask']>>i&1)%2)==c['predict'] for u in range(256))==128
  else:
   accepted=set(c['accepted']);assert len(accepted)==128
   def hit(x):return sum(int(u) in accepted for u in x)
   counts=np.bincount(t,minlength=256);assert hit(t)==sum(sorted(counts)[128:])
  assert hit(t)==c['train_success'];assert hit(h)==v['heldout_success'];assert v['flag']==(binomtest(v['heldout_success'],len(h),.5,alternative='greater').pvalue<=.01/16)
  v['two_sided_sensitivity_p']=binomtest(v['heldout_success'],len(h),.5).pvalue
 print(model,'16 candidate training/validation counts independently verified; two-sided sensitivity flags',[(v['round'],v['kind']) for v in r[model] if v['two_sided_sensitivity_p']<=.01/16])
for j in range(16):assert Path(f'clang_{j:02}.bin').read_bytes()==Path(f'valid_{j:02}.bin').read_bytes()[:64]
a=np.fromfile('train.bin',np.uint8).reshape(24,512,8,256); print('historical R1 bit0 ones',int((a[0,:,0,0]&1).sum()))
print('1024 Clang selected-byte cross-checks pass; all 32 selected balanced predicates verified')
Path('audit_results.json').write_text(json.dumps(r,indent=2))
