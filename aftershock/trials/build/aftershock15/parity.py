"""Rebuild all export tracks in scratch space, compare bytes."""
import sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import take
origin=take.ROOT
different=[]
with tempfile.TemporaryDirectory() as temporary:
    take.ROOT=Path(temporary)
    for i in range(1,16):
        p,t=take.collect(i)
        take.pack(i,p,t)
        for ext in ('b64','json'):
            f=f'cache/{i}.{ext}'
            if (take.ROOT/f).read_bytes()!=(origin/f).read_bytes():different.append(f)
print('DIFFERENCES',different)
if different:
    raise ValueError('Rebuilt motion disagrees with the stored tracks')
