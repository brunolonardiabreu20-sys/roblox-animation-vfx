"""Turn a Sable control animation into a separate, self-contained Studio place."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import bpy
from mathutils import Matrix

ROOT = Path(__file__).resolve().parent
BASIS = Matrix(((1,0,0,0), (0,0,1,0), (0,-1,0,0), (0,0,0,1)))


def cf(row):
    x, y, z, *r = row
    return Matrix(((*r[:3], x), (*r[3:6], y), (*r[6:], z), (0, 0, 0, 1)))


def sample(scene, take):
    if (scene.frame_start, scene.frame_end) != (1, 120) or scene.render.fps / scene.render.fps_base != 30:
        raise ValueError("The Sable player expects frames 1 through 120 at 30 fps")
    offsets = {}
    for part in take["parts"]:
        offsets.setdefault(part["group"], cf(part["localCF"]).inverted())
    rows = []
    for n in range(1, 121):
        scene.frame_set(n)
        row = []
        for group, offset in offsets.items():
            obj = scene.objects["CTRL | " + group]
            m = BASIS @ obj.matrix_world @ BASIS.transposed() @ offset
            if max(abs(a-b) for row1,row2 in zip(m.to_3x3().transposed() @ m.to_3x3(), Matrix.Identity(3)) for a,b in zip(row1,row2)) > 1e-4 or abs(m.determinant()-1) > 1e-4:
                raise ValueError(f"{obj.name} has scaling or shear at frame {n}")
            values = [*m.translation, *(v for r in m.to_3x3() for v in r)]
            if not all(abs(v) < 1000 for v in values):
                raise ValueError(f"Out-of-range transform at {group}, frame {n}")
            row.append(group+"=C("+",".join(f"{v:.7g}" for v in values)+")")
        rows.append("{"+",".join(row)+"}")
    return "local poses={\n"+",\n".join(rows)+"\n}\n"+"""
function Ronin.solve(t)
    t %= Motion.frames
    local i=math.floor(t)
    local a,b=poses[i+1],poses[(i+1)%Motion.frames+1]
    local p={}
    for name,cf in a do p[name]=cf:Lerp(b[name],t-i) end
    return p
end
"""


def export(output):
    if output.exists() or output.suffix.lower() != ".rbxlx":
        raise ValueError("Choose a new .rbxlx output path")
    take = json.loads((ROOT / "take.json").read_text(encoding="utf8"))
    tree = ET.parse(ROOT.parent / "Sable.rbxlx")
    scene = bpy.context.scene
    source = tree.find(".//Item[@referent='Ronin']/Properties/ProtectedString")
    start = source.text.index("function Ronin.solve(t)")
    end = source.text.index("function Ronin.new(parent)")
    source.text = source.text[:start]+sample(scene, take)+source.text[end:]
    cues = [scene.timeline_markers[name].frame-1 for name in ("Cut", "Lift", "Break")]
    if not 0 <= cues[0] < cues[1] < cues[2] < 120:
        raise ValueError("Keep Cut, Lift and Break in this order, within the clip")
    motion = tree.find(".//Item[@referent='Choreography']/Properties/ProtectedString")
    motion.text = "return {frames=120,hits={"+",".join(map(str, cues))+"}}\n"
    with output.open("xb") as stream:
        tree.write(stream, encoding="utf-8", xml_declaration=False)
    print("Wrote", output, "with Studio hits", cues)


if __name__ == "__main__":
    if not bpy.app.background or "--" not in sys.argv:
        raise SystemExit("Run Blender in background mode with -- new-place.rbxlx")
    export(Path(sys.argv[sys.argv.index("--")+1]).resolve())
