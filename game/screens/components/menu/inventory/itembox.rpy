## 인벤토리의 아이템 한 칸
## todo: 아이템 이미지와 개수 표시

screen itembox(name):
    button:
        style "itembox"
        action NullAction()

        text item_data[name]["title"]
