import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
w=json.loads(Path('winners.json').read_text())['actual']
exe=sys.argv[1] if len(sys.argv)>1 else './run'; n=int(sys.argv[2]) if len(sys.argv)>2 else 16384; prefix=sys.argv[3] if len(sys.argv)>3 else 'valid'
def task(item):
 j,a=item;subprocess.run([exe,str(a['direction']),str(a['round']),str(a['byte']),str(n),f'valid_base_{j:02}.bin',f'{prefix}_{j:02}.bin'],check=True);print('validated',j,flush=True)
with ThreadPoolExecutor(max_workers=4) as e:list(e.map(task,enumerate(w)))
