# 메인 화면 하단. 설정 버튼을 보여준다.

screen bottom_layout():
    frame:
        background UI_BACKGROUND
        yfill True
        xfill True
        ysize BOTTOM_LAYOUT_HEIGHT

        use setting_btn_component
