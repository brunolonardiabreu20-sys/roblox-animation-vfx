# Aftershock

**[Reuse effects in a game](REUSE.md)** · [Blender and Studio challenges](trials/README.md) · [All 1,200 preset IDs](presets.csv)

**[Atlas · 15 more effects and 1,200 presets](ATLAS.md)** is built into this same place. Press Play and open **Effects** to browse the sheet. Select **Originals** for the four challenges below.

We built one original effect after each group of 25 video studies. Press **Play** in [Aftershock.rbxlx](Aftershock.rbxlx), open **Effects → Originals** to select one, or [watch the 18-second Studio recording](media/demo.mp4). The impacts include brief flashes.

| 025 · Faultline | 050 · Undertow |
| --- | --- |
| [![A meteor lifts a broken circle of slate](media/faultline.jpg)](media/faultline.jpg) | [![A horned sea serpent breaches a ring of foam](media/undertow.jpg)](media/undertow.jpg) |
| [Impact studies 1–25](studies/r1.md) · [Source](src/Faultline.luau) | [Water studies 26–50](studies/r2.md) · [Source](src/Undertow.luau) |
| **075 · Parallax** | **100 · Daybreak** |
| [![A sword sends a cyan ball back through crossed arcs](media/parallax.jpg)](media/parallax.jpg) | [![Two violet and gold wings open around an eclipse](media/daybreak.jpg)](media/daybreak.jpg) |
| [Trail studies 51–75](studies/r3.md) · [Source](src/Parallax.luau) | [Light studies 76–100](studies/r4.md) · [Source](src/Daybreak.luau) |

## Inspect a shot

The stage appears on the client during Play. The empty Edit view is expected. The buttons work without a keyboard. Press **P** to see a featured pose, then **V** to walk around it and **D** to compare detail levels.

| Control | Action |
| --- | --- |
| Left / Right | Start the previous or next effect |
| Space / R | Pause and resume / switch between 1× and ¼× speed |
| V | Front, side, high or orbit camera |
| P | Pause on this effect’s featured frame |
| L | Cycle through the current collection or repeat one effect |
| D / H | Toggle Full and Lite / hide or show the controls |

For precise comparisons, run these lines one at a time in Studio’s **client** Command Bar during Play. The third effect receives the ball at 1.61 seconds. Compare 1.54, 1.61 and 1.84 to see the change of direction.

```lua
game.Players.LocalPlayer.PlayerGui.Aftershock.Control:Fire("Peak", 3)
game.Players.LocalPlayer.PlayerGui.Aftershock.Control:Fire("Hold", 1.54)
game.Players.LocalPlayer.PlayerGui.Aftershock.Control:Fire("Hold", 1.61)
game.Players.LocalPlayer.PlayerGui.Aftershock.Control:Fire("Hold", 1.84)
```

A held pose reconstructs the geometry at that time. Play from the beginning to see the full history of a smoke or fire burst.

## What the 100 videos cover

The [source manifest](studies/clips.csv) identifies 100 different MP4 files in [Roblox’s Creator Hub documentation](https://github.com/Roblox/creator-docs). Each was checked at six evenly distributed frames, giving 600 visual samples. The four study tables cite 363 selected times. We compared file hashes and checked each cited time against the corresponding clip length. Source links follow the documentation’s main branch, so an upstream edit may change a video later.

These are demonstration clips. Several use the same scene to isolate one setting, and some show a nearly stationary effect. Each entry separates the visible evidence from an idea for the challenge. Sampling can miss a fast flash or the exact instant of contact. The popular games below supplied separate composition references through published screenshots and art. All timings and geometry in the four builds are original.

## Four challenges and what changed

### 025 · Break the floor without losing the hit

The [Stone Coffin gameplay image](https://progameguides.com/roblox/all-wild-psychic-moveset-and-combos-in-the-strongest-battlegrounds/) from [The Strongest Battlegrounds](https://www.roblox.com/games/10449761463/The-Strongest-Battlegrounds) shows heavy tilted slabs, gaps below them and much smaller debris. [Promotional art](https://progameguides.com/roblox/all-martial-artist-moveset-and-combos-in-the-strongest-battlegrounds/) adds a strong white center.

The meteor reaches the mark at **1.14 s**. Each of 19 slate plates waits for the pressure front, rises and tilts, then sinks. The front plates rise less. Small chips follow independent ballistic paths. The first overhead capture cut off the outer circle and the hot center obscured the rocks. The revised camera leaves more space and the smaller star exposes the slab faces. The visible break is temporary geometry above a flat floor.

**Try it** · At 1.69 s, switch to High and compare Full with Lite. The cracks and plates keep their positions as the number of chips falls from 58 to 20. Move forward to 3.8 s to isolate the remaining fissures.

### 050 · Keep a creature visible through a breaking wave

The [sea encounter in Blox Fruits](https://allthings.how/blox-fruits-new-sea-beast/) puts a dark shape against a bright waterline. In [study 31](studies/r2.md), a dense white contact patch holds its ground while the outer foam changes shape.

A function named `path` describes the breach and dive. Each neck section samples the same curve slightly later. A separate lower jaw opens under the snout. The 21 crest sections curl around the body with independently timed heights. The first pass looked like a comb of identical white tips. Varying the lips, spacing the drops and lowering the front edge opened the center. The water here is stylized geometry and spray.

**Try it** · Compare 1.93 s with 2.28 s. The face turns downward first and the neck follows. Switch to Side to see the delayed path. Reduce the delay multiplier in `spine(t-d)` to shorten the visible body.

### 075 · Reverse one projectile at a readable contact point

The [Blade Ball curve guide](https://bo3.gg/games/articles/blade-ball-how-to-curve-the-ball) shows a red threat and a bright, pointed sweep in separate views. [Study 56](studies/r3.md) follows a small bright point at the end of a curling trail.

One white ball follows `track(t)`. The red corona changes to cyan at **1.61 s**. The core stays at the guard for 104 ms and exits diagonally. The first red trail lingered into the return. The revised trail ends with that hold. The warm crescent still visible above the blade belongs to the slash.

**Try it** · Play at ¼× speed and follow the white center through the guard. Shorten the hold and compare how easy it is to read the reversal.

### 100 · Open a large aura around a dark center

A [Sol’s RNG showcase still](https://progameguides.com/roblox/top-10-rarest-auras-in-sols-rng-how-to-get-them/) uses two fans of separated feather tips and a spoked halo. [Studies 94 and 100](studies/r4.md) show a shifting luminous rim and the separate near and far arcs of an aura.

Daybreak replaces the central figure with an eclipse. Two rows of blades per wing open in sequence, with 44 blades in Full and 28 in Lite. Gold and violet orbits cross the dark disc at different angles. A second light stays on the ground. The initial side view clipped a tip and a foreground wall blocked the wider camera in the phone simulator. Moving the near scenery behind the camera cleared that view.

**Try it** · Compare the opening at 1.3 s, the spread at 2.18 s and the fold at 3.8 s. At the peak, look through the spaces between the outer tips. The side view deliberately foreshortens the far wing.

## Bring one effect into a game

Copy [Ink](../src/Ink.luau), [Forge](src/Forge.luau) and the chosen effect as sibling ModuleScripts in ReplicatedStorage. The demo stage manages its own camera, lighting and character spawning. Leave the two stage scripts in the demo. This client example plays one effect on a flat surface at the world origin.

```lua
local rs = game:GetService("ReplicatedStorage")
local run = game:GetService("RunService")
local forge = require(rs:WaitForChild("Forge"))
local shot = require(rs:WaitForChild("Undertow"))
local origin = CFrame.new(0, 0, 0)
local cast = forge.new(shot.title, origin, workspace, 1227, true) -- Lite
shot.build(cast)
cast:seek(0)

local elapsed = 0
local connection
local function cancel()
    if connection then connection:Disconnect() end
    cast:destroy()
end
connection = run.PreRender:Connect(function(dt)
    elapsed += dt
    if elapsed >= 4.62 then
        cancel()
        return
    end
    cast:seek(elapsed)
end)
```

Call `cancel()` early when the ability is interrupted. The cast is cosmetic and noncolliding. Keep damage and hit decisions on the game server. Profile a single Lite cast on the target device before increasing the number of simultaneous casts. The gallery’s bloom and floor lighting influence the contrast.

## Build and verification

Run `pwsh -NoProfile -File aftershock/build.ps1` at the repository root to regenerate the Atlas place. The build embeds the shared Ink module and 16 scripts in [src](src). [Trials](trials/README.md) uses that place as its base.

In Play, run `print(require(game.ReplicatedStorage.Tests)())` on the client. [The test module](src/Tests.luau) checks all four effects in both tiers at 0.1 s intervals, then checks the featured frame, rewind, emitter speed, static layout, contact samples, duplicate destruction and cleanup. The counts below measure instances in one effect, excluding its folder and the arena. The first column includes inactive parts waiting to enter. The second counts children and descendants attached at the featured time.

| Cast | Constructed · Full / Lite | Featured frame · Full / Lite |
| --- | ---: | ---: |
| Faultline | 2,488 / 1,997 | 2,297 / 1,818 |
| Undertow | 3,371 / 2,027 | 2,853 / 1,743 |
| Parallax | 1,826 / 1,394 | 1,613 / 1,193 |
| Daybreak | 4,272 / 1,756 | 3,792 / 1,668 |

All eight original cases passed in Studio. We checked the desktop sequence, paused views and iPhone 13 landscape emulation. The recording shows the front camera before the final side-camera clearance adjustment. Physical phone performance, touch input, simultaneous player casts and multiplayer behavior remain untested. See [Atlas checks](ATLAS.md#studio-checks) for the expanded catalog.
