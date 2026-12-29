# 게임의 메인 루프

# 장면: 메뉴 선택을 기다리는 대기 상태
# 진입: main.rpy의 start, 팝업을 닫은 뒤(actions_label.rpy), 무사수행을 나온 뒤(adventure_label.rpy)
# 다음: 메뉴 버튼을 누르면 MENU_LABELS의 label, 누르지 않으면 자기 자신을 반복
# TODO: 2년이 지나면 엔딩으로 보내는 분기. 엔딩 조건이 정해지지 않았다.
#       필요한 에셋: 엔딩 대사와 엔딩 이미지
label main_loop:

    system "main_loop 입니다."

    system "다시 main_loop로 이동. 계속 반복."

    jump main_loop
