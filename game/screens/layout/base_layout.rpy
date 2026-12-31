# 메인 화면의 기본 틀. 상단, 중단, 하단을 세로로 쌓는다.
# 배치를 위해 나눈 것이므로, 셋의 바탕을 같게 해 경계가 보이지 않게 한다.

screen base_layout():
    vbox:
        xfill True
        yfill True

        use top_layout
        use middle_layout
        use bottom_layout
