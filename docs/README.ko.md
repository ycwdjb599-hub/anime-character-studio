<p align="center"><a href="../README.md">中文</a> &nbsp;·&nbsp; <a href="README.en.md">English</a> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a> &nbsp;·&nbsp; <strong>한국어</strong></p>

<p align="center">
  <img src="media/studio.svg" alt="Anime Character Studio · Codex × Blender" width="100%"><br>
  <img src="media/plum.webp" alt="겨울옷을 입은 아젠이 옆을 보고, 위를 올려다보고, 윙크하는 세 가지 표정의 Blender 렌더링" width="100%">
</p>

<p align="center"><strong>그림 속 캐릭터를 Blender에서 움직여 보세요</strong></p>

<p align="center">
  <a href="https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip"><strong>최신 소스 ZIP 다운로드</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/ycwdjb599-hub/anime-character-studio/releases">릴리스 기록</a>
  &nbsp; · &nbsp; <a href="https://patreon.com/TYDevLab">Patreon에서 후원하기</a>
</p>

## 메시지 두 개로 시작하기

한 번만 설치하면 한국어, 중국어, 영어, 일본어로 사용할 수 있습니다. 원하는 언어로 대화하거나 “영상 프롬프트는 영어로 써 줘”처럼 언어를 지정하세요. [한국어 제작 과정과 프롬프트](../skills/anime-character-studio/references/locale/ko.md)

**1. 스킬을 설치하세요.** Blender가 설치된 컴퓨터에서 Codex를 열고 다음 메시지를 보내 [Anime Character Studio](https://github.com/ycwdjb599-hub/anime-character-studio/tree/main/skills/anime-character-studio)를 설치하세요.

```text
$skill-installer 를 사용해서
아래 GitHub 저장소의 skills 폴더에서
저장소와 이름이 같은 스킬을
설치해 주세요.
소유자 ycwdjb599-hub
저장소 anime-character-studio
```

> **먼저 지속 모드(Persistent mode)를 켜는 것을 권장합니다.** 모델링과 렌더링 결과 비교, 세부 수정을 여러 차례 이어서 진행할 수 있습니다. Ultra나 Max를 선택할 수 있다면 둘 중 하나를 권장합니다.

**2. 원화를 첨부하세요.** 새 대화를 열고 사용 권한이 있는 캐릭터 그림을 첨부하세요. 얼굴부터 확인하고 싶다면 이렇게 요청해 보세요.

```text
$anime-character-studio 를 사용해서
첨부한 그림을 바탕으로 Blender에서
편집할 수 있는 캐릭터를 만들어 줘.
먼저 정면, 좌우 사선과 양쪽 옆모습,
한 바퀴 도는 영상을 보여 줘.
내가 확인한 다음에 몸과 의상을 만들고
리깅을 진행해 줘.
```

이미지만 보내면 Codex가 자료에서 확인한 부분과 추정이 필요한 부분을 설명하고 선택을 기다립니다. 추가 이미지를 만들기 전에도 먼저 동의를 구합니다.

- **A　기존 영상 사용**　머리 회전 영상을 보내면 어떤 각도를 활용할 수 있는지 확인합니다.
- **B　새 영상 만들기**　머리 설정화와 [영상 프롬프트](../skills/anime-character-studio/references/locale/ko.md#머리-주위를-한-바퀴-도는-영상-프롬프트)를 영상 생성 도구에 넣으세요. 길이는 8~10초를 권장합니다. 완성한 영상을 같은 대화에 보내세요.
- **C　이미지만 사용**　“지금 있는 이미지만으로 만들어 줘”라고 하세요. 추정한 부분은 따로 표시합니다.

<details>
<summary><strong>수동 설치, 업데이트 및 실행 환경</strong></summary>

[최신 소스 ZIP](https://github.com/ycwdjb599-hub/anime-character-studio/archive/refs/heads/main.zip)의 압축을 풀고 그 안의 `skills/anime-character-studio` 폴더를 통째로 프로젝트의 `.agents/skills/` 아래에 복사하세요. `.agents/skills/anime-character-studio/SKILL.md` 파일이 있는지 확인하세요.

업데이트할 때는 직접 수정한 내용을 백업한 뒤 스킬 폴더 전체를 교체하고 새 대화를 여세요. 네 언어의 프롬프트는 `references/locale/`에 있습니다. Blender를 다른 위치에 설치했다면 실행 파일 경로를 Codex에 알려 주세요.

선택 사항인 로컬 도구는 Python 3.10 이상, FFmpeg, ffprobe를 사용하며 Blender 5.1.2에서 테스트했습니다. 스킬 폴더에서 `python scripts/studio.py doctor`를 실행하면 필요한 프로그램을 확인할 수 있습니다. 전체 저장소의 최상위 폴더에서 `python tests/smoke.py`를 실행하면 예제 모델 제작, 다시 열기, 렌더링, 프레임 추출을 테스트할 수 있습니다. 필요하면 `BLENDER_BIN`을 설정하세요.

</details>

## 45°는 마지막에 확인하기

아젠(阿笺)을 만들 때는 30°와 60°에서 얼굴형을 잡고 그 사이의 45°는 마지막 확인을 위해 남겨 뒀습니다. 머리가 돌아갈 때 카메라에서 먼 쪽 눈이 얼마나 보이는지, 어느 지점에서 볼이 턱을 향해 좁아지는지 살펴보세요.

<p align="center">
  <img src="media/study.webp" width="56%" alt="참고 영상에서 정면부터 옆모습까지 여섯 각도로 추출한 프레임">
  <img src="media/turn.webp" width="42.5%" alt="완성된 Blender 머리 모델을 360도로 한 바퀴 돌며 보는 영상">
  <br><sub>왼쪽 · 참고 영상에서 추출한 프레임　　오른쪽 · 같은 Blender 모델의 한 바퀴 회전</sub>
</p>

**아래에서 맨 오른쪽 얼굴을 보세요.** 초기 렌더링에서는 볼에서 턱까지 거의 직선으로 이어졌습니다. 수정 후에는 볼이 부드럽게 둥글어졌다가 턱을 향해 조금씩 좁아집니다.

<p align="center">
  <img src="media/refined.webp" alt="수정한 동일 모델을 정면, 30도, 45도에서 렌더링한 결과" width="100%">
  <br><sub>수정 후　·　정면　 /　 30°　 /　 45°</sub>
</p>

<details>
<summary><strong>초기 렌더링과 비교하기</strong></summary>

<img src="media/early.webp" alt="아젠의 초기 렌더링. 사선에서 보이는 턱선과 눈꼬리" width="100%">

</details>

기본 메시를 다듬은 뒤에도 60°에서는 먼 쪽 눈이 너무 많이 가려졌습니다. 그래서 이렇게 요청했습니다.

> 60°에서 먼 쪽 눈이 조금 더 보이게 해 줘. 완전히 옆으로 돌아갈수록 자연스럽게 가려지고, 그 사이에 얼굴이 갑자기 변하지 않게 해 줘.

## 같은 동작으로 의상 세 벌 비교하기

고개를 기울이고 웃는 순간을 보세요. 세 벌 모두 같은 동작을 사용하므로 소매, 치맛자락, 머리 장식이 어떻게 다르게 움직이는지 비교할 수 있습니다.

<p align="center">
  <img src="media/costumes.webp" alt="세 가지 의상을 입은 아젠이 같은 동작을 하는 Blender 비교 영상" width="100%">
  <br><sub>첫 의상　 /　 홍매화와 첫눈　 /　 봄맞이 사자춤</sub>
</p>

아젠은 여러 차례 모델을 만들고 사람이 직접 결과를 고르고 다듬어 완성한 제작 사례입니다. 스킬에는 네 언어의 가이드, Codex 지침, 로컬 스크립트, 초기 설정 예시 두 가지가 들어 있습니다. Blender와 캐릭터 원화는 직접 준비하세요. 아젠의 프로젝트 파일, 의상, 원본 영상은 포함되어 있지 않습니다.

## 완성도 확인하기

Codex는 가장 어색한 각도부터 수정하고 인접한 각도와 반대쪽, 이미 승인한 정면을 다시 확인합니다. 한 장의 이미지가 좋아져도 회전 중 얼굴이 갑자기 바뀌면 더 나은 이전 버전으로 돌아갑니다. 결과를 전달할 때는 외형 검토와 리깅 테스트 결과를 구분하고 다음에 이어서 진행할 작업을 남깁니다.

[각도별 확인 항목](../skills/anime-character-studio/references/quality.md)을 기준으로 눈으로 판단합니다. 참고 자료가 없는 각도는 따로 표시하며 스크립트로 유사도 점수를 자동 산출하지 않습니다.

[스킬 본문](../skills/anime-character-studio/SKILL.md)　·　[눈매와 윤곽](../skills/anime-character-studio/references/craft.md)　·　[전신과 리깅](../skills/anime-character-studio/references/body.md)　·　[로컬 도구](../skills/anime-character-studio/references/tools.md)

## 라이선스

[적용 범위](../skills/anime-character-studio/LICENSE-SCOPE.md)에 명시된 자체 제작 스킬 파일에 [MIT 라이선스](../skills/anime-character-studio/LICENSE)가 적용됩니다. 아젠(A-Jian)의 데모 이미지·영상·모델·의상, `docs/media/`, 제3자 자료에는 적용되지 않습니다.
