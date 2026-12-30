# Sable · a three-strike sword study

For pets, egg hatching, movement and boss attacks, open [Koa’s 16 animation studies](koa/README.md).

![Sable performing the complete attack in Studio](media/combo.gif)

**[Open the Roblox place](Sable.rbxlx)** · **[Edit the motion in Blender](Sable.blend)** · **[Read the animation lessons](LESSONS.md)** · **[Inspect the key poses](src/Choreography.luau)**

Download the raw `.rbxlx` file, open it in Roblox Studio and press **Play**. The actor, lights and camera appear on the client. The initial Edit view is empty. The demo runs for four seconds and repeats. It contains brief bright flashes. Select **VFX** to isolate the movement.

This is a custom articulated character built from 102 parts. A single hand transform carries the grip, guard, edge and tip. The demo drives its own parts and has no dependency on a published animation, paid plugin or asset pack. A standard Roblox avatar will need a separate retargeting pass.

## Review the motion

| Control | What to try |
| --- | --- |
| Click the frame counter | Restart from guard. Studio frames start at zero. |
| VFX | Toggle the entire effects pass, including the impact light. |
| −1 and +1 | Pause and step by one authored frame. |
| Pause / Play | Hold a pose or continue from it. |
| 1x / 0.25x | Watch at full speed or quarter speed. |
| Hero | Cycle through hero, side, front and orbit cameras. |
| Hits | Jump between the three contact poses, then wrap to the first. |

### First cut · see the weight shift

![The contact pose with the effects switched off](media/strike.jpg)

At 17 the weight is mostly over the rear boot. By 20 the chest has started to unwind but the blade is still drawn back. At 24 the hand has traveled past the shoulder. Look at the stepping foot while moving from 20 to 24. The next beat carries the sword below contact instead of snapping it straight back to idle.

| Beat | Studio | Blender | Design decision |
| --- | ---: | ---: | --- |
| Guard | 0 | 1 | Separate the weapon and scarf silhouettes. |
| Coil | 17 | 18 | Shift back, open the free arm and keep the visor visible. |
| Cut | 24 | 25 | Drive the shoulder forward before the blade finishes its arc. |
| Catch | 32 | 33 | Use the low finish to load the return. |
| Lift | 41 | 42 | Reverse the blade and place a red cross at contact. |
| Apex | 54 | 55 | Carry the sword behind the head for the heavy cut. |
| Break | 62 | 63 | Strike from above, then compress through the knees. |
| Brace | 70 | 71 | Hold the low line while the rings and sparks fade. |
| Return | 96 | 97 | Let the scarf settle through the loop seam. |

| First cut | Rising return | Finisher |
| --- | --- | --- |
| ![Blue crescent](media/tidal.jpg) | ![Red cross](media/rose.jpg) | ![Gold descending cut](media/flare.jpg) |

The images show the developing trails shortly after contact. Use **Hits** for the exact onset. In [Edge](src/Edge.luau), the wrist path supplies the ribbon centers. The burst stays at the sampled contact point. The final ground ring begins 1.7 frames after the third contact. Seeking evaluates the entire effect at the requested time, so going backward through a strike leaves no history from the future.

## Change the move

1. Edit the numeric pose rows in [Choreography](src/Choreography.luau). Angles are in degrees and time is in frames at 30 fps. Preserve matching start and end poses. Move the matching markers and hits if a strike changes time.
2. Check [Ronin](src/Ronin.luau) for the two-link limb solver and delayed scarf motion. The hand defines the blade's local X axis. Keep shoulder reach below 1.82 studs and hip-to-ankle reach below 2.36.
3. Rebuild with `pwsh -File ./build.ps1` from this directory. Open the rebuilt place in Studio. Paste [check_studio.luau](check_studio.luau) into the **Client** command bar during Play. It controls the demo briefly and restarts the loop.
4. For a Blender edit, open [Sable.blend](Sable.blend), select a **CTRL** object in the Character collection, and use the Dope Sheet or Graph Editor. The clip runs from 1 through 120 at 30 fps. Keep a copy before simplifying the baked curves. The hand control moves the whole blade. Effects and the temple stage live in the Roblox place.

### Rebuild the Blender copy

[The take](blender/take.json) contains the tested Studio samples. The first frame is Studio frame 0. Each entry in `parts` records its group and local transform. Each frame stores 23 group transforms as position followed by the row-major rotation matrix. The bake converts Roblox (X, Y, Z) to Blender (X, −Z, Y). The checked-in take is a snapshot. Editing Luau or Blender does not automatically update the other file.

Run from this folder with Blender 5.2 on your path. The first command writes a separate copy.

```sh
blender -b -t 3 --factory-startup --python-exit-code 1 --python blender/bake_blender.py -- blender/take.json Sable-copy.blend
blender -b -t 3 --factory-startup Sable-copy.blend --python-exit-code 1 --python blender/check_blend.py -- blender/take.json
```

### Send a Blender edit back to Studio

Keep the original 23 **CTRL** objects, the clip length and the 30 fps timebase. Animate controller positions and rotations. The controllers are independent, so check that the elbows, knees and scarf stay connected. Mesh edits, scaling, camera motion and materials do not transfer. Move the **Cut**, **Lift** and **Break** timeline markers with their poses. Save a separate copy called `MyTake.blend` in this folder.

```sh
blender -b -t 3 --factory-startup MyTake.blend --python-exit-code 1 --python blender/to_studio.py -- MyTake.rbxlx
```

[The exporter](blender/to_studio.py) samples each control at 120 integer frames, restores the original Roblox coordinate system and writes a new copy of the Studio player. Choose a fresh filename for every export. Open it in Studio and press Play. Between the sampled poses, the exported version interpolates the group transforms directly. The original player solves limbs continuously. At fractional frames the two versions can differ slightly. Keep the action near its original location because the camera and final ground ring are set for this stage.

## What passed

- The Studio checker sampled 481 poses at quarter-frame intervals, including the seam. The tip probe stayed at least 0.056 studs above the stage. The largest measured hip-to-ankle distance was 2.326 studs rounded up. This checks a tip point and reach. Other surface intersections can still occur.
- Two consecutive passes through all 120 integer frames had a stable number of children under the effects root within each test (802 in the final run, 808 after fractional-frame playback in a previous run). At most 267 beams were enabled in that sweep. The count returned to zero on reset and when the effects were disabled. This is a single-character showcase. Profile multiple simultaneous attacks before using the full effect in a game.
- The Blender checker compared 12,240 mesh poses with the Studio take. The maximum position difference was below 0.000003 studs. It also checked nine timeline markers, quaternion continuity and camera framing.
- The unmodified Blender scene also exported back to a separate Roblox place and played in Studio. A separate edit raised the hand by 0.1 stud on Blender frame 18 and shifted the Cut marker to 26. Studio confirmed both changes at frames 17 and 25 respectively.
- Desktop Play and the iPhone 13 landscape simulator were checked. There was no physical phone or multiplayer test. Only the demo client controls the camera. Leave the stage and player scripts out of a live game if it already has its own camera and character.

![Studio iPhone 13 landscape simulation](media/phone.jpg)

The [animation sources](LESSONS.md) explain the acting and timing choices. The [13 VFX studies](../docs/studies.md) cover the effects work. See especially studies 4, 5, 10 and 12 for event timing, full-length slashes, beams and client-side playback.
