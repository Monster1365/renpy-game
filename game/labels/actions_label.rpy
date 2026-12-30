# 메뉴와 설정 버튼을 누르면 오는 label. 팝업을 열고, 닫힐 때까지 기다린다.
# 메뉴 버튼과의 연결은 data/constants.rpy의 MENU_LABELS에 있다.

# 장면: 스탯을 보는 팝업
# 진입: 메뉴의 status 버튼
# 다음: 팝업을 닫으면 close_menu_popup
label status_button_label:
    call screen plain_screen("status_component")
    jump close_menu_popup

# 장면: 스케줄을 예약하고 실행하는 팝업
# 진입: 메뉴의 schedule 버튼
# 다음: 실행하면 play_schedule, 그냥 닫으면 close_menu_popup
label schedule_button_label:
    call screen plain_screen("schedule_component")
    if _return == "run":
        jump play_schedule
    jump close_menu_popup

# 장면: 가진 아이템을 보는 팝업
# 진입: 메뉴의 inventory 버튼
# 다음: 팝업을 닫으면 close_menu_popup
label inventory_button_label:
    call screen plain_screen("inventory_component")
    jump close_menu_popup

# 장면: 상점에서 물건을 사거나 무사수행을 떠나는 팝업
# 진입: 메뉴의 outing 버튼
# 다음: 팝업을 닫으면 close_menu_popup, 무사수행에 입장하면 adventure_label
label outing_button_label:
    call screen plain_screen("outing_component")
    jump close_menu_popup

# 장면: 숨겼던 메뉴를 다시 켠다.
# 진입: 위의 네 label에서 팝업이 닫힌 뒤, play_schedule이 끝난 뒤
# 다음: main_loop
label close_menu_popup:
    $ is_visible_menu = True
    jump main_loop

# 장면: 저장 칸과 환경설정 팝업
# 진입: 메인 화면 하단의 설정 버튼
# 다음: 팝업을 닫으면 main_loop
label setting_label:
    $ is_visible_setting_btn = False
    call screen plain_screen("preferences")
    $ is_visible_setting_btn = True
    jump main_loop
