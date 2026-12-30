# 대화창 왼쪽에 나오는 캐릭터 모습
# say 화면(screens/main/screens.rpy)이 부른다. 말하는 사람의 그림이 없으면(나레이션 등) 아무것도 안 보인다.

# 그림은 data/character_data.rpy의 image side ... 에서 정한다.
screen character_image_card():
    if HasSideImage():
        fixed:
            align (0.0, 1.0)
            xysize (CHARACTER_CARD_WIDTH, CHARACTER_CARD_HEIGHT)

            add SideImage():
                xysize (CHARACTER_CARD_WIDTH, CHARACTER_CARD_HEIGHT)
                fit "contain"
                align (0.5, 1.0)
