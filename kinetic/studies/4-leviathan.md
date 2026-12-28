# Leviathan  /  Studies 76–100

[Return to Kinetic](../README.md)

23 caption studies and 2 Roblox Creator clip studies. Times point to a useful moment. Each exercise is a suggested application to the challenge. See the lab guide for what was implemented and measured.

## 076  /  [How to Rig and Animate a Custom Character in Roblox Studio (Full Beginner Guide)](https://www.youtube.com/watch?v=7JGgP8uyr10&t=213s)

Rayan Tech · YouTube captions · 3:33

Rayan Tech builds outward from an invisible central root, connecting the nearest body piece before branching into limbs and head. This separates movement of the entire model from local posing.

**Exercise**  Use one flight path for the serpent’s root and check that a head feint moves the neck without displacing the whole boss.

## 077  /  [How To Make A SCARY MONSTER + Animations / Rigging in Roblox Studio (Make A Horror Game)](https://www.youtube.com/watch?v=fW2mpmO2XHY&t=247s)

ZeDarkAlien · YouTube captions · 4:07

ZeDarkAlien places each pivot at the center of the seam where two monster parts meet. A pivot inside the limb instead would pull its end away from the neighboring piece during rotation.

**Exercise**  Flex each armored neck joint through its full attack angle in profile and look for detached plates or intersecting edges.

## 078  /  [Blender Tutorial how to make animated tail Roblox Studio Skinned MeshPart AUTOMATIC WEIGHt PAINTING](https://www.youtube.com/watch?v=zz_bt0sI3xo&t=222s)

DevBlox Lab · YouTube captions · 3:42

DevBlox Lab scales the Blender tail and its armature together against a Roblox-sized dummy, then plays the motion again before exporting. The dummy provides a real reference for the moving tip’s reach.

**Exercise**  Compare the tail sweep with the hero’s airborne silhouette at game scale so the dodge clears the tip by a visible margin.

## 079  /  [How To Make A SCARY MONSTER NPC + Animations / Rigging in Roblox Studio (FREE KIT!)](https://www.youtube.com/watch?v=pAPylugPf1s&t=658s)

ZeDarkAlien · YouTube captions · 10:58

ZeDarkAlien corrects the facing direction of a monster and positions camera markers relative to its face before connecting them to the rig. A model can move correctly while an attached view still points the wrong way.

**Exercise**  Preview the diving jaw from a side camera and a head-relative camera, then choose a view that keeps the hero and the weak point visible together.

## 080  /  [How to make a Boss Fight - Roblox Tutorial](https://www.youtube.com/watch?v=wJHul9KsfLI&t=1621s)

Ponchokings · YouTube captions · 27:01

Ponchokings plays a monster gesture before the platforms rise and repeats it for each fireball. The repeating cue connects the boss’s movement to a hazard elsewhere in the arena.

**Exercise**  Give each dive the same visible neck coil before release and watch with particles hidden to see whether the hero’s jump still feels motivated.

## 081  /  [ROBLOX STUDIO · How to make a Boss Fight (Part 1/3)](https://www.youtube.com/watch?v=hunymzmxIY4&t=939s)

NoobieYT · YouTube captions · 15:39

NoobieYT briefly shows a rock on the boss during the throw, hides it and starts a separate projectile from the recorded rock position. Matching the two positions prevents a visible jump at release.

**Exercise**  At the hero’s counterstrike, start the broken armor fragment at the plate’s last world pose and check the handoff one frame at a time.

## 082  /  [I Created The Hardest Boss For My Roblox Game!](https://www.youtube.com/watch?v=DDQT0JOqBOE&t=61s)

Roox4 · YouTube captions · 1:01

Roox4 gives the boss a regenerating shield that requires a close-range strike to break. That forces a dangerous approach before the player can damage the boss.

**Exercise**  Open a gap between the serpent’s plates only as the head passes below the airborne hero, then show the plates closing during recovery.

## 083  /  [I made a BOSS FIGHT… for a game about horses](https://www.youtube.com/watch?v=2f8Z1w1IKAA&t=604s)

mini · YouTube captions · 10:04

In the Horsepital boss fight, mini replaces a proposed mirror with a timed deflection. The projectile returns when the moving line reaches a marked region, making the counter window visible.

**Exercise**  Let the bright edge of the serpent’s charge approach the hero’s weapon and reverse the energy exactly when those two shapes meet.

## 084  /  [How to Make a SUPER SAIYAN Transformation in Roblox Studio! ( + Framework)](https://www.youtube.com/watch?v=OwpikrFV0UQ&t=951s)

ArTheDev · YouTube captions · 15:51

ArTheDev attaches a transformation’s head detail and body effects to separate parts, then sets a lifetime for each temporary layer. A head turn can move the detail without dragging the entire aura along.

**Exercise**  Turn the serpent’s head during its windup and check that the mouth glow follows the jaw while the armor glow stays on the corresponding body segments.

## 085  /  [🔥 How to Make an ADVANCED Fireball in Roblox Studio! (Epic Scripting Tutorial)](https://www.youtube.com/watch?v=DMhNNFSF0kQ&t=698s)

ArTheDev · YouTube captions · 11:38

ArTheDev separates the held casting animation from the projectile release. The release checks for an active charge and clears that state before triggering the shot.

**Exercise**  Vary the serpent’s charge duration and confirm that its jaws can stay open without spawning a second projectile.

## 086  /  [Claude MCP +  Codex Help me create Roblox Skill Cutscene in Minutes · Roblox Studio MCP](https://www.youtube.com/watch?v=l9Qx5orXbs8&t=391s)

MrWonderHow · YouTube captions · 6:31

MrWonderHow places two events on the storm animation and matches their names to entries in a table shared with the effect scripts. That makes the animation timeline the place to adjust each cue.

**Exercise**  Put separate cues at the serpent’s last backward coil and forward snap, then shift the snap and verify that only the release moves.

## 087  /  [How to Make a Dash System in Roblox Studio - Beginner Tutorial (E Key, Animation & Sound)](https://www.youtube.com/watch?v=yz8krBzBpos&t=280s)

RamVista · YouTube captions · 4:40

RamVista preserves the character’s vertical velocity when starting a directional dash. This avoids abruptly canceling a rise or fall as sideways movement begins.

**Exercise**  Check the hero’s height just before and after the aerial dodge so the body continues along its arc while slipping past the attack.

## 088  /  [How to make a DASH script! (Roblox Studio)](https://www.youtube.com/watch?v=3StEuP9aVYw&t=597s)

Scriptix · YouTube captions · 9:57

Scriptix shortens a one-second pose sequence to match the half-second dash. The character moves into the extended pose over three frames and takes three frames to come out of it.

**Exercise**  Align the hero’s shoulders and leading arm with the direction of travel before the counter and start recovery as the acceleration ends.

## 089  /  [Make Your Animations 10x Better with Animation Events](https://www.youtube.com/watch?v=d5GGIJJyMpg&t=174s)

Develuper · YouTube captions · 2:54

Develuper assigns a parameter to an impact event so one listener can select different sounds and visuals for several contacts in a single clip.

**Exercise**  Use a small glint for a glancing blow against the serpent’s armor and reserve the larger burst for the hero’s decisive strike.

## 090  /  [How to Make a Lightning Strike Effect · Roblox Studio](https://www.youtube.com/watch?v=GlDhWYsR05s&t=820s)

Twist VFX · YouTube captions · 13:40

Twist VFX starts the lightning impact at a larger size, skips the fade-in and extends the glow so it stays readable after the short strike. The flash and glow need different timing.

**Exercise**  Align the flash with the first frame of armor contact and let the glow fade quickly enough to reveal the serpent’s recoil.

## 091  /  [Roblox Studio Flight System Tutorial (2025)](https://www.youtube.com/watch?v=_EVcCBG4_UU&t=404s)

Scriptix · YouTube captions · 6:44

Scriptix ends flight by stopping the animation and removing the position and orientation constraints from the character. The pose and the forces governing it have separate cleanup steps.

**Exercise**  Watch the hero descend after the counter and check that neither the flight pose nor a lingering constraint keeps the character suspended.

## 092  /  [How to Make a Cutscene in Roblox Studio (Camera Script, Fixed Camera and Skip Button) With Claude AI](https://www.youtube.com/watch?v=0HqtPZOJYmQ&t=227s)

Hunter Dev · YouTube captions · 3:47

Hunter Dev lays out three movable camera markers along a curve, with the middle view controlling the route between the left and right positions.

**Exercise**  Use the middle view to reveal the gap in the serpent’s armor before the hero launches, checking that a foreground coil never hides it.

## 093  /  [Roblox Cutscene Script Tutorial](https://www.youtube.com/watch?v=A3JFj7ugqKg&t=183s)

AlvinBlox · YouTube captions · 3:03

AlvinBlox takes control of the local camera and sets its position and orientation from a starting marker before tweening. This keeps the opening move independent of where the player was looking.

**Exercise**  Replay the serpent’s dive from different starting player angles and check that each take begins with the same wide silhouette.

## 094  /  [Roblox Cutscenes Made Easy (2026) (Full tutorial)](https://www.youtube.com/watch?v=WGwQFK_HCP8&t=21s)

Rool-Studio · YouTube captions · 0:21

Rool-Studio connects a camera proxy to the character root with a Motor6D so the camera and character can be animated together. The proxy inherits both translation and rotation.

**Exercise**  Preview a hero-relative shot during ascent and check the horizon when the hero rolls into the aerial counter.

## 095  /  [Advanced Roblox Scripting Tutorial #28 - Camera Manipulation (Beginner to Pro 2020)](https://www.youtube.com/watch?v=tYX8AorcPew&t=1296s)

TheDevKing · YouTube captions · 21:36

TheDevKing demonstrates that the camera location and the point it faces can be chosen independently by aiming a displaced camera at the world origin.

**Exercise**  Aim between the hero and the serpent’s jaw during the closing pass so both remain visible as the gap narrows.

## 096  /  [(OLD) How to Make a ROBLOX Movie In 6 Days · Complete Beginner Tutorial](https://www.youtube.com/watch?v=Sjqqer0ETTE&t=1388s)

Mаttronix · YouTube captions · 23:08

Mattronix contrasts a cut inside a fast action with the tension of holding a still view, then recommends trimming surplus frames around character movement.

**Exercise**  Hold the coiled threat just long enough to read the windup, then cut on the lunge while preserving a clear frame of contact.

## 097  /  [FINALLY! Add Ragdoll Physics to Roblox Animations - MegMo Animator Plugin](https://www.youtube.com/watch?v=eyBUPuUvKzA&t=125s)

The Meg and Mo Show · YouTube captions · 2:05

In a Roblox Studio demonstration with two R15 actors, The Meg and Mo Show places the playhead at contact and tests several knockback settings on the receiving actor before baking the reaction.

**Exercise**  Start the serpent’s head recoil at the airborne strike, then delay the armored neck segments in sequence to carry that force down the body.

## 098  /  [Como Fazer Cutscene no Roblox Studio](https://www.youtube.com/watch?v=e6uBJ5o0-CE&t=1581s)

Geek · YouTube captions · 26:21

Geek follows the camera move with a timed handoff to the player, treating the return to gameplay as part of the shot.

**Exercise**  Check that the hero’s landing finishes on screen and that the player regains camera control immediately after the recovery beat.

## 099  /  [Facial controls on a creature rig](https://github.com/Roblox/creator-docs/blob/main/content/en-us/assets/avatar/dynamic-heads/animating-dynamic-heads/videos/2-Face-Controls-Example-Goblin.mp4)

Roblox Creator documentation · sampled frames · 0:05.995

At 5.995 s the character opens its mouth and the ears spread. Between 7.081 and 9.254 s the eyes and jaw continue changing while the head stays centered.

**Exercise**  Establish the silhouette with the jaw. Use a smaller eye change to flag attack intent before the neck accelerates.

## 100  /  [Head motion with an animation constraint](https://github.com/Roblox/creator-docs/blob/main/content/en-us/assets/physics/constraints/AnimationConstraint-Demo.mp4)

Roblox Creator documentation · sampled frames · 0:03.300

The hood turns toward one side at 3.300 s and the other at 5.483 s. The boots and torso remain nearly stationary. The smallest readable unit of motion here is the head.

**Exercise**  Give the serpent its own head aim ahead of the traveling movement in the spine.
