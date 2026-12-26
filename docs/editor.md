# Sync a rig to an effect

This is a reference for adapting an effect to your own animated character. The example marker names and review exercises are design suggestions. Publishing a clip, granting access and verifying playback on multiple clients require a separate test with your rig and experience.

## Start from the contact pose

1. Open the [Animation Editor](https://create.roblox.com/docs/animation/editor) from the Avatar tab. Select the same rig type and proportions you plan to ship. Block the strongest contact pose first. Check the hand or tool against the target from the gameplay camera and from the side.
2. Add a windup, a quick approach, follow-through and recovery. Keep the planted foot in place during the windup. Preview without effects until the movement reads at game distance. For a running upper-body action, remove unnecessary leg keys so the locomotion track can continue.
3. Open timeline settings and choose **Show Animation Events**. Scrub to each pose, use **Edit Animation Events**, select **Add Event** and save. The marker can carry a string parameter such as a side or color variant. Renaming a keyframe alone won't create a marker. [Event editor](https://create.roblox.com/docs/animation/events) · [KeyframeMarker](https://create.roblox.com/docs/reference/engine/classes/KeyframeMarker)

| Marker | Pose to look for | Visual response |
| --- | --- | --- |
| `Charge` | Arm reaches its furthest backswing | Gather light around the wrist. Keep the face clear. |
| `Release` | Hand accelerates toward the target | Turn off the charge. Start a short trail between two attachments on the moving prop. |
| `Contact` | Hand reaches the intended contact plane | End the trail. For a staged shot, emit a brief burst at contact. For combat, wait for a confirmed hit before showing a hit spark. |
| `Recover` | Arm returns to guard | Shut down lingering emitters. Let existing particles fade. |

Bind each marker through `AnimationTrack:GetMarkerReachedSignal()` before playback. Keep a single set of listeners per reusable track. Changing playback speed then moves the visual cue with the pose. A fixed delay can drift. Verify the attachment positions and particle lifetime using Roblox’s [trail](https://create.roblox.com/docs/effects/trails) and [particle](https://create.roblox.com/docs/effects/particle-emitters) guides.

## Get the clip into a game

- **Save the editable version.** Studio stores the editor save in ServerStorage. Use **Publish to Roblox** for a reusable cloud animation ID and check that the game references the intended version. [Save and export](https://create.roblox.com/docs/animation/editor#save-an-animation)
- **Check rights and access separately.** Keep the author, source and permitted uses with the asset. Include third-party source files in a public repository only with redistribution rights. To grant runtime access, open the animation in Creator Hub and check **Permissions → Experiences** for the destination experience. Cross-owner sharing is supported. [Roblox asset guidance](https://create.roblox.com/docs/projects/assets) · [Animation permissions announcement](https://devforum.roblox.com/t/sharing-animation-assets-with-connections-and-groups/3892540/1)
- **Load once per rig.** Use the Animator under the Humanoid, or an AnimationController with an Animator on a custom rig. Each call to `Animator:LoadAnimation()` creates a track. Reuse it for repeated plays and rebuild the binding when the rig is replaced. [Playback guide](https://create.roblox.com/docs/animation/using) · [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator)
- **Choose priority by purpose.** Use Idle for a rest pose, Movement for locomotion and Action for a strike. Tracks compete per joint. At a total weight of 1, lower priorities stop contributing to that joint. Equal-priority tracks blend by weight. Check the keyed joints and fades before raising a priority. [AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority)
- **Plan who sees the effect.** A replicated Animator must originate on the server. The owning player can start a track on their character. For a shared NPC, load and start the track on the server. Test the effect separately on a second client. Let the server validate combat and send confirmed contact data to observers. [Animation replication](https://create.roblox.com/docs/reference/engine/classes/Animation) · [Server validation](https://create.roblox.com/docs/scripting/security/client-server-boundary)

## Review before shipping

| Try this | Expected result | If it fails |
| --- | --- | --- |
| Replay at half speed and double speed | The contact cue stays on the same pose | Check marker spelling, published version and listener setup. |
| Cancel immediately after release | The trail stops even when the last marker never fires | Turn off ongoing effects on cancellation and `Stopped`. Use `Ended` for cleanup that must wait for the fade to finish. [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) |
| Trigger ten times, then respawn and retry | One burst per contact | Check duplicate markers, listeners on old rigs and repeated track loads. |
| Run while striking | Feet keep stepping | Check for leg keys and competing full-weight tracks. |
| Watch from a second client | Both players see one intended impact | Inspect playback ownership, the effect delivery path and any overlap between local prediction and server confirmation. |

## Video chapter index

These timestamps come from the creators’ published chapter lists. Use the Roblox documentation above for current API and permission behavior.

- Tomiasz, *Learn to Animate in Roblox* (2025) — [posing at 0:50](https://www.youtube.com/watch?v=X4XF34dK1JE&t=50s) and [publishing at 7:21](https://www.youtube.com/watch?v=X4XF34dK1JE&t=441s).
- BrawlDev, *Roblox Advanced Scripting #20* (2024) — [priority at 15:04](https://www.youtube.com/watch?v=zSK7bOoxuig&t=904s), [events at 22:03](https://www.youtube.com/watch?v=zSK7bOoxuig&t=1323s) and [debugging at 25:45](https://www.youtube.com/watch?v=zSK7bOoxuig&t=1545s).
