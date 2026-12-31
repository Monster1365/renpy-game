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

### 스케줄 실행 흐름

1. 계산: `run_schedules()`가 한 달치를 한 번에 계산하면서, 보여줄 결과와 이벤트를 순서대로 `playback_queue`에 쌓는다.
2. 재생: `label play_schedule`이 큐를 앞에서부터 하나씩 꺼내 보여준다.

보여주는 순서는 `이벤트 → 결과 → 이벤트 → 결과 → 이벤트 → 결과 → 이벤트`다. 이벤트는 자리마다 조건에 맞는 것 중 하나를 랜덤으로 고르고, 없으면 건너뛴다.

주요 인물이 나오는 이벤트(`"character"`를 적은 이벤트)가 끝나면 인상도 조정창이 나온다. 애정 / 증오와 우정을 따로 올리거나 내린다. "수정"을 누르면 처음부터 다시 고를 수 있고, 3번의 기회를 모두 쓰고 확정하면 적용되고 재생이 이어진다.

한 달의 재생이 모두 끝나면 자동 저장된다. 자동 저장은 한 칸뿐이라 이전 것을 덮어쓴다. (`core/save_logic.rpy`)
수동 저장은 설정 화면에서 칸을 고른 뒤 저장 / 불러오기 버튼으로 한다. (`screens/components/setting/`)

이벤트에서 바뀐 스탯과 고른 선택지는 다음 달 계산부터 영향을 준다.

화면은 `core/`의 함수를 부르고, `core/`는 `data/`를 읽어 `state.rpy`의 변수를 바꾼다.

## 자주 하는 작업

- 스케줄 추가: `data/schedule_data.rpy`에 항목을 추가한다. `category`를 `"adventure"`로 하면 무사수행 버튼이 켜진다.
- 캐릭터 이벤트 추가: `data/events/`에 조건을 넣고, `labels/events/`에 같은 이름의 label을 만든다. 쓸 수 있는 조건은 `data/event_data.rpy`에 적혀 있다.
- 공통 이벤트 추가: `data/event_data.rpy`에 조건을 넣고, `labels/event_labels.rpy`에 같은 이름의 label을 만든다.
- 캐릭터 추가: `data/character_data.rpy`에 `Character`와 `image side` 그림을 넣는다. 그 캐릭터가 말할 때만 대화창 왼쪽에 그림이 나온다.
- 이벤트 그림 바꾸기: 이벤트 label에서 `show screen event_screen("assets/images/그림.png")`을 쓴다.
- 아이템 추가: `data/item_data.rpy`에 항목을 추가한다. 상점과 인벤토리에 자동으로 나타난다. 장비는 `is_equippable`을 `True`로 하고 `slot`에 장착할 칸을 적는다.
- 테스트용 아이템 바꾸기: `data/constants.rpy`의 `DEV_ITEMS`를 고친다. 새 게임에만 들어가고, 배포판에서는 빠진다.
- UI 모양 바꾸기: 창과 버튼의 공용 스타일은 `screens/styles.rpy`, 색은 `gui.rpy`, 이미지는 `gui/`와 `gui/ui/`에 있다. 새 창은 `style "ui_panel"`, 새 버튼은 `style "ui_button"`을 쓴다.
- 맵 이미지 교체: `data/constants.rpy`의 `MAP_IMAGE_WIDTH`, `MAP_IMAGE_HEIGHT`도 함께 고친다.

`game/assets/`는 Git에 올라가지 않으므로, 새로 클론하면 이미지를 따로 넣어야 한다.

## 주석 규칙

[CLAUDE.md](CLAUDE.md)에 있다. 파일을 옮기거나 호출 관계를 바꾸면 `docs/architecture.svg`도 함께 고친다.
