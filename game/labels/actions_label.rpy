## 메뉴 버튼을 누르면 오는 label (연결은 data/constants.rpy의 MENU_LABELS)
##
## call screen은 팝업이 Return()으로 닫힐 때까지 기다린다.
## 닫히면 숨겼던 메뉴를 다시 켜고 main_loop로 돌아간다.

label status_button_label:
    call screen plain_screen("status_component")
    jump close_menu_popup

label schedule_button_label:
    call screen plain_screen("schedule_component")
    jump close_menu_popup

label inventory_button_label:
    call screen plain_screen("inventory_component")
    jump close_menu_popup

label outing_button_label:
    call screen plain_screen("outing_component")
    jump close_menu_popup

label close_menu_popup:
    $ is_visible_menu = True
    jump main_loop

label setting_label:
    $ is_visible_setting_btn = False
    call screen plain_screen("preferences")
    $ is_visible_setting_btn = True
    jump main_loop
