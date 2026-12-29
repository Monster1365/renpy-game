## 생일 정하는 화면 (임시) - init_setting_label에서 부른다.

screen select_birthday_screen():
    frame:
        text "1초 뒤에 이 창은 사라집니다."

    timer 1.0 action Return()
