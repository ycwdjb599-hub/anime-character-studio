---
name: anime-character-studio
description: "Use for building a rigged, editable stylized 3D character or head in Blender from user artwork, a turnaround video, or both. 根据角色原画或旋转视频制作可编辑的 Blender 插画风、动漫风人物，含多角度拟合和实渲检查。For an existing model, preserve approved work and only edit the requested parts. Skip modeling for discussion or prompt-only requests."
---

# Anime Character Studio

**照着用户认可的图和视频，在 Blender 里做出同一个能动的人。转到两张参考之间，也要认得出这个人。**

Reply in the user's language. For discussion or a prompt request, answer and stop. Keep existing edits and approved references in scope.

## 新人物先确认参考 / Before building a new character or head

For a new build, read [reference intake and video prompts](references/inputs.md). Inspect the actual files. Without references, explain what to send and wait for an image or clip. If the user requested original artwork, agree on the design before modeling. Skip this intake for ongoing work and targeted edits to an existing model.

1. Tell the user what each reference establishes, what is missing or inferred and how it affects this character. Check both sides separately. Ask permission before generating any extra views. A repeated character on a sheet is one person.
2. Respect decisions already made. A usable clip counts as A. Inspect it and use reliable views. An explicit images-only instruction counts as C. In either case, state remaining assumptions and proceed without repeating the menu or prompt.
3. **只有图片、还没做选择时，即使已有六视图和全身三视图，也要先让用户选。** Explain what a steady 8–10 second head orbit would clarify. Present **A** send an existing clip, **B** create one with the supplied prompt, **C** proceed with images alone. Include the matching prompt from the reference guide in this reply. For a six-view head sheet, copy the block verbatim. Keep duration and extra style descriptions out of the block.
4. **Wait for the choice.** End the reply before writing build scripts, creating a mesh or test rendering. A general request to make the character, detailed pictures, silence or permission to generate more stills cannot select C. For A or B, wait for the video unless the user changes their choice.

## 建模与检查 / Build and review

1. **先做形 / Shape.** Preserve the source and approved front. Match camera, scale and crop. Fit width from the front, depth from the profile, and the turn of the eye corners, temples, cheeks and jaw from three-quarter views. Compare the entire head including the back, hair and ears. Build a stable, editable head. With the expression locked, verify that orbiting the camera alone leaves the base geometry still. Consult [craft notes](references/craft.md) for the first build and to diagnose poor views.
2. **再设色 / Finish.** Match the reference's linework, occlusion, iris, skin and hair in actual renders. Keep expressions working. Fix static geometry before considering subtle view corrections. For a full character, [build and rig the body](references/body.md) as well. Respect a head-only request.
3. **转起来看 / Verify.** Compare actual renders side by side with the reference. Inspect and fix the largest visible mismatch. Recheck the same shot, neighbours and approved front. Watch a full turn, including unused angles and both sides. Test up/down views and real expressions. Revert a closer still that worsens motion. Reopen the separate .blend, check dependencies and deliver it with renders, motion preview and remaining differences.

[Local tools](references/tools.md) are optional. A preset is a starting point. Never present a stock face, a billboard or the input video as a finished model. No upload or paid service is implied.
