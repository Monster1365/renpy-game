# 플레이어 관련 클래스

# Player
#  ├ profile : Profile   이름, 나이, 돈
#  ├ status  : Status    체력, 지력 등의 스탯
#  ├ date    : GameDate  게임 날짜
#  └ skill   : Skill     스케줄 숙련도

init python:

    class Profile:
        def __init__(self):
            self.name = "character"
            self.birthday = None # 정하기 전에는 None, 정한 뒤에는 (월, 일). 예: (5, 3)
            self.age = 12
            self.money = 600

        def add_money(self, amount):
            """돈을 더한다. 음수면 빼고, 0 아래로는 내려가지 않는다."""
            self.money = max(0, self.money + amount)

    class Status:
        def __init__(self):
            self.hp = 30         # 체력
            self.strength = 30   # 근력
            self.attraction = 0  # 매력
            self.morality = 0    # 도덕
            self.intellect = 0   # 지력
            self.stress = 0      # 스트레스
            self.sociality = 0   # 화술
            self.attitude = 0    # 예의
            self.recall = 0      # 회상
            self.bond = 0        # 유대
            self.music = 0       # 음악

        # name에는 위의 변수 이름을 문자열로 넣는다. 예: add("hp", 5)
        def get(self, name):
            return getattr(self, name)

        def add(self, name, amount):
            """스탯을 더한다. 0 아래로는 내려가지 않는다."""
            setattr(self, name, max(0, self.get(name) + amount))

    class GameDate:
        def __init__(self):
            self.year = 2026
            self.month = 1
            self.day = 1

        def advance(self, days):
            """날짜를 days일만큼 넘긴다. 달과 해도 함께 넘어간다."""
            self.day += days
            while self.day > MAX_DAY:
                self.day -= MAX_DAY
                self.month += 1
            while self.month > MAX_MONTH:
                self.month -= MAX_MONTH
                self.year += 1

        def to_text(self):
            return "{}.{}.{}".format(self.year, self.month, self.day)

    class Skill:
        def __init__(self):
            # 숙련도 종류별 현재 레벨
            self.levels = {
                "study": 1,
                "dress": 1,
                "fight": 1,
                "manner": 1,
                "music": 1,
            }
            self.max_levels = {
                "study": 3,
                "dress": 2,
                "fight": 5,
                "manner": 4,
                "music": 3,
            }
            # 스케줄별 실행 횟수. 예: {"study1": 3}
            self.counts = {}

        def record(self, schedule):
            """실행 횟수를 1 늘리고, LEVEL_UP_COUNT번째면 레벨을 올린다."""
            category = schedule_options[schedule]["category"]
            if category not in self.levels:
                return # 휴식은 숙련도가 없다

            self.counts[schedule] = self.counts.get(schedule, 0) + 1
            if (self.counts[schedule] == LEVEL_UP_COUNT
                    and self.levels[category] < self.max_levels[category]):
                self.levels[category] += 1

    class Player:
        def __init__(self):
            self.profile = Profile()
            self.status = Status()
            self.date = GameDate()
            self.skill = Skill()
