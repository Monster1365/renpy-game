# status 팝업. 왼쪽에 장착한 갑옷과 무기, 오른쪽에 스탯을 보여준다.
# 표시할 스탯의 이름과 순서는 data/constants.rpy의 STATUS_LABELS에 있다.

screen status_component():
    use equipment_slots

    button:
        xalign 1.0
        yalign 0.5
        action NullAction()

        frame:
            xsize 400
            ysize 720
            style "ui_panel"
            padding (35, 30)

            vbox:
                spacing 15
                text "status info" style "ui_title"

                vbox:
                    spacing 10

                    for label, name in STATUS_LABELS:
                        grid 2 1:
                            xfill True
                            text "[label]:" xalign 0.0
                            text str(player.status.get(name)) color gui.accent_color xalign 1.0
