## status 팝업
## 표시할 스탯의 이름과 순서는 data/constants.rpy의 STATUS_LABELS에 있다.

screen status_component():
    button:
        xalign 1.0
        yalign 0.5
        action NullAction()

        frame:
            xsize 350
            ysize 690
            xpadding 20
            ypadding 20
            background "#706ddb"

            vbox:
                spacing 15
                text "status info"

                vbox:
                    spacing 10

                    for label, name in STATUS_LABELS:
                        grid 2 1:
                            xfill True
                            text "[label]:" color "#fff" xalign 0.0
                            text str(player.status.get(name)) color "#fff" xalign 1.0
