# Koa in motion

**[Play the Studio lab](Koa-Lab.rbxlx)** · **[Add a hatch to a game](studio/README.md)** · **[Watch and edit all 16 studies](LESSONS.md)**

![Six frames from the Blender studies](gallery/Preview.jpg)

Start with the move your game needs. Each entry in the [field guide](LESSONS.md) pairs a silent movie with an editable Blender scene, the poses that matter and a way to test the result.

| Game mechanic | Studies | First check |
| --- | --- | --- |
| Pet reactions and eggs | 01, 03, 04, 09, 15 | Watch [the hatch](gallery/09.mp4). Can you spot the kick coming during the pause? |
| Sprinting, jumping and traversal | 02, 05, 07, 10 | Stop [the wall run](gallery/07.mp4) at frames 26, 36 and 46. Watch one boot at a time. |
| Heavy weapons and combat | 06, 08, 11, 13, 16 | Inspect [the parry](gallery/08.mp4) at frame 46. Check both blades from another angle in Blender. |
| Riding and carrying | 12, 14 | Follow the hand, boot and knee contacts during [takeoff](gallery/12.mp4). |

## Review the motion

- **Roblox Studio** — Download the raw [Koa-Lab.rbxlx](Koa-Lab.rbxlx) and press **Play**. The client builds the scene, so Edit mode starts empty. Playback opens on **15 · Dawn guardian**, continues to **16 · Cinderfall**, then cycles from 01. Some strikes contain bright flashes.
- **Browser** — Keep the [gallery](gallery/) folder together after cloning or extracting the repository. Open [Koa15.html](gallery/Koa15.html) locally to play the 15 tests, step frames and jump to beats. Cinderfall has separate links. GitHub's file view displays the HTML source.
- **Blender** — Open a numbered scene from the [guide](LESSONS.md). Press Space to play and F12 to render the active camera. The 15 challenges total 86 seconds at 24 fps. [Cinderfall](gallery/Cinderfall.blend) adds 4.8 seconds at 30 fps. The scenes were built with Blender 5.2.2.

## Bring a lesson into a game

Use the [hatch kit](studio/README.md) for a client-side reveal, or borrow the contact timing from a study and pose your own character. These animations move rigid parts. Using them on an R6 or R15 avatar requires retargeting. The Studio viewer approximates the Blender meshes and materials with native parts.

![Dawn guardian in Roblox Studio Play at frame 109](studio/Guardian.jpg)

## Rebuild or investigate

- [Blender source and contact tests](source/README.md) explain how to regenerate the scenes and measure foot drift.
- [Studio source, playback checks and export steps](studio/README.md) show how to change the choreography and rebuild the place.
- [Ten video studies](REFERENCES.md) link 39 specific moments to exercises for posing, timing, prop transfers and export.
