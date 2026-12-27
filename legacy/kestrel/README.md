# Kestrel · Roblox animation and VFX lab

A mechanical falcon strikes a target, flies over it and lands on a perch. Step through the same moments with the effects on and off. Each move has a readable silhouette, an independent visual cue and a test that exercises its timing.

![Studio recording of Strike, Feint and Perch](media/flight.gif)

## Try it

Download **Code → Download ZIP**, extract it and open [MotionLab.rbxlx](MotionLab.rbxlx) in Roblox Studio. Press **Play**. The scene is generated on the client, so an empty Edit view is expected.

| Control | Action |
| --- | --- |
| Replay | Restart the selected 2.7-second shot |
| Move | Cycle Strike → Feint → Perch |
| Speed | Switch the pose timeline between full speed and quarter speed |
| Pose | Freeze on the next of seven review poses |
| Effects | Toggle the charge, speed lines, burst and ripple. The bird and target remain visible. |

Try **Strike → Pose 4 → Effects**. Does the beak still meet the target without the flash? Then try **Feint → Pose 4**. There should be clear air under the bird and no flash. **Perch → Pose 6** catches the feet on the pad as the ripple expands.

| Charge | Travel | Contact |
| --- | --- | --- |
| ![Charge](media/charge.jpg) | ![Dash](media/dash.jpg) | ![Impact](media/contact.jpg) |

## What to read

- [Visual comparisons and Studio evidence](docs/review.md) pairs the individual effects with reference images, names the weak points and explains what changed.
- [Five games and YouTube viewing cues](docs/motion.md) cover fighting, arena play, sports and shooters. [Flight and harvesting references](docs/genres.md) add two noncombat examples.
- [Flight mechanics](docs/flight.md) explains folding and braking. [Animation Editor and markers](docs/editor.md) covers adapting the timing ideas to a character rig.
- [Effect troubleshooting](docs/effects.md) helps isolate invisible trails, crowded impacts and missed cues.

## Adapt the source

The bird is a custom animated assembly of rigid panels. It uses no uploaded animation, third-party model, plugin or external module. The motion is driven by time. The effects do not deal damage or decide whether a player hit something.

| Module | Responsibility |
| --- | --- |
| [Flight](src/Flight.luau) | Sample a pose at any timestamp, including wing fold, tail angle, foot contact and movement phase. |
| [Falcon](src/Falcon.luau) | Build a bird and evaluate local hinge transforms from a fresh base each frame. |
| [Effects](src/Effects.luau) | Reuse the arc, streak and fragment parts. Control the trail and single particle emitter. |
| [Canvas](src/Canvas.luau) | Create the parts, UI and camera used by the lab. |
| [Showcase](src/Showcase.client.luau) | Assemble the runway, bind the controls and advance playback. |
| [Stage](src/Stage.server.luau) | Suppress player spawning in this standalone room. |
| [Checks](src/Checks.luau) | Exercise all moves, effect lifetimes and interruption paths. |

For an interactive prototype, copy Flight, Falcon, Effects and Canvas into one folder. Call the Falcon and Effects factories once with the same parent. Pass each sampled pose to the drawing function, then pass its returned base transform to the effects object. See [the playback loop](src/Showcase.client.luau). The sample uses a fixed world-space runway. Move the target, effect sockets, camera and flight path together when relocating it. Keep the camera, lighting and character settings local to the demo.

To rebuild, close the place, preserve any Studio-only edits and run `pwsh -File ./build.ps1` in PowerShell 7. It replaces MotionLab.rbxlx with the current sources. The static poses and GIF in this repository are captures from the lab.
