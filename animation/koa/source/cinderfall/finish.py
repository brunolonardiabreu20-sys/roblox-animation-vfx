include('court')
include('stage')
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active
            sp.region_3d.view_perspective='CAMERA'
            sp.region_3d.view_camera_zoom=8
            sp.region_3d.view_distance=13
            sp.region_3d.view_location=(0,0,2.7)
            sp.overlay.show_overlays=False
            sp.shading.type='SOLID'
            sp.shading.color_type='MATERIAL'
            sp.shading.light='FLAT'
            sp.shading.show_specular_highlight=False
            sp.shading.show_cavity=True
            sp.shading.cavity_type='SCREEN'
            sp.shading.curvature_ridge_factor=.61
            sp.shading.curvature_valley_factor=1.21
sc.frame_set(1)
print('Ready',len(bpy.data.objects),'objects',len(bpy.data.actions),'actions',flush=True)
