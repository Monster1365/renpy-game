## 플레이어가 가진 아이템 하나의 상태
## 이름, 가격 같은 고정 정보는 data/item_data.rpy에서 name으로 찾는다.

init python:

    class Item:
        def __init__(self, name, quantity=0, equipped=False):
            self.name = name          # item_data의 키
            self.quantity = quantity  # 가진 개수
            self.equipped = equipped  # 장착 여부 (아직 사용하지 않음)

        def add_quantity(self, amount):
            self.quantity = max(0, self.quantity + amount)
