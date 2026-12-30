# 측면의 메뉴 버튼 하나
# option은 MENU_LABELS의 키. 누르면 메뉴를 숨기고 연결된 label로 이동한다.

screen menu_btn_component(option):
    button:
        style "ui_button"
        xysize (270, 84)
        action [SetVariable("is_visible_menu", False), Jump(MENU_LABELS[option])]

        # 아이콘은 gui/ui/icon_(option)_idle.png와 icon_(option)_hover.png를 쓴다.
        foreground Image("gui/ui/icon_" + option + "_idle.png", xpos=24, yalign=0.5)
        hover_foreground Image("gui/ui/icon_" + option + "_hover.png", xpos=24, yalign=0.5)

        text option:
            style "ui_button_text"
            xpos 64
            xanchor 0.0
