# 하단 대화창. 게임의 모든 대사와 나레이션이 여기에 나온다.
# say 화면(screens/main/screens.rpy)이 부르므로, 대사를 쓰면 자동으로 나타난다.

# who  : 말하는 사람의 이름. 나레이션이면 None
# what : 대사
# id "window", "namebox", "who", "what"은 Ren'Py가 대사를 출력할 때 찾는 이름이라 바꾸면 안 된다.
screen script_bar(who, what):
    # 캐릭터 카드가 대화창 왼쪽을 덮으므로, 카드가 있으면 글자를 오른쪽으로 민다.
    $ text_left = 55 + (CHARACTER_CARD_WIDTH - CONTENT_X if HasSideImage() else 0)

    window:
        id "window"
        pos (CONTENT_X, Y_FULL - SCRIPT_BAR_HEIGHT)
        anchor (0.0, 0.0)
        xfill False
        xysize (CONTENT_WIDTH, SCRIPT_BAR_HEIGHT)
        background "gui/ui/dialogue.png"

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                pos (text_left, -28)
                text who id "who"

        text what:
            id "what"
            pos (text_left, 60)
            xsize CONTENT_WIDTH - text_left - 130
