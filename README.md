<p align="center"><strong>中文</strong> &nbsp;·&nbsp; <a href="docs/README.en.md">English</a> &nbsp;·&nbsp; <a href="docs/README.ja.md">日本語</a> &nbsp;·&nbsp; <a href="docs/README.ko.md">한국어</a></p>

<p align="center">
  <img src="docs/media/studio.svg" alt="Anime Character Studio · Codex × Blender" width="100%"><br>
  <img src="docs/media/plum.webp" alt="阿笺身着红梅初雪，同一角色侧望、抬头和眨眼的三张 Blender 渲染" width="100%">
</p>

<p align="center"><strong>让画里的角色在 Blender 里动起来</strong></p>

<p align="center">
  <a href="https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip"><strong>下载最新源码 ZIP</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases">更新记录</a>
  &nbsp; · &nbsp; <a href="https://patreon.com/TYDevLab">在 Patreon 上支持我</a>
</p>

## 用两句话开始

一次安装即可使用中文、英文、日文和韩文。直接用你习惯的语言提问，或指定“请用日语给我视频提示词”。[查看中文建模流程和提示词](skills/anime-character-studio/references/locale/zh.md)

**第一句，安装。** 在装有 Blender 的电脑上打开 Codex，发这条消息安装 [Anime Character Studio](https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio)。

```text
请用 $skill-installer 安装
以下 GitHub 仓库的同名技能。
作者 ycwdjb599-hub
仓库 anime-character-studio
位置 skills 目录下
```

> **建议先开启「持续模式」**，方便连续建模、对照渲染并细修。如果可以选择 Ultra 或 Max，也建议选其中一档。

**第二句，做你的角色。** 安装后新开对话，附上一张你有权使用的角色图。想先把脸做好，可以这样说。

```text
用 $anime-character-studio
按图制作可编辑的 Blender 角色。
先给我看正脸、两侧斜脸和侧脸，
再看一圈连续转面。
我确认后再做身体、服装和绑定。
```

只有图片时，Codex 会先说清哪些细节有依据、哪些还要推测，再等你选。补图前会征求你的同意。

- **A　发已有视频**　直接附上头部转面，Codex 会检查哪些角度可用。
- **B　生成一段视频**　把头部图和 [整段视频提示词](skills/anime-character-studio/references/locale/zh.md#头部环绕视频提示词) 放进即梦等工具，建议设为 8–10 秒。生成后把视频发回同一对话。
- **C　只用原图**　直接说“只用图片建模”。没拍到的部分会标明推测。

<details>
<summary><strong>手动安装、升级和运行环境</strong></summary>

解压[最新源码 ZIP](https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip)，把其中的 `skills/anime-character-studio` 整个文件夹复制到项目的 `.agents/skills/`。确认文件路径为 `.agents/skills/anime-character-studio/SKILL.md`。

从旧版升级时，先备份本地改动，再替换整个技能文件夹并新开对话。四种语言的提示词都在 `references/locale/`。若 Blender 安装在自定义位置，把可执行文件路径告诉 Codex。

可选的本地工具使用 Python 3.10+、FFmpeg 和 ffprobe，已在 Blender 5.1.2 测试。在 Skill 目录运行 `python scripts/studio.py doctor` 检查依赖。在完整源码仓库根目录运行 `python tests/smoke.py` 可测试示例建模、回读、渲染和抽帧。必要时设置 `BLENDER_BIN`。

</details>

## 先把 45° 留到最后

做阿笺时，我先用 30° 和 60° 调脸型，特意把中间的 45° 留着。等模型转到这一帧，再看远侧眼睛还露出多少、脸颊从哪里开始往下巴收。

<p align="center">
  <img src="docs/media/study.webp" width="56%" alt="阿笺的头部转面参考，正面到侧面共六个角度">
  <img src="docs/media/turn.webp" width="42.5%" alt="阿笺的 Blender 模型完整旋转一圈，展示两侧脸和后脑">
  <br><sub>左 · 参考视频抽帧　　右 · 同一个 Blender 模型转一圈</sub>
</p>

**看下图最右边的脸。** 早期试渲里，从面颊到下巴几乎是一条直线。调整后先有一段柔和的弧线，再慢慢收窄。

<p align="center">
  <img src="docs/media/refined.webp" alt="精修后的正面、30° 和 45° 同一模型实渲" width="100%">
  <br><sub>精修后　·　正面　 /　 30°　 /　 45°</sub>
</p>

<details>
<summary><strong>展开对照早期试渲</strong></summary>

<img src="docs/media/early.webp" alt="阿笺早期试渲，观察右侧斜脸的下颌线和眼尾" width="100%">

</details>

修完底模，阿笺转到 60° 时，远侧的眼睛还是露得太少。我用这句话描述要改的地方。

> 转到 60° 时，让远侧的眼睛多露一点。接近正侧面时，让它自然被遮住。整个过渡要平滑。

## 同一个动作，换三套衣服

看她歪头笑的那一刻。三套造型用的是同一段动作，衣袖、裙摆和发饰让轮廓有了不同的变化。

<p align="center">
  <img src="docs/media/costumes.webp" alt="同一段 Blender 动作，阿笺身穿初衣、红梅初雪、醒狮闹春并排演示" width="100%">
  <br><sub>初衣　 /　 红梅初雪　 /　 醒狮闹春</sub>
</p>

阿笺是这套工作流的开发案例，经过多轮建模、人工选稿和精修。Skill 提供四语使用指南、Codex 指令、本地脚本和两组起稿参数。请自备 Blender 和角色素材。阿笺的工程、服装和原始视频不在包内。

## 怎么判断做完了

Codex 会优先修最差的角度，复查相邻视角、另一侧和已认可的正脸。某一帧更像了，转动却突然变脸，就回退到更好的版本。交付时分开说明外观与绑定检查结果，并记录未完成项，方便接着做。

[分角度美术目标](skills/anime-character-studio/references/quality.md) 供看图判断。缺少参考的角度会单独说明，脚本不会自动给角色打相似度分数。

[查看 Skill](skills/anime-character-studio/SKILL.md)　·　[眼神与轮廓](skills/anime-character-studio/references/craft.md)　·　[全身与绑定](skills/anime-character-studio/references/body.md)　·　[本地工具](skills/anime-character-studio/references/tools.md)

## 许可

技能目录中列明的原创说明、提示词、脚本和两组起稿参数采用 [MIT 许可证](skills/anime-character-studio/LICENSE)。[授权范围](skills/anime-character-studio/LICENSE-SCOPE.md)不包含阿笺的演示图、视频、模型、服装、`docs/media/` 或第三方素材。
