# 인벤토리 로직 전체: 처음 가진 아이템 만들기, 장비 장착과 해제, 아이템 사용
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

    def get_item_effects(item_name):
        """사용하거나 장착했을 때 바뀌는 스탯 [(스탯 이름, 변화량)]. 회복량(heal)은 체력에 더한다."""
        item = item_data[item_name]
        effects = list(item["status"].items())
        if item["heal"]:
            effects.append(("hp", item["heal"]))
        return effects

    def get_effect_text(item_name):
        """화면에 보여줄 효과. 예: "체력 +20, 근력 +15". 효과가 없으면 빈 문자열"""
        labels = {name: label for label, name in STATUS_LABELS}
        return ", ".join("{} {:+d}".format(labels[name], amount) for name, amount in get_item_effects(item_name))

    def use_item(item_name):
        """아이템을 하나 써서 스탯을 바꾼다. 다 쓰면 사용 버튼 팝업을 닫는다."""
        item = inventory[item_name]
        if item.quantity <= 0:
            return

        item.add_quantity(-1)
        for name, amount in get_item_effects(item_name):
            player.status.add(name, amount)

        if item.quantity == 0:
            renpy.store.selected_inventory_item = ""
