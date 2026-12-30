# 측면의 메뉴

screen menu_component():
    vbox:
        xalign 0.0
        yalign 0.5

        frame:
            style "ui_panel"

            has vbox:
                spacing 10

            for option in MENU_LABELS:
                use menu_btn_component(option)
