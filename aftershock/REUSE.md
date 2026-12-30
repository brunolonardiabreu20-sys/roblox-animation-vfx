# Reusing Aftershock in a Roblox game

| What you need | Start here |
|---|---|
| One spell or impact at a position in your map | [Atlas setup and LocalScript](ATLAS.md#reuse-inside-another-place) |
| A variation you can reproduce from an ID | [Preset catalog](presets.csv) and [Atlas](src/Atlas.luau) |
| Choreography for a dodge, portal, boss attack or cutscene | [15 Trials](trials/README.md) and the [Studio place](trials/outputs/Aftershock15/Aftershock-Trials.rbxlx) |

## Mount a spell

1. **Pick a cast.** In [Aftershock](Aftershock.rbxlx), press Play, then **M**. Try `P0858` for Venom Skull with Lotus, Pendulum and Ember. Store the public ID `858`. In code, `Atlas.get(19 + 858)` selects it. Indices 1–4 select originals and 5–19 select base effects.
2. **Copy the modules.** For plain Venom Skull, put [Ink](../src/Ink.luau), [Forge](src/Forge.luau) and [Specters](src/Specters.luau) together in ReplicatedStorage and select `require(game.ReplicatedStorage.Specters)[11]`. For presets, copy the full module list in [Atlas](ATLAS.md#reuse-inside-another-place). Leave the showcase scripts in the demo. They take over the camera and disable character spawning.
3. **Place the effect.** Use your impact or attachment CFrame as the origin in `Forge.new`. Call `effect.build(cast)` once. Advance `cast:seek(elapsedSeconds)` on the client. Ink multiplies each layer pose by `cast.origin`. Update that origin before each seek for a moving aura. Keep it fixed for a crater.
4. **Control the clock.** For quarter speed, advance elapsed time by `dt * 0.25` and call `cast:setRate(0.25)` for particles. Pause both clocks together. A jump to the peak can skip earlier bursts, so check continuous playback too.
5. **Clean up.** At 4.62 seconds, or immediately on cancellation or despawn, disconnect the frame callback and call `cast:destroy()`. Test repeated casts at the same location and check that the folder count returns to baseline.

Keep hit detection, target choice and damage on the server. Send clients the approved cast ID, origin, seed and timing. For a projectile, check its authored path against the actual impact point. Keep layer names in sync with `anchorNames` in Atlas or the preset decoration can stop following its projectile.

## Adapt a Trial

In the Trials place, press **Play → T**, select a shot, then use **R** for quarter speed, **V** for another angle and **D** for Lite. The table uses zero-based source samples at 24 fps. Add one for the frame in each individual Blender file.

| Shot | Technique to reuse |
|---|---|
| [01–05 · Timing and impact](trials/build/aftershock15/impact.py) | |
| 01 Thunder Step | Use the planted foot position for both the splash and the ripple. |
| 02 Perfect Dodge | Hold the double at the dodge point. Start the shards at blade contact. |
| 03 Molten Cut | Split the seam at the corner and offset each segment along its own surface normal. |
| 04 Frost Bloom | Clip every branch against the expanding ice front and the pond boundary. |
| 05 Echo Punch | Schedule pulses at samples 26, 50, 74 and 98. Count four distinct reactions with sound off. |
| [06–10 · Motion](trials/build/aftershock15/motion.py) | |
| 06 Chain Storm | Update both bolt endpoints as targets move. Trigger each flash on arrival. |
| 07 Gravity Sling | Match velocity at the tangent before accelerating. Scale chip height as the orbit forms. |
| 08 Portal Shot | Use distinct entry and exit trails. Switch heads at sample 60 so interpolation cannot bridge the portals. |
| 09 Spell Thief | Preserve each spell's shape and color in its slot. Release the slots in reverse order. |
| 10 Mirror Maze | Bisect the directions from each mirror to its two neighbors. Rotate the plate around that normal. |
| [11–15 · Boss attacks](trials/build/aftershock15/boss.py) | |
| 11 Frozen Second | Hold the shared effect clock from sample 34 through 78. Let the camera keep moving. |
| 12 Origami Dragon | Move the neck and tail along one spine. Check the wing silhouette from a distance. |
| 13 Glassstorm | Spawn glass at the overlap. Time each crack to its shard's floor contact. |
| 14 Arena Rewind | Evaluate the same slab motion backward. Compare the first and last poses of all 45 slabs. |
| 15 Heavenfall | Reveal the safe route before raising the swords. Preserve all 100 warnings in Lite. |

[MotionDeck](trials/build/aftershock15/MotionDeck.luau) plays a staged sequence with anchored parts. Keep its sibling `MotionBank` from the Trials place. `Deck.new(8, true)` constructs Portal Shot in Lite. Drive `cast:seek(seconds)` from 0 to 5 and destroy the cast when done. Its rate method is empty, so adjust elapsed time directly. Positions are baked in arena space. For live targets, adapt the source paths to your game and rebuild. Editing a Blender file alone leaves the Studio data unchanged.

## Check before shipping

- Run [Atlas checks](ATLAS.md#studio-checks) in the Play client. Run [Checks.luau](trials/build/aftershock15/Checks.luau) in the Trials client with the demo UI present. It expects all seven mesh templates and rejects fallback geometry.
- Check readability on bright and dark terrain. Watch for bloom hiding warning markers and for geometry crossing the floor.
- Profile several simultaneous casts on target devices. Start with Lite and add detail only where frame time allows. Verify multiplayer timing separately.
