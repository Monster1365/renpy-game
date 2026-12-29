# 메인 화면의 기본 틀. 상단, 중단, 하단을 세로로 쌓는다.

screen base_layout():
    vbox:
        xfill True
        yfill True

        use top_layout
        use middle_layout
        use bottom_layout
