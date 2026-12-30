# 식사 결과창 - core/outing_logic.rpy의 buy_item()이 띄운다.

screen outing_buy_result():
    button:
        align (0.5, 0.8)
        action NullAction()

        frame:
            style "outing_buy_result_frame"

            vbox:
                align (0.5, 0.5)
                spacing 8

                for name, amount in meal_result:
                    frame:
                        xsize 500
                        text "[name] = [amount]"
