# 多视角验收与精修 / Visual review

Use this after reference selection. Honor the user's requested scope, style, accepted views, deadlines and review points. A head-only request ends at the head. For a full build, review the head early while changes are cheap, then check it again in the final rig and lighting. Continue through the requested stages unless the user asked to approve a stage.

## 美术目标 / Art targets

The percentages express the intended level of visual fidelity. Use the visible criteria to judge the work. Without a user rating or an agreed, reproducible measurement, report specific matches, differences and uncertainty in words. Never supply an invented percentage. A silhouette error in pixels, a technical test or a count of frames cannot establish likeness.

| Reference-backed view | Aim | Inspect at matched scale, pose and expression |
| --- | --- | --- |
| Front | 95% | Preserve the approved identity and expression. Match hair framing, eye spacing, upper-lid overlap, mouth corners and chin. |
| Left and right 30° and 45° | 90% each | Keep the gaze, far eye, cheek turn and jaw recognizable as the same person. Check brow and iris placement against the lids. |
| Left and right 60° and 90° | 85% each | Match eye occlusion and the forehead–nose–lip–chin profile. Check ear exposure, jaw depth and the neck transition. |
| Back and hair | 85% | Compare volume, parting, tied hair, ornament locations and their overlap from both sides. |
| Overall finish | 90% | Match the reference's line weight, skin light and shadow, colour, iris highlights, hair texture and material response. |

Use the targets as priorities. At the front, even a small change in expression deserves attention. At 30° and 45° the face and gaze should still read the same at normal viewing size. At steep angles allow minor detail differences while preserving the characteristic silhouette. Compare the same scale again at close range to separate a styling choice from a defect.

**每个有可靠参考的关键视角底线为 80%。单项明显失真就继续修，其他角度再好也不能抵消。** Treat a different-looking face, unreadable gaze, a broken silhouette, or a sudden change during a turn as a failure. The floor never replaces the higher target. Respect the user's explicit acceptance of an intentional difference.

For each side, distinguish a matched reference from an inferred view. Inspect unseen sides and gentle high/low angles for continuity, volume and clipping. Label uncertain details. Do not assign similarity to an unseen angle, mirror a reference silently or require a video after the user chose stills.

## 每轮怎么做 / Iteration

1. **Establish the baseline.** Preserve the original, the approved front and the current best editable file. Match camera, scale, crop, pose and lighting before judging geometry. For a new head inspect 0°, both 30°, 45°, 60°, 90°, the back and slight high/low views. Add the actual reference angles when different. For local edits focus on affected views and protected features.
2. **Inspect the images.** Open the renders next to the references. Look at the whole head, then the relevant detail. Identify the single most distracting difference and where it first appears in motion. Check the adjacent frames and any angle left out of the fit. For example, if the far eye touches the face edge at 45°, compare the eye corner and cheek arc at 35°, 45° and 55° before changing eye spacing.
3. **Make a real correction.** Work on a new candidate. Use [the troubleshooting guide](craft.md) to test one plausible cause. Change the model or shading, render again under matched conditions and inspect the results. An inspection, a proposal or exporting another copy does not count as a correction.
4. **Select and repeat.** Compare reference, best and candidate at the problem view, its neighbours, opposite side and approved front. Keep the improvement only if protected features, motion and expressions hold up. Otherwise return to the best version and try a different cause. Continue with the largest remaining fixable issue. Do not stop at the first improvement or after a fixed number of rounds.
5. **Verify the selected version.** Make a second visual pass even when the baseline looks good. Check the full 360° turn at playback speed, transitions and seam, then inspect adjacent frames around suspect angles. Check blinks, gaze, smile and mouth opening where supported. For a full character also check proportions, clothing, skinning and [requested movements](body.md). Reopen the saved best file. Show previews from that version. If a check reveals a regression, return to step 2.

Reuse valid evidence for untouched areas. During production keep a brief checkpoint in the project's existing work log or a new local note such as `work/visual-review.md`. Update it each round. Include the best file, protected views, failing angle, reference and before/after render paths, change, keep/revert decision and next action. On resume, confirm the files and user decisions still match and pick up from there. Never overwrite the user's original or assume that the newest file is the best one.

## 何时结束 / Decision to finish

- **Ready for review.** Required work and visual checks are complete. Evidence supports the targets, protected views hold up and no major unresolved issue remains. Supply the editable model, a matched comparison including the weakest view, a continuous turn, requested motion and a short account of remaining differences. Reserve final aesthetic approval for the user.
- **Continue.** If a visible mismatch has a feasible correction, do it now. A successful rig check, an exported movie or a high average is insufficient. Do not ask the user to prompt another round.
- **Partial or paused.** Stop at a user-requested checkpoint, a genuine blocker or a documented plateau. For a plateau, compare multiple materially different attempts against the best version and explain why they failed. Try any remaining promising alternative and finish independent work first. Honor a request to stop immediately. Keep the best file, mark what was not verified and give the next actionable step. If only frames were sampled, say so and leave continuous playback unverified.

In the handoff separate **visual review**, **technical checks** and **user decisions**. A user may accept a deliberate trade-off. Carry that decision forward and continue any other requested work.
