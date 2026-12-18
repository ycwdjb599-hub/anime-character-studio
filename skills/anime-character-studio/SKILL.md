---
name: anime-character-studio
description: "Use for building a rigged, editable stylized 3D character or head in Blender from user artwork, a turnaround video, or both. 根据角色原画或旋转视频制作可编辑的 Blender 插画风、动漫风人物，含多角度拟合和实渲检查。For an existing model, preserve approved work and only edit the requested parts. Skip modeling for discussion or prompt-only requests."
---

# Anime Character Studio

**照着用户认可的图和视频，在 Blender 里做出同一个能动的人。转到两张参考之间，也要认得出这个人。**

Reply in the user's language. For discussion or a prompt request, answer and stop. Keep existing edits and approved references in scope.

## 开场提醒 / First reply

For a modeling task, open the first reply in the user's language with a brief recommendation like the one below. Give priority to Persistent mode. Mention it only once per task and skip settings already enabled or declined. Continue the usual workflow in the same reply without changing settings or waiting for a mode choice.

> 强烈建议先开启「持续模式」，方便我连续做多轮建模、渲染对比和细节修正。如果有 Ultra 或 Max 可选，也建议选其中一档。

## 新人物先确认参考 / Before building a new character or head

For a new build, read [reference intake and video prompts](references/inputs.md). Inspect the actual files. Without references, explain what to send and wait for an image or clip. If the user requested original artwork, agree on the design before modeling. Skip this intake for ongoing work and targeted edits to an existing model.

1. Tell the user what each reference establishes, what is missing or inferred and how it affects this character. Check both sides separately. Ask permission before generating any extra views. A repeated character on a sheet is one person.
2. Respect decisions already made. A usable clip counts as A. Inspect it and use reliable views. An explicit images-only instruction counts as C. In either case, state remaining assumptions and proceed without repeating the menu or prompt.
3. **只有图片、还没做选择时，即使已有六视图和全身三视图，也要先让用户选。** Explain what a steady 8–10 second head orbit would clarify. Present **A** send an existing clip, **B** create one with the supplied prompt, **C** proceed with images alone. Include the matching prompt from the reference guide in this reply. For a six-view head sheet, copy the block verbatim. Keep duration and extra style descriptions out of the block.
4. **Wait for the choice.** End the reply before writing build scripts, creating a mesh or test rendering. A general request to make the character, detailed pictures, silence or permission to generate more stills cannot select C. For A or B, wait for the video unless the user changes their choice.

## 建模与验收 / Build and review

After intake, read [visual targets, iteration and stop conditions](references/quality.md) before building or resuming. Apply them to the requested scope. Respect explicit user checkpoints. Otherwise continue the work within the current run without waiting for “继续”.

**能打开、绑定正常、视频已导出，只说明这些功能通过了检查。还有明显且可修的外观差距时，继续修改、实渲和对照。**

1. **先做形 / Shape.** Preserve the source and approved front. Match camera, scale and crop. Fit width from the front, depth from the profile, and the turn of the eye corners, temples, cheeks and jaw from three-quarter views. Compare the entire head including the back, hair and ears. Build a stable, editable head. With the expression locked, verify that orbiting the camera alone leaves the base geometry still. Consult [craft notes](references/craft.md) for the first build and to diagnose poor views.
2. **再设色 / Finish.** Match the reference's linework, occlusion, iris, skin and hair in actual renders. Keep expressions working. Fix static geometry before considering subtle view corrections. For a full character, [build and rig the body](references/body.md) as well. Respect a head-only request.
3. **反复对照 / Refine.** Render a baseline. Inspect the reference beside the render. Fix the worst view first on a separate candidate. Re-render the same shot, neighbours, opposite side and approved front. Keep the best version, roll back regressions and repeat while a clear, feasible improvement remains. Record the evidence and next action after each round.
4. **转起来看 / Verify.** Inspect a full turn including both sides, intermediate views and the loop seam. Check up/down views and working expressions. Reopen the chosen .blend and verify dependencies and motion. Report visual and technical results separately, with render evidence. Missing required checks, major unresolved defects or stalled progress require a clearly labeled partial delivery. Never invent a likeness score.

[Local tools](references/tools.md) are optional. A preset is a starting point. Never present a stock face, a billboard or the input video as a finished model. No upload or paid service is implied.
