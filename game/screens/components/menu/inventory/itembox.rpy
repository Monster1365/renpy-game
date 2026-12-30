# 인벤토리의 아이템 한 칸
# TODO: 개수 표시와 아이템 이미지. 필요한 에셋: item_data의 아이템별 아이콘

screen itembox(name):
    button:
        style "itembox"
        action NullAction()

        text item_data[name]["title"] style "itembox_text"
