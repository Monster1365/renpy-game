# character1의 이벤트 장면. 일어날 조건은 data/events/character1_events.rpy에 있다.
# TODO: 모두 예시 대사. 필요한 에셋: character1의 이름, 대사, 그림

# 장면: character1과의 첫 만남
# 진입: 글 배우기가 끝난 뒤 play_schedule에서 call. 한 번만 일어난다.
# 다음: return으로 play_schedule에 돌아간다.
label char1_first_meet:
    "길에서 짐을 떨어뜨린 사람을 만났다."

    # 도와준다: 호감도 +5, 선택 "help" -> char1_spring_picnic이 열린다.
    # 지나친다: 선택 "ignore"
    # 두 선택 모두 char1_reunion의 대사를 바꾼다. 결말에 주는 영향은 아직 없다.
    menu:
        character1 "저기, 짐 줍는 것 좀 도와줄래?"

        "도와준다":
            $ record_choice("help")
            $ main_characters["character1"].relationship.add_affection(5)

        "지나친다":
            $ record_choice("ignore")

    return

# 장면: character1과 다시 만남
# 진입: char1_first_meet을 본 다음 달부터 play_schedule에서 call. 한 번만 일어난다.
# 다음: return으로 play_schedule에 돌아간다.
label char1_reunion:
    # char1_first_meet의 선택에 따라 대사가 달라진다. 도와줬으면 호감도 +5
    if event_choices.get("char1_first_meet") == "help":
        character1 "지난번엔 고마웠어!"
        $ main_characters["character1"].relationship.add_affection(5)
    else:
        "지난번에 지나친 사람이 말없이 고개를 돌린다."

    return

# 장면: character1과 꽃놀이
# 진입: 첫 만남에서 도와줬고 호감도가 5 이상이면 첫해 3~5월에 play_schedule에서 call
# 다음: return으로 play_schedule에 돌아간다.
label char1_spring_picnic:
    "함께 꽃놀이를 갔다."
    $ main_characters["character1"].relationship.add_affection(5)
    return
