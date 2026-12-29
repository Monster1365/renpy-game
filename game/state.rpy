## 플레이 중에 바뀌는 변수
##
## default로 만든 변수는 세이브 파일에 저장된다.
## 바뀌지 않는 값은 data/, 클래스 정의는 models/에 있다.

## 플레이어와 세계 #############################################################

default player = Player()

# 가진 아이템. 아이템 이름 -> Item. item_data의 모든 아이템이 0개로 들어 있다.
default inventory = {name: Item(name) for name in item_data}

# 주요 인물 (아직 사용하지 않음)
default main_characters = {name: MainCharacter(name) for name in main_character_data}

## 화면 표시 ###################################################################

default is_visible_menu = True
default is_visible_setting_btn = True

## 스케줄 ######################################################################

# 열려 있는 분류: "" (분류 선택 화면) / "study" / "rest" / "adventure"
default selected_schedule_category = ""

# 실행을 기다리는 스케줄. 최대 MAX_SCHEDULES개. 예: ["study1", "reading"]
default schedule_queue = []

# 방금 실행한 결과. 형식은 ScheduleManager.run() 참고
default latest_schedule_results = []

# 지금까지 실행한 모든 결과
default schedule_history = []

## 외출 ########################################################################

# 고른 장소(outing_options의 키)와 아이템(item_data의 키). ""이면 고르지 않은 상태
default selected_outing = ""
default selected_outing_item = ""

# 식당에서 먹고 오른 스탯 [(스탯 이름, 변화량)]. 비어 있으면 결과창이 닫힌 상태
default meal_result = []

## 무사수행 ####################################################################

# 맵 왼쪽 위를 (0, 0)으로 하는 좌표. 계산은 core/adventure_logic.rpy 참고
default player_position = Position(X_FULL / 2, Y_FULL / 2)
default camera_position = Position(0, 0)

# 지금 누르고 있는 방향키
default pressed_keys = {"up": False, "down": False, "left": False, "right": False}
