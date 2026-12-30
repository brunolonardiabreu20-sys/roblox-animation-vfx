"""Measure contacts in studies 02, 07, 10 and 14 at integer frames.

Gaps are in Blender units. Visibility uses sample rays. Surface intersections
exclude tests for containment and motion between integer frames.
"""

import argparse
from pathlib import Path
import bpy, math, json, sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def ranges(values):
    result=[]
    for x in sorted(set(values)):
        if not result or result[-1][1]!=x-1:result.append([x,x])
        else:result[-1][1]=x
    return result
def minimum(seq):
    v,f=min((v,f) for f,v in seq)
    return [round(v,7),f]
def check(num, path, report):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    objs=sc.objects
    hero=[o for o in objs if o.type=='MESH' and o.users_collection[0].name.startswith('01 ')]
    assert hero
    boots=[objs['Tabi • sole'],objs['Tabi • sole.001']]
    petroot=objs.get('CHIME • Moon hare')
    petmesh=[o for o in petroot.children_recursive if o.type=='MESH'] if petroot else []
    if num in (10,14):assert petmesh
    beam=[o for o in objs if o.type=='MESH' and o.name.startswith('Crossbeam')]
    gate=[o for o in objs if o.type=='MESH' and o.name.startswith('Gate •')]
    if num==14:assert beam
    if num==10:assert gate
    sc.frame_set(1)
    dg=bpy.context.evaluated_depsgraph_get()
    geo={}
    for o in set(hero+boots+petmesh+beam+gate):
        ev=o.evaluated_get(dg)
        d=ev.data
        geo[o]=([v.co.copy() for v in d.vertices],[tuple(p.vertices) for p in d.polygons],[Vector(x) for x in ev.bound_box])
    def verts(o):
        mat=o.matrix_world.copy()
        return [mat@v for v in geo[o][0]]
    def bounds(o):
        mat=o.matrix_world.copy()
        pts=[mat@v for v in geo[o][2]]
        return tuple((min(ns),max(ns)) for ns in zip(*pts))
    def collide(left,right):
        if not left or not right:return []
        leftbounds=[(o,bounds(o)) for o in left]
        rightbounds=[(o,bounds(o)) for o in right]
        clip=[(min(q[axis][0] for o,q in rightbounds),max(q[axis][1] for o,q in rightbounds)) for axis in range(3)]
        bvh={}
        def tree(o):
            if o not in bvh:bvh[o]=BVHTree.FromPolygons(verts(o),geo[o][1])
            return bvh[o]
        def test(u,v):
            return all(x<=w and z<=y for (x,y),(z,w) in zip(u,v))
        return [(a.name,b.name) for a,la in leftbounds if test(la,clip) for b,rb in rightbounds if test(la,rb) and tree(a).overlap(tree(b))]
    def visibility(pet,camera):
        mat=camera.calc_matrix_camera(dg,x=sc.render.resolution_x,y=sc.render.resolution_y)@camera.matrix_world.inverted()
        # Check the projected bounds of the evaluated pet meshes.
        margin=1.
        for o in petmesh:
            pmat=mat@o.matrix_world
            for p in geo[o][0]:
                q=pmat@p.to_4d()
                margin=min(margin,.5*(1-max(abs(q.x),abs(q.y))/q.w))
        origin=camera.matrix_world.translation
        targets=[pet.matrix_world@Vector((0,y,z)) for y in (-.414,0,.414) for z in (-.297,0,.279)]
        targets.extend(o.matrix_world.translation for o in petmesh if o.name.startswith('Chime • pupil'))
        hit=0
        for goal in targets:
            d=(goal-origin).normalized()
            ray=sc.ray_cast(dg,origin,d)
            if ray[0] and ray[4].original in petmesh:hit+=1
        return margin,hit
    def record(d,f,hits):
        for a,b in hits:d.setdefault(a+' vs '+b,[]).append(f)
    def compress(d):return {k:ranges(v) for k,v in d.items()}
    floor=[];sole={};edge=[];wall=[];motion={};margin=[];hits=[];gap=[]
    petinter={};beaminter={};gateinter={};propinter={};catch=[]
    print(f'Shot {num:02}: {sc.frame_end} frames / {len(hero)} character meshes / {len(petmesh)} pet meshes',flush=True)
    for f in range(1,sc.frame_end+1):
        sc.frame_set(f)
        feet=[verts(o) for o in boots]
        sole[f]=[o.matrix_world.translation.copy() for o in boots]
        floor.append((f,min(p.z for foot in feet for p in foot)))
        if num==2:
            edge.append((f,3.887-max(p.x for foot in feet for p in foot)))
            if f>=52:motion[f]=[objs[k].matrix_world.translation.copy() for k in ('Ribbon • 10','Tail • 08')]
        if num==7:wall.append((f,[3.08-max(p.x for p in boot) for boot in feet]))
        if petroot:
            m,v=visibility(petroot,sc.camera)
            margin.append((f,m));hits.append((f,v))
            delta=petroot.matrix_world.translation-objs['01 • Spine'].matrix_world.translation
            gap.append((f,math.hypot(delta.x,delta.y)))
            overlaps=collide(hero,petmesh)
            record(petinter,f,overlaps)
            if any(a.startswith(('Glove','Knuckle','Thumb')) for a,b in overlaps):catch.append(f)
            if num==10 and 27<=f<=83:
                record(gateinter,f,collide(petmesh,gate))
                record(propinter,f,collide(hero,gate))
        if num==14 and 14<=f<=81:record(beaminter,f,collide(hero,beam))
    summary=dict(shot=num,frames=sc.frame_end,sole_z_min_value_frame=minimum(floor))
    start={2:52,7:88,10:108,14:148}[num]
    summary['foot_lock_from']=start
    summary['max_locked_foot_drift']=round(max((sole[f][i]-sole[start][i]).length for f in range(start,sc.frame_end+1) for i in range(2)),7)
    if num==2:
        summary['min_roof_edge_clearance_frame']=minimum(edge)
        summary['skid_distance_x']=round(sole[52][0].x-sole[36][0].x,6)
        summary['max_ribbon_tail_excursion_after_lock']=[round(max((p[j]-motion[52][j]).length for p in motion.values()),5) for j in (0,1)]
    if wall:
        summary['touch_ranges_r_l']=[ranges(f for f,gaps in wall if abs(gaps[j])<1e-5) for j in (0,1)]
        summary['min_wall_gap_frame']=minimum((f,min(gaps)) for f,gaps in wall)
        summary['step_lock_drift']=[round(max((sole[f][i]-sole[start][i]).length for f in range(start,end+1)),7) for start,end,i in ((26,31,0),(36,41,1),(46,50,0))]
    if petroot:
        summary['least_pet_image_margin_frame']=minimum(margin)
        summary['fewest_pet_rays_of_11_frame']=minimum(hits)
        summary['frames_no_pet_ray']=ranges(f for f,v in hits if v==0)
        summary['min_pet_to_hip_horizontal_distance_frame']=minimum(gap)
        summary['pet_hero_surface_intersection_frames']=ranges(f for fs in petinter.values() for f in fs)
        summary['pet_gate_intersections']=compress(gateinter)
        summary['hero_gate_intersections']=compress(propinter)
        if num==14:
            summary['hero_beam_intersections']=compress(beaminter)
            summary['pet_hand_intersections']=ranges(catch)
    print('RESULT '+json.dumps(summary,ensure_ascii=False),flush=True)
    details=dict(summary=summary,pet_mesh_contacts=compress(petinter),ray_hits=hits,frame_margin=margin,wall_gaps=wall,sole_z=floor)
    with report.open("x", encoding="utf-8") as stream:
        json.dump(details, stream, ensure_ascii=False, indent=2)


def main():
    if not bpy.app.background:
        raise RuntimeError("Run contacts.py in Blender background mode.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Folder containing the studies")
    parser.add_argument("--output", required=True, type=Path, help="New report folder")
    parser.add_argument("studies", type=int, nargs="*", metavar="NUMBER")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    supported = (2, 7, 10, 14)
    paths = {}
    for num in args.studies or supported:
        if num not in supported:
            parser.error("Contact checks support 02, 07, 10 and 14.")
        path = args.input.expanduser().resolve() / f"{num:02}.blend"
        if not path.is_file():
            raise FileNotFoundError(path)
        paths[num] = path
    reports = args.output.expanduser().absolute()
    reports.mkdir(parents=True, exist_ok=False)
    for num, path in paths.items():
        check(num, path, reports / f"contacts{num:02}.json")


if __name__ == "__main__":
    main()
