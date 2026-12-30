# 스케줄 실행 결과창 - core/schedule_manager.rpy의 run_schedules()가 띄운다.

screen print_schedule_screen():
    button:
        align (0.5, 0.5)
        action NullAction()

        frame:
            xsize 1000
            ysize 700
            padding (20, 20, 20, 20)
            align (0.5, 0.5)
            background "#706ddb"

            vbox:
                for result in latest_schedule_results:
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
