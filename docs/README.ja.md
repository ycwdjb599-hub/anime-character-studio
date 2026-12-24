<p align="center"><a href="../README.md">中文</a> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <strong>日本語</strong> &nbsp;·&nbsp; <a href="README.ko.md">한국어</a></p>

<p align="center">
  <img src="media/studio.svg" alt="Anime Character Studio · Codex × Blender" width="100%"><br>
  <img src="media/plum.webp" alt="冬の装いの阿笺。横目で見る、見上げる、ウインクする表情を Blender でレンダリング" width="100%">
</p>

<p align="center"><strong>一枚の絵から、Blender で動かせるキャラクターへ</strong></p>

<p align="center">
  <a href="https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip"><strong>最新版のソース ZIP をダウンロード</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases">リリース履歴</a>
  &nbsp; · &nbsp; <a href="https://patreon.com/TYDevLab">Patreonで応援する</a>
</p>

## 2つのメッセージで始める

一度インストールすれば日本語、中国語、英語、韓国語の4言語で使えます。日本語で話しかけるか、「動画用のプロンプトは英語でください」のように言語を指定してください。[日本語の制作手順とプロンプト](../skills/anime-character-studio/references/locale/ja.md)

**1. スキルをインストールする。** Blender が入っているパソコンで Codex を開き、次のメッセージを送って [Anime Character Studio](https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio) をインストールします。

```text
$skill-installer で次の GitHub
リポジトリの skills フォルダから
リポジトリと同名のスキルを
インストールしてください。
所有者 ycwdjb599-hub
リポジトリ anime-character-studio
```

> **まずは継続モード（Persistent mode）がおすすめです。** モデリング、レンダリング結果の比較、細部の修正を続けて行えます。Ultra または Max が選べる場合は、どちらかをおすすめします。

**2. 原画を添えて制作を依頼する。** 新しいチャットを開き、使用する権利のあるキャラクターの絵を添付します。まず顔を確認したいときは、次のように依頼します。

```text
$anime-character-studio を使い、
添付の絵から Blender で編集できる
キャラクターを作ってください。
まず正面、左右の斜めと真横、
一周する動画を見せてください。
私が確認してから、体と衣装の制作、
リギングに進んでください。
```

静止画だけの場合、Codex は資料から分かる点と推測が必要な点を説明してから、次の選択を待ちます。追加の絵を作る前にも確認します。

- **A　手元の動画を使う**　頭部の回転動画を送ると、参考にできる角度を確認します。
- **B　動画を作る**　頭部の設定画と[動画用プロンプト](../skills/anime-character-studio/references/locale/ja.md#頭部を一周する動画用プロンプト)を動画生成ツールに渡します。長さは8〜10秒が目安です。できた動画を同じチャットに送ってください。
- **C　画像だけで進める**　「この画像だけで作って」と伝えます。推測した部分は明記します。

<details>
<summary><strong>手動インストール、更新、動作環境</strong></summary>

[最新版のソース ZIP](https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip) を展開し、中の `skills/anime-character-studio` フォルダを丸ごとプロジェクトの `.agents/skills/` にコピーします。`.agents/skills/anime-character-studio/SKILL.md` があることを確認してください。

更新する場合は、手元の変更をバックアップしてからスキルのフォルダ全体を置き換え、新しいチャットを開きます。4言語のプロンプトは `references/locale/` にあります。Blender のインストール先を変更している場合は、実行ファイルのパスを Codex に伝えます。

任意のローカルツールには Python 3.10 以上、FFmpeg、ffprobe を使います。Blender 5.1.2 で検証済みです。スキルのフォルダで `python scripts/studio.py doctor` を実行すると依存関係を確認できます。リポジトリのルートで `python tests/smoke.py` を実行すると、サンプルの生成、再読み込み、レンダリング、フレーム抽出を確認できます。必要に応じて `BLENDER_BIN` を指定します。

</details>

## 45°は最後のチェックに残す

阿笺（アージエン）を作ったときは、30°と60°を使って顔の形を整え、間の45°を確認用に残しました。頭が回るにつれて、奥の目がどれだけ見えるか、頬のどこから顎に向かって細くなるかに注目してください。

<p align="center">
  <img src="media/study.webp" width="56%" alt="参考動画から抜き出した正面から横顔までの6つの角度">
  <img src="media/turn.webp" width="42.5%" alt="完成した頭部を Blender で一周して見る">
  <br><sub>左 · 参考動画からの抜き出し　　右 · 同じ Blender モデルを一周</sub>
</p>

**下の一番右の顔を見てください。** 初期のレンダリングでは、頬から顎までがほぼ直線でした。修正後は頬に柔らかな丸みがあり、そこから徐々に顎に向かって細くなります。

<p align="center">
  <img src="media/refined.webp" alt="同一モデルを正面、30°、45°からレンダリングした修正後の比較" width="100%">
  <br><sub>修正後　·　正面　 /　 30°　 /　 45°</sub>
</p>

<details>
<summary><strong>初期のレンダリングと見比べる</strong></summary>

<img src="media/early.webp" alt="初期の阿笺。斜めから見た頬と顎のラインに注目" width="100%">

</details>

ベースメッシュを整えた後も、60°で奥の目が隠れすぎていました。そこで、こう伝えました。

> 60°のところで奥の目がもう少し見えるようにしてください。真横に近づくにつれて自然に隠れるようにし、途中で形が急に変わらないようにしてください。

## 同じ動きで3着を見比べる

首をかしげて笑う瞬間に注目してください。3着とも同じモーションを使っているので、袖や裾、髪飾りの動きの違いが分かります。

<p align="center">
  <img src="media/costumes.webp" alt="3種類の衣装を着た阿笺が同じ動きをする Blender の比較映像" width="100%">
  <br><sub>最初の装い　 /　 紅梅と初雪　 /　 春を祝う獅子舞</sub>
</p>

阿笺は、モデリングと人の目による選定、修正を繰り返して仕上げた制作例です。スキルには4言語のガイド、Codex 用の指示、ローカルスクリプト、2種類の初期設定が含まれます。Blender と原画はご用意ください。阿笺のプロジェクトファイル、衣装、元の動画は同梱していません。

## 仕上がりをどう確認するか

Codex は最も違和感のある角度から直し、その前後、反対側、承認済みの正面を再確認します。静止画が改善しても回転中に顔が急に変わる場合は、より良い版に戻します。納品時には見た目とリグの検証結果を分け、未完了の作業も記録します。

[角度ごとの確認項目](../skills/anime-character-studio/references/quality.md)を見ながら判断します。資料のない角度は明記し、スクリプトによる類似度の自動採点は行いません。

[スキル本体](../skills/anime-character-studio/SKILL.md)　·　[目線と輪郭](../skills/anime-character-studio/references/craft.md)　·　[全身とリグ](../skills/anime-character-studio/references/body.md)　·　[ローカルツール](../skills/anime-character-studio/references/tools.md)

## ライセンス

[適用範囲](../skills/anime-character-studio/LICENSE-SCOPE.md)に記載されたオリジナルのスキルファイルは、[MIT ライセンス](../skills/anime-character-studio/LICENSE)で提供します。阿箋（A-Jian）のデモ画像・動画・モデル・衣装、`docs/media/`、第三者の素材は対象外です。
