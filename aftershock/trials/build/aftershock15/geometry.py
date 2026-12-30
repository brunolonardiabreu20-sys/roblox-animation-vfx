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

def ordered(shapes):
    # Blender can emit the same sphere faces in different orders. Keep the
    # vertex sequence, triangle winding and any repeated faces significant.
    return [(name, vertices, sorted(faces)) for name, vertices, faces in shapes]

matches = path.exists() and ordered(json.loads(data)) == ordered(json.loads(path.read_text(encoding='utf8')))
if matches:
    # Preserve the order already embedded in the Studio place on a no-op export.
    print('Matched',len(geo),'mesh templates')
elif 'check' in st.args:
    raise ValueError('Stored geometry differs from Blender prototypes')
else:
    path.parent.mkdir(exist_ok=True)
    path.write_text(data,encoding='utf8')
