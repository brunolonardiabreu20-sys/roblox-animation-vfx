"""Blender 5.2. Background build of one independent shot per .blend file."""
import sys,os,bpy,bmesh,random,time,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from take import *
args=sys.argv[sys.argv.index('--')+1:]
def init(i):
    global sc,mats,meshes
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.name=slug(i) if i else 'Prototypes'
    sc.render.engine='CYCLES'
    sc.cycles.samples=8
    sc.cycles.max_bounces=1
    sc.cycles.use_denoising=False
    sc.cycles.use_adaptive_sampling=False
    sc.cycles.use_light_tree=False
    sc.render.use_persistent_data=True
    sc.render.resolution_x=1600;sc.render.resolution_y=900
    sc.render.resolution_percentage=100
    sc.render.fps=24
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB'
    sc.render.image_settings.compression=12
    sc.render.filepath='//renders/'+sc.name+'_'
    sc.view_settings.view_transform='Standard'
    sc.view_settings.look='None'
    sc.frame_start=1;sc.frame_end=121
    sc.world=bpy.data.worlds.new('Midnight')
    sc.world.color=(.007,.012,.043)
    for node in sc.world.node_tree.nodes:
        if node.type=='BACKGROUND':node.inputs[0].default_value=(.004,.007,.028,1)
    sc.unit_settings.system='METRIC'
    sc.unit_settings.scale_length=1
    bpy.context.preferences.filepaths.save_version=0
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
    mats={};meshes={}
def group(n):
    c=bpy.data.collections.new(n)
    sc.collection.children.link(c)
    return c
def rgb(h):
    return tuple(((int(h[j:j+2],16)/255+.055)/1.055)**2.4 for j in (0,2,4))
def ink(h,g=0,floor=False):
    key=h,g,floor
    if key in mats:return mats[key]
    m=mats[key]=bpy.data.materials.new(f'M_{h}_{g:g}'+('_Steel' if floor else ''))
    col=rgb(h)
    m.diffuse_color=(*col,1)
    m.cycles.emission_sampling='NONE'
    tree=m.node_tree;tree.nodes.clear()
    link=tree.links.new
    def node(id,x,y):
        n=tree.nodes.new('ShaderNode'+id);n.location=x,y;return n
    end=node('OutputMaterial',780,0)
    em=node('Emission',325,0)
    em.inputs[0].default_value=(*col,1)
    em.inputs[1].default_value=1+g*.29
    if floor:
        mirror=node('BsdfAnisotropic',340,-180)
        mirror.inputs['Color'].default_value=(.068,.084,.117,1)
        mirror.inputs['Roughness'].default_value=.055
        add=node('AddShader',560,0)
        link(mirror.outputs[0],add.inputs[1]);link(em.outputs[0],add.inputs[0])
        link(add.outputs[0],end.inputs[0])
    else:link(em.outputs[0],end.inputs[0])
    if g<.001:
        ge=node('NewGeometry',-1040,50)
        def dot(v,y):
            d=node('VectorMath',-833,y);d.operation='DOT_PRODUCT'
            d.inputs[1].default_value=V(v).normalized()
            link(ge.outputs['Normal'],d.inputs[0]);return d.outputs['Value']
        def gain(input,a,b,y):
            d=node('Math',-596,y);d.operation='MULTIPLY_ADD'
            link(input,d.inputs[0]);d.inputs[1].default_value=a;d.inputs[2].default_value=b
            return d.outputs[0]
        def tint(f,c,y):
            d=node('VectorMath',-330,y);d.operation='SCALE';d.inputs[0].default_value=c
            link(f,d.inputs[3]);return d.outputs[0]
        d=node('VectorMath',-75,0);d.operation='ADD'
        light=gain(dot((-.4,-.72,1),200),.58,.77,200)
        edge=gain(dot((.56,.9,.4),-129),3.3,-1.82,-129)
        edge.node.use_clamp=True
        link(tint(light,col,220),d.inputs[0]);link(tint(edge,(.033,.109,.28),-152),d.inputs[1])
        link(d.outputs[0],em.inputs[0])
    return m
def mesh(kind):
    if kind in meshes:return meshes[kind]
    m=meshes[kind]=bpy.data.meshes.new('SM_'+kind.title())
    b=bmesh.new()
    if kind=='box':bmesh.ops.create_cube(b,size=1)
    elif kind=='ball':bmesh.ops.create_uvsphere(b,u_segments=24,v_segments=16,radius=.5)
    elif kind=='rock':bmesh.ops.create_icosphere(b,subdivisions=1,radius=.5)
    elif kind in ['cone','rod','floor']:
        bmesh.ops.create_cone(b,cap_ends=True,cap_tris=True,segments=96 if kind=='floor' else 16,radius1=.5,radius2=.5 if kind!='cone' else 0,depth=1)
    elif kind=='wedge':
        vs=[b.verts.new((x,y,z)) for x in [-.5,.5] for y,z in ((-.5,-.5),(.5,-.5),(.5,.5))]
        for face in [(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]:b.faces.new([vs[k] for k in face])
    elif kind=='gem':
        vs=[b.verts.new(v) for v in ((.5,0,0),(0,.5,0),(-.5,0,0),(0,-.5,0),(0,0,.5),(0,0,-.5))]
        for k in range(4):
            b.faces.new([vs[4],vs[k],vs[(k+1)%4]])
            b.faces.new([vs[5],vs[(k+1)%4],vs[k]])
    else:raise ValueError(kind)
    bmesh.ops.recalc_face_normals(b,faces=list(b.faces))
    for face in b.faces:face.smooth=(kind=='ball')
    b.to_mesh(m);m.update();b.free()
    m.materials.append(None)
    return m
def add(c,name,kind,pos,size,h,rot=(0,0,0),glow=0,floor=False):
    ob=bpy.data.objects.new(name,mesh(kind))
    c.objects.link(ob)
    ob.material_slots[0].link='OBJECT'
    ob.material_slots[0].material=ink(h,glow,floor)
    ob.scale=size;ob.location=pos;ob.rotation_euler=rot
    return ob
def stage(i):
    rng=random.Random(342)
    c=group('ENV • Observatory')
    def place(*a,**kw):return add(c,f'Basin_{len(c.objects):04d}',*a,**kw)
    place('box',(0,0,-.38),(90,90,.6),'0B1227')
    for x in range(-6,7):
        for y in range(-4,8):
            tone=rng.choice(['17223B','142037','131F36','16223A'])
            place('box',(2*x,2*y,-.05),(1.986,1.986,.096),tone,floor=True)
    # Precision inlay and amber compass ticks.
    for j in range(96):
        a=tau*j/96
        def polar(r,z=0):return r*cos(a),r*sin(a),z
        for r,w,h in [(8.8,.024,'406394'),(9.13,.072,'23375B'),(6.25,.016,'293F63')]:
            place('box',polar(r,.0001),(w,.99*r*tau/96,.004),h,(0,0,a),.2)
        place('box',polar(8.55,.001),(.18 if j%4 else .41,.03,.007),'CE9B55' if j%4==0 else '42608C',(0,0,a),.3)
    for j in range(36):
        a=tau*j/36;h=rng.uniform(1.5,4.1)
        if i==8 and sin(a)<-.55:continue
        pos=lambda r,z:(cos(a)*r,sin(a)*r,z)
        place('box',pos(17,h/2-1),(1.3,1.28,h+2),'1B2545',(0,0,a))
        place('box',pos(17,h+.04),(1.36,1.32,.08),'446DB2',(0,0,a),.64)
        place('box',pos(17,h+.24),(1.53,1.55,.32),'222D4B',(0,0,a))
        place('gem',pos(17,h+1.14),(.39,.39,.91),'365085',(0,0,a),1.38)
        place('box',pos(16.31,h/2),(.07,.084,h),'415588',(0,0,a),.4)
        place('box',pos(44,-1),(6,7,rng.uniform(11,29)),'14203A',(rng.uniform(-.24,.25),.3,a))
    for j in range(145):
        a=tau*rng.random();r=rng.uniform(10,24);w=rng.uniform(.019,.055)
        place('gem',(r*cos(a),r*sin(a),rng.uniform(.25,12)),(w,w,w*2.25),rng.choice(['CC9854','81BEFF','4163AC']),(0,0,a),1.13)
def camera(i):
    c=group('CAM • Program')
    data=bpy.data.cameras.new('Arena lens')
    ob=bpy.data.objects.new('CAM_Master',data)
    c.objects.link(ob);sc.camera=ob
    data.lens=52;data.clip_start=.05;data.passepartout_alpha=1
    ob.rotation_mode='QUATERNION'
    for f in range(121):
        u=f/120
        angle=.115+.094*u
        target=V((0,0,2.67))
        tilt=.354
        if i in (4,7,14):tilt=.61;target.z=1.68 if i==4 else 2.31
        if i==15:tilt=.71;target.z=3.25;angle=.08
        if i==8:tilt=.066;target.z=3.17
        if i in (12,13):target.z=3.32
        if i==11:
            q=min(1,max(0,(f-34)/44))
            angle=.12+2.75*q*q*(3-2*q)
            tilt=.38+.18*sin(pi*q)
        distance=(30.45 if i in (8,12,13,15) else 28.7)-.82*u
        if i==15:distance=32.6
        ob.location=target+V((sin(angle)*cos(tilt),-cos(angle)*cos(tilt),sin(tilt)))*distance
        rot=(target-ob.location).to_track_quat('-Z','Y')
        if ob.rotation_quaternion.dot(rot)<0:rot=-rot
        ob.rotation_quaternion=rot
        for k in ('location','rotation_quaternion'):ob.keyframe_insert(k,frame=f+1)
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                v=a.spaces.active
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=9
                v.region_3d.view_distance=16
                v.region_3d.view_location=(0,0,2.6)
                v.overlay.show_overlays=False
                v.shading.type='SOLID';v.shading.color_type='MATERIAL'
                v.shading.light='STUDIO';v.shading.show_specular_highlight=False
def bloom():
    tree=bpy.data.node_groups.new('Luminous ink','CompositorNodeTree')
    sc.compositing_node_group=tree
    tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    r=tree.nodes.new('CompositorNodeRLayers');r.location=(-340,0)
    g=tree.nodes.new('CompositorNodeGlare')
    g.inputs['Type'].default_value='Fog Glow'
    for name,value in [('Threshold',.42),('Strength',3.9),('Size',.67)]:
        if g.inputs.get(name):g.inputs[name].default_value=value
    out=tree.nodes.new('NodeGroupOutput');out.location=(290,0)
    tree.links.new(r.outputs[0],g.inputs[0]);tree.links.new(g.outputs[0],out.inputs[0])

def actor(i,tracks):
    core=group('FX • Primary')
    dust=group('FX • Full detail')
    for j,((name,kind,h,g,lite),spans) in enumerate(tracks):
        ob=add(core if lite else dust,f'{j:04d}_{name}',kind,(0,0,0),(1,1,1),h,glow=g)
        ob.rotation_mode='QUATERNION'
        ob['track']=name
        for path in spans:
            for f,v in path:
                ob.location=v[:3];ob.scale=v[3:6];ob.rotation_quaternion=v[6:]
                for k in ['location','scale','rotation_quaternion']:ob.keyframe_insert(data_path=k,frame=f+1)
            for a,b in [(path[0][0],False),(path[-1][0]+1,True)]:
                if a==path[0][0] and a>0:
                    ob.hide_render=True;ob.hide_viewport=True
                    for k in ('hide_render','hide_viewport'):ob.keyframe_insert(data_path=k,frame=a)
                ob.hide_render=b;ob.hide_viewport=b
                for k in ('hide_render','hide_viewport'):ob.keyframe_insert(data_path=k,frame=a+1)
        for curve in ob.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for pt in curve.keyframe_points:
                pt.interpolation='CONSTANT' if curve.data_path.startswith('hide_') else 'LINEAR'
            curve.update()
        ob.animation_data.action.name=f'FX{i:02d}_{j:04d}_{name}'
def setupgpu():
    prefs=bpy.context.preferences.addons['cycles'].preferences
    try:
        prefs.compute_device_type='OPTIX'
        prefs.refresh_devices()
        for d in prefs.devices:d.use=d.type=='OPTIX'
        if any(d.use for d in prefs.devices):sc.cycles.device='GPU'
    except Exception as e:print(e)
def render(i,f,folder='peaks',pct=80,sp=4):
    if sc.cycles.device!='GPU':setupgpu()
    sc.frame_set(f+1)
    sc.render.resolution_percentage=pct;sc.cycles.samples=sp
    p=ROOT/folder;p.mkdir(exist_ok=True)
    sc.render.filepath=str(p/f'{i:02d}_{f:03d}.png')
    bpy.ops.render.render(write_still=True)
def build(i):
    init(i)
    if i==0:
        c=group('FX • Mesh tests')
        for j,k in enumerate(KINDS):
            add(c,k,k,((j-3)*2.12,0,2),(1.1,1.1,2),'FAC143' if j%2 else '25CFFF',(.2,.25,.12),1.45 if j%2 else 0)
        peak=50
    else:
        peak,tracks=collect(i)
        pack(i,peak,tracks)
        if 'packonly' in args:return
        actor(i,tracks)
    stage(i);camera(i);bloom()
    sc.timeline_markers.new('Start',frame=1)
    sc.timeline_markers.new('Hero',frame=peak+1)
    if i==11:
        sc.timeline_markers.new('Freeze',frame=35)
        sc.timeline_markers.new('Release',frame=79)
    for number,beat in enumerate({1:[15,29,43,57,71,85,99],2:[31,46],3:[24,56,84],4:[27,84],5:[26,50,74,98],6:[24,41,58,75,92],7:[56,96],8:[60,78],9:[30,45,60,72,86,100],10:[16,23,30,37,44],12:[28,88],14:[60,120],15:[10,23,44]}.get(i,[]),1):
        sc.timeline_markers.new(f'Beat {number}',frame=beat+1)
    sc.frame_set(peak+1)
    bpy.data.orphans_purge(do_recursive=True)
    if 'save' in args:bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(slug(i)+'.blend')),compress=True)
    if 'preview' in args:render(i,peak)
    if 'movie' in args:
        for f in range(120):render(i,f,'frames',80,4)
    if 'test' in args:
        for f in range(5):render(i,f,'tests',60,3)
if __name__=='__main__':
    for arg in args:
        if arg.isnumeric():build(int(arg))
