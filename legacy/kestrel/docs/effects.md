# Diagnose a charge, dash or impact

**Operator’s guide.** These are suggested isolation tests for a mechanical bird striking a target. Use a duplicate of the demo for experiments. The tests also apply to custom variants that add beams, particles or camera movement. The linked documentation describes engine behavior. This page makes no claims about completed playtests.

Pick one symptom. Save the starting camera and playback speed. Change one thing, replay from the same start, then restore the original setting to see whether the fault returns.

## Charge

| What you see | Likely cause | Try this and look for the result |
| --- | --- | --- |
| One arc bows away from the ring | A [Beam](https://create.roblox.com/docs/effects/beams) uses the first attachment’s positive X axis and the second attachment’s negative X axis to place its control points. | Set both curve sizes to zero. If the straight chord connects the right points, keep the endpoints still and correct one tangent at a time. Restore the curve. Check the joins from above. |
| The ring disappears when the camera orbits | A flat beam can turn edge-on. | Compare the same arc with `FaceCamera` on and off. For a world-space floor marker, also check from ground level. Keep a solid center mark if a camera-facing ribbon makes the footprint ambiguous. |
| The charge looks stronger than the collision | A large area reaches peak brightness during preparation. | Hide the glow and check the folding wings and shrinking gap. Bring back only enough glow to identify the source. Compare the two frames in grayscale. The strongest small patch should land on contact. |

Riot’s [VFX artists on readable effects](https://www.riotgames.com/en/artedu/visual-effects) and their [video lesson](https://www.youtube.com/watch?v=3QKK2o5rWSQ) provide the art direction behind the last test. Try describing the move using only its shapes.

## Dash

| What you see | Likely cause | Try this and look for the result |
| --- | --- | --- |
| A ribbon appears during flight but vanishes when you jump directly to a pose | A [Trail](https://create.roblox.com/docs/effects/trails) records movement between samples. A still pose has no travel history. | Replay from before takeoff. For a deterministic still, use a fixed streak between two known points. A screenshot of a jumped-to pose alone cannot establish whether the live trail works. |
| The path cuts corners during a slow bank | [MinLength](https://create.roblox.com/docs/reference/engine/classes/Trail#MinLength) controls how far an attachment must travel before a new segment forms. | Reduce the threshold, restart the flight and inspect the curve at the same speed. If the error remains, check how often the bird’s pose actually changes. |
| A line connects the target to the launch perch | The trail sampled the return teleport. | Disable the trail and [clear its segments](https://create.roblox.com/docs/reference/engine/classes/Trail#Clear) before returning the rig. Enable it again at takeoff. Run two consecutive flights. The gap should stay empty between runs. |

## Impact

| What you see | Likely cause | Try this and look for the result |
| --- | --- | --- |
| Sparks start across the entire target | A [particle emitter on a part](https://create.roblox.com/docs/effects/particle-emitters) may sample its volume. | Use a point attachment at the contact position with a standard box-shaped emitter. Check from the side. The first sparks should cluster at the surface. Sphere and cylinder emitters need a part parent. |
| A spark cloud follows the retreating bird | [LockedToPart](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#LockedToPart) carries active particles with the emitter. | Move the burst source onto a stationary target attachment and disable locking. Repeat with the bird immediately leaving. Fragments should continue from the strike point. |
| The burst keeps firing while playback is paused at contact | Continuous emission is enabled or every frame inside the contact interval triggers another burst. | Disable continuous emission. Trigger [one burst](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Emit) when playback crosses contact. Hold the pose longer than the longest particle lifetime. The cloud should clear. Replay from the start and check it fires once again. |

## Cost and comfort

**If the close shot stutters**, halve particle diameter while keeping count and lifetime constant. At fixed distance, a sprite then covers roughly one quarter of its old screen area. A large improvement suggests checking [overlapping transparency](https://create.roblox.com/docs/performance-optimization/improve) first. Compare frame times during the same beat with the [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler). Record the device, quality setting, camera distance and longest observed frame in each run. A reduction in screen area alone cannot predict the speedup.

**If motion obscures the result**, try a fixed camera, a steady charge outline and a brief change in the target’s shape. Keep the timing and destination identical. Roblox exposes [Reduced Motion](https://create.roblox.com/docs/production/publishing/accessibility#reduced-motion) for interface animation. In a custom 3D scene, explicitly decide which decorative effects to suppress. Check that a viewer with sound muted can still identify the action and its outcome.
