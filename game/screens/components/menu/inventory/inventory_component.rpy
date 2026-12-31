# inventory 팝업
# 오른쪽: 탭(소지품 / 장비)을 고르면 그 종류의 아이템을 보여준다.
# 왼쪽  : 장비 칸과, 아이템을 고르면 나오는 사용 버튼 팝업(item_popup)

screen inventory_component():
    # 열려 있는 탭. item_data의 type과 같은 값: "belongings" (소지품) / "clothes" (장비)
    default selected_tab = "belongings"

    use equipment_slots

    if selected_inventory_item:
        use item_popup(selected_inventory_item)

    button:
        xalign 1.0
        yalign 0.5
        action NullAction()

        frame:
            style "ui_panel"

            vbox:
                spacing 15
                hbox:
                    spacing 10
                    xalign 0.5
                    textbutton "Belongings" style "ui_button" action [SetLocalVariable("selected_tab", "belongings"), SetVariable("selected_inventory_item", "")] selected selected_tab == "belongings"
                    textbutton "Clothes" style "ui_button" action [SetLocalVariable("selected_tab", "clothes"), SetVariable("selected_inventory_item", "")] selected selected_tab == "clothes"

                use item_grid(selected_tab)

# 가지고 있는 아이템 중 type이 item_type인 것만 보여준다.
screen item_grid(item_type):
    frame:
        style "ui_inner"
        xysize (640, 400)

        vpgrid:
            cols 5
            spacing 10
            mousewheel True
            draggable True
            scrollbars "vertical"

            for name, item in inventory.items():
                if item_data[name]["type"] == item_type and item.quantity > 0:
                    use itembox(name)
