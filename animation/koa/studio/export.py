"""Bake Blender world-space object motion into compact, non-executable Studio data.
Run via Blender in background. Originals are opened read-only with scripts disabled.
"""
import base64
import bpy
import json
import math
from mathutils import Matrix, Vector
from pathlib import Path
import struct
import sys

HERE = Path(__file__).resolve().parent
BASIS = Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))
RECORD = struct.Struct('<7h3H')

def rgb(mat):
    def srgb(x):
        return max(0,min(255,round((12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)*255)))
    return ''.join(f'{srgb(v):02x}' for v in mat.diffuse_color[:3])

def rnd(seq):
    return [round(x,5) for x in seq]

def pose(o):
    p,q,s=(BASIS @ o.matrix_world).decompose()
    if q.w<0:q.negate()
    values=[*(round(x*192) for x in p),*(round(x*32767) for x in (q.x,q.y,q.z,q.w)),*(min(65535,round(abs(x)*512)) for x in s)]
    if max(s)<.003:values[-3:]=[0,0,0]
    if any(abs(x)>32767 for x in values[:3]):
        raise ValueError(f'{o.name} lies outside the recording volume: {p}')
    return RECORD.pack(*values)

def track(o):
    while o:
        if o.animation_data:return True
        o=o.parent
    return False

def part(kind,center,size,angle=0):
    return [kind,*rnd(center),*rnd(size),round(angle,5)]

def pieces(o):
    # Local Z is the axle of an authored cylinder. Roblox uses local X.
    vs=o.data.vertices
    n=len(vs)
    pts=[v.co for v in vs]
    if not n:return []
    lo=Vector([min(p[i] for p in pts) for i in range(3)])
    hi=Vector([max(p[i] for p in pts) for i in range(3)])
    dims=hi-lo
    center=(lo+hi)*.5
    name=o.name
    if name.startswith('Porcelain'):
        sign=1 if 'lid' in name else -1
        rows=[(pts[i*24].x,pts[i*24].z if i else .012) for i in range(6)]
        shell=[]
        for (r,z),(s,w) in zip(rows,rows[1:]):
            for j in range(2):
                t=(j+.5)/2
                d=2*(r+(s-r)*t)
                shell.append(part('C',(0,0,z+(w-z)*t),(d,d,abs(w-z)*.5+.008)))
        return shell
    if o.data.shape_keys:
        # Deformed strips are a Blender-only layer. Do not substitute a solid bounding box.
        return []
    if 'Indigo paving' in name or 'Compass' in name or dims.z<.00001:return []
    if name.startswith('Paving bed'):
        return [part('C',(0,0,.012),dims)]
    if name.startswith('Spring cloth'):
        return [part('C',(0,0,-.975),(5.38,5.38,.042))]
    # Four-vertex cross-sections of a complete ring or an open arc.
    if n>=12 and n%4==0 and (pts[1].xy-pts[2].xy).length<1e-5 and (pts[0].xy-pts[3].xy).length<1e-5 and abs(pts[0].z-pts[1].z)<1e-5 and abs(pts[0].z-pts[3].z)>1e-6:
        r0=pts[0].xy.length;r1=pts[1].xy.length
        delta=math.atan2(pts[1].x*pts[5].y-pts[1].y*pts[5].x,pts[1].xy.dot(pts[5].xy))
        if r1>r0 and abs(delta)>.00001:
            last=n//4 if len(o.data.polygons)==n else n//4-1
            arc=delta*last
            amount=min(last,max(2,round(abs(arc)*3.83)))
            if name.startswith(('Apron','Pad •','Spring • foot binding')):amount=min(amount,16)
            result=[]
            r=(r0+r1)/2
            for k in range(amount):
                a=math.atan2(pts[1].y,pts[1].x)+arc*(k+.5)/amount
                result.append(part('B',(r*math.cos(a),r*math.sin(a),center.z),(r1-r0,2*r*abs(math.tan(arc/amount/2))+.004,dims.z),a))
            return result
    kind='B'
    if n>12 and n%2==0 and abs(pts[0].x)+abs(pts[0].y)<1e-5 and abs(pts[-1].x)+abs(pts[-1].y)<1e-5:
        kind='S'
    elif n>=10 and n%2==0 and all(abs(v.z-pts[0].z)<1e-5 for v in pts[:n//2]) and abs(dims.x-dims.y)<.08*max(dims.x,dims.y):
        kind='C'
    elif n==6 or ('dust' in name.lower() and n<12):kind='S'
    elif n>8 and 'Ear •' in name:kind='S'
    elif 'wing membrane' in name.lower():
        # Span-wise strips preserve the wing outline as the outer wing folds.
        contour=pts[:n//2]
        sections=[]
        for i in range(12):
            y=lo.y+dims.y*(i+.5)/12
            xs=[]
            for a,b in zip(contour,contour[1:]+contour[:1]):
                if min(a.y,b.y)<=y<max(a.y,b.y):
                    xs.append(a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y))
            if xs:sections.append(part('B',((min(xs)+max(xs))/2,y,center.z),(max(xs)-min(xs),dims.y/12+.006,dims.z)))
        return sections
    return [part(kind,center,dims)]

def export(scene_file,target,key):
    bpy.ops.wm.open_mainfile(filepath=str(scene_file),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    sc.frame_set(1)
    frames=sc.frame_end
    rows=[];moving=[];samples=[];cameras=[]
    for o in sorted(sc.objects,key=lambda o:o.name):
        if o.type!='MESH' or o.hide_render or not o.data.materials:continue
        geometry=pieces(o)
        if not geometry:continue
        m=o.data.materials[0]
        band=o.users_collection[0].name[:2] if o.users_collection else '03'
        glow=m.name.startswith(('Solar','Arc •','Aether','Milk','Court • golden','Court • silk'))
        category='stage' if band in ('05','06') else 'prop' if band=='02' else 'actor' if band=='01' else 'action'
        row=[o.name,rgb(m),int(glow),category,0,0,geometry]
        rows.append(row)
        samples.append(bytearray(pose(o)))
        if track(o):moving.append((o,samples[-1]))
    for f in range(1,frames+1):
        sc.frame_set(f)
        mat=BASIS@sc.camera.matrix_world
        q=mat.to_quaternion()
        cameras.append(rnd([*mat.translation,q.x,q.y,q.z,q.w,math.degrees(2*math.atan(36/sc.camera.data.lens*9/32))]))
        if f>1:
            for o,block in moving:block.extend(pose(o))
    data=bytearray();offsets={}
    for row,raw in zip(rows,samples):
        if raw==raw[:20]*(len(raw)//20):raw=raw[:20]
        buf=bytes(raw)
        if buf not in offsets:
            offsets[buf]=len(data)
            data.extend(buf)
        row[4]=offsets[buf];row[5]=len(buf)//20
    doc=dict(id=key, name='Cinderfall' if key=='16' else sc.name.split('/',1)[-1].strip(),frames=frames,fps=sc.render.fps,
        markers=sorted([[m.frame,m.name] for m in sc.timeline_markers]),camera=cameras,tracks=rows)
    (target/(key+'.json')).write_text(json.dumps(doc,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    (target/(key+'.b64')).write_bytes(base64.b64encode(data))
    print('BAKED',key,frames,len(rows),sum(len(r[6]) for r in rows),len(data),flush=True)

if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    target=Path(args[0]).resolve()
    target.mkdir(exist_ok=True,parents=True)
    directory=Path(args[1]).resolve() if len(args)>1 else HERE.parent/'gallery'
    for key in args[2:] or [f'{i:02}' for i in range(1,17)]:
        export(directory/('Cinderfall.blend' if key=='16' else key+'.blend'),target,key)
