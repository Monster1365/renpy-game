## 화면의 버튼이 부르는 함수
## 사용 예: action Function(add_schedule, "study1")

init python:

## 스케줄 ######################################################################

    def clear_schedules():
        renpy.store.schedule_queue = []

    def add_schedule(schedule):
        if len(schedule_queue) < MAX_SCHEDULES:
            schedule_queue.append(schedule)

    def remove_last_schedule():
        if schedule_queue:
            schedule_queue.pop()

    def run_schedules():
        """예약한 스케줄을 모두 실행하고 결과창을 띄운다."""
        results = ScheduleManager().run_all(schedule_queue)
        clear_schedules()

        renpy.store.latest_schedule_results = results
        schedule_history.append(results)

        # 스케줄 화면이 떠 있던 plain_screen의 내용을 결과창으로 바꾼다.
        renpy.show_screen("plain_screen", "print_schedule_screen")

    def get_schedules(category):
        """
        스케줄 화면의 분류("study" / "rest" / "adventure")에 보여줄 스케줄 목록.
        학습은 숙련도 종류마다 현재 레벨의 스케줄만 보여준다.
        """
        if category == "rest":
            return REST_SCHEDULES
        if category == "adventure":
            return [name for name, option in schedule_options.items() if option["category"] == "adventure"]

        available = []
        for skill, level in player.skill.levels.items():
            schedules = {
                name: option["level"] for name, option in schedule_options.items()
                if option["category"] == skill
            }
            # 현재 레벨의 스케줄이 아직 없으면 있는 것 중 가장 높은 레벨을 보여준다.
            shown_level = min(level, max(schedules.values()))
            available += [name for name, needed in schedules.items() if needed == shown_level]
        return available

## 외출 ########################################################################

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
