# 인벤토리에서 고른 아이템의 설명과 사용 버튼. 화면 왼쪽의 빈 공간에 나온다.
# 바깥을 클릭하면 닫힌다. (screens/plain_screen.rpy)

screen item_popup(name):
    $ item = item_data[name]
    $ effect_text = get_effect_text(name)

    button:
        pos (100, 440)
        action NullAction()

        frame:
            style "ui_panel"
            xysize (720, 400)
            padding (40, 35)

            vbox:
                spacing 14
                text item["title"] style "ui_title" xalign 0.0
                text item["description"] size 28
                if effect_text:
                    text effect_text size 28 color gui.accent_color
                text "가진 개수: [inventory[name].quantity]" size 28

            # 장착 / 해제: inventory의 equipped와 player.status가 바뀐다.
            # 사용: inventory의 개수가 하나 줄고 player.status가 바뀐다.
            # 결말 조건이 정해지면 스탯이 영향을 줄 수 있다. (core/inventory_logic.rpy)
            if item["is_equippable"]:
                textbutton ("해제하기" if inventory[name].equipped else "장착하기"):
                    style "item_popup_button"
                    action Function(toggle_equip, name)
            elif item["is_consumable"]:
                textbutton "사용하기":
                    style "item_popup_button"
                    action Function(use_item, name)
            else:
                textbutton "사용할 수 없음":
                    style "item_popup_button"
                    action None

style item_popup_button is ui_button:
    align (1.0, 1.0)
    xysize (260, 84)

style item_popup_button_text is ui_button_text
