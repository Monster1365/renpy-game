# 등장인물 데이터

# 대사를 말하는 캐릭터. 이벤트 label에서 character1 "대사"처럼 쓴다.
# image를 적은 캐릭터가 말하면 이름이 같은 side 그림이 대화창 왼쪽에 나온다.
define character1 = Character("character1", image="character1")

# TODO: 임시 회색 칸. 필요한 에셋: character1 그림 (385 x 387, 배경 투명)
#       그림이 생기면 image side character1 = "assets/images/파일이름.png"로 바꾼다.
image side character1 = Fixed(Solid("#8d8d8d"), Text("character1", color="#ffffff", align=(0.5, 0.5)))

init python:
    # 스케줄별 선생님 (아직 사용하지 않음)
    sub_character_data = {
        "teacher": {
            "attraction": {},
            "fight": {},
            "attitude": {},
            "music": {},
            "mindset": {},
        },
    }

    # 주요 인물
    main_character_data = {
        "character1": {
            "name": "character1",
        },
        "character2": {
            "name": "character2",
        },
        "character3": {
            "name": "character3",
        },
    }
