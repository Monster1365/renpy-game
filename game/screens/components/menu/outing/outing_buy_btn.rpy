# 구매 확인창
# 가진 돈이 모자라면 구매 버튼이 눌리지 않는다.

screen outing_buy_btn(item_name):
    $ affordable = can_buy(item_name)

    button:
        align (0.9, 0.8)
        action NullAction()

        frame:
            style "outing_buy_frame"

            vbox:
                align (0.5, 0.5)
                spacing 20
                text ("정말 구매하시겠습니까?" if affordable else "돈이 부족합니다.") xalign 0.5

                button:
                    style "ui_button"
                    xysize (200, 84)
                    xalign 0.5

                    # 구매: player의 돈이 줄고, 음식이면 스탯이, 나머지는 inventory가 바뀐다.
                    #       결말 조건이 정해지면 이 값들이 영향을 줄 수 있다.
                    if affordable:
                        text "구매" style "ui_button_text"
                        action Function(buy_item, item_name)
                    else:
                        text "구매불가" style "ui_button_text"
