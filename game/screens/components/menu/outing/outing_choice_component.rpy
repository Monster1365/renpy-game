# 고른 장소의 내용
# 상점이면 파는 아이템 목록, 무사수행이면 입장 버튼을 보여준다.

screen outing_choice_component(outing):
    $ category = outing_options[outing]["category"]

    button:
        align (0.05, 0.9)
        action NullAction()

        frame:
            style "outing_choice_cmp_frame"

            # 입장: 팝업과 메인 화면을 닫고 adventure_label로 이동한다.
            # TODO: 버튼 글자 "test"는 임시
            if category == "adventure":
                button:
                    align (0.5, 0.5)
                    style "ui_button"
                    xysize (240, 100)

                    text "test" style "ui_button_text"
                    action [
                        SetVariable("selected_outing", ""),
                        SetVariable("is_visible_menu", True),
                        Hide("plain_screen"),
                        Hide("main_screen"),
                        Jump("adventure_label"),
                    ]

            # 아이템 선택: selected_outing_item이 바뀌고 구매창이 열린다.
            else:
                vpgrid:
                    cols (2 if category == "restaurant" else 3)
                    spacing 10
                    xalign 0.5

                    for name, item in item_data.items():
                        if item["category"] == category:
                            button:
                                style "outing_choice_cmp_button"
                                text item["title"] style "ui_button_text"
                                selected selected_outing_item == name
                                action [SetVariable("selected_outing_item", name), Show("outing_buy_btn", item_name=name)]
