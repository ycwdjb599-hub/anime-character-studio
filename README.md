<p align="center">
  <img src="docs/media/studio.svg" alt="Anime Character Studio · Codex × Blender" width="100%"><br>
  <img src="docs/media/plum.webp" alt="阿笺身着红梅初雪，同一角色侧望、抬头和眨眼的三张 Blender 渲染" width="100%">
</p>

<p align="center"><strong>从一张原画，到会转头、会笑的 Blender 角色</strong></p>

<p align="center">
  <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases/latest/download/anime-character-studio.zip"><strong>下载 Skill ZIP</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases">更新记录</a>
  &nbsp; · &nbsp; <a href="docs/README.en.md">English</a>
</p>

## 用两句话开始

**第一句，安装。** 在装有 Blender 的电脑上打开 Codex，发这条消息安装 [Anime Character Studio](https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio)。

```text
请用 $skill-installer 从以下仓库安装
ycwdjb599-hub/anime-character-studio
目录 skills/anime-character-studio
```

**第二句，做你的角色。** 安装后新开对话，附上一张你有权使用的角色图。想先把脸做好，可以这样说。

```text
用 $anime-character-studio
把图里的人物做成可编辑的 Blender 角色。
先看正脸、左右斜脸、侧脸和连续转面。
我确认后再做身体、服装和绑定。
```

只有图片时，Codex 会先说清哪些细节有依据、哪些还要推测，再等你选。补图前会征求你的同意。

- **A　发已有视频**　直接附上头部转面，Codex 会检查哪些角度可用。
- **B　生成一段视频**　把头部图和 [整段提示词](skills/anime-character-studio/references/inputs.md) 放进即梦等工具，建议设为 8–10 秒。生成后把视频发回同一对话。
- **C　只用原图**　直接说“只用图片建模”。没拍到的部分会标明推测。

<details>
<summary><strong>手动安装、升级和运行环境</strong></summary>

下载 [发布包](https://github.com/ycwdjb599-hub/anime-character-studio/releases/latest/download/anime-character-studio.zip)，解压到项目的 `.agents/skills/`，确认 `anime-character-studio` 文件夹里直接放着 `SKILL.md`。

从 v0.1.1 升级到 v0.1.2 时，先备份自己的改动，替换 `SKILL.md` 并加入 `references/quality.md`，然后新开对话。若 Blender 安装在自定义位置，把可执行文件路径告诉 Codex。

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

阿笺是这套工作流的开发案例，经过多轮建模、人工选稿和精修。下载包提供 Codex 指令、本地脚本和两组起稿参数。请自备 Blender 和角色素材。阿笺的工程、服装和原始视频不在包内。

## 怎么判断做完了

Codex 会优先修最差的角度，复查相邻视角、另一侧和已认可的正脸。某一帧更像了，转动却突然变脸，就回退到更好的版本。交付时分开说明外观与绑定检查结果，并记录未完成项，方便接着做。

[分角度美术目标](skills/anime-character-studio/references/quality.md) 供看图判断。缺少参考的角度会单独说明，脚本不会自动给角色打相似度分数。

[查看 Skill](skills/anime-character-studio/SKILL.md)　·　[眼神与轮廓](skills/anime-character-studio/references/craft.md)　·　[全身与绑定](skills/anime-character-studio/references/body.md)　·　[本地工具](skills/anime-character-studio/references/tools.md)
