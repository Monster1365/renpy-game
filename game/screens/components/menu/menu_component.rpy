## 측면의 메뉴

screen menu_component():
    vbox:
        xalign 0.0
        yalign 0.5

        frame:
            xsize 200
            ysize 400
            padding (10, 10, 10, 10)
            background "#706ddb"

            has vbox

            for option in MENU_LABELS:
                use menu_btn_component(option)
