# Roblox animation and VFX

**[Build an effect for your game](aftershock/REUSE.md)** · [Search 1,200 presets](aftershock/presets.csv) · [Watch 15 Blender challenges](aftershock/trials/outputs/Aftershock15/Aftershock-15.mp4)

For a spell that follows your player or fires at an impact point, start with **Atlas**. For a multi-part scene like a portal shot or a timed boss attack, start with **Trials**. Both use the Aftershock arena. The Trials place includes both collections.

| Start here | Open in Studio | Learn the workflow |
| --- | --- | --- |
| **Koa** · 15 animation challenges plus Cinderfall | [Koa Lab](animation/koa/Koa-Lab.rbxlx) | [Use a hatch in your game](animation/koa/studio/README.md) · [Blender scenes and field guide](animation/koa/README.md) |
| **Aftershock Trials** · 15 motion studies | [Trials place](aftershock/trials/outputs/Aftershock15/Aftershock-Trials.rbxlx) | [Shot guide and rebuild steps](aftershock/trials/README.md) · [Editable Blender timeline](aftershock/trials/outputs/Aftershock15/Aftershock-15.blend) |
| **Aftershock Atlas** · 15 spell families and 1,200 presets | [Atlas place](aftershock/Aftershock.rbxlx) | [Preset mixer and code](aftershock/ATLAS.md) · [Studio reel](aftershock/media/Aftershock-Atlas.mp4) |
| **Aftershock Originals** · four VFX challenges | [Atlas place → Effects → Originals](aftershock/Aftershock.rbxlx) | [100 VFX video studies and gallery](aftershock/README.md) · [Studio reel](aftershock/media/demo.mp4) |
| **Kinetic** · four animation challenges | [Kinetic.rbxlx](kinetic/Kinetic.rbxlx) | [100 video studies and Studio checks](kinetic/README.md) · [Watch the reel](kinetic/media/reel.gif) |
| **Sable** · three connected sword attacks | [Sable.rbxlx](animation/Sable.rbxlx) | [Animation guide](animation/README.md) · [Editable Blender scene](animation/Sable.blend) |
| **Supernova** · eight original spells | [Supernova.rbxlx](Supernova.rbxlx) | [VFX guide](docs/studio.md) · [13 video studies](docs/studies.md) |

## Aftershock

Open the Trials place in Studio and press **Play**. Press **T** for the 15 challenges, **B** for effects or **M** for presets. The demos use bright flashes. For an example of breaking a motion down, watch the portal transfer at quarter speed with **R**, then inspect the two trail paths in [motion.py](aftershock/trials/build/aftershock15/motion.py).

[![Fifteen Blender effects, from Thunder Step through Heavenfall](aftershock/trials/outputs/Aftershock15/Contact-Sheet.jpg)](aftershock/trials/README.md)

## Sable

[![A three-strike sword combo in Studio](animation/media/combo.gif)](animation/README.md)

Pause at each strike, switch off VFX to inspect the body mechanics or watch the full attack at quarter speed. [Learn how the combo was animated](animation/LESSONS.md) and [bring Blender edits back into Studio](animation/README.md#send-a-blender-edit-back-to-studio). Both demos contain brief bright flashes.

## Supernova

Eight original effects in one playable Studio place. Watch the sequence, pause a spell, then move the camera around it to see how the pieces fit together.

**[Open the Studio place](Supernova.rbxlx)** · [Watch the 28-second reel](media/supernova.mp4) · [Use an effect in your game](docs/studio.md) · [Explore the 13 tutorials](docs/studies.md)

[![Eight highlights recorded in Studio Play](media/preview.gif)](media/supernova.mp4)

*Recorded in Roblox Studio. The preview cuts between eight highlights. The silent MP4 shows longer casts. Both feature bright flashes.*

## Try it

Download **Code → Download ZIP**, extract it and open **Supernova.rbxlx** in Roblox Studio. Press **Play**. The stage and effects appear on the client, so Edit starts empty. The place uses built-in textures and Luau geometry. No plugin, uploaded mesh, published experience or animation ID is needed.

Start with **Nightfall**. Pause it with **P** at the moment all three chains are taut, then press **V** twice to see the floor seal from above. Press **Space** to resume.

| Controls | Action |
| --- | --- |
| Back / Next or ← / → | Switch effect |
| Pause / Play or Space | Hold or resume the cast |
| Cycle / Repeat or L | Run the gallery or loop the current effect |
| 1x / 0.25x or R | Change playback speed |
| Front / Side / High / Orbit or V | Change camera view |
| Full / Lite or D | Rebuild with more or fewer strokes |
| P · H · B | Show the featured pose · hide or show controls · toggle bloom |

## Gallery

Click any still for a larger Studio capture. Numbers double as effect IDs for the [Luau module](src/Supernova.luau).

| 01 · Solar Tide | 02 · Nightfall |
| --- | --- |
| [![Orange sphere with streaked plasma and arcs along the ground](media/solar-tide.jpg)](media/solar-tide.jpg) | [![Three violet sigils chained to a suspended prism](media/nightfall.jpg)](media/nightfall.jpg) |
| **03 · Solstice** | **04 · Stormbreak** |
| [![Twin spinning gold seals and a vertical chain](media/solstice.jpg)](media/solstice.jpg) | [![Blue storm funnel with forked lightning](media/stormbreak.jpg)](media/stormbreak.jpg) |
| **05 · Fault Star** | **06 · Cinder Crown** |
| [![White glint and black radial spikes over a red floor](media/fault-star.jpg)](media/fault-star.jpg) | [![Orange and gold flame tips rising from concentric rings](media/cinder-crown.jpg)](media/cinder-crown.jpg) |
| **07 · Crosscut** | **08 · Event Horizon** |
| [![Two scarlet slashes cross in a white flash](media/crosscut.jpg)](media/crosscut.jpg) | [![Dark comet with a blue and violet electrical tail](media/event-horizon.jpg)](media/event-horizon.jpg) |

## Build, study and test

- [Studio guide](docs/studio.md) covers the two reusable modules, cancellation, placement, layer timing, rebuilding and tests.
- [Visual review](docs/review.md) compares each effect to its brief and records Full and Lite counts and simulator limits.
- [Tutorial notes](docs/studies.md) connect 38 timestamped passages to specific design decisions. The project uses original geometry and code.
- [Kestrel archive](legacy/kestrel/README.md) preserves the earlier procedural falcon animation lab, its place, source, tests and documentation.

This is a client-side showcase. The stage disables character spawning and takes over camera and lighting. Copy only **Ink** and **Supernova** to reuse the effects in another experience.
