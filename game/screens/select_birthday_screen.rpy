# 생일을 정하는 화면. init_setting_label에서 부른다.
# TODO: 1초 뒤 닫히는 임시 화면이다. 월과 일을 고르는 입력이 필요하다.

screen select_birthday_screen():
    frame:
        text "1초 뒤에 이 창은 사라집니다."

    timer 1.0 action Return()
