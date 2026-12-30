# 계산이 끝난 한 달을 순서대로 보여준다. 여기서는 스탯과 날짜를 계산하지 않는다.
# 큐는 core/schedule_manager.rpy의 run_schedules()가 채운다.

# 장면: 스케줄 결과와 이벤트를 하나씩 재생. 주요 인물의 이벤트 뒤에는 인상도 조정창이 나온다.
# 진입: 스케줄 팝업의 "실행하기" (actions_label.rpy의 schedule_button_label)
# 다음: 큐가 비면 자동 저장한 뒤 close_menu_popup
label play_schedule:
    while playback_queue:
        $ current_playback = playback_queue.pop(0)

        # 이벤트: 이름과 같은 label을 부른다. seen_events가 바뀌고, 나머지는 각 이벤트에 적는다.
        if current_playback["kind"] == "event":
            $ mark_event_seen(current_playback["content"])
            show screen event_screen
            call expression current_playback["content"] from play_schedule_event

            # 주요 인물이 나온 이벤트면 인상도를 조정한다. 확정하면 그 인물의 impression에서
            # relation과 affection이 각각 바뀐다.
            # 결말 조건이 정해지면 이 값이 영향을 줄 수 있다.
            if "character" in event_options[current_playback["content"]]:
                call screen impression_screen(event_options[current_playback["content"]]["character"])
                $ apply_impression(event_options[current_playback["content"]]["character"], *_return)

            hide screen event_screen

        # 결과: 배경을 클릭하면 다음으로 넘어간다. 바뀌는 변수는 없다.
        else:
            call screen plain_screen("print_schedule_screen")

    $ current_playback = None
    $ is_visible_menu = True

    # 한 달이 끝났으므로 자동 저장한다. 미리보기 그림에 메인 화면이 찍히도록 한 번 그린 뒤 저장한다.
    $ renpy.pause(0.05)
    $ autosave_month()
    jump close_menu_popup
