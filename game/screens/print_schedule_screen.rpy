# 스케줄 하나의 결과창. label play_schedule이 plain_screen 안에 띄운다.

screen print_schedule_screen():
    $ result = current_playback["content"]

    button:
        align (0.5, 0.5)
        action NullAction()

        frame:
            xsize 1000
            ysize 700
            padding (20, 20, 20, 20)
            align (0.5, 0.5)
            background "#706ddb"

            hbox:
                spacing 10
                text result["schedule"]
                frame:
                    hbox:
                        spacing 20
                        vbox:
                            text result["start_date"]
                            text result["end_date"]
                        hbox:
                            spacing 15
                            for name, value in result["status"]:
                                text "[name]:[value]"
