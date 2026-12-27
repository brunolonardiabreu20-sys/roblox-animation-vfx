# Five visual checks for three moves

The dash has the clearest direction. The contact light is less convincing. It hits the correct end of the bird but can obscure the tip of the beak. These judgments compare Studio captures with published examples. Stills cannot establish timing, frame rate or equivalent impact feel.

## 1 · Charge

![Charge pose](../media/charge.jpg)

[Volleyball Legends](https://static.deltiasgaming.com/2025/05/Volleyball-legends.jpg) separates the serve meter from the heading indicator. Here the contracting circle shows buildup and the ground arrows show direction. The wing hid the gap in the first version. Moving it in front of the beak and leaving a dim guide made the remaining charge legible. **Comparable separation of aim and power.** The inward fragments are easier to lose than a solid meter at phone scale.

## 2 · Dash

![Dash pose](../media/dash.jpg)

The [Strongest Battlegrounds side dash](https://image.thenerdstash.com/2024/02/The-Strongest-Battlegrounds-Side-Dash-1024x576.jpg) keeps the head clear while narrow cyan streaks describe travel. We replaced blunt bars with seven tapered streaks, folded the tips toward the tail and placed the live Trail behind the body. **Comparable directional clarity.** The brightest streak can merge with the glowing wing at smaller sizes. Try Pose 3 with Effects off.

## 3 · Contact and dissipation

| At 1.215 s | At 1.340 s |
| --- | --- |
| ![Contact](../media/contact.jpg) | ![Expanding ring](../media/burst.jpg) |

In the [Untitled Boxing Game still](https://www.online-station.net/mobile-game/692385), the strongest light is localized between the fighters. Our first pass placed a broad white disc against an already luminous yellow target. The updated prism uses a matte amber center. We narrowed the core and tapered the splinters. **The contact point reads, with less fine detail at the center than the boxing reference.** During playback a single request for 18 particles supplements the geometry. Pose inspection omits time-dependent dust and the live Trail.

## 4 · Near miss

![Near miss](../media/clear.jpg)

The [Blade Ball arena preview](https://tenor.com/view/blade-ball-blade-ball-fight-roblox-koji-kcji-gif-15796098406250574562) keeps the path to the threat visible. In our first miss, the belly crossed the prism and the target's own glow suggested contact. We lifted the route, extended its endpoint and dimmed the target. The miss now passes above the prism with no burst or recoil. **The hit and miss are distinct at this camera angle.** Multi-target combat readability remains untested.

## 5 · Flare and landing

| Braking | Landing ripple |
| --- | --- |
| ![Raised panels](../media/brake.jpg) | ![Ground contact](../media/perch.jpg) |

Compare the shadow and runway markings in the [Pilot Training Flight Simulator preview](https://odysee.com/@gamerwei2:f/roblox-ptfs-landing-competition-md11:3). The falcon rises slightly before the feet plant and the chassis settles once. We lifted the body off the foot plane, dimmed the launch lights, removed the horizon stripe from this shot and added a pose at 1.74 seconds. **Comparable ground cues in profile.** The shallow ripple becomes a thin line at lower angles.

## Studio results · December 25, 2026 ET

Open MotionLab.rbxlx, start **Play** and run this in the **Server** command bar.

```lua
print(require(game.ReplicatedStorage.Checks)())
```

The packaged place returned this result.

```text
PASS | 12 runs | 122 pooled descendants | 21 pose resets | teardown clean
```

- Each of the three moves was sampled at 15, 30, 60 and 120 steps per second. Those frequencies exercise the timeline. They do not measure client frame rate.
- Each run checked final effect visibility and pool size. Talon bottoms stayed at Y = 0.53 after 1.64 s on Perch. The miss check samples vertical clearance on the final segment. The paths are staged without collision detection.
- Toggling effects after a hit preserves the spent flag. The test checks that re-enabling them cannot produce a second burst. During a separate live Play run the client reported **Strike 1, Feint 0, Perch 0**. These are emitter requests. The number of particles drawn depends on client settings.
- The client cycled all 21 poses, exercised both speeds and hid the effects. The 122 descendants belong to the Effects folder. The stable count and teardown check do not measure GPU load or exclude every possible leak.
- Studio's iPhone 13 landscape preset at 844 × 390 kept the action clear of the controls. No physical phone, multiplayer latency, published rig or cloud animation was tested. Studio also reported unrelated plugin icon warnings.

| Contact | Clearance | Landing |
| --- | --- | --- |
| ![Strike on phone](../media/phone.jpg) | ![Feint on phone](../media/phoneMiss.jpg) | ![Perch on phone](../media/phoneLand.jpg) |

Each shot restarts with a cut. Quarter speed retimes the poses and solid effects. Native trail and particle lifetimes still use wall time. Reduced motion selects the pose viewer. There is no camera shake. The [short GIF](../media/flight.gif) samples live footage at a lower frame rate. Use Play to judge responsiveness.
