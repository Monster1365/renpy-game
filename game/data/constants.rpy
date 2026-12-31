# 게임 전체에서 쓰는 상수
# 플레이 중에 바뀌는 값은 state.rpy에 있다.

# 공통 ########################################################################

# 개발 환경 표시 (아직 사용하지 않음)
define ENV = "development"

# 메인 메뉴에 보이는 게임 제목
# TODO: 임시 제목. 정식 제목이 정해지면 바꾼다. 필요한 에셋: 제목 로고 이미지
define GAME_TITLE = "title"

# 시스템 대사를 말하는 캐릭터
define system = Character('system', color="#c8ffc8")

# 화면 ########################################################################

define X_FULL = 1920
define Y_FULL = 1080

# 상단 + 중단 + 하단 = Y_FULL
define TOP_LAYOUT_HEIGHT = 100
define MIDDLE_LAYOUT_HEIGHT = 850
define BOTTOM_LAYOUT_HEIGHT = 130

# 이벤트 그림과 대화창의 왼쪽 위치와 너비
define CONTENT_X = 185
define CONTENT_WIDTH = 1516

# 하단 대화창과, 그 왼쪽에 겹쳐 나오는 캐릭터 카드의 크기
define SCRIPT_BAR_HEIGHT = 255
define CHARACTER_CARD_WIDTH = 385
define CHARACTER_CARD_HEIGHT = 387

# 메뉴 ########################################################################

# 메뉴 버튼 이름 -> 이동할 label (labels/actions_label.rpy)
define MENU_LABELS = {
    "status": "status_button_label",
    "schedule": "schedule_button_label",
    "inventory": "inventory_button_label",
    "outing": "outing_button_label",
}

# 상태창에 보여줄 순서대로 (표시 이름, Status의 변수 이름)
define STATUS_LABELS = [
    ("체력", "hp"),
    ("근력", "strength"),
    ("매력", "attraction"),
    ("도덕성", "morality"),
    ("지력", "intellect"),
    ("스트레스", "stress"),
    ("사회성", "sociality"),
    ("예의", "attitude"),
    ("회상", "recall"),
    ("유대", "bond"),
    ("음악", "music"),
]

# 날짜와 스케줄 ###############################################################

# 한 달은 21일(3주), 스케줄 하나는 7일이므로 한 번에 3개를 넣으면 한 달이 지난다.
define MAX_DAY = 21
define MAX_MONTH = 12
define DAYS_PER_SCHEDULE = 7
define MAX_SCHEDULES = 3

# 같은 스케줄을 이 횟수만큼 하면 숙련도 레벨이 오른다.
define LEVEL_UP_COUNT = 10

# 아직 사용하지 않음
define MAX_YEAR = 2          # 플레이 기간(년). 엔딩 조건이 정해지면 사용
define TIME_DISPLAY = "days" # "days" 또는 "weeks"

# 인벤토리 ####################################################################

# 개발 중에만 새 게임에 넣어주는 테스트용 아이템. 아이템 이름 -> 개수
# 배포용으로 빌드하면 config.developer가 꺼져 자동으로 빠진다.
define DEV_ITEMS = {
    "small_potion": 2,
    "dumbbell": 1,
    "knife": 1,
    "silver_sword": 1,
    "leather_armor": 1,
    "dress": 1,
}

# 저장 ########################################################################

# 설정 화면의 한 페이지에 보이는 수동 저장 칸의 수 (자동 저장 칸은 별도로 하나)
define MANUAL_SLOTS = 3

# 이벤트 ######################################################################

# 이벤트가 끝난 뒤 인상도를 올리거나 내릴 수 있는 횟수
define IMPRESSION_CHANCES = 3

# 무사수행 ####################################################################

define MAP_SCALE = 5       # 맵 이미지 확대 배율
define PLAYER_STEP = 30    # 한 프레임에 움직이는 거리(픽셀)

# 맵 이미지(washington.jpg)의 원본 크기. 이미지를 바꾸면 함께 고쳐야 한다.
define MAP_IMAGE_WIDTH = 612
define MAP_IMAGE_HEIGHT = 408

# 확대한 맵의 크기. 플레이어와 카메라가 이 범위를 벗어나지 못한다.
define MAP_WIDTH = MAP_IMAGE_WIDTH * MAP_SCALE
define MAP_HEIGHT = MAP_IMAGE_HEIGHT * MAP_SCALE
