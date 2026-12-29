## 메인 루프
##
## 메뉴 버튼을 누르면 labels/actions_label.rpy로 갔다가 다시 여기로 돌아온다.
## todo: 엔딩 조건이 정해지면 여기에서 검사

label main_loop:

    system "main_loop 입니다."

    system "다시 main_loop로 이동. 계속 반복."

    jump main_loop
