"""Offline release consistency check. Python 3.11+, standard library only."""
import base64
import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
BUILD = ROOT / "build" / "aftershock15"
OUT = ROOT / "outputs" / "Aftershock15"


def expect(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_atlas():
    place = ET.parse(BASE / "Aftershock.rbxlx")
    scripts = {}
    for item in place.iter("Item"):
        props = item.find("Properties")
        if props is not None and props.find("ProtectedString") is not None:
            scripts[props.findtext("string")] = props.findtext("ProtectedString")
    files = list((BASE / "src").glob("*.luau")) + [BASE.parent / "src" / "Ink.luau"]
    expect(len(files) == len(scripts) == 17, "Unexpected Atlas scripts")
    for path in files:
        actual = scripts[path.name.split(".")[0]]
        expect(actual == path.read_text(encoding="utf-8"), f"Rebuild Atlas after editing {path.name}")

    with (BASE / "presets.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expect(len(rows) == 1200, "Missing Atlas IDs")
    labels = []
    for key in ("shapes", "motions", "palettes"):
        group = re.search(r"Atlas\." + key + r"\s*=\s*\{([^}]+)\}", scripts["Atlas"])
        labels.append(re.findall(r'"([^"]+)"', group[1]))
    expect([len(group) for group in labels] == [5, 4, 4], "Unexpected mixer dimensions")
    families = [row["Effect"] for row in rows[::80]]
    expect(len(set(families)) == 15, "Missing or repeated Atlas family")
    for i, row in enumerate(rows):
        family, slot = divmod(i, 80)
        shape, rest = divmod(slot, 16)
        motion, palette = divmod(rest, 4)
        expected = [str(i + 1), families[family], labels[0][shape], labels[1][motion], labels[2][palette]]
        expect(list(row.values()) == expected, f"Wrong preset mapping at ID {i + 1}")
    print("Atlas matches 17 scripts and 1,200 ordered presets.")


def check_trials():
    subprocess.run([sys.executable, str(BUILD / "package.py"), "--check"], check=True)
    report = load(BUILD / "verify.json")
    studio = load(BUILD / "studio-qa.json")
    cuts = load(BUILD / "master.json")
    video = load(BUILD / "video.json")
    expect(report["ok"] and len(report["scenes"]) == 15, "Blender report incomplete")
    expect(studio["casts"] == 30 and studio["frames"] == 3630, "Studio report incomplete")
    expect(len(cuts) == 45 and len(video["chapters"]) == 15, "Missing cut or chapter")
    expect(digest(OUT / "Aftershock-15.mp4") == video["sha256"], "Review the new reel")
    for i, scene in enumerate(report["scenes"], 1):
        meta = load(BUILD / "cache" / f"{i}.json")
        data = BUILD / "cache" / f"{i}.b64"
        expect(scene["ok"] and scene["index"] == meta["index"] == i, f"Wrong shot {i}")
        expect(scene["frames"] == 121 and scene["file"] == meta["file"] + ".blend", f"Bad take {i}")
        expect(digest(data) == scene["cache_sha256"], f"Check track export {i}")
        expect(len(base64.b64decode(data.read_bytes(), validate=True)) == meta["bytes"], f"Bad stream {i}")
        expect(digest(OUT / scene["file"]) == scene["blend_sha256"], f"Run verify_tracks.py for shot {i}")
        expect((OUT / "Clips" / (meta["file"] + ".mp4")).stat().st_size > 0, f"Missing clip {i}")
        expect(video["chapters"][i-1]["tags"]["title"] == meta["title"], f"Chapter {i}")
        hero = scene["markers"]["Hero"]
        expect(hero["frame"] == meta["peak"] + 1, f"Wrong hero frame {i}")
        for offset, tier in [(0, "full"), (15, "lite")]:
            expect(studio["checks"][offset+i-1] == hero[tier], f"Studio peak {i} {tier}")
        for j, frame in enumerate([1, hero["frame"], 120]):
            shot, at, visible, camera = cuts[3*(i-1)+j]
            expect(shot == i and at == 120*(i-1)+frame and camera.startswith(f"{i:02}_"), f"Cut {i}")
            if j == 1:
                expect(visible == hero["full"], f"Master peak {i}")
    for line in (ROOT / "media.sha256").read_text(encoding="utf8").splitlines():
        checksum, name = line.split("  ", 1)
        expect(digest(OUT / name) == checksum, f"Asset changed: {name}")
    print("Trials matches 15 clips, 15 scenes, 45 cut checks and 30 recorded Studio peaks.")


if __name__ == "__main__":
    check_atlas()
    check_trials()
