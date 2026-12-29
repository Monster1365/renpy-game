## 외출 장소 데이터
##
## category가 item_data의 category와 같은 아이템을 그 장소에서 판다.
## "adventure"는 상점이 아니라 무사수행 화면으로 이동한다.

init python:
    outing_options = {
        "outing1": {
            "category": "restaurant",
            "title": "restaurant",
        },
        "outing2": {
            "category": "general_store",
            "title": "general store",
        },
        "outing3": {
            "category": "adventure",
            "title": "adventure",
        },
    }
