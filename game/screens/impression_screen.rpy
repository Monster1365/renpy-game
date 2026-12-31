# 인상도 조정창. 주요 인물이 나오는 이벤트가 끝나면 label play_schedule이 이벤트 화면 위에 띄운다.

# character : main_character_data의 키
# 애정 / 증오(relation)와 우정(affection)은 서로 다른 값이라 따로 올리고 내린다.
# 기회 IMPRESSION_CHANCES번은 두 값이 함께 나눠 쓰고, 모두 써야 확정할 수 있다.
# 여기서는 값을 바꾸지 않고, 확정하면 (애정 / 증오 변화량, 우정 변화량)을 돌려준다. 예: (2, -1)
screen impression_screen(character):
    default relation_change = 0
    default affection_change = 0
    default chances = IMPRESSION_CHANCES

    $ name = main_character_data[character]["name"]
    $ impression = main_characters[character].impression

    frame:
        align (0.5, 0.4)
        xysize (900, 560)
        style "ui_panel"
        padding (30, 40)

        vbox:
            xfill True
            spacing 25

            text "[name]에 대한 인상도" style "ui_title"
            text "남은 기회: [chances]번" style "impression_text"

            use impression_row("애정 / 증오", "relation_change", relation_change, impression.relation + relation_change, chances)
            # 우정은 0 아래로 내려가지 않으므로, 0이면 내리기를 끈다.
            use impression_row("우정", "affection_change", affection_change, impression.affection + affection_change, chances, minimum=0)

            hbox:
                xalign 0.5
                spacing 30

                # 수정: 올리고 내린 것을 모두 취소하고 기회를 되돌린다.
                textbutton "수정":
                    style "impression_button"
                    sensitive chances < IMPRESSION_CHANCES
                    action [
                        SetScreenVariable("relation_change", 0),
                        SetScreenVariable("affection_change", 0),
                        SetScreenVariable("chances", IMPRESSION_CHANCES),
                    ]

                textbutton "확정":
                    style "impression_button"
                    sensitive chances == 0
                    action Return((relation_change, affection_change))

# 값 하나를 조정하는 줄. 버튼을 누르면 impression_screen의 변수가 바뀐다.
# variable : 변화량을 담은 impression_screen의 변수 이름, change: 그 변수의 지금 값
# value    : 화면에 보여줄 값, minimum: 더 내릴 수 없는 값 (None이면 제한 없음)
screen impression_row(label, variable, change, value, chances, minimum=None):
    hbox:
        xalign 0.5
        spacing 30

        text label:
            style "impression_text"
            min_width 170
            yalign 0.5

        textbutton "내리기":
            style "impression_button"
            sensitive chances > 0 and (minimum is None or value > minimum)
            action [SetScreenVariable(variable, change - 1), SetScreenVariable("chances", chances - 1)]

        text "[value]":
            style "impression_text"
            size 60
            color gui.accent_color
            min_width 120
            yalign 0.5

        textbutton "올리기":
            style "impression_button"
            sensitive chances > 0
            action [SetScreenVariable(variable, change + 1), SetScreenVariable("chances", chances - 1)]

style impression_text is default:
    xalign 0.5
    textalign 0.5

style impression_button is ui_button:
    xalign 0.5
    xysize (210, 90)

style impression_button_text is ui_button_text
