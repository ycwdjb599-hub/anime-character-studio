---
name: anime-character-studio
description: "Use for building a rigged, editable stylized 3D character or head in Blender from user artwork, a turnaround video, or both. 根据角色原画或旋转视频制作可编辑的 Blender 插画风、动漫风人物，含多角度拟合和实渲检查。For an existing model, preserve approved work and only edit the requested parts. Skip modeling for discussion or prompt-only requests."
---

# Anime Character Studio

**照着用户认可的图和视频，在 Blender 里做出同一个能动的人。转到两张参考之间，也要认得出这个人。**

Match the approved character in the requested style. Reply in the user's language. For a discussion or prompt request, answer that request and stop.

1. **先看参考 / Inspect.** Look at the actual files. Explain the specific missing views. Ask before generating supplements. If useful, offer the [single-block video prompt](references/inputs.md) and suggest 8–10 seconds. A sheet of the same person at six angles shows one character. Use reliable views already available. Label inferred details.
2. **先做形 / Shape.** Preserve the source and approved front. Match camera, scale and crop. Fit width from the front, depth from the profile, and the turn of the eye corners, temples, cheeks and jaw from three-quarter views. Compare the entire head including the back, hair and ears. Build a stable, editable head. With the expression locked, verify that orbiting the camera alone leaves the base geometry still. Consult [craft notes](references/craft.md) for the first build and to diagnose poor views.
3. **再设色 / Finish.** Match the reference's linework, occlusion, iris, skin and hair in actual renders. Keep expressions working. Fix static geometry before considering subtle view corrections. For a full character, [build and rig the body](references/body.md) as well. Respect a head-only request.
4. **转起来看 / Verify.** Compare actual renders side by side with the reference. Inspect and fix the largest visible mismatch. Recheck the same shot, neighbours and approved front. Watch a full turn, including unused angles and both sides. Test up/down views and real expressions. Revert a closer still that worsens motion. Reopen the separate .blend, check dependencies and deliver it with renders, motion preview and remaining differences.

[Local tools](references/tools.md) are optional. A preset is a starting point. Never present a stock face, a billboard or the input video as a finished model. No upload or paid service is implied.
