"""Verify the explicit inventory. Run with --seal only when constructing a snapshot."""
from pathlib import Path
import re,sys,hashlib
assert __debug__
roots='krakken.c krakken.h SOURCE_MANIFEST.sha256 RESEARCH_LEDGER.md RESEARCH_MAP.md CUMULATIVE_ASSESSMENT_01_10.md CUMULATIVE_ASSESSMENT_01_12.md FINAL_MATHEMATICAL_ASSESSMENT.md THEOREM_INDEX.md OPEN_PROBLEMS.md REPRODUCIBILITY.md'.split()
paths=roots+['iterations/ITERATION_%02d.md'%i for i in range(1,13)]
# Fixed campaign inventory, no traversal at replay time.
paths+= ['experiments/activity10.py', 'experiments/activity11.sh', 'experiments/activity11.so', 'experiments/adjacent.py', 'experiments/algebra05.py', 'experiments/archive12.py', 'experiments/arith07.py', 'experiments/assurance11.py', 'experiments/attain10.py', 'experiments/base08.py', 'experiments/bound07', 'experiments/bound07.c', 'experiments/carry04.py', 'experiments/carry05.py', 'experiments/check04.py', 'experiments/check04.so', 'experiments/check05.so', 'experiments/check06.so', 'experiments/check07.so', 'experiments/check08.so', 'experiments/check09.so', 'experiments/check10.so', 'experiments/check11.so', 'experiments/check12.so', 'experiments/composition07.py', 'experiments/continue03.py', 'experiments/controls09.py', 'experiments/count05.py', 'experiments/cubes12.py', 'experiments/decoder11.py', 'experiments/degree10.py', 'experiments/degree11.py', 'experiments/dom08.py', 'experiments/domain04.py', 'experiments/domain05.py', 'experiments/domain07.py', 'experiments/double10.py', 'experiments/dual12.py', 'experiments/edge10.py', 'experiments/extend09.py', 'experiments/extend11.py', 'experiments/fast12.py', 'experiments/field04.py', 'experiments/global09.py', 'experiments/index12.py', 'experiments/inverse10.c', 'experiments/join09.inc', 'experiments/linear08.py', 'experiments/min10.py', 'experiments/model04.c', 'experiments/oneword10', 'experiments/oneword10.c', 'experiments/ops07.py', 'experiments/opt10.py', 'experiments/orders08.py', 'experiments/pair10.py', 'experiments/parity10', 'experiments/parity10.c', 'experiments/pilot09.inc', 'experiments/pressure06.py', 'experiments/prob07.py', 'experiments/probe09.sh', 'experiments/quad12.py', 'experiments/rank08.py', 'experiments/rate.py', 'experiments/rate.so', 'experiments/replay12.py', 'experiments/review06.py', 'experiments/run.sh', 'experiments/run02.sh', 'experiments/run03.sh', 'experiments/run04.sh', 'experiments/run05.sh', 'experiments/run06.sh', 'experiments/run07.sh', 'experiments/run08.sh', 'experiments/run09.sh', 'experiments/run10.sh', 'experiments/run11.sh', 'experiments/run12.sh', 'experiments/scalar.so', 'experiments/scalar10.o', 'experiments/scalar11.o', 'experiments/shift10.py', 'experiments/shift11.py', 'experiments/short06.py', 'experiments/short10.py', 'experiments/single08.py', 'experiments/slice09', 'experiments/slice09.cpp', 'experiments/slice10.py', 'experiments/sparse08.py', 'experiments/sponge09.py', 'experiments/src09.o', 'experiments/stability06.py', 'experiments/study.py', 'experiments/test03.py', 'experiments/third.so', 'experiments/three06', 'experiments/three06.c', 'experiments/two03.py', 'experiments/two10', 'experiments/two10.cpp', 'experiments/two11', 'experiments/two11.cpp', 'experiments/unequal10.py', 'experiments/upper08.py', 'experiments/verify10.py', 'experiments/witness07.py', 'experiments/witness08.py', 'experiments/wrap08.py']
paths+= ['evidence/algebra05.txt', 'evidence/arith07.txt', 'evidence/assurance11.txt', 'evidence/attain10.txt', 'evidence/bound07.txt', 'evidence/carry04.txt', 'evidence/carry05.txt', 'evidence/check04.txt', 'evidence/composition07.txt', 'evidence/continue03.txt', 'evidence/controls09.txt', 'evidence/count05.txt', 'evidence/cubes12.txt', 'evidence/decoder11.txt', 'evidence/degree10.txt', 'evidence/degree11.txt', 'evidence/dom08.txt', 'evidence/domain04.txt', 'evidence/domain05.txt', 'evidence/domain07.txt', 'evidence/dual04.txt', 'evidence/dual12.txt', 'evidence/extend09.txt', 'evidence/extend11.txt', 'evidence/fast12.txt', 'evidence/field04.txt', 'evidence/global09.txt', 'evidence/linear08.txt', 'evidence/list05.txt', 'evidence/min10.txt', 'evidence/oneword10.txt', 'evidence/ops07.txt', 'evidence/opt10.txt', 'evidence/orders08.txt', 'evidence/pair10.txt', 'evidence/parity10.txt', 'evidence/pilot03.txt', 'evidence/pilot04.txt', 'evidence/pressure06.txt', 'evidence/prob07.txt', 'evidence/quad12.txt', 'evidence/rank08.txt', 'evidence/rate.txt', 'evidence/recheck11.txt', 'evidence/replay12.txt', 'evidence/results.txt', 'evidence/review06.txt', 'evidence/shift11.txt', 'evidence/short06.txt', 'evidence/single08.txt', 'evidence/slice09-3-131.txt', 'evidence/slice09-3-3.txt', 'evidence/slice09-4-131.txt', 'evidence/slice09-4-3.txt', 'evidence/slice09-5-131.txt', 'evidence/slice09-5-3.txt', 'evidence/sparse08.txt', 'evidence/sponge09.txt', 'evidence/stability06.txt', 'evidence/three06.txt', 'evidence/two03.txt', 'evidence/two11.txt', 'evidence/unequal10.txt', 'evidence/upper08.txt', 'evidence/verify10.txt', 'evidence/witness07.txt', 'evidence/witness08.txt', 'evidence/wrap08.txt']
paths+= ['logs/activity11.txt', 'logs/adjacent.txt', 'logs/alternate09-3-131.txt', 'logs/alternate09-3-3.txt', 'logs/alternate09-4-131.txt', 'logs/alternate09-4-3.txt', 'logs/alternate09-5-131.txt', 'logs/alternate09-5-3.txt', 'logs/assurance11.txt', 'logs/attain10.txt', 'logs/bound07.txt', 'logs/carry04.txt', 'logs/checkpair07.txt', 'logs/completeprobe09.txt', 'logs/controls09.txt', 'logs/count05.txt', 'logs/cubes12.txt', 'logs/decoder11.txt', 'logs/degree10.txt', 'logs/degree11.txt', 'logs/dual12.txt', 'logs/expand09.txt', 'logs/extend11.txt', 'logs/extension09.txt', 'logs/factorprobe08.txt', 'logs/factors08.txt', 'logs/fast12.txt', 'logs/finalprobe07.txt', 'logs/globalprobe09.txt', 'logs/legal09.txt', 'logs/linprobe08.txt', 'logs/minprobe10.txt', 'logs/minprobe10b.txt', 'logs/orderprobe08.txt', 'logs/pair07.txt', 'logs/pairprobe10.txt', 'logs/pairs06.txt', 'logs/pilot02.txt', 'logs/pilot02b.txt', 'logs/pilot04.txt', 'logs/pilot07.txt', 'logs/pilot08.txt', 'logs/probe06.txt', 'logs/probe06b.txt', 'logs/probe08.txt', 'logs/probe08time.txt', 'logs/rankprobe08.txt', 'logs/recheck11.txt', 'logs/run.txt', 'logs/run02.txt', 'logs/run03.txt', 'logs/run04.txt', 'logs/run05.txt', 'logs/run06.txt', 'logs/run07.txt', 'logs/run08.txt', 'logs/run09.txt', 'logs/run10.txt', 'logs/run12.txt', 'logs/sections11.txt', 'logs/single08.txt', 'logs/sliceprobe09.txt', 'logs/sponge09.txt', 'logs/three06.txt', 'logs/twoprobe10.txt', 'logs/twotime10.txt', 'logs/unequalprobe10.txt', 'logs/verify07.txt', 'logs/verify10.txt', 'logs/witness07.txt', 'logs/wordprobe10.txt', 'logs/wrap08.txt']
paths+=['logs/early12.txt','evidence/early12.txt','experiments/early12.py']
paths+=['experiments/activity12.sh','logs/activityproof12.txt']
for n in 'rows ends residual triples unions finalpair witness'.split():
 paths+=['logs/'+n+'12.txt','evidence/'+n+'12.txt']
 base='experiments/'+n+'12'
 if n in ('triples','unions','finalpair'):paths+=[base,base+'.cpp']
 else:paths+=[base+'.py']
assert Path('evidence/dual12.txt').read_bytes()==Path('evidence/fast12.txt').read_bytes()
assert len(paths)==len(set(paths))
for d in ['iterations','experiments','evidence','logs']:
 assert not Path(d).is_symlink()
def digest(name):
 p=Path(name)
 assert not p.is_symlink() and p.is_file(),name
 return hashlib.sha256(p.read_bytes()).hexdigest()
result=''.join(digest(name)+'  '+name+'\n' for name in sorted(paths))
def text(name):return Path(name).read_text()
for line in text('SOURCE_MANIFEST.sha256').splitlines():
 h,p=line.split()
 assert p in roots[:2] and h==digest(p)
keys=re.findall(r'^\* (K\d\d-\d\d) —',text('RESEARCH_LEDGER.md'),re.M)
assert len(set(keys))==len(keys)==60
assert keys==re.findall(r'^\|\[(K\d\d-\d\d)\]',text('THEOREM_INDEX.md'),re.M)
for k in keys:assert k in text('iterations/ITERATION_'+k[1:3]+'.md')
for name in roots[3:]:
 for dest in re.findall(r'\]\(([^)]+)\)',text(name)):
  assert dest in paths,(name,dest)
for name in ['evidence/replay12.txt','evidence/cubes12.txt','evidence/quad12.txt','evidence/fast12.txt']:
 assert Path(name).stat().st_size
assert text('evidence/replay12.txt')==text('evidence/verify10.txt')+text('evidence/decoder11.txt')
assert text('evidence/extend11.txt').splitlines()[1].split()[1]==text('evidence/cubes12.txt').splitlines()[0].split()[2]
assert text('evidence/fast12.txt').splitlines()==['2048 12225 12225','1272 10681 10681']
p=Path('FINAL_MANIFEST.sha256')
assert not p.is_symlink()
if sys.argv[1:]==['--seal']:p.write_text(result)
else:assert len(sys.argv)==1
assert p.read_text()==result
print(len(paths),'files verified, 60 indexed findings, both source hashes match')
