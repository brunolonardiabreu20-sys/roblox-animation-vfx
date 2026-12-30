"""Render each corrected .blend with Cycles on the local GPU."""
import bpy,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from take import *
jobs=[int(n) for n in st.args if n.isnumeric()] or list(range(1,16))
for i in jobs:
    bpy.ops.wm.open_mainfile(filepath=str(OUT/(slug(i)+'.blend')),load_ui=True,use_scripts=False)
    sc=st.sc=bpy.context.scene
    if 'cpu' not in st.args:st.setupgpu()
    else:sc.cycles.device='CPU'
    sc.render.resolution_percentage=80
    sc.cycles.samples=3
    sc.render.threads_mode='FIXED';sc.render.threads=6
    if hasattr(sc.render,"compositor_device"):sc.render.compositor_device=sc.cycles.device
    sc.frame_start=1;sc.frame_end=120
    sc.render.filepath=str(ROOT/'reel'/f'{i:02d}_###')
    sc.render.use_overwrite='refresh' in st.args
    print('RENDERING',sc.name,sc.cycles.device,getattr(sc.render,'compositor_device',None),flush=True)
    bpy.ops.render.render(animation=True)
