# Animated light spill on slate and gold using the same world-space
# impact point as the particles. No image dependencies or light cache.
for m in bpy.data.materials:
    if not m.name.startswith('Court • ') or not any(x in m.name for x in ['slate','bronze','gold','gilded','grout']):continue
    tree=m.node_tree
    nodes=tree.nodes
    L=tree.links.new
    em=next(n for n in nodes if n.type=='EMISSION')
    def node(t,x,y):
        n=nodes.new(t);n.location=(x,y);return n
    geo=node('ShaderNodeNewGeometry',-1130,-30)
    dis=node('ShaderNodeVectorMath',-923,-30);dis.operation='DISTANCE'
    dis.inputs[1].default_value=origin
    L(geo.outputs['Position'],dis.inputs[0])
    fo=node('ShaderNodeMapRange',-707,-30)
    fo.interpolation_type='SMOOTHERSTEP'
    fo.inputs['From Max'].default_value=4.52;fo.inputs['To Min'].default_value=1.
    fo.inputs['To Max'].default_value=0.
    L(dis.outputs[1],fo.inputs[0])
    lum=node('ShaderNodeMath',-499,-30);lum.operation='MULTIPLY'
    for f,v in [(1,0),(68,0),(70,.055),(72,1.57),(73,1.16),(75,.673),(81,.272),(89,.067),(100,0),(145,0)]:
        lum.inputs[1].default_value=v
        lum.inputs[1].keyframe_insert(data_path='default_value',frame=f)
    L(fo.outputs[0],lum.inputs[0])
    tint=node('ShaderNodeVectorMath',-299,-30);tint.operation='SCALE'
    tint.inputs[0].default_value=(1.,.27,.046)
    L(lum.outputs[0],tint.inputs[3])
    add=node('ShaderNodeVectorMath',-88,-30);add.operation='ADD'
    add.inputs[0].default_value=em.inputs[0].default_value[:3]
    L(tint.outputs[0],add.inputs[1]);L(add.outputs[0],em.inputs[0])
bpy.data.texts.new('READ ME • Cinderfall').write("""CINDERFALL   /   Koa and the Sunbreaker
A Blender action study.  30 fps   •   144 frames   •   4.8 seconds

SPACE to play.  Numpad 0 toggles the shot camera.
F12 renders a frame with warm rim light, the floor flash and bloom.
The solid preview uses simpler lighting for quick playback.
For the full timing use the companion movie, Cinderfall.mp4.

01    Pose controls live under MASTER in the Outliner. Turn overlays
      on with Shift Alt Z on the default keymap, or use the overlapping
      circles at the top right. The named empties drive rigid pieces.
      The motion is keyed every frame. Edit a range with proportional
      editing in the Graph Editor. Eyelids are keyed on the eye pieces.
02    The hammer has a separate grip control. Move the paw with it.
03    The golden sweep and turquoise echo use animated shape keys.
      These are baked to the original swing. If you retime the hammer,
      retime the strips, lights and sparks too.
04    Camera choreography and contact shadows.
05    Twilight court with an impact flash in the slate materials.
06    Layered scenery built for this camera angle.

30 coil  /  36 lift  /  53 apex  /  69 plant  /  72 strike
98 gather  /  111 return  /  128 settle  /  145 repeats 1

This is an original, self-contained Blender scene with object animation.
It uses no external add-ons, textures, audio or linked assets.
""")
