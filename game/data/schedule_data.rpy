## 스케줄 데이터
##
## 사용처: core/schedule_manager.rpy (계산), screens/components/menu/schedule (화면)
##
## category    : 숙련도 종류. Skill.levels의 키와 같다. (휴식은 숙련도가 없다)
## level       : 이 스케줄이 열리는 숙련도 레벨
## status      : 하루 스탯 변화량 [최소, 최대]
## requirement : 이 스탯이 value 이상이면 좋은 결과가 나온다. (휴식에는 없다)
##
## 무사수행 스케줄은 아직 없다. category가 "adventure"인 항목을 추가하면
## 스케줄 화면의 "무사수행" 버튼이 자동으로 켜진다.

init python:
    # 숙련도와 성공 판정이 없는 휴식 스케줄
    REST_SCHEDULES = ["mindset", "reading", "outing"]

    schedule_options = {
        "study1": {
            "category": "study",
            "title": "글 배우기",
            "level": 1,
            "status": {
                "intellect": [1, 2],
                "sociality": [0, 1],
                "bond": [1, 2],
                "stress": [1, 1],
            },
            "requirement": {
                "status": "intellect",
                "value": 10,
            },
        },
        "study2": {
            "category": "study",
            "title": "서적 탐독",
            "level": 2,
            "status": {
                "intellect": [1, 3],
                "sociality": [0, 1],
                "bond": [1, 1],
                "stress": [1, 2],
            },
            "requirement": {
                "status": "intellect",
                "value": 30,
            },
        },
        "study3": {
            "category": "study",
            "title": "학문 연마",
            "level": 3,
            "status": {
                "intellect": [2, 4],
                "sociality": [1, 1],
                "bond": [1, 1],
                "stress": [2, 3],
            },
            "requirement": {
                "status": "intellect",
                "value": 80,
            },
        },
        "study4": {
            "category": "study",
            "title": "수사학",
            "level": 3,
            "status": {
                "intellect": [1, 2],
                "sociality": [1, 4],
                "bond": [1, 1],
                "stress": [2, 3],
            },
            "requirement": {
                "status": "intellect",
                "value": 80,
            },
        },
        "dress1": {
            "category": "dress",
            "title": "몸단장",
            "level": 1,
            "status": {
                "attraction": [1, 2],
                "attitude": [0, 1],
                "stress": [1, 1],
            },
            "requirement": {
                "status": "attraction",
                "value": 10,
            },
        },
        "dress2": {
            "category": "dress",
            "title": "옷차림 익히기",
            "level": 2,
            "status": {
                "attraction": [2, 2],
                "attitude": [0, 2],
                "stress": [1, 1],
            },
            "requirement": {
                "status": "attraction",
                "value": 30,
            },
        },
        "fight1": {
            "category": "fight",
            "title": "호신술",
            "level": 1,
            "status": {
                "hp": [1, 3],
                "strength": [0, 2],
                "intellect": [0, 1],
                "stress": [1, 2],
            },
            "requirement": {
                "status": "strength",
                "value": 10,
            },
        },
        "fight2": {
            "category": "fight",
            "title": "격투술",
            "level": 2,
            "status": {
                "hp": [2, 5],
                "strength": [1, 4],
                "intellect": [0, 1],
                "stress": [2, 4],
            },
            "requirement": {
                "status": "strength",
                "value": 30,
            },
        },
        "manner1": {
            "category": "manner",
            "title": "기초 예법",
            "level": 1,
            "status": {
                "attraction": [0, 1],
                "attitude": [1, 2],
                "stress": [1, 1],
            },
            "requirement": {
                "status": "attitude",
                "value": 10,
            },
        },
        "manner2": {
            "category": "manner",
            "title": "고급 예법",
            "level": 2,
            "status": {
                "attraction": [0, 1],
                "attitude": [2, 4],
                "stress": [1, 2],
            },
            "requirement": {
                "status": "attitude",
                "value": 30,
            },
        },
        "music1": {
            "category": "music",
            "title": "음악 입문",
            "level": 1,
            "status": {
                "attraction": [0, 1],
                "music": [1, 2],
                "stress": [1, 1],
            },
            "requirement": {
                "status": "music",
                "value": 10,
            },
        },
        "music2": {
            "category": "music",
            "title": "피아노 교습",
            "level": 2,
            "status": {
                "attraction": [0, 2],
                "music": [1, 3],
                "stress": [1, 2],
            },
            "requirement": {
                "status": "music",
                "value": 20,
            },
        },
        "music3": {
            "category": "music",
            "title": "독주회 준비",
            "level": 3,
            "status": {
                "attraction": [0, 2],
                "music": [2, 5],
                "stress": [1, 3],
            },
            "requirement": {
                "status": "music",
                "value": 30,
            },
        },
        "mindset": {
            "category": "mindset",
            "title": "마음수양",
            "level": 1,
            "status": {
                "morality": [1, 2],
                "stress": [-1, -1],
                "recall": [1, 1],
            },
        },
        "reading": {
            "category": "reading",
            "title": "독서",
            "level": 1,
            "status": {
                "intellect": [1, 1],
                "attraction": [1, 1],
                "music": [1, 1],
                "stress": [-1, -1],
            },
        },
        "outing": {
            "category": "outing",
            "title": "외출",
            "level": 1,
            "status": {
                "hp": [1, 1],
                "morality": [-1, -1],
                "sociality": [0, 1],
                "stress": [-3, -3],
            },
        },
    }
