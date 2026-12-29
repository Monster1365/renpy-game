## 측면의 메뉴 버튼 하나
## option은 MENU_LABELS의 키. 누르면 메뉴를 숨기고 연결된 label로 이동한다.

screen menu_btn_component(option):
    frame:
        textbutton option action [SetVariable("is_visible_menu", False), Jump(MENU_LABELS[option])]
