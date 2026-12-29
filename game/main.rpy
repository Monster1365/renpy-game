# 게임 시작 지점

# 장면: 새 게임의 시작
# 진입: 메인 메뉴의 시작 버튼
# 다음: init_setting_label을 마치고 돌아온 뒤 메인 화면을 띄우고 main_loop로 이동
label start:

    call init_setting_label

    # TODO: 임시 대사. 필요한 에셋: 본편 도입부 대사
    system "대충 스토리가 나옴"

    system "game/core/main_loop.rpy - main_loop 이동"

    show screen main_screen()

    jump main_loop
