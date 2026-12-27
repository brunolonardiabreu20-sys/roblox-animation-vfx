"""Read-only Blender 5.2 check of an existing bake against its Studio take.

blender -b -t 3 --factory-startup Sable.blend --python-exit-code 1 --python blender/check_blend.py -- blender/take.json
"""

import json
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector


def cframe(row):
    x, y, z, *r = row
    return Matrix(((*r[:3], x), (*r[3:6], y), (*r[6:], z), (0, 0, 0, 1)))


def check(take):
    scene = bpy.context.scene
    frames, parts = take["frames"], take["parts"]
    assert scene.frame_start == 1 and scene.frame_end == len(frames)
    assert scene.render.fps / scene.render.fps_base == take["fps"]
    assert {m.name: m.frame for m in scene.timeline_markers} == take["markers"]
    assert len({p["name"] for p in parts}) == len(parts)

    groups = {p["group"] for p in parts}
    controls = {g: scene.objects["CTRL | " + g] for g in groups}
    for ctrl in controls.values():
        action = ctrl.animation_data.action
        curves = action.layers[0].strips[0].channelbags[0].fcurves
        assert len(curves) == 7 and ctrl.rotation_mode == "QUATERNION", ctrl.name
        for curve in curves:
            assert len(curve.keyframe_points) == len(frames), ctrl.name
            for n, key in enumerate(curve.keyframe_points, 1):
                assert key.co.x == n and key.interpolation == "LINEAR", (ctrl.name, n)

    meshes = []
    for p in parts:
        obj = scene.objects[p["name"]]
        assert obj.type == "MESH" and obj.parent == controls[p["group"]], obj.name
        sx, sy, sz = p["size"]
        bounds = [Vector((*pt, 1)) for pt in obj.bound_box]
        for k, size in enumerate((sx, sz, sy)):
            assert abs(max(pt[k] for pt in bounds) - size / 2) < 1e-4, obj.name
            assert abs(min(pt[k] for pt in bounds) + size / 2) < 1e-4, obj.name
        meshes.append((obj, p["group"], cframe(p["localCF"]), bounds))

    # Convert Blender world matrices back to Roblox coordinates. Compute
    # the expected world transform directly in the source coordinate system.
    to_studio = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))
    to_blender = to_studio.transposed()
    previous = {}
    worst_position = worst_basis = 0.0
    min_margin = 1.0
    for n, frame in enumerate(frames, 1):
        scene.frame_set(n)
        world = {g: cframe(frame[g]) for g in groups}
        cam = scene.camera
        r = scene.render
        projection = cam.calc_matrix_camera(
            bpy.context.evaluated_depsgraph_get(), x=r.resolution_x, y=r.resolution_y,
            scale_x=r.pixel_aspect_x, scale_y=r.pixel_aspect_y) @ cam.matrix_world.inverted()
        for g, ctrl in controls.items():
            q = ctrl.rotation_quaternion.copy()
            assert q.dot(previous.get(g, q)) >= 0, (g, n, "quaternion reversal")
            previous[g] = q
        for obj, g, local, corners in meshes:
            expected = world[g] @ local
            observed = to_studio @ obj.matrix_world @ to_blender
            delta = observed - expected
            position = delta.translation.length
            basis = max(abs(v) for row in delta.to_3x3() for v in row)
            assert position < 1e-4 and basis < 1e-4, (obj.name, n, position, basis)
            worst_position = max(worst_position, position)
            worst_basis = max(worst_basis, basis)
            clip = projection @ obj.matrix_world
            for corner in corners:
                x, y, z, w = clip @ corner
                assert max(abs(x), abs(y), abs(z)) < w, (obj.name, n, "outside camera")
                min_margin = min(min_margin, (1 - max(abs(x), abs(y)) / w) / 2)

    print(f"PASS | {len(parts)} meshes x {len(frames)} frames = {len(parts)*len(frames)} poses")
    print(f"{len(controls)} controls, {len(scene.timeline_markers)} markers, {r.fps} fps")
    print(f"Max position error {worst_position:.8g} studs, max basis error {worst_basis:.8g}")
    print(f"Minimum camera margin {min_margin:.2%} across mesh bounding boxes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable Python assertions during verification")
    path, = sys.argv[sys.argv.index("--") + 1:]
    check(json.loads(Path(path).read_text(encoding="utf-8-sig")))
