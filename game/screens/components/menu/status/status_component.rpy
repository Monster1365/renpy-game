# status 팝업. 왼쪽에 장착한 갑옷과 무기, 오른쪽에 스탯을 보여준다.
# 표시할 스탯의 이름과 순서는 data/constants.rpy의 STATUS_LABELS에 있다.

screen status_component():
    button:
        pos (310, 221)
        action NullAction()

        hbox:
            spacing 56
            use equipment_slot("착용한 갑옷", "armor")
            use equipment_slot("장착한 무기", "weapon")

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

# 장비 한 칸. slot은 item_data의 slot과 같은 값: "armor" / "weapon"
# TODO: 아이템 이미지. 필요한 에셋: item_data의 장비별 아이콘
screen equipment_slot(title, slot):
    $ item_name = get_equipped(slot)

    vbox:
        spacing 10

        text title size 28 color gui.accent_color xalign 0.5

        frame:
            style "ui_panel"
            xysize (186, 186)

            if item_name:
                text item_data[item_name]["title"] size 28 align (0.5, 0.5) textalign 0.5
            else:
                text "없음" size 28 color gui.insensitive_color align (0.5, 0.5)
