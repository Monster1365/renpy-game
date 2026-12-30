# 이벤트 데이터의 형식과, 특정 캐릭터에 속하지 않는 공통 이벤트
# 캐릭터별 이벤트는 data/events/에 캐릭터마다 파일을 나눠 넣는다.

# 이벤트 추가: event_options에 항목을 넣고, 같은 이름의 label을 만든다.
#   공통 이벤트   -> labels/event_labels.rpy
#   캐릭터 이벤트 -> labels/events/
#
# 키   : 이벤트 이름 = 실행할 label 이름. 캐릭터 이벤트는 "char1_..."처럼 시작한다.
# once : True면 게임 전체에서 한 번만, False면 조건이 맞을 때마다 일어날 수 있다.
# character : 이벤트에 나오는 주요 인물 (main_character_data의 키). 적으면 이벤트가 끝난 뒤
#             그 인물의 인상도 조정창이 나온다. 주요 인물이 없는 이벤트에는 적지 않는다.
# when : 일어날 조건. 적은 조건을 모두 만족해야 하고, 적지 않은 조건은 검사하지 않는다.
#   finished  : ["study1"]         방금 끝난 스케줄이 이 중 하나
#   upcoming  : ["study1"]         바로 다음 스케줄이 이 중 하나
#   years     : [2026]             이 해에만. months와 함께 쓰면 놓쳤을 때 다시 볼 수 없다.
#   months    : [3, 4, 5]          이 달에만
#   status    : {"stress": 10}     스탯이 이 값 이상
#   affection : {"character1": 20} 캐릭터가 플레이어에게 가지는 우정이 이 값 이상
#   seen      : ["이벤트 이름"]    지난달까지 이 이벤트를 모두 봤음
#   choices   : {"이벤트 이름": "선택"}  지난달까지 그 이벤트에서 이 선택지를 골랐음
#   custom    : lambda: True / False     위의 조건으로 표현할 수 없을 때만 쓴다.
#
# 한 달치를 먼저 계산하고 나중에 보여주므로, 이번 달에 본 이벤트와 고른 선택지는
# 다음 달부터 seen과 choices에 반영된다.

init python:
    event_options = {
        # TODO: 구조를 보여주는 예시 이벤트. 실제 이벤트를 만들면 지운다.
        "event_example_tired": {
            "once": True,
            "when": {"status": {"stress": 10}},
        },
    }
