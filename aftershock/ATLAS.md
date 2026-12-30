# Aftershock · Atlas

[Use a spell in your game](REUSE.md) · [Watch the Studio showcase](media/Aftershock-Atlas.mp4) · [Open the preset list](presets.csv)

![Atlas gallery in Roblox Studio](media/Aftershock-Atlas.jpg)

Open [Aftershock.rbxlx](Aftershock.rbxlx) in Studio and press **Play**. The arena appears during Play. Some spells include bright flashes.

- **Effects** or **B** opens the 15-effect reference sheet. Each tile is a posed Lite version in 3D. Click a tile to play the full cast in the arena.
- **Originals** in the gallery brings back Faultline, Undertow, Parallax and Daybreak.
- **Presets** or **M** opens the mixer. Use the arrows to switch families or click the family name to pick from the sheet. Choose a shape, motion and palette. **Use** returns to the arena with that preset. Turning on **Cycle** plays the rest in order.
- **ID** accepts a number from 1 through 1200, with an optional P prefix. Try **P0858** for Venom Skull with Lotus, Pendulum and Ember. Press Enter or click Go.
- **Shuffle** picks a random combination. **Peak** freezes the featured pose. **Replay** restarts it. The arrow keys step through presets while the mixer is open.

The base designs come from the 15 visible effects on the supplied sheet. The 1,200 additional presets are original combinations. Each decorates one of those effects with 1 of 5 geometric structures, 1 of 4 motion curves and 1 of 4 palettes. A moving projectile carries its structure with it. The 1,200 entries are generated on demand. The original four casts form a separate collection.

[Browse the searchable preset list](presets.csv)

| Tile | Effect | Silhouette | Preset IDs |
| ---: | --- | --- | ---: |
| 01 | Skybreaker | Lightning strike and blue spray | 1–80 |
| 02 | Cinderfall | Ember with a trail of rolling smoke | 81–160 |
| 03 | Rose Aegis | Pink electric shield | 161–240 |
| 04 | Northstar | Star in a drifting blue orb | 241–320 |
| 05 | Garnet Lance | Crimson bolt through violet hoops | 321–400 |
| 06 | Violet Caldera | An explosion contained inside a dome | 401–480 |
| 07 | Ember Pulse | Rising tiers of fire | 481–560 |
| 08 | Pyre | A twisting yellow fireball | 561–640 |
| 09 | Abyssal Eye | Dark vortex with a violet rim | 641–720 |
| 10 | Live Wire | An arcing cable of blue lightning | 721–800 |
| 11 | Venom Skull | A skull with a green wake | 801–880 |
| 12 | Wishing Star | A star trailing blue and purple dust | 881–960 |
| 13 | Ashfall | Smoke column with scarlet lightning | 961–1040 |
| 14 | Stormglass | Blue sphere enclosing a bright reactor | 1041–1120 |
| 15 | Black Sun | A dark comet and five satellites | 1121–1200 |

## Reuse inside another place

Keep Ink, Forge, Atlas, Strikes, Bolts, Specters, Spheres and the four original effect modules together in ReplicatedStorage for the complete catalog. The gallery UI, camera and arena are optional. Run this snippet in a LocalScript after adding those modules. The effect is cosmetic.

```lua
local storage = game:GetService("ReplicatedStorage")
local run = game:GetService("RunService")
local catalog = require(storage:WaitForChild("Atlas"))
local forge = require(storage:WaitForChild("Forge"))
local id = catalog.id(11, 4, 3, 2) -- Venom Skull, Lotus, Pendulum, Ember
local effect = catalog.get(19 + id)
local cast = forge.new(effect.title, CFrame.new(0, 0, 0), workspace, 1227, true)
effect.build(cast)
local t = 0
local connection
connection = run.PreRender:Connect(function(dt)
    t += dt
    if t >= 4.62 then
        connection:Disconnect()
        cast:destroy()
    else
        cast:seek(t)
    end
end)
```

The first index in `catalog.get` is 1. Use 1–4 for the originals, 5–19 for the sheet, or 19 plus the preset ID. For a single unmodified spell, require its family module directly and select the numbered tile, for example `require(storage.Specters)[11]`. Only Forge and Ink are required alongside that family module.

## Studio checks

Run `print(require(game.ReplicatedStorage.AtlasTests).bases())` in the Play client for the 15 base spells at Full and Lite. Run `print(require(game.ReplicatedStorage.AtlasTests).batch(1, 60, true))` for a range of Lite presets. The final argument selects Lite when true and Full when false. The tests construct effects under an isolated folder, inspect the geometry at the featured pose and check cleanup at 4.62 seconds. The base suite also checks intermediate times, rewind and pause. These checks cover correctness. Profile performance separately on target hardware.
