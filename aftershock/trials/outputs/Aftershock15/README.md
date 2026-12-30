# Aftershock  /  15 VFX challenges

Open **Aftershock-15.blend** in Blender 5.2.2. Press Space to play the full 75 seconds. Each camera marker starts a new shot. If a shot runs slowly, open its numbered file or play the rendered video. The individual files start at their hero pose. Shift + Left Arrow jumps to the first frame. F12 shows the final Cycles glow and reflections.

In **Aftershock-Trials.rbxlx**, press Play, then **T** or **Trials**. The scene cycles through the challenges. Select one and toggle Cycle to Repeat to stay on it. Space pauses. R changes between regular and quarter speed. P jumps to the hero pose. V switches among front, side, high and orbit cameras. D switches between Full and Lite. H hides the controls. B opens the previous effects and M opens the 1,200-preset picker.

The map and the Blender scenes are separate local files. Both use the same authored motion. These are staged demonstrations with anchored models and scripted impacts. Damage, collision detection, player input for the attacks, avatar animation tracks and multiplayer replication are outside this demo. Editing a Blender file does not update Studio automatically.

## Shot guide

Each shot runs at 24 fps. The individual files include a final boundary pose at frame 121. The reel and master use frames 1 through 120, then cut to the next shot. The dots under the video mark key events. The clips are silent.

| Start | Master frame | Challenge | Solo peak | What to watch |
|---|---:|---|---:|---|
| 0:00 | 1 | [01 · Thunder Step](01-Thunder-Step.blend) | 63 | Count seven splashes. Each crown starts under the planted boot. |
| 0:05 | 121 | [02 · Perfect Dodge](02-Perfect-Dodge.blend) | 51 | The glass decoy survives the dodge and shatters when the blade reaches it. |
| 0:10 | 241 | [03 · Molten Cut](03-Molten-Cut.blend) | 76 | Watch from the side. The glowing seam follows the floor and then the wall. |
| 0:15 | 361 | [04 · Frost Bloom](04-Frost-Bloom.blend) | 96 | Follow the first branch from the fingertip. Each branch ends at the rim. |
| 0:20 | 481 | [05 · Echo Punch](05-Echo-Punch.blend) | 105 | Count the punch and three later pulses with no audio. |
| 0:25 | 601 | [06 · Chain Storm](06-Chain-Storm.blend) | 77 | Each of the five moving targets flashes as its bolt arrives. |
| 0:30 | 721 | [07 · Gravity Sling](07-Gravity-Sling.blend) | 74 | From above, watch the stones leave orbit along a tangent. |
| 0:35 | 841 | [08 · Portal Shot](08-Portal-Shot.blend) | 66 | At quarter speed the downward comet appears on frame 61. No trail joins the portals. |
| 0:40 | 961 | [09 · Spell Thief](09-Spell-Thief.blend) | 61 | Red, green and violet arrive in sequence. Violet leaves first and red leaves last. |
| 0:45 | 1081 | [10 · Mirror Maze](10-Mirror-Maze.blend) | 72 | Trace the core of the beam through the centers of all four moving mirrors. |
| 0:50 | 1201 | [11 · Frozen Second](11-Frozen-Second.blend) | 57 | The explosion holds its pose through frames 35 to 79 while the camera moves. |
| 0:55 | 1321 | [12 · Origami Dragon](12-Origami-Dragon.blend) | 88 | Look for the head, two folding wings and long tail as the paper gathers. |
| 1:00 | 1441 | [13 · Glassstorm](13-Glassstorm.blend) | 60 | Follow the contact line of the two funnels to the falling glass and floor cracks. |
| 1:05 | 1561 | [14 · Arena Rewind](14-Arena-Rewind.blend) | 58 | The 45 tiles at frame 121 line up with their original positions at frame 1. |
| 1:10 | 1681 | [15 · Heavenfall](15-Heavenfall.blend) | 71 | Switch to Lite. The turquoise route is visible before the first of 100 swords drops. |

## Editing notes

The FX collections separate primary shapes from decorative Full detail. Mesh data is shared between instances. Make the mesh single-user before reshaping just one copy. The shots use animated transforms and stepped visibility. Preserve linear interpolation for the freeze, the return to the ground and the contact frames. The camera has its own keys.

The Studio place rebuilds seven Blender shapes locally. If a device refuses mesh creation, the player falls back to simpler Roblox parts. The tested desktop client loaded all seven. Lighting, glow and ground treatment differ between the two renderers. Keep the original Aftershock place for the previous version.

## Verification

- Blender 5.2.2 reloaded the 15 shots. All 1,815 poses matched the packed animation data within 0.003 units per component. This included 570,308 visible object transforms and 934,483 visibility checks.
- The combined timeline was reopened and checked at the first, hero and last rendered frame of each shot, including its active camera.
- Roblox Studio checked all 15 effects at Full and Lite. The test covered 3,630 sampled poses, return to the peak, cleanup, the portal transition, the frozen interval, slab alignment and 100 blade warnings. The legacy gallery, the picker and preset endpoints were also exercised.
- The seven shared meshes passed topology checks. The QA display puts three shapes on a raised review row. Their height warnings are expected. Animated sizes and airborne fragments are intentional.
- Desktop only. No device performance claim, public upload or cloud save.

Triangle counts per shared shape are box 12, ball 720, gem 8, rod 64, wedge 8, cone 32, rock 20.
