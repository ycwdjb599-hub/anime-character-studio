# Anime Character Studio

用一张人物图开始，把角色做成能在 Blender 里编辑、转动和做表情的三维人物。先看看原图没交代清楚什么，再决定要不要补图或拍一个转面。头部特写和全身角色都可以指定。

Build an editable Blender character from artwork and optional turnaround footage with Codex. Start with a drawing, add missing views when useful, and inspect real renders between the reference angles.

**[下载 Skill ZIP / Download](https://github.com/ycwdjb599-hub/anime-character-studio/releases/latest/download/anime-character-studio.zip)** · [版本记录 / Releases](https://github.com/ycwdjb599-hub/anime-character-studio/releases) · [查看指令 / Inspect the skill](skills/anime-character-studio/SKILL.md)

## 安装 / Install

在能运行本机 Blender 的 Codex 中复制下面这句。安装完成后，在下一轮输入 `$anime-character-studio` 检查是否可用。

```text
请用 $skill-installer 从 https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio 安装这个 Skill。
```

Or paste this into Codex with local Blender access.

```text
Use $skill-installer to install https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio
```

**手动安装 / Manual install**　也可以下载上方 ZIP，解压到项目的 `.agents/skills/`，确认中间只有一层 `anime-character-studio`，再用 Codex 打开这个项目。

Extract the release ZIP into your project's `.agents/skills/` and open the project in Codex. Check the final path matches this example.

```text
.agents/skills/anime-character-studio/SKILL.md
```

## 第一次使用 / First run

上传一张你有权使用的角色原画就能开始。已有头部特写、侧面图、视频或可编辑模型，可以一起发。做全身时，建议再给一张看得清衣服和身材比例的图。

```text
用 $anime-character-studio 根据附件做可编辑的 Blender 人物。先给我看头部的正面、左右斜侧面、正侧面和连续转面。等我选定脸型和神态，再做身体、服装和绑定。
```

Codex 会先说明图中能确认的细节和需要推测的地方。补画角度前会征求你的同意。新角色只有图片时，即使给了多视图，Codex 也会先给出[可复制的视频提示词](skills/anime-character-studio/references/inputs.md)，等你选择后再建模。

| 选择 | 你可以怎么做 |
| --- | --- |
| A · 已有转面视频 | 直接发视频。Codex 会检查哪些角度可用。 |
| B · 想补一段视频 | 把头部图和提示词交给即梦等工具，建议生成 8–10 秒，再把视频发回来。 |
| C · 只用图片 | 直接说“只用图片建模”。Codex 会说明哪些部分需要推测，继续制作。 |

水平转面有助于判断远侧眼睛何时被挡住、面颊如何过渡。它不能补全俯仰视角。若你已经提供可用视频或明确选择只用图片，Codex 会沿用你的选择。

Attach a drawing of your character and any existing views, footage or model. For a new character with still images alone, Codex explains what is missing, supplies a copyable prompt and waits for your choice. You can send an existing head turn, make an 8–10 second orbit with the prompt, or ask to work from stills alone. A usable video or an explicit stills-only request settles the choice up front.

```text
Use $anime-character-studio to build an editable Blender character from my reference. Show me the head from the front, both three-quarter views, both profiles and a continuous turn. Wait for my feedback before making the body, clothes and rig.
```

## 怎么判断该继续修还是交付 / Visual review

选定参考素材后，Codex 会把原画、当前最佳版和候选版放在同一机位下比较，优先修最差的角度，再检查相邻角度、另一侧和已认可的正脸。如果静帧更像了，转动时却突然变脸，就保留原来的最佳版。你不必每轮都说“继续”。

[分角度美术目标和验收方法](skills/anime-character-studio/references/quality.md)覆盖正脸、两侧斜脸、侧脸、后脑和整体画风。百分比用来表达美术预期。没有可靠参考的角度会标明推测，脚本不会自动给人物打相似度分数。

交付时会分开说明外观和技术检查结果。若受阻或多种尝试都没改善，会保留最佳文件，标明未完成项，并在本地记录下一步。中断后可在同一项目继续。

Codex compares the weakest view with the reference and the best saved version. It rechecks nearby angles, the opposite side and the approved front, and keeps a local record for resuming. [Visual targets](skills/anime-character-studio/references/quality.md) guide artistic review. Technical checks alone cannot establish likeness.

## 范围与验证 / Scope and validation

这是给 Codex 使用的建模工作流和本地工具。示例脚本按输入的尺寸生成头部草稿。角色相似度、斜侧面、表情和动作仍需逐项看图确认。下载包不含 Blender、成品角色或私人参考素材。

Codex reads the references and performs the modeling work. The optional head scaffold uses measurements you supply. Expressions, likeness, skinning, unseen areas and motion need visual review. Blender, finished characters and personal reference media are not bundled.

[本地工具说明 / Tools](skills/anime-character-studio/references/tools.md) · [斜面与眼睛 / Craft](skills/anime-character-studio/references/craft.md) · [全身绑定 / Rigging](skills/anime-character-studio/references/body.md)

脚本测试环境为 Blender 5.1.2、Python 3.10 以上和带 ffprobe 的新版 FFmpeg。仓库内的 `python tests/smoke.py` 会在临时目录测试内置样例的生成、回读、实渲、转面、视频抽帧和轮廓检查。它只验证工具运行。角色是否好看，需要用未见过的参考独立建模后再看。

使用非标准安装路径时，把 Blender 可执行文件的路径告诉 Codex，或设置 `BLENDER_BIN`。在已解压的 Skill 目录中运行 `python scripts/studio.py doctor` 可以检查本地依赖。

For the optional tools use Python 3.10+, Blender (tested with 5.1.2) and recent FFmpeg with ffprobe. In the skill folder run `python scripts/studio.py doctor`. Set `BLENDER_BIN` if needed. Run `python tests/smoke.py` from the source repository for the full script test. It does not score the likeness of a character.
