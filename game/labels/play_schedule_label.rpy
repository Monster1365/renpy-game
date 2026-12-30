# 계산이 끝난 한 달을 순서대로 보여준다. 여기서는 스탯과 날짜를 계산하지 않는다.
# 큐는 core/schedule_manager.rpy의 run_schedules()가 채운다.

# 장면: 스케줄 결과와 이벤트를 하나씩 재생
# 진입: 스케줄 팝업의 "실행하기" (actions_label.rpy의 schedule_button_label)
# 다음: 큐가 비면 close_menu_popup
label play_schedule:
    # 재생 도중 설정창을 열면 main_loop로 빠져나가므로 버튼을 숨긴다.
    $ is_visible_setting_btn = False

    while playback_queue:
        $ current_playback = playback_queue.pop(0)

        # 이벤트: 이름과 같은 label을 부른다. seen_events가 바뀌고, 나머지는 각 이벤트에 적는다.
        if current_playback["kind"] == "event":
            $ mark_event_seen(current_playback["content"])
            show screen event_screen
            call expression current_playback["content"] from play_schedule_event
            hide screen event_screen

        # 결과: 배경을 클릭하면 다음으로 넘어간다. 바뀌는 변수는 없다.
        else:
            call screen plain_screen("print_schedule_screen")

    $ current_playback = None
    $ is_visible_setting_btn = True
    jump close_menu_popup
