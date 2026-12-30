"""Export shared, triangulated Blender mesh templates in Studio coordinates."""
from pathlib import Path
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import studio as st
st.init(0)
c=st.group('Canonical solids')
geo=[]
for i,kind in enumerate(st.KINDS):
    ob=st.add(c,'SM_'+kind,kind,((i%4-1.45)*1.6,0,(i//4)*1.6+.5),(1,1,1),'57BBD4')
    m=ob.data
    m.calc_loop_triangles()
    verts=[(round(v.co.x,7),round(v.co.z,7),round(-v.co.y,7)) for v in m.vertices]
    tris=[tuple(n+1 for n in t.vertices) for t in m.loop_triangles]
    if not tris or not verts or any(len(set(t))!=3 for t in tris):
        raise ValueError(f'Invalid geometry for {kind}')
    geo.append([kind,verts,tris])
path=root/'cache'/'geometry.json'
data=json.dumps(geo,separators=(',',':'))
if 'check' in st.args:
    if data!=path.read_text(encoding='utf8'):
        raise ValueError('Stored geometry differs from Blender prototypes')
    print('Matched',len(geo),'mesh templates')
else:
    path.parent.mkdir(exist_ok=True)
    path.write_text(data,encoding='utf8')
