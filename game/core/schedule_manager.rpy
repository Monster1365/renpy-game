# 스케줄 로직 전체: 예약 목록 관리와 실행 (스탯 계산, 날짜 진행, 숙련도)

# 화면은 아래쪽의 함수만 부르고, ScheduleManager는 run_schedules()가 쓴다.
#
# 한 달의 흐름: ScheduleManager.run_all()
#   이벤트 -> 스케줄 -> 이벤트 -> 스케줄 -> 이벤트 -> 스케줄 -> 이벤트
#   이벤트는 자리마다 최대 하나이고, 조건에 맞는 것이 없으면 건너뛴다. (core/event_manager.rpy)
#
# 스케줄 하나(7일)의 흐름: ScheduleManager.run()
#   update_status()            바뀌는 스탯마다
#     └ roll_amount()          하루치 변화량을 정한다
#         ├ roll_grade()       1) 등급: fail / normal / good / best
#         └ amount_for_grade() 2) 등급에 맞는 숫자
#   player.skill.record()      숙련도
#   player.date.advance()      날짜
#   add_playback("result")     결과를 재생 큐에 넣는다
#
# 계산은 여기서 한 달치를 모두 끝내고, 재생 큐에 쌓인 장면은
# labels/play_schedule_label.rpy가 나중에 하나씩 보여준다.

init python:

# 스케줄 실행 #################################################################

    class ScheduleManager:

        # 7일 동안 매일이 아니라 한 번만 오르는 스탯
        ONCE_PER_WEEK = ["bond", "recall"]

        def run_all(self, schedules):
            """스케줄을 차례로 계산하고, 그 앞뒤와 사이에 이벤트를 하나씩 넣는다."""
            results = []
            finished = None # 방금 끝난 스케줄
            for schedule in schedules:
                add_random_event(finished, upcoming=schedule)
                results.append(self.run(schedule))
                finished = schedule

            if finished:
                add_random_event(finished, upcoming=None)
            return results

        def run(self, schedule):
            """스케줄 하나를 계산해 재생 큐에 넣고, 결과를 반환한다."""
            start_date = player.date.to_text()

            status_result = self.update_status(schedule)
            player.skill.record(schedule)
            player.date.advance(DAYS_PER_SCHEDULE)

            result = {
                "schedule": schedule,
                "start_date": start_date,
                "end_date": player.date.to_text(),
                "status": status_result, # [(스탯 이름, 실행 후의 값)]
            }
            add_playback("result", result)
            return result

        def update_status(self, schedule):
            """스탯을 바꾸고 [(스탯 이름, 바뀐 뒤의 값)]을 반환한다."""
            status_ranges = schedule_options[schedule]["status"]

            # 독서는 스트레스 외의 스탯 중 하나만 랜덤으로 오른다.
            if schedule == "reading":
                growth = renpy.random.choice([name for name in status_ranges if name != "stress"])
                status_ranges = {name: status_ranges[name] for name in ("stress", growth)}

            result = []
            for name, (minimum, maximum) in status_ranges.items():
                days = 1 if name in self.ONCE_PER_WEEK else DAYS_PER_SCHEDULE
                # 도중에 0 아래로 내려가지 않도록 하루씩 더한다.
                for amount in [self.roll_amount(schedule, name, minimum, maximum) for _ in range(days)]:
                    player.status.add(name, amount)
                result.append((name, player.status.get(name)))
            return result

        def roll_amount(self, schedule, name, minimum, maximum):
            """하루치 스탯 변화량을 정한다."""
            if minimum == maximum:
                return minimum # 고정값은 등급과 상관없다

            grade = self.roll_grade(schedule)
            # 스트레스는 적게 오를수록 좋은 결과다. 실패하면 최대로 쌓인다.
            if name == "stress":
                if grade == "fail":
                    return maximum
                return self.amount_for_grade(grade, worst=maximum, best=minimum)
            return self.amount_for_grade(grade, worst=minimum, best=maximum)

        def roll_grade(self, schedule):
            """체력, 스트레스, 필요 스탯을 보고 등급을 정한다."""
            if schedule in REST_SCHEDULES:
                return "best"

            hp = player.status.hp
            stress = player.status.stress
            requirement = schedule_options[schedule]["requirement"]

            # 1. 스트레스가 체력의 2배를 넘으면 무조건 실패
            if stress > hp * 2:
                return "fail"

            # 2. 필요 스탯이 모자라면 normal 또는 good
            if player.status.get(requirement["status"]) < requirement["value"]:
                return renpy.random.choice(["normal", "good"])

            # 3. 필요 스탯을 채웠고 체력이 스트레스보다 높으면 best
            if hp > stress:
                return "best"

            # 4. 체력이 스트레스 이하면, 차이가 클수록 good이 될 확률이 높다
            good_chance = (stress - hp) / max(hp, 1)
            return "good" if renpy.random.random() < good_chance else "best"

        def amount_for_grade(self, grade, worst, best):
            """
            worst ~ best 사이의 정수 중 등급에 맞는 값을 고른다.
            normal은 worst, good은 중간, best는 best에 가까운 값이고 fail은 0이다.
            예: worst=1, best=3 -> normal 1, good 2, best 3
            """
            if grade == "fail":
                return 0

            targets = {"normal": worst, "good": (worst + best) / 2, "best": best}
            numbers = range(min(worst, best), max(worst, best) + 1)

            # 세 기준값 중 이 등급의 기준값과 가장 가까운 숫자들
            candidates = [
                number for number in numbers
                if abs(number - targets[grade]) == min(abs(number - target) for target in targets.values())
            ]

            # [1, 2]처럼 중간 정수가 없으면 good은 둘 중 하나를 고른다.
            return renpy.random.choice(candidates or list(numbers))

# 화면의 버튼이 부르는 함수 ###################################################

    def clear_schedules():
        renpy.store.schedule_queue = []

    def add_schedule(schedule):
        if len(schedule_queue) < MAX_SCHEDULES:
            schedule_queue.append(schedule)

    def remove_last_schedule():
        if schedule_queue:
            schedule_queue.pop()

    def run_schedules():
        """예약한 스케줄을 모두 계산한다. 보여주는 것은 label play_schedule이 한다."""
        schedule_history.append(ScheduleManager().run_all(schedule_queue))
        clear_schedules()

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
