# character1의 이벤트 조건. 형식은 data/event_data.rpy, 장면은 labels/events/character1_labels.rpy에 있다.
# TODO: 모두 구조를 보여주는 예시. 실제 이벤트를 만들면 지운다.

# event_options가 만들어진 뒤에 추가해야 하므로 init 1이다.
init 1 python:
    event_options.update({
        # 첫 만남. 여기서 고른 선택지가 아래 두 이벤트에 영향을 준다.
        "char1_first_meet": {
            "character": "character1",
            "once": True,
            "when": {"finished": ["study1"]},
        },
        # 다시 만남. 선택에 따라 장면 안의 대사가 달라진다.
        "char1_reunion": {
            "character": "character1",
            "once": True,
            "when": {"seen": ["char1_first_meet"]},
        },
        # 꽃놀이. 첫 만남에서 도와준 경우에만, 첫해 봄에만 일어난다. 놓치면 볼 수 없다.
        "char1_spring_picnic": {
            "character": "character1",
            "once": True,
            "when": {
                "years": [2026],
                "months": [3, 4, 5],
                "affection": {"character1": 5},
                "choices": {"char1_first_meet": "help"},
            },
        },
    })
