# 무사수행 진입

# 장면: 맵을 돌아다니는 무사수행 화면
# 진입: 외출 팝업에서 adventure를 고르고 입장 버튼을 누름 (outing_choice_component.rpy)
# 다음: 화면을 클릭하면 main_loop
label adventure_label:
    call screen adventure_main_screen()
    jump main_loop
