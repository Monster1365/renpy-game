# 메인 화면 중단. 메뉴를 보여준다. 메뉴 팝업이 열려 있으면 메뉴를 숨긴다.
# TODO: 배경과 캐릭터 표시. 필요한 에셋: 집 배경 이미지, 아이 스탠딩 이미지

screen middle_layout():
    frame:
        background UI_BACKGROUND
        yfill True
        xfill True
        ysize MIDDLE_LAYOUT_HEIGHT

        if is_visible_menu:
            use menu_component
