# Visual and Studio review

**27 December 2026** · [Open the gallery](../README.md#gallery) · [Watch the Studio capture](../media/supernova.mp4)

The brief included seven visual references. One was a sheet of motifs and another paired a blue vortex with red slashes. The result is eight original studies. The table describes what carried over and what changed. It does not claim that the effects outperform a particular game.

| Reference | Studio result | Visual judgment |
| --- | --- | --- |
| 1 · Elemental projectile sheet | [Event Horizon](../media/event-horizon.jpg) | The bright rim keeps the dark center visible as the tail crosses the screen. The design develops one cosmic projectile in 3D. The rest of the sheet and its pixel grid are outside this study. |
| 2 · Crimson ground burst | [Fault Star](../media/impact.jpg) | The white glint stays in front of red smoke and black radial strokes. The original has softer ink-like edges. Here the streaks read as longer shards. |
| 3 · Suspended gold seals | [Solstice](../media/solstice.jpg) | Opposing rotation separates the two discs. The central tether and sparks remain legible from the front. The high view reveals the engraving but shortens the apparent chain. |
| 4 · Blue funnel | [Stormbreak](../media/stormbreak.jpg) | The lightning narrows to a floor contact while the blue spiral widens above it. At high bloom some near-white branches merge at the base. |
| 4 · Red crossing blades | [Crosscut](../media/crosscut.jpg) | Two cuts sweep across each other. The short white flash clears before the red trails. A floor ring marks the center. |
| 5 · Rising orange fire | [Cinder Crown](../media/cinder-crown.jpg) | Bent, tapered flame tips rise above a low spiral. The gaps between tips keep the crown readable. The shapes are smoother than the angular reference. |
| 6 · Sun with torn bands | [Solar Tide](../media/solar-tide.jpg) | Six shells travel at different speeds. Reducing core brightness and bloom restored orange between the bright strips. The surface is cleaner and less densely scratched than the illustration. |
| 7 · Three violet tethers | [Nightfall](../media/nightfall.jpg) | Alternating planes make each link distinct. Moving the dark outline back fixed missing-looking links. A floating crystal anchors the chains in place of a character. |

## Why playback matters

[![Frame from Fault Star with the delayed smoke visible](../media/impact.jpg)](../media/supernova.mp4)

At 15.44 seconds in the reel, Fault Star shows its delayed smoke behind the white glint. Compare the [direct pose preview](../media/fault-star.jpg), which isolates the radial geometry. A jump to the featured pose leaves out earlier emitter bursts. For smoke timing, play the shot normally or use quarter speed.

## Tests on the packaged place

The same [client test](../src/StudioTests.luau) passed on desktop and in Studio's iPhone 13 landscape simulator. It builds each shot twice, evaluates eight times per detail level including the featured pose and final clear, rewinds, checks emitter speed and pause, and calls destruction twice. It also samples the Crosscut flash on synthetic 12, 30 and 60 Hz timelines, then plays two simultaneous effects, cancels one twice and checks that the other clears on its own.

| Shot | Full beams | Lite beams | Featured time |
| --- | ---: | ---: | ---: |
| Solar Tide | 760 | 214 | 1.65 s |
| Nightfall | 921 | 402 | 1.36 s |
| Solstice | 825 | 274 | 1.53 s |
| Stormbreak | 622 | 246 | 1.75 s |
| Fault Star | 507 | 207 | 1.16 s |
| Cinder Crown | 403 | 161 | 1.18 s |
| Crosscut | 274 | 146 | 1.31 s |
| Event Horizon | 215 | 144 | 1.71 s |

Counts include all beams created for one cast, including layers that appear at different times. They exclude emitters, lights and attachments. They are useful for comparing variants. They cannot predict a frame rate.

## Device checks and limits

| Nightfall · Lite | Solstice · High view |
| --- | --- |
| ![Landscape simulator showing Lite and the transport controls](../media/phoneNova.jpg) | ![Landscape simulator with the high camera showing both seals](../media/phoneHigh.jpg) |

- **Desktop.** All seven on-screen buttons changed the expected state when clicked. The gallery stills and recording used Studio Play graphics level 19. Automatic quality can produce less bloom. The test setting was restored afterward.
- **Phone simulator.** The iPhone 13 landscape preset was 844 × 390. We checked the rendered interface, Full and Lite modes, and the high camera. Simulated mouse input did not confirm touch activation. No physical phone was tested.
- **Recording.** A local Studio capture stepped through the eight effects approximately every 3.5 seconds. The viewer normally cycles every 3.81 seconds. The gallery contains peak poses. The MP4 is a silent, scaled copy of the capture.
- **Scope.** This was local Studio Play. There was no Roblox cloud publication, live multiplayer test, gameplay integration or device performance certification. Repeated casts in a busy scene need profiling before shipping.
