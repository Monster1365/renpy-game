# 인벤토리 로직 전체: 처음 가진 아이템 만들기, 장비 장착과 해제
# 아이템을 사는 것은 core/outing_logic.rpy에 있다.

init python:

    def create_inventory():
        """새 게임의 인벤토리. 개발 중에는 DEV_ITEMS를 넣고, 배포한 게임에서는 비어 있다."""
        items = {name: Item(name) for name in item_data}
        if config.developer:
            for name, quantity in DEV_ITEMS.items():
                items[name].add_quantity(quantity)
        return items

    def get_equipped(slot):
        """slot("armor" / "weapon")에 장착한 아이템의 이름. 없으면 None"""
        for name, item in inventory.items():
            if item.equipped and item_data[name].get("slot") == slot:
                return name
        return None

    def toggle_equip(item_name):
        """장착 중이면 해제하고, 아니면 장착한다. 같은 칸에 있던 장비는 자동으로 해제된다."""
        if inventory[item_name].equipped:
            set_equipped(item_name, False)
            return

        previous = get_equipped(item_data[item_name]["slot"])
        if previous:
            set_equipped(previous, False)
        set_equipped(item_name, True)

    def set_equipped(item_name, equipped):
        """장착 여부를 바꾸고, 장비의 스탯을 더하거나 뺀다."""
        inventory[item_name].equipped = equipped
        for name, amount in item_data[item_name]["status"].items():
            player.status.add(name, amount if equipped else -amount)
