# 플레이 중에 바뀌는 변수

# default로 만든 변수는 세이브 파일에 저장된다.
# 바뀌지 않는 값은 data/, 클래스 정의는 models/에 있다.

# 플레이어와 세계 #############################################################

# 플레이어(키우는 아이). 돈과 스탯은 0 이상이고 상한은 없다.
# 숙련도 레벨은 1부터 Skill.max_levels까지다. (models/player.rpy)
default player = Player()

# 가진 아이템. 아이템 이름 -> Item. item_data의 모든 아이템이 들어 있고 개수는 0 이상이다.
# 장착한 장비는 칸(무기 / 갑옷)마다 최대 하나다. (core/inventory_logic.rpy)
default inventory = create_inventory()

# 주요 인물. 인물 이름 -> MainCharacter. relation은 음수도 되고 affection은 0 이상이다.
# relationship은 상대가 플레이어에게, impression은 플레이어가 상대에게 가지는 감정이다.
# TODO: 필요한 에셋: 인물별 이름, 대사, 스탠딩 이미지
default main_characters = {name: MainCharacter(name) for name in main_character_data}


# 화면 표시 ###################################################################

# 메인 화면의 메뉴 표시 여부: True / False (메뉴 팝업이 열려 있는 동안 False)
default is_visible_menu = True


# 스케줄 ######################################################################

# 열려 있는 분류: "" (분류 선택 화면) / "study" / "rest" / "adventure"
default selected_schedule_category = ""

# 실행을 기다리는 스케줄. schedule_options의 키가 0 ~ MAX_SCHEDULES개. 예: ["study1", "reading"]
default schedule_queue = []

# 지금까지 실행한 모든 결과. 한 달치 결과 목록이 하나씩 쌓인다. 개수 제한은 없다.
# 결과의 형식은 ScheduleManager.run() 참고
default schedule_history = []


# 이벤트와 결과 재생 ##########################################################

# 플레이어에게 보여줄 장면을 순서대로 담은 큐. 스케줄 결과와 이벤트가 함께 들어간다.
# core/event_manager.rpy에서 넣고 label play_schedule에서 앞부터 꺼낸다. 재생이 끝나면 빈 리스트.
# 원소의 형식은 add_playback() 참고
default playback_queue = []

# 지금 보여주는 장면: None (재생 중이 아님) 또는 playback_queue에서 꺼낸 원소
default current_playback = None

# 플레이어가 본 이벤트. event_options의 키가 0개 이상이고 중복은 없다.
default seen_events = []

# 이벤트에서 고른 선택지. 이벤트 이름 -> record_choice()에 넣은 값. 예: {"char1_first_meet": "help"}
# 선택지가 있고 이미 본 이벤트만 들어 있다. 이벤트의 조건과 대사가 달라지는 데 쓴다.
default event_choices = {}


# 인벤토리 ####################################################################

# 고른 아이템: "" (고르지 않음) 또는 item_data의 키
default selected_inventory_item = ""


# 외출 ########################################################################

# 고른 장소: "" (고르지 않음) 또는 outing_options의 키
default selected_outing = ""

# 고른 아이템: "" (고르지 않음) 또는 item_data의 키
default selected_outing_item = ""

# 식당에서 먹고 오른 스탯 [(스탯 이름, 변화량)]. 비어 있으면 결과창이 닫힌 상태
default meal_result = []


# 무사수행 ####################################################################

# 좌표는 맵 왼쪽 위가 (0, 0)이다. 계산은 core/adventure_logic.rpy에 있다.

# 플레이어 위치. x: 0 ~ MAP_WIDTH, y: 0 ~ MAP_HEIGHT
default player_position = Position(X_FULL / 2, Y_FULL / 2)

# 화면 왼쪽 위의 위치. x: 0 ~ MAP_WIDTH - X_FULL, y: 0 ~ MAP_HEIGHT - Y_FULL
default camera_position = Position(0, 0)

# 방향키별로 지금 누르고 있는지: True / False
default pressed_keys = {"up": False, "down": False, "left": False, "right": False}
