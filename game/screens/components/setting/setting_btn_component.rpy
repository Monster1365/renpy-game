# 하단의 설정 버튼. 누르면 labels/actions_label.rpy의 setting_label로 이동한다.

screen setting_btn_component():
    button:
        style "ui_button"
        action Jump("setting_label")
        align (0.005, 0.5)
        xysize (90, 90)
        foreground Image("gui/ui/icon_setting_idle.png", align=(0.5, 0.5))
        hover_foreground Image("gui/ui/icon_setting_hover.png", align=(0.5, 0.5))
