# 인벤토리의 아이템 한 칸. 누르면 item_popup.rpy의 사용 버튼 팝업이 나온다.
# TODO: 개수 표시와 아이템 이미지. 필요한 에셋: item_data의 아이템별 아이콘

screen itembox(name):
    button:
        style "itembox"
        selected selected_inventory_item == name
        action SetVariable("selected_inventory_item", name)

        text item_data[name]["title"] style "itembox_text"

        if inventory[name].equipped:
            text "장착 중" style "itembox_equipped_text"
