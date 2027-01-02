# 2315 SPY
주인공은 제3세력의 `스파이🕵️‍♀️`입니다. 강대한 두 종족 사이를 오가며 전황을 비등하게 맞추어 전쟁을 오래끌게 만들어 그들이 쇠락하도록 만들어야 합니다. 제3세력의 부흥을 이끌어야 하기 때문입니다.


![image](https://user-images.githubusercontent.com/8960704/222304140-88afa09f-69a6-4e49-8468-c76e1edfe6f4.png)


## 게임의 룰
주인공은 두 세력 중 하나의 특정 유닛으로 변장하여 움직일 수 있습니다. 아군을 방해하거나 적군을 도와 **전황을 5:5로 최대한 맞추십시오.** 이 상태가 오랫동안 지속될수록 좋습니다. 다만 양 진영에는 모두 `와처(Watcher)👀`들이 있습니다. 옵저버들은 정해진 범위 내에서 스파이를 감지해 낼 수 있습니다.

스파이가 발각된다면 어떻게 될까요? 맵에 남아있는 모든 유닛이 스파이의 적이 됩니다. 최대한 전쟁을 오래 끌어 남아있는 유닛의 수를 최대한 줄여야하는 이유가 여기에 있습니다. 남아있는 모든 유닛을 쓰러뜨리면 당신의 정체는 외부로 새어나가지 않을 것입니다. 즉, 스테이지 클리어입니다!

## 조작 방법
- 변장하고자 하는 유닛을 선택한 뒤에 우측 하단의 스파이 버튼을 누르세요. 이제 그 유닛은 제껍니다.
- 변장이 끝나면 땅을 눌러 그 곳을 이동할 수 있습니다. 적 유닛을 클릭하면 공격할 수 있고요.
- 조작하는 유닛이 죽어도 상관이 없습니다. 이 게임은 원래 그런 것이니까요. 곧바로 다른 유닛을 선택해 전황을 조작하세요!
<img alt="image" src="https://user-images.githubusercontent.com/8960704/222303897-7f483aaa-ce84-4bdd-9bfe-0ac053d73861.png">

- 원하는 지역을 보기 위해 화면을 상하좌우로 스크롤해 화면을 이동시킵시다.
- 전체 전황이 궁금하다면 두 손가락을 오므려(Pinch Zoom) 미니맵 모드를 활성화하세요. 미니맵의 특점 지점을 눌러 그 지점으로 바로 이동할 수도 있습니다.

![image](https://user-images.githubusercontent.com/8960704/222304198-36e18b5f-4ca4-4c2d-a684-52046c6161ee.png)

## 실행 방법
### 브라우저 (2.0)
**[▶ 브라우저에서 바로 하기](https://develup4.github.io/2315_spy/)** (PC, 안드로이드, 아이폰)

WebGL2를 지원하는 최신 브라우저가 필요합니다. PC에서는 마우스로 누르고 끌고, **마우스 휠을 아래로 굴리면 미니맵**이 열립니다. 가로 화면에 맞춰져 있어 폰은 가로로 들고 하세요. 첫 전투 전에 조작법이 나오고(PC에서는 H 키로 다시 보기), 한쪽이 전멸하면 전쟁을 끈 시간과 최고 기록이 나옵니다. 기록은 그 브라우저에만 남습니다.

### 안드로이드 APK
[`release/2315SPY-2.0.apk`](release/2315SPY-2.0.apk)를 안드로이드 기기에 받아 실행하면 설치됩니다. Android 7.0 이상이 필요합니다.

| 버전 | 파일 | 대상 |
|---|---|---|
| **2.0 (2026)** | `release/2315SPY-2.0.apk` | 요즘 기기 (64비트 전용 기기 포함) |
| 원작 (2013) | `release/legacy/2315_spy.apk` | 그 시절 기기 |

원작 APK는 32비트 전용이라 Galaxy S25 같은 최신 기기에는 설치되지 않습니다. 2.0은 아직 실기기에서 검증하지 않았습니다.

<img width="1019" alt="image" src="https://user-images.githubusercontent.com/8960704/220623481-e33da57f-601a-4d94-9df0-b89779c51572.png">


## 2.0에서 달라진 점
![2.0 화면](docs/screenshots.png)

- 원작의 씬, 그림, 소리, 수치, C# 스크립트를 변환해 최신 기기에서 돌아가는 새 실행 환경으로 옮겼습니다.
- 원작 씬에 임시 그림으로 남아 있던 타이틀, 스테이지 선택, 유닛을 `art/`의 완성본으로 교체했습니다.
- 완성 애니메이션이 없던 Leviathan에는 간단한 움직임을 넣었습니다.

## 디렉토리 구조
```
original/           2026-12-29까지의 원본 그대로 (고치지 않음, 아래 "원본 보관" 참고)
unity/              2013년 원작 Unity 프로젝트
  Assets/             씬, 스크립트(C#), 그림, 소리
  ProjectSettings/
art/                원본 아트 자료 (Images, Sounds, Atlas)
port/               2.x 버전 소스 (웹과 APK가 같은 코드)
  build.sh            전체 빌드 (unity/ + art/ → 웹 페이지 → APK)
  runtime/            Unity API를 흉내 낸 작은 실행 환경 (WebGL2, planck.js)
  game/               게임별 코드와 원작 스크립트 보정
  tools/              변환 도구: 씬 내보내기, C# → JS, 묶기
  android/            APK 껍데기(WebView)와 서명 스크립트
  test/               화면 점검
release/            설치용 APK (legacy/ 는 원작)
docs/               README 이미지
.github/workflows/  웹 버전을 GitHub Pages에 배포 (pages.yml)
```

### 유료 에셋
재배포할 수 없는 유료 에셋은 레포에서 뺐습니다. 2D Toolkit은 새 버전이 쓰는 데모 폰트, 그림, 효과음만 남겼습니다. `port/` 빌드에는 영향이 없습니다. `unity/`를 Unity에서 열려면 NGUI 2.6.3과 2D Toolkit를 직접 구해 임포트해야 합니다.

## 빌드 방법
Ubuntu/Debian 기준입니다. Unity는 필요 없습니다.

```bash
sudo apt install nodejs npm default-jdk-headless aapt apksigner zipalign dalvik-exchange libandroid-23-java
cd port
pip install -r requirements.txt
./build.sh        # build/www 와 build/2315SPY-2.0.apk 생성
./build.sh web    # 브라우저용 build/www 만 생성
```

따로 지정하지 않으면 테스트용 키로 서명합니다. 이미 설치한 배포판에 업데이트로 덮어쓰려면 배포판과 같은 키가 필요합니다.

```bash
KEYSTORE=/절대경로/release.jks KEYSTORE_PASS=비밀번호 ./build.sh
```

서명 키는 레포에 올리지 않습니다. 새 버전을 낼 때는 `android/make.sh`의 `VC`와 `VN`을 올리세요.

웹 버전만 브라우저로 확인하려면 `./build.sh web` 후 `python3 -m http.server -d build/www` 를 실행하고 http://localhost:8000 을 여세요.

`build.sh` 실행 후 `node test/play.mjs`로 제목부터 결과 화면까지 브라우저 없이 점검합니다. 배포 전에도 자동으로 돕니다. 실제 화면까지 보려면 `python3 test/run.py test/smoke.py`를 씁니다. 처음 한 번 `playwright install chromium`이 필요합니다.

## 웹 배포
`master`에 push하면 [`.github/workflows/pages.yml`](.github/workflows/pages.yml)이 `port/`로 웹 버전을 빌드해 GitHub Pages에 올립니다. 처음 한 번은 저장소 **Settings > Pages > Build and deployment > Source**를 **GitHub Actions**로 바꿔야 합니다. Actions 탭의 "Deploy web to GitHub Pages"에서 직접 다시 돌릴 수도 있습니다.

## 개발 배경
이 게임은 2013년 개발된 Unity 3D 엔진으로 작성된 `Mobile RTS Game`입니다. 삼성 소프트웨어 멤버십의 미니 프로젝트로 시작된 프로젝트로 안드로이드 기기를 타겟으로 개발된 모바일 게임입니다. 게임의 전체적인 테마는 스타크래프트에서 따왔지만, **어느 쪽도 이기지 않도록 하는 것**이 차별점입니다. 세 명의 프로그래머🧑‍💻, 한 명의 기획자🧑‍💼 그리고 가장 힘든 작업을 진행해 준 두 명의 디자이너👩‍🎨에 의해 한달만에 개발되었습니다.
![image](https://user-images.githubusercontent.com/8960704/222302801-4e87e870-8e57-49f2-9422-ccdda1f039f4.jpeg)

## 기술 스택
- 원작: Unity 3D, 2D Toolkit, NGUI, Spine, C#
- 2.x: JavaScript, WebGL2, planck.js, Android WebView, Python(변환 도구)

## 원본 보관
[`original/`](original)은 2026년 12월 29일까지 손으로 작성한 코드와 README를 한 글자도 바꾸지 않고 보관한 곳입니다. 원래 README는 [`original/README.md`](original/README.md)에 있고, 원본의 마지막 커밋은 `f49f84c`입니다. 다만 재배포할 수 없는 유료 Asset Store 에셋(NGUI, 2D Toolkit, Cartoon FX)은 원본 폴더에서도 뺐습니다. 지난 커밋 기록에는 남아 있습니다. 이 폴더가 조금이라도 바뀌면 `Protect original` 검사(`.github/workflows/protect-original.yml`)가 실패하고, `CODEOWNERS`로 저장소 주인의 리뷰가 필요하게 해 두었습니다. 새로 고칠 것은 바깥 폴더에 만드세요.

## License
GPL license
