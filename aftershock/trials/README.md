# Aftershock Trials

[Open the Studio place](outputs/Aftershock15/Aftershock-Trials.rbxlx) · [Download the Blender timeline](outputs/Aftershock15/Aftershock-15.blend) · [Watch the 75-second reel](outputs/Aftershock15/Aftershock-15.mp4) · [Browse individual clips](outputs/Aftershock15/Clips)

[![The 15 VFX challenges in Blender](outputs/Aftershock15/Contact-Sheet.jpg)](outputs/Aftershock15/README.md)

**To use an effect in a game**, start with the [integration guide](../REUSE.md). Atlas lets you place a cast at a chosen origin. Trials demonstrates more complex timing and choreography in a fixed arena. The demo scripts control the camera, lighting and character spawning. Keep them out of your gameplay scripts.

**To study a shot**, press Play in Studio and use **T** to pick a challenge. Try **08 Portal Shot** at quarter speed with **R**. The incoming head vanishes and the outgoing one appears at sample 60. Separate trail objects keep the two paths disconnected. Switch cameras with **V** and compare Full and Lite with **D**. **B** and **M** bring up the previous [Atlas collection](../ATLAS.md).

**To edit motion**, use the [shot guide](outputs/Aftershock15/README.md) to find a numbered Blender file. Each opens at its featured pose. Source samples 0–120 correspond to Blender frames 1–121. At 24 fps the last pose is a boundary key. The master shows 120 frames per shot. The clips are silent and contain brief flashes.

## Where to make changes

| Goal | Files to start with |
| --- | --- |
| Align effects with planted feet, a blade, ice or punch contact | [01–05 · impact.py](build/aftershock15/impact.py) |
| Redirect projectiles, handle a portal, or animate reflected beams | [06–10 · motion.py](build/aftershock15/motion.py) |
| Freeze time, fold a dragon, rewind terrain or mark a safe lane | [11–15 · boss.py](build/aftershock15/boss.py) |
| Change how samples become tracks or how motion is compressed | [take.py](build/aftershock15/take.py) |
| Change meshes, materials, lighting, or Blender cameras | [studio.py](build/aftershock15/studio.py) and [geometry.py](build/aftershock15/geometry.py) |
| Reuse the Studio player or picker | [MotionDeck.luau](build/aftershock15/MotionDeck.luau) and [Trials.luau](build/aftershock15/Trials.luau) |
| See how the player is wired into Atlas | [package.py](build/aftershock15/package.py) |

The Python functions describe positions, sizes, rotations and visibility once. Blender curves and the Studio track data are two outputs of those functions. A manual .blend edit stays in that file. To update both players, edit the shared source and regenerate the affected shots.

## Fast checks and rebuild

The submitted place works as downloaded. To verify a checkout, run this from the repository root using Python 3.11 or newer. The check compares files and saved test results. It does not launch Studio.

```sh
python aftershock/trials/check.py
```

If you change the Atlas modules, regenerate the base place first with PowerShell 7. The second command embeds the 15 cached clips into a separate place. It also works by itself when the base place is current. It uses only the Python standard library.

```sh
pwsh -NoProfile -File aftershock/build.ps1
python aftershock/trials/build/aftershock15/package.py
```

The packer checks each insertion point in the Atlas client and library. If you change those scripts and an insertion point no longer matches, update the corresponding source fragment in the packer. Keep the place files closed when rebuilding them.

## Author a new version

Use a working branch or copy. The build rewrites generated assets. These commands run in **aftershock/trials/build/aftershock15** with Blender 5.2.2 on the command path. Pass fewer shot numbers to update only the selected scenes. Regenerate the geometry file when changing a shared mesh.

```sh
blender -b --factory-startup --python-exit-code 1 -P studio.py -- 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 save preview
blender -b --factory-startup --python-exit-code 1 -P geometry.py --
blender -b --factory-startup --python-exit-code 1 -P verify_tracks.py
python package.py
```

In the rebuilt Studio place, press Play. Run [Checks.luau](build/aftershock15/Checks.luau) in the **client** Command Bar and save the returned JSON in [studio-qa.json](build/aftershock15/studio-qa.json) after reviewing the results. The next command assembles the combined timeline and checks each peak against the recorded Studio counts.

```sh
blender -b --factory-startup --python-exit-code 1 -P master.py -- all
```

To check existing files without regenerating the scenes, use the following. The last command refreshes the camera report. Some checks lock the original object counts and timing. Review the expected values when deliberately changing the choreography.

```sh
blender -b --factory-startup --python-exit-code 1 -P parity.py --
blender -b --factory-startup --python-exit-code 1 -P geometry.py -- check
blender -b --factory-startup --python-exit-code 1 -P master.py -- check
```

## Preview and release

The optional video tools use Python with Pillow 10.1 or newer, FFmpeg and ffprobe. Run from the same build folder. The commands refresh rendered frames, encode the clips, join the chaptered video and make the contact sheet. Add `cpu` after `refresh` for CPU rendering.

```sh
blender -b --factory-startup --python-exit-code 1 -P finalreel.py -- refresh
python cut.py force
python review.py
```

Inspect the video, peak poses, timing and cleanup before updating the [media checksums](media.sha256). Paths in that file are relative to [the output folder](outputs/Aftershock15). The [Studio results](build/aftershock15/studio-qa.json), [Blender comparison](build/aftershock15/verify.json), [cut checks](build/aftershock15/master.json), [original mesh inspection](build/aftershock15/qa.json) and [video chapters](build/aftershock15/video.json) describe this version. Repeat the relevant tests when making changes.

The Studio version was exercised in a desktop Play client. Physical devices and multiplayer were outside this test. The attacks have scripted contact, no damage logic, and no network layer. Profile the parts and mesh budget on your target devices before shipping.
