# renpy-game

아이를 2년 동안 맡아 키우는 육성 시뮬레이션 게임. Ren'Py 8.5로 만든다.

## 폴더 구조

| 위치 | 역할 |
|---|---|
| `game/main.rpy` | 게임 시작 지점 (`label start`) |
| `game/state.rpy` | 플레이 중에 바뀌는 변수. 세이브에 저장된다 |
| `game/data/` | 바뀌지 않는 값: 상수, 스케줄, 아이템, 몬스터 |
| `game/models/` | 클래스: 플레이어, 아이템, 몬스터, 관계, 좌표 |
| `game/core/` | 게임 규칙과 계산 |
| `game/labels/` | 화면을 부르는 순서 |
| `game/screens/` | 화면에 보이는 것 |

## 아키텍처

![프로젝트 아키텍처](docs/architecture.svg)

- 화살표는 부르거나 이동하는 방향이다.
- 분홍 선은 상태가 화면에 표시되는 길이다. `adventure_main`도 같은 방식으로 좌표를 읽는다.
- 점선 상자는 만드는 중이거나 아직 게임에서 쓰지 않는 부분이다.
- 화면이 `data/`를 직접 읽는 선(아이템 이름, 스케줄 제목 등)은 생략했다.

화면은 `core/`의 함수를 부르고, `core/`는 `data/`를 읽어 `state.rpy`의 변수를 바꾼다.

## 자주 하는 작업

- 스케줄 추가: `data/schedule_data.rpy`에 항목을 추가한다. `category`를 `"adventure"`로 하면 무사수행 버튼이 켜진다.
- 아이템 추가: `data/item_data.rpy`에 항목을 추가한다. 상점과 인벤토리에 자동으로 나타난다.
- 맵 이미지 교체: `data/constants.rpy`의 `MAP_IMAGE_WIDTH`, `MAP_IMAGE_HEIGHT`도 함께 고친다.

`game/assets/`는 Git에 올라가지 않으므로, 새로 클론하면 이미지를 따로 넣어야 한다.

## 주석 규칙

[CLAUDE.md](CLAUDE.md)에 있다. 파일을 옮기거나 호출 관계를 바꾸면 `docs/architecture.svg`도 함께 고친다.
