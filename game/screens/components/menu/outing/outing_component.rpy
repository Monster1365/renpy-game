# outing 팝업
# 장소 선택 -> 아이템 목록 -> 구매창(outing_buy_btn) -> 식사 결과창(outing_buy_result)

# 뒤로 가기는 plain_screen.rpy가 처리한다.

screen outing_component():
    # TODO: 장소 그림이 들어갈 자리. 필요한 에셋: 식당, 잡화점, 무사수행 이미지 (600x500)
    button:
        align (0.05, 0.1)
        action NullAction()

        frame:
            xsize 600
            ysize 500
            background "#db6dd4"

    if selected_outing:
        use outing_choice_component(selected_outing)

    else:
        # 장소 선택: selected_outing이 바뀐다. 결말에는 영향이 없다.
        button:
            align (1.0, 0.7)
            action NullAction()

            frame:
                xsize 550
                ysize 300
                padding (20, 20)
                background "#706ddb"

                grid 2 2:
                    spacing 10
                    align (0.5, 0.5)

                    for outing, option in outing_options.items():
                        button:
                            style "outing_cmp_button"
                            text option["title"]
                            action SetVariable("selected_outing", outing)
