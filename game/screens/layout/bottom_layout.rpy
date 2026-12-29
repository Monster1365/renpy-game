# 메인 화면 하단. 설정 버튼을 보여준다. 설정창이 열려 있으면 숨긴다.

screen bottom_layout():
    frame:
        background "#c9ffca"
        yfill True
        xfill True
        ysize BOTTOM_LAYOUT_HEIGHT

        if is_visible_setting_btn:
            use setting_btn_component
