# 오프닝 화면. init_setting_label에서 부른다.
# TODO: 1초 뒤 닫히는 임시 화면이다. 필요한 에셋: 오프닝 영상 또는 이미지, 배경음악

screen opening_screen():
    frame:
        text "1초 뒤에 이 창은 사라집니다."

    timer 1.0 action Return()
