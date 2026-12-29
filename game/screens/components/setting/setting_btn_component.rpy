# 하단의 설정 버튼. 누르면 labels/actions_label.rpy의 setting_label로 이동한다.
# TODO: 필요한 에셋: 설정 아이콘 이미지

screen setting_btn_component():
    button:
        action Jump("setting_label")
        
        align (0.005, 0.5)
        xsize 100
        ysize 100
        background "#706ddb"

        text "setting"
