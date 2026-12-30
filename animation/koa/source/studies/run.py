"""Build one of the fifteen studies in a clean background session."""

from pathlib import Path

base = Path(__file__).resolve().parent


def one(num):
    ns = dict(__name__='koa_scene', __file__=str(base / 'run.py'), NUM=num)
    for file in ['base','rig']:
        exec(compile((base/(file+'.py')).read_text(encoding='utf-8-sig'),file+'.py','exec'),ns)
    tag='creatures' if num in [1,4,9,15] else 'combat' if num in [6,8,11,13] else 'parkour' if num in [2,7,10,14] else 'flight'
    ns['include'](tag)
    ns[tag](num)
    sc=ns['sc'];bpy=ns['bpy']
    sc.frame_set(1)
    if num==10:
        pet=bpy.data.objects['CHIME • Moon hare']
        toes=[o for o in bpy.data.objects if o.name.startswith(('Little foot','Little pad'))]
        lift={}
        for f in range(1,sc.frame_end+2):
            sc.frame_set(f)
            dg=bpy.context.evaluated_depsgraph_get()
            low=min((o.matrix_world@v.co).z for part in toes for o in [part.evaluated_get(dg)] for v in o.data.vertices)
            if low<0:lift[f]=(pet.location.x,pet.location.y,pet.location.z-low)
        for f,loc in lift.items():
            pet.location=loc
            pet.keyframe_insert(data_path='location',frame=f)
        sc.frame_set(1)
    if num==4:
        for obj in bpy.data.objects:
            if not obj.animation_data:continue
            for field in ('location','rotation_quaternion' if obj.rotation_mode=='QUATERNION' else 'rotation_euler','scale'):
                obj.keyframe_insert(data_path=field,frame=sc.frame_end+1)
        sc.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces.active;rv=sp.region_3d
                rv.view_perspective='CAMERA';rv.view_camera_zoom=8;rv.view_distance=13;rv.view_location=(0,0,2.7)
                sp.overlay.show_overlays=False
                sh=sp.shading;sh.type='SOLID';sh.color_type='MATERIAL';sh.light='FLAT'
                sh.show_specular_highlight=False;sh.show_cavity=True
                sh.cavity_type='SCREEN';sh.curvature_ridge_factor=.61;sh.curvature_valley_factor=1.21
    markers=sorted((m.frame,m.name) for m in sc.timeline_markers)
    msg=sc.name+'    /    MOTION STUDIES\n\nSpace   Play or pause\nF12   Render the current pose with rim lighting\nNumpad 0   Toggle camera\n\n24 fps   /   '+str(sc.frame_end)+' frames\n\n'
    msg+='\n'.join([f'{f:03}    {n}' for f,n in markers])
    msg+='\n\nThis self-contained study uses keyed object transforms.\nEdit the named controls under the scene collections.\nThe camera is animated. The solid preview uses simple lighting.\n'
    bpy.data.texts.new('READ ME • shot notes').write(msg)
