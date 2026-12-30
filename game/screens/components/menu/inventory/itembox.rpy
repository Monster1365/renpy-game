# 인벤토리의 아이템 한 칸. 장비를 누르면 장착하거나 해제한다.
# TODO: 개수 표시와 아이템 이미지. 필요한 에셋: item_data의 아이템별 아이콘

screen itembox(name):
    button:
        style "itembox"
        selected inventory[name].equipped

        # 장비: inventory의 equipped와 player.status가 바뀐다. (core/inventory_logic.rpy)
        #       결말 조건이 정해지면 스탯이 영향을 줄 수 있다.
        if item_data[name]["is_equippable"]:
            action Function(toggle_equip, name)
        else:
            action NullAction()

        text item_data[name]["title"] style "itembox_text"

        if inventory[name].equipped:
            text "장착 중" style "itembox_text" size 16 yalign 1.0
