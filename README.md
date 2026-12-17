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

上传一张你有权使用的角色原画。已有侧面图、视频或可编辑模型也可以一起给。素材不足时，先决定要不要补图。可选的转面视频建议 8–10 秒，[这里有可复制的提示词](skills/anime-character-studio/references/inputs.md)。

```text
用 $anime-character-studio 根据附件做可编辑的 Blender 人物。先检查参考图，缺少哪些角度请告诉我，补图前征求同意。先做头部，给我正面、左右斜侧面、正侧面实渲和连续转面。等我选定脸型和神态，再做身体、服装和绑定。
```

Attach a drawing of your character and any existing views, footage or model. Try this request.

```text
Use $anime-character-studio to build an editable Blender character from my reference. Ask before generating extra views. Show me the head from the front, both three-quarter views, both profiles and a continuous turn. Wait for my feedback before making the body, clothes and rig.
```

## 范围与验证 / Scope and validation

这是给 Codex 使用的建模工作流和本地工具。示例脚本按输入的尺寸生成头部草稿。角色相似度、斜侧面、表情和动作仍需逐项看图确认。下载包不含 Blender、成品角色或私人参考素材。

Codex reads the references and performs the modeling work. The optional head scaffold uses measurements you supply. Expressions, likeness, skinning, unseen areas and motion need visual review. Blender, finished characters and personal reference media are not bundled.

[本地工具说明 / Tools](skills/anime-character-studio/references/tools.md) · [斜面与眼睛 / Craft](skills/anime-character-studio/references/craft.md) · [全身绑定 / Rigging](skills/anime-character-studio/references/body.md)

脚本测试环境为 Blender 5.1.2、Python 3.10 以上和带 ffprobe 的新版 FFmpeg。仓库内的 `python tests/smoke.py` 会在临时目录测试内置样例的生成、回读、实渲、转面、视频抽帧和轮廓检查。它只验证工具运行。角色是否好看，需要用未见过的参考独立建模后再看。

使用非标准安装路径时，把 Blender 可执行文件的路径告诉 Codex，或设置 `BLENDER_BIN`。在已解压的 Skill 目录中运行 `python scripts/studio.py doctor` 可以检查本地依赖。

For the optional tools use Python 3.10+, Blender (tested with 5.1.2) and recent FFmpeg with ffprobe. In the skill folder run `python scripts/studio.py doctor`. Set `BLENDER_BIN` if needed. Run `python tests/smoke.py` from the source repository for the full script test. It does not score the likeness of a character.
