# Working with Supernova

## Run one effect

Open [the place](../Supernova.rbxlx), copy **Ink** and **Supernova** from ReplicatedStorage, then paste the two ModuleScripts into your own ReplicatedStorage. The two modules must be siblings. The display place also contains a no-character server script and a client that takes over the lighting and camera. Keep both of those in the display place.

Try this in a LocalScript under StarterPlayerScripts. The cast's origin is the point on the floor below its center. For example, a flat floor at Y = 0 puts the bottom ring at ground level.

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Supernova = require(ReplicatedStorage:WaitForChild("Supernova"))
local impact = CFrame.new(0, 0, -12)
local stop = Supernova.play(2, impact, workspace, 719, true)
-- If the player cancels the spell early, call stop().
-- Otherwise the effect disposes itself after 3.77 seconds.
```

The arguments are the [shot number](../README.md#gallery), origin, parent, numeric seed and a boolean for Lite. The last four default to the identity transform, Workspace, 719 and false. Use a live world container as the parent. The seed controls generated geometry. Roblox simulates the individual smoke particles independently. Use the same origin and seed to compare two shapes.

For a fixed pose, use the lower-level interface. The caller owns cleanup.

```lua
local fx = Supernova.new(3, CFrame.new(0, 0, -12))
fx:seek(1.53)
task.delay(3, function()
    fx:destroy()
end)
```

`seek` takes **seconds from the beginning**, not a delta. It evaluates the geometry analytically. A hard jump to the middle does not reconstruct old particles. Watch the spell from the start to review smoke. During continuous playback the viewer drives `seek` with elapsed time and matches emitter speed via `setRate`. Never run a second timeline on a cast created with `play`.

## Change the look

1. Start in the shot table at the bottom of [Supernova](../src/Supernova.luau). Its order defines the numbers. The focus, tilt, height, bloom and peak fields are viewer settings. The palette and the actual shapes live in the named build functions.
2. Find one layer by its name. Its pose function receives global time and seconds since the layer started. Return a local CFrame, optional scale and optional opacity. The four trailing numbers of `fx:layer` set start, end, attack and fade length in seconds.
3. A stroke uses two endpoints, widths at each end and optional Bézier tangent vectors. Longer handles pull the middle away from a straight line. In `arc`, the last two arguments add rise along the local Z axis and a radius change. Rotate the frame by −90° around X to put a ring on the floor.
4. Check the shape in **Side** and **High** views. Toggle bloom with **B**, then inspect the same moment in **Lite**. If the contact point disappears, change the geometry or depth before increasing brightness.

| To change | Where to look | What to watch |
| --- | --- | --- |
| Sun surface | `sun`, Plasma | Keep some core color visible between narrow strips. The fastest shell should carry the finest marks. |
| Emblems and links | `seal`, `chain` | Keep endpoints apart in depth. The dark edge sits behind the colored stroke. |
| Funnel or flame | `vortex`, Shear | Radius change controls flare. Rise controls height. Reduce the number of thin accents before removing the large silhouette. |
| Impact | `rupture`, Contact and Ink | The center turns on first. Smoke starts 80 ms later and sits behind it. |
| Sword trails | `crosscut`, Edge and Flash | The cuts start 128 ms apart. The extra white exposure is 50 ms. The red arcs outlast it. |
| Projectile | `comet`, path and Wake | Move the dark center, rim and streaks in the same local space. A detached trail looks like a second projectile. |

## Integrate with play

The gallery runs locally and has no damage, hitboxes, projectiles on the server or shared state. When connecting a spell to combat, let the server decide whether the move is valid and where it hits. Send only the accepted event data to relevant clients. If the caster already showed a predicted cue, reconcile it using the cast ID so the same flash does not fire twice. Treat the visual comet path as decoration.

Full detail is for one featured effect at a time. Every beam has two attachments. Lite reduces both detail and curve subdivisions. In a live game, skip distant casts, limit simultaneous work and profile the devices you target. A lower beam count tells you about geometry, not the cost of translucent pixels or the device frame rate.

## Rebuild and verify

Use PowerShell 7 to run `pwsh -NoProfile -File ./build.ps1` at the repository root. This rewrites Supernova.rbxlx using the five Luau sources. Back up any edits made directly to the place before rebuilding. The script packs modules into ReplicatedStorage, a LocalScript into StarterPlayerScripts and a Script into ServerScriptService.

Start Play in Studio and run this in the **client** command bar. Wait for the overlap and cleanup check to finish.

```lua
print(require(game.ReplicatedStorage.StudioTests)())
```

See [recorded results](review.md) and [test implementation](../src/StudioTests.luau).

Roblox references for further work include [beam curves](https://create.roblox.com/docs/effects/beams), [particle emitters](https://create.roblox.com/docs/effects/particle-emitters), [post-processing](https://create.roblox.com/docs/environment/post-processing-effects) and [on-screen controls](https://create.roblox.com/docs/ui/buttons).
