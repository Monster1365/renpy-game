# 팝업의 바탕 화면

# inner_screen에 이름을 넣은 화면을 반투명 배경 위에 띄운다.
# 예: call screen plain_screen("status_component")
#
# 배경을 클릭하면 한 단계 뒤로 가고, 더 돌아갈 단계가 없으면 팝업을 닫는다.
# 팝업 안쪽 클릭이 배경까지 전달되지 않도록, 안쪽 화면은
# action NullAction()인 button으로 감싼다.

screen plain_screen(inner_screen):

    # 팝업이 열린 동안에는 Esc나 우클릭으로 저장 화면을 열 수 없게 한다.
    # 팝업에서 바꾼 값은 팝업을 닫아야 저장에 남는다.
    key "game_menu" action NullAction()

    button:
        # 스케줄: 분류 안 -> 분류 선택
        if inner_screen == "schedule_component" and selected_schedule_category:
            action SetVariable("selected_schedule_category", "")

        # 스케줄: 분류 선택 -> 닫기 (예약한 스케줄도 비운다)
        elif inner_screen == "schedule_component":
            action [Function(clear_schedules), Hide("plain_screen"), Return()]

        # 인벤토리: 사용 버튼 팝업 -> 아이템 목록
        elif inner_screen == "inventory_component" and selected_inventory_item:
            action SetVariable("selected_inventory_item", "")

        # 외출: 식사 결과창 -> 구매창
        elif inner_screen == "outing_component" and meal_result:
            action [SetVariable("meal_result", []), Hide("outing_buy_result")]

        # 외출: 구매창 -> 아이템 목록
        elif inner_screen == "outing_component" and selected_outing_item:
            action [SetVariable("selected_outing_item", ""), Hide("outing_buy_btn")]

        # 외출: 아이템 목록 -> 장소 선택
        elif inner_screen == "outing_component" and selected_outing:
            action SetVariable("selected_outing", "")

        else:
            action [Hide("plain_screen"), Return()]

        frame:
            xfill True
            yfill True
            background "#0b0a0db0"

            use expression inner_screen
