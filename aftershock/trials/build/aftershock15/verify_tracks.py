"""Verify the saved .blend files against the game cache, without rebuilding.

Run with blender -b --factory-startup --python-exit-code 1 -P verify_tracks.py
The only output on disk is verify.json, in the same folder as this script.
"""
import base64
import hashlib
import json
import math
from pathlib import Path
import struct
import traceback

import bpy


HERE = Path(__file__).resolve().parent
CACHE = HERE / 'cache'
DELIVERY = HERE.parents[1] / 'outputs' / 'Aftershock15'
KINDS = ('box', 'ball', 'gem', 'rod', 'wedge', 'cone', 'rock')
SAMPLE = struct.Struct('<B10h')
N = 121
TOLERANCE = .003


def require(condition, description):
    if not condition:
        raise ValueError(description)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unpack_tracks(raw):
    """Parse the little-endian stream independently, including all gaps."""
    offset = 0
    tracks = []
    key_count = 0
    while offset < len(raw):
        kind, glow, lite, length = raw[offset:offset + 4]
        offset += 4
        label = raw[offset:offset + length].decode('utf8')
        offset += length
        color = raw[offset:offset + 3].hex().upper()
        offset += 3
        span_count = raw[offset]
        offset += 1
        require(lite in (0, 1) and span_count > 0, ('bad track header', label))
        samples = [None] * N
        prior_end = -1
        for _ in range(span_count):
            count = raw[offset]
            offset += 1
            require(count > 0, ('empty span', label))
            last = None
            for _ in range(count):
                frame, *values = SAMPLE.unpack_from(raw, offset)
                offset += SAMPLE.size
                key_count += 1
                require(prior_end < frame < N, ('bad frame', label, frame))
                data = tuple(x/(800 if j < 6 else 32760) for j, x in enumerate(values))
                if last is not None:
                    # Each Blender component curve uses linear interpolation.
                    for h in range(prior_end + 1, frame):
                        t = (h - prior_end)/(frame - prior_end)
                        samples[h] = tuple(a + (b-a)*t for a, b in zip(last, data))
                samples[frame] = data
                last = data
                prior_end = frame
        tracks.append((label, KINDS[kind], bool(lite), color, glow, samples))
    require(offset == len(raw), 'truncated cache')
    return tracks, key_count


def max_error(a, b):
    return max(abs(x-y) for x, y in zip(a, b))


def quat_error(a, b):
    # Compare normalized orientations. Both q and -q describe the same rotation.
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(x*x for x in b))
    if sum(x*y for x, y in zip(a, b)) < 0:
        nb *= -1
    return max(abs(x/na-y/nb) for x, y in zip(a, b))


def verify(i, result):
    meta = json.loads((CACHE / f'{i}.json').read_text(encoding='utf8'))
    src = CACHE / f'{i}.b64'
    files = list(DELIVERY.glob(f'{i:02d}-*.blend'))
    require(len(files) == 1 and files[0].stem == meta['file'] and i == meta['index'],
            ('file identity', i, files, meta['file']))
    path = files[0]
    result.update(file=path.name, blend_sha256=digest(path), cache_sha256=digest(src))
    raw = base64.b64decode(src.read_bytes(), validate=True)
    require(len(raw) == meta['bytes'], 'cache byte count')
    tracks, keys = unpack_tracks(raw)
    require(keys == meta['keys'], 'cache key count')
    lite = sum(row[2] for row in tracks)
    require((len(tracks), lite) == (meta['full'], meta['lite']), 'cache membership')
    result.update(full_tracks=len(tracks), lite_tracks=lite, packed_keys=keys)
    status = bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    require('FINISHED' in status, 'open_mainfile failed')
    sc = bpy.context.scene
    require((sc.frame_start, sc.frame_end, sc.render.fps, sc.render.fps_base)
            == (1, N, 24, 1), 'timeline mismatch')
    require(sc.camera and sc.camera.type == 'CAMERA', 'camera missing')
    require(sc.timeline_markers['Hero'].frame == meta['peak']+1, 'hero marker mismatch')
    primary = sc.collection.children['FX • Primary']
    secondary = sc.collection.children['FX • Full detail']
    for col in (primary, secondary):
        require(not col.hide_render and not col.hide_viewport, ('disabled collection', col.name))
        require(not bpy.context.view_layer.layer_collection.children[col.name].exclude,
                ('excluded collection', col.name))
    require(len(primary.objects) == lite, 'unexpected primary count')
    obs = sorted([*primary.objects, *secondary.objects], key=lambda ob: ob.name)
    require(len(obs) == len(tracks), 'unexpected full count')
    interpolation = {'transform': {}, 'visibility': {}}
    for j, (ob, track) in enumerate(zip(obs, tracks)):
        label, kind, is_primary, color, glow, _ = track
        require(ob.name.startswith(f'{j:04d}_') and ob['track'] == label,
                ('track identity', j, ob.name, label))
        require(tuple(ob.users_collection) == (primary if is_primary else secondary,),
                ('membership', j, ob.name))
        require(ob.type == 'MESH' and ob.data.name == 'SM_' + kind.title(),
                ('mesh', j, ob.data.name, kind))
        require(ob.active_material.name.startswith('M_' + color + '_'),
                ('color', j, ob.active_material.name, color))
        intensity = float(ob.active_material.name.split('_')[2])
        require(min(255, round(intensity*32)) == glow, ('glow', ob.name))
        require(ob.rotation_mode == 'QUATERNION' and ob.animation_data and ob.animation_data.action,
                ('action missing', ob.name))
        require(ob.parent is None and not ob.constraints, ('unexpected transform driver', ob.name))
        curves = ob.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
        for fc in curves:
            group = interpolation['visibility' if fc.data_path.startswith('hide_') else 'transform']
            first_key = fc.keyframe_points[0].interpolation
            group[first_key] = group.get(first_key, 0) + 1
    result['first_key_interpolation_by_curve'] = interpolation
    errors = []
    failures = 0
    maxima = [0., 0., 0.]
    counts = []
    samples = 0
    first, last = N, 0
    for f in range(N):
        sc.frame_set(f+1)
        graph = bpy.context.evaluated_depsgraph_get()
        onscreen, primary_count = 0, 0
        for ob, track in zip(obs, tracks):
            data = track[-1][f]
            hidden = data is None
            if ob.hide_viewport != hidden or ob.hide_render != hidden:
                failures += 1
                if len(errors) < 8:
                    errors.append(dict(frame=f+1, name=ob.name, expected_hidden=hidden,
                                       hide_render=ob.hide_render, hide_viewport=ob.hide_viewport))
            if hidden:
                continue
            samples += 1
            onscreen += 1
            primary_count += int(track[2])
            ev = ob.evaluated_get(graph)
            delta = (max_error(ev.location, data[:3]), max_error(ev.scale, data[3:6]),
                     quat_error(ev.rotation_quaternion, data[6:]))
            for j, x in enumerate(delta):
                maxima[j] = max(maxima[j], x)
            if any(not math.isfinite(x) or x > TOLERANCE for x in delta):
                failures += 1
                if len(errors) < 8:
                    errors.append(dict(frame=f+1, name=ob.name, transform_errors=delta))
        counts.append((onscreen, primary_count))
        if onscreen:
            first, last = min(first, f+1), max(last, f+1)
    require(samples >= keys and 0 < first <= last, 'missing active samples')
    result.update(frames=N, active_frames=[first, last],
                  visibility_samples=N*len(tracks), transform_samples=samples,
                  interpolated_samples=samples-keys,
                  max_error=dict(zip(['location', 'scale', 'normalized_quaternion'], maxima)),
                  # The counts are Full and Lite at each marked Blender frame.
                  markers={m.name: dict(frame=m.frame, full=counts[m.frame-1][0],
                                        lite=counts[m.frame-1][1]) for m in sc.timeline_markers},
                  failures=failures, examples=errors)
    require(digest(path) == result['blend_sha256'] and digest(src) == result['cache_sha256'],
            'input changed during verification')
    result['ok'] = failures == 0


def main():
    report = dict(blender=bpy.app.version_string, tolerance=TOLERANCE,
                  frame_index='Blender 1–121', scenes=[])
    for i in range(1, 16):
        result = dict(index=i, ok=False)
        report['scenes'].append(result)
        try:
            verify(i, result)
        except Exception:
            result['error'] = traceback.format_exc()
        print('VERIFY', i, result['ok'], result.get('transform_samples'),
              result.get('error', result.get('examples', [])[:1]), flush=True)
    report['ok'] = all(row['ok'] for row in report['scenes'])
    report['totals'] = {k: sum(row.get(k, 0) for row in report['scenes'])
                        for k in ('frames', 'full_tracks', 'lite_tracks', 'packed_keys',
                                  'visibility_samples', 'transform_samples', 'interpolated_samples')}
    (HERE / 'verify.json').write_text(json.dumps(report, indent=2), encoding='utf8')
    print('RESULT', report['ok'], report['totals'], flush=True)
    require(report['ok'], 'see verify.json for details')


if __name__ == '__main__':
    main()
