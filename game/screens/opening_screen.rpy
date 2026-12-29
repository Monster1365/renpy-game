## 오프닝 화면 (임시) - init_setting_label에서 부른다.
## 프롤로그 대사는 labels/init_setting_label.rpy에 있다.

screen opening_screen():
    frame:
        text "1초 뒤에 이 창은 사라집니다."

    timer 1.0 action Return()
