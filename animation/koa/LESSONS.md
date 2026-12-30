# Koa in motion · A field guide for game animators

Choose a problem, watch the movie at normal speed, then open the matching Blender file. Pause one frame before the action and predict what will happen. If the pose gives away the direction, weight and target, the animation is doing useful work for the player.

The numbered studies run at **24 fps**. Cinderfall runs at **30 fps**. Frame 1 is time zero. To move a beat between timelines, use `seconds = (frame - 1) / fps`. Frame numbers below are local to each scene.

These Blender scenes use named controls and baked transforms on rigid parts. The camera, scenery and effects are staged for each shot. For a game, recreate the important poses on the target rig, decide which system moves the character, and test the result from the player's camera. The checks below were done in Blender. Roblox avatar compatibility, gameplay and device performance remain untested.

### Where to change the motion

| Scenes | Source | First thing to inspect |
|---|---|---|
| 01, 04, 09, 15 | [creatures.py](source/studies/creatures.py) | Ear and head delays, shell pivots, growth curves |
| 02, 07, 10, 14 | [parkour.py](source/studies/parkour.py) | Plant intervals and paths through obstacles |
| 03, 05, 12 | [flight.py](source/studies/flight.py) | Paw offsets, flight arcs and saddle targets |
| 06, 08, 11, 13 | [combat.py](source/studies/combat.py) | Grip ownership, blade depth and attack timing |
| Cinderfall | [motion.py](source/cinderfall/motion.py) and [effects.py](source/cinderfall/effects.py) | The swing angle and the trail that samples it |

For shared character changes, start with `koa()` in [rig.py](source/studies/rig.py). It takes world-space hands and feet and solves the elbows and knees between them and the body. Adjust a target before changing the limb solver.

## Make an intention readable

### 01 · A treat in sight — [Watch](gallery/01.mp4) · [Edit](gallery/01.blend)

Biscuit's ears perk at **10**, the head turns at **17**, the hind legs load at **33**, and the pounce starts at **38**. The seven-frame delay between hearing and looking gives the player time to notice the change. During the jump, a short segment connects each moving paw to the body so the feet stay attached when the legs stretch.

**Try it.** Hide the carrot and pause at 33. Ask a viewer to point to the landing spot. If they guess wrong, turn the muzzle and front paws toward the target before adding an attention effect.

### 04 · Sleepy hatchling — [Watch](gallery/04.mp4) · [Edit](gallery/04.blend)

Pepper nods at **16**, slumps at **39**, then jolts awake between the bubble pop at **59** and the wide eyes at **63**. The bubble follows a point on the rotating snout. The tail responds progressively later toward its tip.

**Loop check.** The animated transforms match at 1 and 97. Play **1–96** so the first pose appears once per cycle. After editing, compare the motion from 96 to 1 with 1 to 2. Matching endpoints can still hide a speed change.

### 09 · The fake-out hatch — [Watch](gallery/09.mp4) · [Edit](gallery/09.blend)

The crack starts at **26**. From **40 to 68** the audience gets just over a second to wonder if the egg is stuck. Pip kicks at **72**, lands at **87** and chirps at **104**. The shell halves share a zigzag edge. The lid has its own pivot, so it can separate while the lower cup stays put.

**Try it.** Shorten the hold for repeated hatches. Keep the kick, lid departure and landing together. Check from the side that the chick stays inside before the reveal and the feet land on the front lip.

## Put feet, paws and props in the right place

### 02 · Rooftop skid — [Watch](gallery/02.mp4) · [Edit](gallery/02.blend)

The braking curve moves a boot **2.215 scene units** between **36 and 52**. From 52 onward both boot positions stay fixed while Koa teeters at **61**. The furthest scarf and tail controls still move about 1.99 and 3.29 units from their lock positions.

**Retest the ledge.** The closest sole vertex cleared the edge by only **0.001872** units. Give a gameplay ledge extra room for different shoes, approach speeds and animation blending. Measure the toe, since the boot pivot can be safely inland while the toe hangs over.

### 03 · Hot egg juggling — [Watch](gallery/03.mp4) · [Edit](gallery/03.blend)

The egg starts on the right paw, leaves at **8**, passes its apex near **16** and lands on the left at **25**. Each toss turns once. While held, the egg follows the paw. In flight it interpolates between release and catch locations with an added arc proportional to `4 * t * (1 - t)`. That term vanishes at both ends.

**Catch check.** At **1, 25, 49, 73 and 97**, the egg centre sits 0.951 units above the receiving paw. Recompute that offset for a new prop. Scrub the frames on either side of each catch for a jump or an early wrist dip.

### 05 · Three bounces — [Watch](gallery/05.mp4) · [Edit](gallery/05.blend)

| Launch → landing | Flight intervals | Deepest compression frame | Bed centre height |
|---|---:|---:|---:|
| 9 → 23 | 14 | 26 | 0.970 |
| 30 → 51 | 21 | 54 | 0.751 |
| 59 → 88 | 29 | 91 | 0.435 |

Each landing leads the deepest compression by three frames. The generator scales peak height with the square of flight time and keeps the outer rim fixed. If game physics supplies the jump, let the character follow that trajectory and drive the bed and knee bend from landing speed. Check the feet against the moving centre throughout compression.

### 07 · Wall run to backflip — [Watch](gallery/07.mp4) · [Edit](gallery/07.blend)

The right sole plants at **26–31**, the left at **36–41**, then the right at **46–50**. Each planted boot showed zero measured drift. The pivots sit 0.285 units from the wall during contact. A small lift while the boots turn keeps the toe from cutting through the floor.

**Try it.** Set a contact target relative to the wall and solve the knee toward it while the hips travel. Release at **52**. Recheck the sole corners during the transition, the facing direction after the turn at **78**, and both feet at **88**.

### 10 · The shortcut — [Watch](gallery/10.mp4) · [Edit](gallery/10.blend)

Koa takes the high lane while Chime ducks at **56**, clears the gate at **68**, bounds at **78** and brakes at **105**. Folding the ears and raising the stance to clear the paving solved different clearance problems. No pet–player or gate surface intersections appeared in the sampled frames.

**Retest with a moving player.** Turn sharply as the pet leaves the gate. Give the pet a destination beside the player and slow it before it reaches the slot. At frame 64 only three of eleven camera rays reached Chime. Try a lower camera and a taller pet.

## Give weapons weight and opponents clear cues

### Cinderfall · The original strike — [Watch](gallery/Cinderfall.mp4) · [Edit](gallery/Cinderfall.blend)

At **30 fps**, Koa coils at **30**, lifts at **36**, hangs at **53** and swings at **65**. The boots plant at **69** and the hammer strikes at **72**. That **100 ms** gap lets the body brace before the blow. At 24 fps the same gap is 2.4 frames. Preserve the timing in seconds when scheduling events.

The golden sweep follows sampled hammer positions. Retiming the grip also requires retiming or rebuilding the trail, floor light, sparks and camera kick. The review caught overlapping brass bands on the hammer and tight framing during the return. After the fixes, the 172 character and weapon meshes passed the sampled check, and the controls matched at 1 and 145. Play **1–144**. Recheck the frame edges around **111** with a longer weapon.

### 06 · Stuck hammer — [Watch](gallery/06.mp4) · [Edit](gallery/06.blend)

The hammer stays pinned through the failed pulls at **18** and **39** and the brace at **62**. The release pose is **69**. After that the heavy head follows its own path, with the grip calculated from the rotated shaft. Koa tucks at **81** and sits at **93**. The hammer lands separately at **102**.

**Try it.** Lock the tool first and let both hands follow it during the struggle. Watch the release without dust. If the handle slips before 69, adjust the torso or elbow reach.

### 08 · Perfect parry — [Watch](gallery/08.mp4) · [Edit](gallery/08.blend)

The generator computes the crossing of the two blade lines and brings the blade faces together in depth at **46**. Koa compresses on that same frame. The deflection follows at **51**, then the counter at **76**. The flash uses the crossing point.

**Retest from above.** Turn off the star and check the gap at 45, 46 and 47. A convincing screen overlap can hide a miss in depth. When implementing a parry, decide the allowed input interval separately from the visible contact pose.

### 11 · Hammer recall — [Watch](gallery/11.mp4) · [Edit](gallery/11.blend)

The paw controls the handle through **42**. During free flight the hammer head drives the handle. After recall at **74**, Koa ducks at **84**, clears the weapon at **92** and catches it behind his back at **103**. The right paw and grip coincide there. The drag at **109** carries the remaining momentum into the shoulders.

**Retest the handoff.** Compare position and orientation just before and after 42 and 103. A longer handle changes the catch position even when the head travels along the same curve. Check the returning head against the ears and scarf.

### 13 · Four-arm combo — [Watch](gallery/13.mp4) · [Edit](gallery/13.blend)

| Attack | Cue → strike | Lead time at 24 fps |
|---|---|---:|
| Violet jab | 14 → 30 | 0.67 s |
| Ice cross | 41 → 49 | 0.33 s |
| Red uppercut | 67 → 84 | 0.71 s |
| Solar hammerfall | 112 → 151 | 1.63 s |

These intervals measure the gap between animation markers. Test player reaction times separately. The last windup includes a lift at **139**. Hide the colored seals and pause before each strike. Ask which arm is coming and where it will land. If the ice cross is hard to read, start the shoulder motion earlier before speeding up the rest of the combo.

## Keep two characters connected

### 12 · Dragon takeoff — [Watch](gallery/12.mp4) · [Edit](gallery/12.blend)

Koa grips at **29**, finds the stirrup at **44**, swings a leg over at **63** and settles at **75**. From then on the grip and stirrup targets share Nimbus's local space. A separate saddle orientation keeps Koa's lean from pulling the knees away during the bank at **143**.

**Retest with a different rider.** The original checks sampled every third frame from 75 and found less than 0.00001 scene units of deviation at the hands, boots and knees. For new proportions, inspect the leg crossing before the lock and check every frame through launch at **114**.

### 14 · Bridge rescue — [Watch](gallery/14.mp4) · [Edit](gallery/14.blend)

Koa slides at **32** and clears the beam at **56**. Chime leaps at **81** and blends onto the carry target by **95**. Hand contact already appears at **83** and continues while Koa rolls at **131**. If the game needs a pickup event, decide whether it belongs at first touch or at the secure hold.

**Check visibility separately from collision.** The sampled beam missed Koa, and at least ten of eleven camera rays reached Chime in every sampled frame. The hand overlap is deliberate. Inspect the ears and face from a second camera, especially when the scarf sweeps across the roll.

### 15 · Dawn guardian — [Watch](gallery/15.mp4) · [Edit](gallery/15.blend)

Sol emerges at **22**. The body grows from **48 to 84**, with crown, armor and long feathers following from **62 to 84**. Delaying those details keeps the hatchling recognizable. The pose opens before the shield blocks at **108, 121 and 134**. Sol gathers at **146** and releases the wave at **155**.

**Test without particles.** Hide the sparks and wave rings. Check that the hatchling fits inside the closed shell, the wing tips stay in frame, Koa remains visible behind the guardian, and the body still signals the blast. For gameplay, check the shield's actual protected area against the visual disc.

## Before using a study in a game

1. **Pick one source of movement.** If a controller moves the player, remove duplicate forward travel from the animation. Preserve the local step and plant timing.
2. **Anchor the critical contact.** Use a surface for a planted foot, a grip for a held prop, or the saddle for a mounted rider. Recalculate offsets when sizes change.
3. **Test the transition.** Enter and leave the move at different speeds. Interrupt it before contact, during contact and after release. Check for stuck attachments, lingering effects and duplicate hit events.
4. **Review from gameplay distance.** Check the smallest intended viewport, repeat at low frame rates, and inspect fast crossings between frames. Integer-frame samples can miss a collision.
5. **Measure the target asset.** The Blender mesh review sampled a principal assembly at one pose per study, with UV checks disabled for procedural colors. Floor offsets can be intentional for a held egg or flying creature. Recheck the exported rig, materials, scene cost and actual device playback independently.
