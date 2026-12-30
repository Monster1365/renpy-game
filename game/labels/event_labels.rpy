# 공통 이벤트 장면 모음. 캐릭터 이벤트는 labels/events/에 있다.
# label 이름은 data/event_data.rpy의 키와 같아야 하고, return으로 끝나야 한다.
# event_screen은 play_schedule이 켜고 끈다. 선택지와 함께 보일 대사는 menu 안의 첫 줄에 쓴다.
# 한 달 계산이 끝난 뒤 재생되므로, 여기서 바꾼 스탯은 다음 달 스케줄부터 영향을 준다.

# 장면: 스트레스가 쌓인 아이에게 말을 건넨다. (예시)
# 진입: 스트레스가 10 이상이면 play_schedule에서 call. 한 번만 일어난다.
# 다음: return으로 play_schedule에 돌아간다.
# TODO: 예시 대사. 필요한 에셋: 이벤트 대사, 지친 표정의 아이 이미지
label event_example_tired:
    # 쉬게 한다: stress -5 / 격려한다: bond +1
    # 결말 조건이 정해지면 이 값들이 영향을 줄 수 있다.
    menu:
        "[player.profile.name]이 지쳐 보인다."

        "쉬게 한다":
            $ player.status.add("stress", -5)

        "격려한다":
            $ player.status.add("bond", 1)

    return
