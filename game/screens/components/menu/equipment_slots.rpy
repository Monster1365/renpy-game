# 화면 왼쪽 위의 장비 칸. status 팝업과 inventory 팝업에서 함께 쓴다.

screen equipment_slots():
    button:
        pos (100, 130)
        action NullAction()

        hbox:
            spacing 56
            use equipment_slot("착용한 갑옷", "armor")
            use equipment_slot("장착한 무기", "weapon")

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
