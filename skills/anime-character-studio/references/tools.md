# 本地工具 / Local helpers

Optional tools. Run from this skill folder using a separate working directory for outputs. Replace the example paths, including the Blender executable when it is not on PATH. Start each run in an unused destination. The Python CLI uses the standard library. Blender scripts use its bundled Python and NumPy. The scripts do not send files anywhere.

## 参考视频 / Inspect

```sh
python scripts/studio.py doctor
python scripts/studio.py sample "input/turn.mp4" "run/picks" -n 25
```

Use Python 3.10+ with a recent FFmpeg and ffprobe. The CLI also accepts BLENDER_BIN, FFMPEG_BIN and FFPROBE_BIN as executable paths. Set these only for the current process when needed. Invoke Blender by its actual path for the commands below.

Review sheet.jpg, then the original-size frames. The sampler selects by decoded frame index, retaining timestamps. Fill in views.csv yourself using the images. Split changes in direction. Reserve unused frames to check continuity. 25 is an example. A front, a profile, a few strong diagonals and the back can be enough to start. Sample more around occlusion changes.

## 可选起稿 / Optional head study

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 11 -P scripts/portrait.py -- run/study.blend --profile assets/indigo.json
```

Run only in a fresh background process. This builds a new two-bone head study from numbers. It does not infer parameters from an image. Prefer the user's existing model when supplied. The example profiles are original demonstrations. Do not use their faces, colours or hair as a substitute for a character.

Copy a profile to the working folder and adjust it. For the front image, take the midpoint of the eye line as origin. Estimate the face half-width there, excluding ears and hair. Divide measured distances by that half-width. X points right, Z up, the nose faces negative Y. Start with height and depth multipliers of 1. Set eye_gap to half the eye-centre distance, eye_half to half the lid width, iris to its radius and lip_z below zero. Estimate nose and chin depth from a matching profile. Iterate in rendered images. The numerical controls are approximate. Edit the script copy or resulting mesh directly for shapes outside its range.

- See DEFAULT and sections() in [portrait.py](../scripts/portrait.py). Optional profile rows are [z, halfWidth, frontY, backY], bottom to top, before nose/lip relief. Start from the entire built-in curve with endpoints at -1.126 and 1.86. Adjust width and depth independently. Modify surface() for the transition to the cheek.
- Hair options are knot, double, bob, cap, none. Custom strokes and flower placements use model coordinates. Check for clipping and floating parts after every substantial design change. The rig has Head and Neck with custom properties on Portrait Controls for Blink.L, Blink.R, Gaze, LookUp, Smile and Talk. Set these as floating-point values. Use the saved Design.json text block to trace the starting values. It does not automatically update the mesh.

## 回读与试渲 / Reopen and render

```sh
blender -b --factory-startup --disable-autoexec run/study.blend --python-exit-code 11 -P scripts/review.py -- run/check --angles 0 30 -30 45 -45 60 -60 90 -90 180 --tilt --expressions
blender -b --factory-startup --disable-autoexec run/study.blend --python-exit-code 11 -P scripts/review.py -- run/spin --only-orbit --orbit 192 --samples 8 --size 640
python scripts/studio.py viewer run/spin run/player --fps 24 --movie
```

Use real Blender renders. For another model, omit --expressions and set --center X Y Z and --span WIDTH in world units. Choose --offset DEGREES for a different front direction. Z up, camera starts at negative Y. The view script uses an orthographic camera and Cycles CPU for diagnosis at a fixed --frame. It changes camera settings in memory and does not save the model. Use the project's own renderer for custom shading, animation, moving cameras or perspective checks. Do not enable embedded scripts from unknown files. Inspect any file dependencies and invalid drivers in review.json. --audit-only skips renders.

The HTML viewer steps through actual render frames on a horizontal orbit. The MP4 encodes those frames without in-between synthesis. Neither is free 3D navigation. Use the editable Blender file for arbitrary views. A camera orbit alone does not test neck weights or acting.

## 与原片叠线 / Compare an aligned pair

```sh
python scripts/studio.py compare input/aligned.png run/check/yaw-45.0.png run/overlay
```

Open compare.html. Compare matched poses and framing. The helper letterboxes both images and searches each row for sustained colour changes from the margins. See rows.csv for signed differences on a 512 square. --threshold adjusts sensitivity. A transparent or cluttered background, sparse hair, moving crop or clipped margins can invalidate the result. Inspect the overlay before interpreting any number. Also look at the crown, inner face and moving eyes manually. This tool does not fit a mesh or judge likeness.
