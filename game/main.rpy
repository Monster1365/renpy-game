## 게임 시작 지점
## 초기 설정(이름, 생일, 프롤로그) -> 메인 화면 표시 -> 메인 루프

label start:

    call init_setting_label

    system "대충 스토리가 나옴"

    system "game/core/main_loop.rpy - main_loop 이동"

    show screen main_screen()

    jump main_loop
