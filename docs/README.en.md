<p align="center"><a href="../README.md">中文</a> &nbsp;·&nbsp; <strong>English</strong> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a> &nbsp;·&nbsp; <a href="README.ko.md">한국어</a></p>

<p align="center">
  <img src="media/studio.svg" alt="Anime Character Studio · Codex × Blender" width="100%"><br>
  <img src="media/plum.webp" alt="Three Blender renders of A-Jian in her winter outfit, looking up and winking" width="100%">
</p>

<p align="center"><strong>Turn a drawing into an editable Blender character with Codex.</strong></p>

<p align="center">
  <a href="https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip"><strong>Download latest source ZIP</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases">Releases</a>
  &nbsp; · &nbsp; <a href="https://patreon.com/TYDevLab">Support on Patreon</a>
</p>

## Two messages to get started

One installation supports Chinese, English, Japanese and Korean. Write in your preferred language or ask for a specific one, such as “Give me the video prompt in Japanese.” [English workflow and prompts](../skills/anime-character-studio/references/locale/en.md)

**1. Install the skill.** On a computer with Blender installed, ask Codex to install [Anime Character Studio](https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio).

```text
Use $skill-installer.
GitHub owner  ycwdjb599-hub
Repo  anime-character-studio
Install the same-named skill
from the skills folder.
```

> **We recommend turning on Persistent mode first** to keep modeling, comparing renders and refining the details over several passes. Choose Ultra or Max if available.

**2. Attach your art.** In a new chat, share a character drawing you have permission to use. To review the face before committing to a full build, try this.

```text
Use $anime-character-studio
to make an editable character
in Blender from my art.
Show the front, both profiles,
both three-quarter views and
a full head turn. Wait for my
feedback before building the
body, clothes and rig.
```

With stills alone, Codex explains which details it can see and what it would have to infer. It asks before generating more art and waits for your choice.

- **A · Use a clip you have.** Send a head turn. Codex checks which views are reliable.
- **B · Make a clip.** Use a head study and the [video prompt](../skills/anime-character-studio/references/locale/en.md#head-orbit-video-prompt) in a video tool. Try an 8–10 second orbit and return the clip to the same chat.
- **C · Work from stills.** Say “use the images alone.” Codex will flag inferred details.

<details>
<summary><strong>Manual installation, upgrades and requirements</strong></summary>

Extract the [latest source ZIP](https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip). Copy the entire `skills/anime-character-studio` folder into your project's `.agents/skills/`. Check for `.agents/skills/anime-character-studio/SKILL.md`.

To upgrade, back up local edits, replace the whole skill folder and start a new chat. All four sets of prompts live in `references/locale/`. If Blender is installed in a custom location, give Codex the executable path.

The optional tools use Python 3.10+, FFmpeg and ffprobe. Tested with Blender 5.1.2. Run `python scripts/studio.py doctor` from the skill folder to check dependencies. Run `python tests/smoke.py` from the full repository to test the sample build, reopening, rendering and frame extraction. Set `BLENDER_BIN` if needed.

</details>

## Save 45° for last

When building A-Jian, I used the 30° and 60° views to shape her face and saved 45° for a check. As the head turns, watch how much of the far eye is visible and where the cheek starts to taper toward the chin.

<p align="center">
  <img src="media/study.webp" width="56%" alt="Six frames from a head turn, spanning front to profile">
  <img src="media/turn.webp" width="42.5%" alt="A full 360-degree orbit around the finished Blender head">
  <br><sub>Left · Frames from the reference video　　Right · One Blender model</sub>
</p>

**Look at the rightmost face below.** The early cheek ran almost straight to the chin. In the refined model the cheek rounds out slightly before the jaw narrows.

<p align="center">
  <img src="media/refined.webp" alt="The refined model rendered at 0, 30 and 45 degrees" width="100%">
  <br><sub>Refined model　·　Front　 /　 30°　 /　 45°</sub>
</p>

<details>
<summary><strong>Compare the early renders</strong></summary>

<img src="media/early.webp" alt="Earlier renders of A-Jian with a straighter jawline in three-quarter view" width="100%">

</details>

Once the base mesh was in place, too little of the far eye showed at 60°. This is how I described the adjustment.

> At 60°, show a little more of the far eye. Let it slip naturally out of sight as the face reaches profile. Keep the transition smooth.

## One motion, three outfits

Watch her lean forward and smile. Each outfit uses the same performance, so you can compare the movement of the sleeves, hems and hair ornaments.

<p align="center">
  <img src="media/costumes.webp" alt="Three Blender outfits side by side with the same motion" width="100%">
  <br><sub>First Dress　 /　 Plum Blossom Snow　 /　 Spring Lion</sub>
</p>

A-Jian was developed through several rounds of modeling, human selection and refinement. The skill includes guides in four languages, Codex instructions, local scripts and two sample profiles. Bring your own artwork and Blender installation. A-Jian's project files, outfits and source footage are not included.

## What counts as finished?

Codex works on the weakest view first, then checks nearby angles, the other side and the approved front. If a still improves but the face jumps during a turn, it reverts to the better version. The handoff separates visual review from technical checks and records unfinished work for the next session.

The [view-by-view targets](../skills/anime-character-studio/references/quality.md) guide visual judgment. Inferred angles are labeled. The scripts do not calculate a likeness score.

[Read the skill](../skills/anime-character-studio/SKILL.md)　·　[Faces and eyes](../skills/anime-character-studio/references/craft.md)　·　[Body and rig](../skills/anime-character-studio/references/body.md)　·　[Local tools](../skills/anime-character-studio/references/tools.md)

## License

The original skill files listed in the [license scope](../skills/anime-character-studio/LICENSE-SCOPE.md) are available under the [MIT License](../skills/anime-character-studio/LICENSE). A-Jian demo images, videos, models and outfits, `docs/media/`, and third-party materials are not covered.
