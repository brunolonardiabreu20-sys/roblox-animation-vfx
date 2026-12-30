"""Rebuild Cinderfall and Koa’s fifteen studies without external assets."""

import argparse
from pathlib import Path
from runpy import run_path
import sys

import bpy


SOURCE = Path(__file__).resolve().parent
SCENES = ("Cinderfall", *(f"{n:02d}" for n in range(1, 16)))


def scene_key(raw):
    if raw.lower() == "cinderfall":
        return "Cinderfall"
    if raw.isascii() and raw.isdigit() and 1 <= int(raw) <= 15:
        return f"{int(raw):02d}"
    raise argparse.ArgumentTypeError("Choose Cinderfall or a study from 01 to 15.")


def main():
    if not bpy.app.background:
        raise RuntimeError("Run build.py in Blender background mode.")
    if bpy.app.version < (5, 2, 0):
        raise RuntimeError("These scripts require Blender 5.2.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="New destination directory")
    parser.add_argument("scenes", nargs="*", type=scene_key, help="Default is every scene")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    keys = list(dict.fromkeys(args.scenes or SCENES))
    out = args.output.expanduser().absolute()
    out.mkdir(parents=True, exist_ok=False)
    studies = run_path(str(SOURCE / "studies" / "run.py"))
    for key in keys:
        destination = out / (key + ".blend")
        if key == "Cinderfall":
            run_path(str(SOURCE / "cinderfall" / "main.py"), run_name="koa_scene")
        else:
            studies["one"](int(key))

        scene = bpy.context.scene
        if scene.camera is None or not scene.timeline_markers or scene.frame_end <= 1:
            raise RuntimeError(f"Incomplete scene {key}")
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        result = bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)
        if "FINISHED" not in result or not destination.is_file():
            raise RuntimeError(f"Save failed for {key}")
        print(f"Saved {destination}  /  {scene.frame_end} frames at {scene.render.fps} fps",
              flush=True)


if __name__ == "__main__":
    main()
