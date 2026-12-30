# 메인 화면 상단. 날짜, 돈, 이름과 나이를 보여준다.

screen top_layout():
    frame:
        background Frame("gui/ui/topbar.png", 10, 12)
        yfill True
        xfill True
        ysize TOP_LAYOUT_HEIGHT

        hbox:
            spacing 20
            yalign 0.4
            use time_stamp_component
            use show_money_component
            use show_profile_component
