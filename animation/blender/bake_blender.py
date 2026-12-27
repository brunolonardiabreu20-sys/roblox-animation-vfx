"""Bake a Studio pose sample into an editable Blender 5.2 scene.

blender -b -t 3 --factory-startup --python-exit-code 1 --python bake_blender.py -- take.json take.blend

The input has fps, parts, frames and optional one-based markers. Each frame
maps group names to CFrame:GetComponents() arrays. Parts carry a localCF.
Every part has a unique name, a group, a shape, RGB fractions, size and neon.
Each group's first component supplies the pivot of its animated empty.
"""

import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector


# Roblox (x, y, z) -> Blender (x, -z, y), with one Blender unit per stud.
BASIS = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
INVERSE = BASIS.transposed()


def pose(row):
    if len(row) != 12 or not all(math.isfinite(v) for v in row):
        raise ValueError("Expected a position plus a row-major 3x3 rotation")
    rot = Matrix((row[3:6], row[6:9], row[9:12]))
    mat = (BASIS @ rot @ INVERSE).to_4x4()
    mat.translation = BASIS @ Vector(row[:3])
    return mat


def geometry(part):
    mesh = bpy.data.meshes.new(part["name"])
    bm = bmesh.new()
    kind = part["shape"]
    if kind == "Block":
        bmesh.ops.create_cube(bm, size=1)
    elif kind == "Ball":
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=0.5)
        for face in bm.faces:
            face.smooth = True
    elif kind == "Cylinder":
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.5,
                              radius2=0.5, depth=1,
                              matrix=Matrix.Rotation(math.pi / 2, 4, "Y"))
        for face in bm.faces:
            face.smooth = len(face.verts) == 4
    elif kind == "Wedge":
        # Vertical face at Roblox +Z, sloping down toward -Z.
        verts = [bm.verts.new((x, y, z)) for x in (-0.5, 0.5)
                 for y, z in ((-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5))]
        for face in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1),
                     (1, 4, 5, 2), (2, 5, 3, 0)):
            bm.faces.new([verts[i] for i in face])
    else:
        raise ValueError(f"Unsupported shape {kind!r}")
    bm.transform((BASIS @ Matrix.Diagonal(Vector(part["size"]))).to_4x4())
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return mesh


def material(rgb, glow=False):
    name = ("Glow " if glow else "Paint ") + "".join(f"{round(v*255):02X}" for v in rgb)
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    color = tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
                  for v in rgb) + (1.0,)
    mat.diffuse_color = color
    inputs = mat.node_tree.nodes["Principled BSDF"].inputs
    inputs["Base Color"].default_value = color
    inputs["Roughness"].default_value = 0.42
    if glow:
        inputs["Emission Color"].default_value = color
        inputs["Emission Strength"].default_value = 2.4
    return mat


def animate(obj, matrices):
    obj.rotation_mode = "QUATERNION"
    positions, quats = [], []
    for mat in matrices:
        q = mat.to_quaternion()
        if quats and q.dot(quats[-1]) < 0:
            q.negate()
        positions.append(mat.translation)
        quats.append(q)
    action = bpy.data.actions.new("Motion | " + obj.name)
    obj.animation_data_create().action = action
    for path, samples in (("location", positions), ("rotation_quaternion", quats)):
        for axis in range(len(samples[0])):
            curve = action.fcurve_ensure_for_datablock(obj, path, index=axis)
            points = curve.keyframe_points
            points.add(len(samples))
            for frame, (pt, sample) in enumerate(zip(points, samples), 1):
                pt.co = frame, sample[axis]
                pt.interpolation = "LINEAR"
            curve.update()


def collection(parent, name):
    col = bpy.data.collections.new(name)
    parent.children.link(col)
    return col


def add(col, name, data=None):
    obj = bpy.data.objects.new(name, data)
    col.objects.link(obj)
    return obj


def preview(scene, lo, hi):
    col = collection(scene.collection, "Preview studio")
    center = (lo + hi) * 0.5
    span = hi - lo
    length = max(1.0, span.length)
    cam = add(col, "Preview", bpy.data.cameras.new("Preview"))
    cam.location = center + Vector((0, -2.2, 0.32)) * length
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 1.18 * max(span.x, (span.z + 0.146 * span.y) * 16/9)
    cam.data.clip_end = 10 * length
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    scene.world = bpy.data.worlds.new("Midnight")
    scene.world.color = (0.027, 0.042, 0.078)
    floor = add(col, "Stage", geometry(dict(name="Stage", shape="Block",
                                            size=[10 * length, 0.08, 10 * length])))
    floor.location = (center.x, center.y, lo.z - 0.045)
    floor.data.materials.append(material((0.105, 0.136, 0.215)))
    floor.hide_select = True
    for name, offset, tint, power in (
        ("Key", (-0.65, -0.85, 1.0), (1, 0.84, 0.73), 29),
        ("Fill", (0.7, -0.65, 0.5), (0.52, 0.74, 1), 15),
        ("Rim", (0.1, 0.65, 0.65), (0.38, 0.66, 1), 34),
    ):
        light = add(col, name, bpy.data.lights.new(name, type="AREA"))
        light.location = center + Vector(offset) * length
        light.rotation_euler = (center - light.location).to_track_quat("-Z", "Y").to_euler()
        light.data.energy = power * length**2
        light.data.color = tint
        light.data.size = 0.65 * length
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.overlay.show_overlays = False
                space.shading.color_type = "MATERIAL"
                space.region_3d.view_location = center
                space.region_3d.view_distance = length
                space.region_3d.view_perspective = "CAMERA"


def bake(take, output):
    parts, frames = take["parts"], take["frames"]
    if not parts or not frames or any(any(p['group'] not in row for p in parts) for row in frames):
        raise ValueError("Each frame must contain one transform per group")
    if len(set(p["name"] for p in parts)) != len(parts):
        raise ValueError("Every part needs a unique name")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start, scene.frame_end = 1, len(frames)
    scene.render.fps = int(take["fps"])
    for label, frame in take.get("markers", {}).items():
        scene.timeline_markers.new(label, frame=frame)
    character = collection(scene.collection, "Character")
    groups = {}
    lo = Vector((1e20,) * 3)
    hi = -lo
    independent = []
    for i, part in enumerate(parts):
        group = part["group"]
        seq = [pose(row[group]) @ pose(part['localCF']) for row in frames]
        if group not in groups:
            col = collection(character, group)
            root = add(col, "CTRL | " + group)
            root.empty_display_type = "PLAIN_AXES"
            root.empty_display_size = 0.18
            animate(root, seq)
            groups[group] = col, root, [m.inverted() for m in seq]
        col, root, inv = groups[group]
        obj = add(col, part["name"], geometry(part))
        obj.data.materials.append(material(part["color"], part.get("neon", False)))
        obj.parent = root
        relative = [a @ b for a, b in zip(inv, seq)]
        obj.matrix_basis = relative[0]
        # Preserve genuine secondary motion without duplicating rigid keys.
        if any(any(abs(v) > 0.001 for row in mat - relative[0] for v in row)
               for mat in relative[1:]):
            animate(obj, relative)
            independent.append(obj.name)
        # Transform the local box extents to fit all poses in the camera.
        sx, sy, sz = part["size"]
        extent = Vector((sx, sz, sy)) * 0.5
        for mat in seq:
            for j in range(3):
                d = sum(abs(mat[j][k]) * extent[k] for k in range(3))
                lo[j] = min(lo[j], mat[j][3] - d)
                hi[j] = max(hi[j], mat[j][3] + d)
    preview(scene, lo, hi)
    scene.frame_set(1)
    bpy.context.preferences.filepaths.save_version = 0
    result = bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    if "FINISHED" not in result:
        raise RuntimeError("Blender did not save the scene")
    print(f"Baked {len(frames)} frames, {len(parts)} parts and {len(groups)} groups.")
    if independent:
        print("Additional local motion tracks:", independent)


if __name__ == "__main__":
    if not bpy.app.background or "--" not in sys.argv:
        raise SystemExit("Run in background mode with -- input.json output.blend")
    source, target = [Path(p).resolve() for p in sys.argv[sys.argv.index("--") + 1:]]
    if target.suffix.lower() != ".blend" or source == target:
        raise ValueError("Supply a separate .blend output path")
    bake(json.loads(source.read_text(encoding="utf-8-sig")), target)
