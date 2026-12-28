# Kinetic · 100 videos, four animation challenges

[![Four animations running in Roblox Studio](media/reel.gif)](Kinetic.rbxlx)

Download [Kinetic.rbxlx](Kinetic.rbxlx) using **Download raw file**, open it in Roblox Studio and press **Play**. The first scene starts automatically. Edit mode is intentionally empty. The client builds the stage, characters and controls, so no plugins, character spawns or asset uploads are required.

## Choose a study

| Checkpoint | Animation challenge | Research notes | Editable take |
| --- | --- | --- | --- |
| 25 | Run and flip across two rooftops | [001–025 · locomotion](studies/1-skyline.md) | [Vault](src/Vault.luau) |
| 50 | Coordinate a two-person block, cross and knockback | [026–050 · contact](studies/2-reversal.md) | [Counter](src/Counter.luau) |
| 75 | Strike a descending ball overhead and score | [051–075 · aerial control](studies/3-overhead.md) | [Volley](src/Volley.luau) |
| 100 | Evade a serpent and strike its snout in midair | [076–100 · bosses and camera](studies/4-leviathan.md) | [Leviathan](src/Leviathan.luau) |

Each round pairs 25 studies with one original exercise. The 100 sources include **87 YouTube videos studied through time-coded captions** and **13 Roblox Creator demonstration videos inspected at sampled frames**. The notes focus on specific moments, including animation authoring, gameplay tells, posing, prop handling, camera, effects and playback code. For caption studies, use the linked time to inspect the motion yourself. The Creator clip links open the original files on GitHub, with the sample times in the notes. Each exercise suggests how to use a lesson. The implementation and tests below identify what made it into the place.

### Playback

Use **Prev** or **Next** to switch scenes, **Pause** to freeze, **Pose** to advance through the authored checkpoints and the **frame number** to replay from the start. **1x** switches to quarter speed. **Hero** cycles through Side, Front and Orbit. **Cycle** switches to Repeat. For close inspection, use Side and Pose together. Timing is authored at 30 frames per second with continuous sampling between frames.

## 01 · Skyline

[![Inverted tuck above the gap](media/flip.jpg)](studies/1-skyline.md)

**The challenge** was to keep the speed of a chase such as [Evade](https://www.roblox.com/games/9872472334/Evade) while showing a convincing landing. Sable runs through a five-frame support phase, reaches the edge, tucks through a full forward rotation over a six-stud gap and opens before touching down.

- Watch frames **46 → 63 → 81 → 85**. At 81 the boots stop. At 85 the body sinks between them.
- The first version lifted the hip target independently of the feet. Adding the same flight offset to both ankle targets keeps the legs within reach. Subtracting horizontal pelvis travel from the planted targets prevents skating.
- The sampled sole endpoints over the decks stayed at least 0.126 studs above the deck between takeoff and landing. Maximum boot-center drift from frame 81 through the end was below 0.000001 studs.

## 02 · Reversal

[![Contact between two armored fighters](media/cross.jpg)](studies/2-reversal.md)

For a close-range exchange inspired by [The Strongest Battlegrounds](https://www.roblox.com/games/10449761463/The-Strongest-Battlegrounds), the trick was making a block, a return and the opponent's loss of balance readable in a single camera view.

- At **21** the defending glove meets the attack. At **39** the body coils. At **50** the other fist reaches the opposing chest plate. Both rigs stay fixed until **53** while the spark burst expands. Look for the delayed heel catch around **69**.
- In the first pass the return fist stopped short. Moving the attacking root forward 0.257 studs and lowering its hand target put the fist center at approximately (0.828, 1.019, −0.074) in the defender's chest frame. The gem face sits at local X = 0.60 and the glove is roughly 0.45 studs across.
- The guard glove centers were 0.468 studs apart. The hold test compares every actor transform over the three-frame interval. Turn off the trail calls in the module to study the body timing alone.

## 03 · Overhead

[![The ball crosses the line after the overhead shot](media/net.jpg)](studies/3-overhead.md)

[Blue Lock: Rivals](https://www.roblox.com/games/18668065416/Blue-Lock-Rivals) suggested a sports challenge. Face away from the goal, track a descending pass and make the two legs exchange roles before contact.

- Step through **23 → 33 → 42 → 49 → 59**. The left knee leads. The right boot accelerates past it. After a short hold, the ball leaves on an independent arc.
- The contact point comes from the solved boot transform. At **42**, the first minimum sampled distance from ball center to the boot envelope was 0.600 studs, matching the radius. At **59**, the center was at (−10.80, 3.94, −1), fully across the goal plane at X = −10.
- The animated flight is deterministic. For a competitive game, keep scoring, ownership and collision validation on the server. The replay itself grants no goals.

## 04 · Leviathan

[![The airborne counter connects with the serpent](media/smash.jpg)](studies/4-leviathan.md)

The boss encounters in [Blox Fruits](https://www.roblox.com/games/2753915549/Blox-Fruits) suggested a scale problem. How can a small actor stay readable alongside a giant moving head? The glowing target circle, changing eye color and opening jaw announce the bite. The camera then frames the space between fist and snout.

- Inspect **22 → 40 → 54 → 66 → 71 → 93**. Fifteen neck segments follow the head. Each segment has its own phase offset and a lower pitch limit near the deck.
- An early version pushed the jaw and neck through the roof. Closing the jaw sooner, raising the bite and limiting the neck pitch kept the geometry above the deck in a second Studio pass.
- At **40**, both boot centers are more than 3.3 studs above the head pivot. At **66** the fist reaches (−2.99, 0, 0) in head space. The pose holds for four frames while the shock ring expands.

## Edit and verify

[Actor](src/Actor.luau) adapts this repository's [Sable](../animation/README.md) design to a custom, anchored presentation rig. The chest drives the shoulders. An analytic two-link solve locates each elbow and knee. In [Motion](src/Motion.luau), local +X points forward and +Z points to the right. Angles in the shot tables are degrees. Heights and hand and foot targets are in studs. [Director](src/Director.client.luau) owns playback and camera selection. [Arena](src/Arena.luau) draws the stage. [Streak](src/Streak.luau) samples a short section of a known path so trails work even when scrubbing backwards.

1. Edit the Luau source under `src`. In PowerShell 7 run `pwsh -File ./kinetic/build.ps1` from the repository root. This rebuilds the place from source. Save any Studio-only edits back to the source files first.
2. Open the rebuilt place, press Play, then run [checks.luau](checks.luau) in the **Client** command bar. It should print `Kinetic passed` with **2224** actor samples. Samples are taken every quarter frame and include the second fighter. The checks cover floor clearance of the actor parts, leg reach and the contact measurements above.
3. For an exact frame, run the following in the Client command bar. Change the two numbers to inspect another scene or pose.

```luau
local controls = game.Players.LocalPlayer.PlayerGui.Kinetic.Control
controls:Fire("Shot", 3)
controls:Fire("Frame", 42)
```

**Review scope.** Tested in Roblox Studio desktop Play, including the four views, pose stepping, 0.25× playback, repeat and automatic cycling. The GIF is a reduced-rate preview of a Studio recording. The checks sample the authored paths and approximate contact surfaces. They do not establish full mesh collision, device performance or multiplayer behavior. The place uses local procedural animation. Reusing the choreography on a standard R15 avatar requires retargeting. The game links are genre references. Characters, staging and motion were built for this exercise.
