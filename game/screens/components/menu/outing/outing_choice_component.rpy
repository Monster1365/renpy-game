## 고른 장소의 내용
## 상점이면 파는 아이템 목록, 무사수행이면 입장 버튼을 보여준다.

screen outing_choice_component(outing):
    $ category = outing_options[outing]["category"]

    button:
        align (0.05, 0.9)
        action NullAction()

        frame:
            style "outing_choice_cmp_frame"

            if category == "adventure":
                button:
                    align (0.5, 0.5)
                    xsize 200
                    ysize 100
                    background "#ceb1fc"

                    text "test"
                    action [
                        SetVariable("selected_outing", ""),
                        SetVariable("is_visible_menu", True),
                        Hide("plain_screen"),
                        Hide("main_screen"),
                        Jump("adventure_label"),
                    ]

            else:
                vpgrid:
                    cols (2 if category == "restaurant" else 3)
                    spacing 10
                    xalign 0.5

                    for name, item in item_data.items():
                        if item["category"] == category:
                            button:
                                style "outing_choice_cmp_button"
                                text item["title"]
                                action [SetVariable("selected_outing_item", name), Show("outing_buy_btn", item_name=name)]
