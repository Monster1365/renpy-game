# 게임의 메인 루프

# 장면: 메뉴 선택을 기다리는 대기 상태
# 진입: main.rpy의 start, 팝업을 닫은 뒤(actions_label.rpy), 무사수행을 나온 뒤(adventure_label.rpy)
# 다음: 메뉴 버튼을 누르면 MENU_LABELS의 label, 누르지 않으면 자기 자신을 반복
# TODO: 2년이 지나면 엔딩으로 보내는 분기. 엔딩 조건이 정해지지 않았다.
#       필요한 에셋: 엔딩 대사와 엔딩 이미지
label main_loop:
    # 직전 대사의 빈 대화창이 남지 않게 숨긴다.
    window auto hide

    # 넘기기가 켜진 채로 오면 대기 없이 무한 반복되므로 끈다.
    $ config.skipping = None

    # 대사 없이 메뉴 버튼을 기다린다. hard=True라서 빈 곳을 클릭해도 넘어가지 않는다.
    $ renpy.pause(hard=True)

    jump main_loop
