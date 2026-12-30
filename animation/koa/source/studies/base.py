# KOA 15 | Standalone scene generator for Blender 5.2
import bpy, math, random
from pathlib import Path
from math import pi, sin, cos, sqrt, radians as rad
from mathutils import Vector as V, Quaternion as Q, Euler, Matrix
HERE=Path(__file__).resolve().parent
if __name__ != 'koa_scene' or not bpy.app.background:
    raise RuntimeError('Use the background build.py command in the source README.')
def include(name):
    exec(compile((HERE/(name+'.py')).read_text(encoding='utf-8-sig'),name+'.py','exec'),globals())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name="Cinderfall | Forge of the setting sun"
sc.render.engine='CYCLES'
sc.cycles.samples=5
sc.cycles.max_bounces=0
sc.cycles.use_denoising=False
sc.cycles.use_adaptive_sampling=False
sc.cycles.use_light_tree=False
sc.render.use_persistent_data=True
sc.render.resolution_x=1280
sc.render.resolution_y=720
sc.render.resolution_percentage=100
sc.render.fps=30
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.compression=15
sc.render.filepath='//renders/Cinderfall_'
sc.view_settings.view_transform='Standard'
sc.view_settings.look='None'
sc.frame_start=1
sc.frame_end=144
sc.world=bpy.data.worlds.new('Plum dusk')
sc.world.color=(.065,.018,.065)
bpy.context.preferences.filepaths.save_version=0
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def group(n):
    global coll
    coll=bpy.data.collections.new(n)
    sc.collection.children.link(coll)
    return coll
def link(n,d,p=None):
    o=bpy.data.objects.new(n,d);coll.objects.link(o)
    if p:o.parent=p
    return o
def ctrl(n,p=None):
    o=link(n,None,p);o.empty_display_type='CIRCLE';o.empty_display_size=.43
    o.rotation_mode='QUATERNION'
    return o
def color(s):
    srgb=tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in srgb)
def mat(n,h,power=1,shade=False):
    m=bpy.data.materials.new(n)
    rgb=color(h)
    m.diffuse_color=(*rgb,1)
    m.use_nodes=True
    m.cycles.emission_sampling='NONE'
    nd=m.node_tree.nodes;nd.clear()
    L=m.node_tree.links.new
    def node(typ,x,y):
        t=nd.new(typ);t.location=(x,y);return t
    out=node("ShaderNodeOutputMaterial",480,0)
    emit=node('ShaderNodeEmission',230,0);emit.inputs[0].default_value=(*rgb,1)
    emit.inputs[1].default_value=power
    L(emit.outputs[0],out.inputs[0])
    if shade:
        geo=node('ShaderNodeNewGeometry',-930,0)
        def dot(v,y):
            t=node('ShaderNodeVectorMath',-710,y);t.operation='DOT_PRODUCT'
            t.inputs[1].default_value=V(v).normalized()
            L(geo.outputs["Normal"],t.inputs[0]);return t.outputs['Value']
        def calc(op,a,b,c,y):
            t=node('ShaderNodeMath',-480,y);t.operation=op
            L(a,t.inputs[0]);t.inputs[1].default_value=b;t.inputs[2].default_value=c
            return t.outputs[0]
        key=calc('MULTIPLY_ADD',dot((.48,-.6,1),220),.57,.74,220)
        rim=calc('MULTIPLY_ADD',dot((-.78,.69,.58),-140),4.25,-2.32,-140)
        rim.node.use_clamp=True
        def tint(f,c,y):
            t=node('ShaderNodeVectorMath',-255,y);t.operation='SCALE';t.inputs[0].default_value=c
            L(f,t.inputs[3]);return t.outputs[0]
        add=node('ShaderNodeVectorMath',0,0);add.operation='ADD'
        L(tint(key,rgb,200),add.inputs[0]);L(tint(rim,(.62,.152,.04),-100),add.inputs[1])
        L(add.outputs[0],emit.inputs[0])
    return m
def ink(n,h):return mat(n,h,1,True)
def mesh(n,verts,faces,m,p=None,pos=(0,0,0),rot=(0,0,0),bevel=0,segments=2):
    d=bpy.data.meshes.new(n)
    d.from_pydata(verts,[],faces)
    d.materials.append(m);d.update()
    o=link(n,d,p);o.location=pos;o.rotation_euler=rot
    if bevel:
        md=o.modifiers.new('Rounded edge','BEVEL');md.width=bevel;md.segments=segments;md.harden_normals=True
        wn=o.modifiers.new('Polished facets','WEIGHTED_NORMAL');wn.keep_sharp=True
    return o
def box(n,center,dimensions,material,angle=0,bevel=0,p=None,rot=None,segments=2):
    a,b,c=[v*.5 for v in dimensions]
    vs=[(x,y,z) for z in (-c,c) for x,y in ((-a,-b),(a,-b),(a,b),(-a,b))]
    return mesh(n,vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],material,p,center,rot or (0,0,angle),bevel,segments)
def cyl(n,center,radius,depth,material,sides=32,rot=(0,0,0),p=None,bevel=0):
    vs=[(radius*cos(2*pi*i/sides),radius*sin(2*pi*i/sides),z) for z in (-depth/2,depth/2) for i in range(sides)]
    return mesh(n,vs,rimfaces(sides),material,p,center,rot,bevel)
def rimfaces(k):
    return [tuple(reversed(range(k))),tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
def shape(n,outline,x,t,m,p,bevel=0):
    if sum(a*d-b*c for (a,b),(c,d) in zip(outline,outline[1:]+outline[:1]))<0:outline=outline[::-1]
    return mesh(n,[(u,y,z) for u in (x-t/2,x+t/2) for y,z in outline],rimfaces(len(outline)),m,p,bevel=bevel)
def ring(n,r,width,height,m,z=0,p=None,k=96,start=0,end=2*pi):
    vs=[];fs=[]
    full=(end-start>=2*pi-.000001)
    for i in range(k+int(not full)):
        a=start+(end-start)*i/k
        for R,Z in ((r-width,-height/2),(r,-height/2),(r,height/2),(r-width,height/2)):
            vs.append((R*cos(a),R*sin(a),z+Z))
    for i in range(k):
        j=4*((i+1)%k if full else i+1)
        for b in range(4):
            c=(b+1)%4
            fs.append((4*i+b,j+b,j+c,4*i+c))
    if not full:fs+=[(0,1,2,3),(4*k+3,4*k+2,4*k+1,4*k)]
    return mesh(n,vs,fs,m,p)
def rxyz(*a):return Euler(tuple(rad(i) for i in a),'XYZ').to_quaternion()
def apply(o,loc=None,rot=None,scale=None,f=None):
    if loc!=None:o.location=loc
    if rot!=None:
        if o.rotation_mode!='QUATERNION':o.rotation_mode='QUATERNION'
        if o.rotation_quaternion.dot(rot)<0:rot=-rot
        o.rotation_quaternion=rot
    if scale!=None:o.scale=scale if hasattr(scale,'__iter__') else (scale,)*3
    if f!=None:
        for var,x in [('location',loc),('rotation_quaternion',rot),('scale',scale)]:
            if x!=None:o.keyframe_insert(data_path=var,frame=f,group='Motion')
def along(d,side=(0,1,0)):
    z=d.normalized();x=V(side).cross(z).normalized();y=z.cross(x)
    return Matrix((x,y,z)).transposed().to_quaternion()
def clamp(x):return min(max(x,0),1)
def ease(u):return u*u*(3-2*u)
def sample(f,keys,soft=1):
    if f<=keys[0][0]:return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if f<=b:
            t=(f-a)/(b-a);t=t*(1-soft)+ease(t)*soft
            return x+(y-x)*t
    return keys[-1][1]
def curve(f,*items,soft=1):
    return sample(f,[(a,V(b)) for a,*b in items],soft)
def arc(f,start,end):
    u=clamp((f-start)/(end-start));return 4*u*(1-u)
def solve(a,b,l,pole):
    u=(b-a).normalized()
    n=(V(pole)-u*u.dot(V(pole))).normalized()
    return (a+b)*.5+n*sqrt(max(.006,l*l-(b-a).length_squared*.25))
def segment(ob,a,b,f):
    delta=a-b;apply(ob,(a+b)*.5,along(delta),(1,1,delta.length),f)
