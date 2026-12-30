# 한 분류의 스케줄 버튼 목록. 누르면 예약 목록에 추가된다.
# category: "study" / "rest" / "adventure"

screen schedule_list_component(category):
    vpgrid:
        cols 2
        spacing 10

        for schedule in get_schedules(category):
            button:
                style "schedule_cmp_button"
                text schedule_options[schedule]["title"] style "ui_button_text"

                # 예약이 꽉 차면 action이 없어 눌리지 않는다.
                if len(schedule_queue) < MAX_SCHEDULES:
                    action Function(add_schedule, schedule)
