# 입력한 이름을 확인하는 화면. init_setting_label에서 부른다.

screen select_name_screen():
    frame:
        textbutton "'[player.profile.name]'으로 확정하시겠습니까?" action Return()
