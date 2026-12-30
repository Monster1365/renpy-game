# 식사 결과창 - core/outing_logic.rpy의 buy_item()이 띄운다.

screen outing_buy_result():
    button:
        align (0.5, 0.8)
        action NullAction()

        frame:
            style "outing_buy_result_frame"

            vbox:
                ysize 200
                spacing 3

                for name, amount in meal_result:
                    frame:
                        xsize 500
                        ysize 50
                        text "[name] = [amount]"
