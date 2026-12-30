# 외출 로직 전체: 상점에서 물건 사기, 식당에서 먹기
# 무사수행의 이동은 core/adventure_logic.rpy에 있다.

init python:

    def can_buy(item_name):
        return player.profile.money >= item_data[item_name]["price"]

    def buy_item(item_name):
        """음식은 사는 즉시 먹고, 나머지는 인벤토리에 넣는다."""
        if not can_buy(item_name):
            return

        item = item_data[item_name]
        player.profile.add_money(-item["price"])

        if item["category"] == "restaurant":
            for name, amount in item["status"].items():
                player.status.add(name, amount)
            renpy.store.meal_result = list(item["status"].items())
            renpy.show_screen("outing_buy_result")
        else:
            inventory[item_name].add_quantity(1)
