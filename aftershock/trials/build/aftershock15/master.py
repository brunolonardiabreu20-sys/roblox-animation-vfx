"""Single Blender timeline, original individual shots remain independently editable."""
import bpy,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import studio as st
from take import *
p=OUT/'Aftershock-15.blend'
def compile_master():
    st.init(8);st.stage(8);st.bloom()
    sc=st.sc
    sc.name='Aftershock | Fifteen trials'
    sc.render.filepath='//renders/Trials_'
    sc.frame_start=1;sc.frame_end=1800
    sc.render.fps=24
    cams=[]
    for i in range(1,16):
        start=1+(i-1)*120
        mark=f'{i:02d}  {NAMES[i]}'
        group=st.group(mark)
        with bpy.data.libraries.load(str(OUT/(slug(i)+'.blend')),link=False) as (src,dst):
            dst.collections=[c for c in src.collections if c.startswith(('FX','CAM'))]
        assert len(dst.collections)==3
        camera=None
        for col in dst.collections:
            group.children.link(col)
            col.name=f'{i:02d}_'+col.name.split('.')[0]
            for ob in col.objects:
                ob.name=f'{i:02d}_'+ob.name
                if ob.type=='CAMERA':camera=ob
                act=ob.animation_data.action
                for curve in act.layers[0].strips[0].channelbags[0].fcurves:
                    hide=curve.data_path in ('hide_render','hide_viewport')
                    if start!=1:
                        pts=curve.keyframe_points
                        buf=[0.0]*(2*len(pts))
                        pts.foreach_get('co',buf)
                        for j in range(0,len(buf),2):buf[j]+=start-1
                        pts.foreach_set('co',buf)
                    if hide:
                        for f in (start-1,start+120):
                            key=curve.keyframe_points.insert(f,1.,options={'FAST'})
                            key.interpolation='CONSTANT'
                    curve.update()
        assert camera is not None
        sc.timeline_markers.new(mark,frame=start).camera=camera
        cams.append(camera)
        print('CUT',start,mark,flush=True)
    sc.camera=cams[0]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=5
                v.region_3d.view_location=(0,0,2.6)
                v.region_3d.view_distance=17
                v.overlay.show_overlays=False
                v.shading.type='SOLID'
                v.shading.color_type='MATERIAL'
                v.shading.light='STUDIO'
                v.shading.show_specular_highlight=False
    sc.frame_set(1)
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(p),compress=True)
def verify():
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=True,use_scripts=False)
    sc=bpy.context.scene
    assert len(sc.timeline_markers)==15 and len(bpy.data.libraries)==0
    actors=[o for o in sc.objects if 'track' in o]
    assert len(actors)==7723
    peaks=json.loads((ROOT/'studio-qa.json').read_text())['checks'][:15]
    report=[]
    for i in range(1,16):
        data=json.loads((ROOT/'cache'/f'{i}.json').read_text())
        for f in (0,data['peak'],119):
            frame=1+(i-1)*120+f
            sc.frame_set(frame)
            on=[o for o in actors if not o.hide_render]
            assert all(not o.hide_viewport and o.name.startswith(f'{i:02d}_') for o in on),(i,f,[o.name for o in on if not o.name.startswith(f'{i:02d}_')][:10])
            assert sc.camera.name.startswith(f'{i:02d}_'),(i,f,sc.camera.name)
            if f==data['peak']:assert len(on)==peaks[i-1],(i,len(on),peaks[i-1])
            report.append([i,frame,len(on),sc.camera.name])
        print('CHECKED',i,flush=True)
    (ROOT/'master.json').write_text(json.dumps(report))
    print('PASS 45 checks plus all 15 cut cameras',flush=True)
if 'check' not in st.args:compile_master()
verify()