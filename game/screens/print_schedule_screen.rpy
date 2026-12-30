# 스케줄 하나의 결과창. label play_schedule이 plain_screen 안에 띄운다.

screen print_schedule_screen():
    $ result = current_playback["content"]

    button:
        align (0.5, 0.5)
        action NullAction()

        frame:
            style "ui_panel"
            xsize 900
            padding (45, 40)
            align (0.5, 0.5)

            vbox:
                xfill True
                spacing 25
                text result["schedule"] style "ui_title"
                text result["start_date"] + " ~ " + result["end_date"] xalign 0.5

                frame:
                    style "ui_inner"
                    xfill True

                    vbox:
                        spacing 12
                        for name, value in result["status"]:
                            fixed:
                                yfit True
                                text name
                                text "[value]" color gui.accent_color xalign 1.0
