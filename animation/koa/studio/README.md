# Play an egg hatch in your game

Download the raw [KoaHatch.rbxmx](KoaHatch.rbxmx) file. In Studio, insert it into **ReplicatedStorage** using **Insert from File**. The top folder should be named **KoaHatch** and contain **PlayHatch**, **MotionPlayer** and **KoaBank → 09**. It has no auto-running scripts. The player builds the egg, chick and accents on the client.

For a quick test, add an anchored part named **HatchPad** in Workspace and a LocalScript in **StarterPlayerScripts**. Position the pad in view of the spawn. Put this code in the LocalScript and press **Play**.

```luau
local storage = game:GetService("ReplicatedStorage")
local kit = storage:WaitForChild("KoaHatch")
local hatch = require(kit:WaitForChild("PlayHatch"))
local pad = workspace:WaitForChild("HatchPad")
local floor = pad.CFrame * CFrame.new(0, pad.Size.Y / 2, 0)

local cancel = hatch(floor, function(beat, frame)
    if beat == "Kick" then
        print("Play the shell pop on frame", frame)
    end
end)
script.Destroying:Connect(cancel)
```

The egg sits at the supplied floor transform. View it from its local positive Z side and leave space to the right for the lid. The reveal lasts five seconds. It leaves your gameplay camera and lighting alone. Call `cancel()` to interrupt the reveal. If you reuse the pad, cancel the previous reveal before starting another.

| Moment | Frame at 24 fps | Use in a game |
| --- | ---: | --- |
| Knock | 12 | Draw the eye to the egg |
| Crack | 26 | Trigger a small glint |
| Hold | 40 | Let the motion settle |
| Feet first | 68 | Signal that the pause is ending |
| Kick | 72 | Align the pop with the lid |
| Land | 87 | Bring in the pet name |
| Cheep | 104 | Show the next action |

Let the server choose and award the pet. Use these client callbacks for presentation only. The chick in the model is fixed. To use another species, change the [creature source](../source/studies/creatures.py) and rebuild, or use the timings to animate your own pet.

## Inspect the full collection

[Open Koa Lab](../Koa-Lab.rbxlx) in Studio and press **Play**. Use **Prev** and **Next** to choose a shot. **Pause** stops the clock, **+1 f** steps one frame, and **1x** cycles through half and quarter speed. **Play all** switches to a single looping study. Click the title or frame counter to jump to the next marker.

For another shot, copy **ReplicatedStorage → MotionPlayer** and just the numbered folder you need from **KoaBank**. Keep the bank folder around that shot. Leave the lab's viewer and **NoSpawn** inside the demo. The viewer controls the camera and lighting and the server script disables automatic character spawning.

- [MotionPlayer.luau](MotionPlayer.luau) creates anchored, non-colliding parts. Call `Motion.load(shotFolder, workspace, origin, include)`. The optional filter receives the object name and group. Groups come from Blender collections. `stage` contains the common scenery, `actor` usually contains Koa, `prop` includes weapons and `action` includes creatures, set pieces and accents. Check the names for your chosen shot.
- Drive `clip:seek(1 + seconds * clip.info.fps)` from a client render connection. It interpolates between samples, clamps at the ends and returns the camera CFrame and vertical field of view. Only the [viewer](Viewer.client.luau) applies the review camera. Disconnect your update and call `clip:destroy()` on completion or interruption.
- [PlayHatch.luau](PlayHatch.luau) shows a complete example. It skips the stage and fires each marker crossed since the last frame, even if the client missed a frame.

## Rebuild from Blender

Run these commands from `animation/koa` with Blender 5.2 and Python 3 on your path. Work on copies of the scenes. Use a scratch cache and new output filenames. The exporter defaults to the checked-in gallery. To bake a [fresh Blender build](../source/README.md), add `source/rebuilt` after `cache` on the Blender line.

```sh
blender -b --factory-startup --disable-autoexec -t 3 --python-exit-code 1 -P studio/export.py -- cache
python studio/pack.py cache Rebuilt.rbxlx
python studio/extract_hatch.py Rebuilt.rbxlx HatchCopy.rbxmx
```

[export.py](export.py) rotates Blender's axes into Roblox space and samples world poses, scale, camera and markers. Each pose uses 20 bytes. The three position components use 1/192 stud units, the quaternion uses four signed components divided by 32767, and scale uses three unsigned components divided by 512. Constant tracks store one pose. [pack.py](pack.py) validates the track ranges and embeds the data in the place. [extract_hatch.py](extract_hatch.py) packages shot 09 and the two modules separately.

## Verification

- In desktop Studio Play, [check_play.luau](check_play.luau) sought all **2,208 integer frames** and one fractional frame per clip. It checked model replacement, part flags, camera bounds, moving parts in view at a chosen beat per shot, playback and pause. [Open the result](Playback.txt). To repeat, use the client command bar in Koa Lab during Play.
- A separate blank test place loaded the exact folder from the hatch model in ReplicatedStorage. [check_hatch.luau](check_hatch.luau) passed on the client with a translated, rotated origin, all seven markers, 260 parts, double cancellation, natural cleanup and an unchanged test camera. Run this test without a second hatch running.
- Visual checks covered selected poses including the pounce, parry, hatch, dragon, guardian and Cinderfall. The Studio version approximates curved meshes with parts and omits deforming ribbons. Some flashes look blockier. Compare the [Blender clips](../LESSONS.md) before final art approval.

The lab is a motion review tool. Complete scenes use 681–1,374 parts each. Profile on your target devices before allowing several reveals at once. Phone performance, multiplayer behavior and R6/R15 retargeting have not been tested.
