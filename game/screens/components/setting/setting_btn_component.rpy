# 하단의 설정 버튼. 누르면 설정 화면(setting_layout.rpy)이 열린다.

screen setting_btn_component():
    button:
        style "ui_button"
        action ShowMenu("preferences")
        align (0.005, 0.5)
        xysize (90, 90)
        foreground Image("gui/ui/icon_setting_idle.png", align=(0.5, 0.5))
        hover_foreground Image("gui/ui/icon_setting_hover.png", align=(0.5, 0.5))
