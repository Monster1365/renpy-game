# schedule 팝업

# 왼쪽  : 예약한 스케줄 목록과 버튼 설명
# 오른쪽: 상태에 따라 셋 중 하나
#   1. 분류를 골랐다            -> 그 분류의 스케줄 버튼과 "삭제하기"
#   2. 예약이 꽉 찼다 (3개)     -> "돌아가기" / "실행하기"
#   3. 그 외                    -> 분류 선택 (학습 / 휴식 / 무사수행)

screen schedule_component():
    # 예약이 꽉 찬 뒤 "돌아가기"를 눌러 고치는 중인지: True / False
    default is_editing = False

    $ is_full = len(schedule_queue) >= MAX_SCHEDULES

    # 왼쪽
    button:
        align (0.3, 0.5)
        action NullAction()

        frame:
            xsize 550
            ysize 700
            padding (20, 20, 20, 20)
            align (0.5, 0.5)
            background "#706ddb"

            vbox:
                spacing 20
                align (0.5, 0.5)

                frame:
                    xsize 500
                    ysize 400
                    background "#aeeae8"

                    vbox:
                        spacing 10

                        for schedule in schedule_queue:
                            text schedule_options[schedule]["title"]

                        if not schedule_queue:
                            text "schedule is empty..."

                # 마우스를 올린 버튼의 tooltip
                frame:
                    xsize 500
                    ysize 200
                    background "#aeeae8"

                    text (GetTooltip() or "Nothing...")

    # 오른쪽
    button:
        align (1.0, 0.5)
        action NullAction()

        frame:
            xsize 550
            ysize 700
            padding (20, 20)
            background "#706ddb"

            # 1. 고른 분류의 스케줄 버튼
            if selected_schedule_category and (not is_full or is_editing):
                vbox:
                    spacing 30
                    align (0.5, 0.5)

                    use schedule_list_component(selected_schedule_category)

                    frame:
                        xsize 430
                        ysize 250
                        ypadding 10
                        background "#696880"

                        button:
                            align (0.5, 0.5)
                            xsize 430
                            ysize 100
                            xpadding 10
                            ypadding 10
                            background "#cac9e5"

                            text "삭제하기"
                            action [Function(remove_last_schedule), SetLocalVariable("is_editing", False)]

            # 2. 실행 확인
            # 돌아가기: is_editing만 바뀐다.
            # 실행하기: 스탯, 숙련도, 날짜가 바뀐다. (core/schedule_manager.rpy)
            #           결말 조건이 정해지면 이 값들이 영향을 줄 수 있다.
            elif is_full and not is_editing:
                vbox:
                    spacing 10
                    align (0.0, 0.5)

                    use schedule_wide_button("돌아가기", "돌아가시겠습니까?", SetLocalVariable("is_editing", True))
                    use schedule_wide_button("실행하기", "실행하시겠습니까?", [
                        SetVariable("selected_schedule_category", ""),
                        Function(run_schedules),
                        Hide("plain_screen"),
                        Return("run"),
                    ])

            # 3. 분류 선택: selected_schedule_category가 바뀐다. 결말에는 영향이 없다.
            else:
                vbox:
                    spacing 10
                    align (0.5, 0.5)

                    use schedule_wide_button("학습", "학습에 대한 설명...", SetVariable("selected_schedule_category", "study"))
                    use schedule_wide_button("휴식", "휴식에 대한 설명...", SetVariable("selected_schedule_category", "rest"))

                    # 무사수행 스케줄 데이터가 생기면 자동으로 켜진다.
                    if get_schedules("adventure"):
                        use schedule_wide_button("무사수행", "무사수행에 대한 설명...", SetVariable("selected_schedule_category", "adventure"))
                    else:
                        use schedule_wide_button("무사수행 (준비 중)", "아직 준비 중입니다.", NullAction())

# 오른쪽 영역에서 쓰는 가로로 긴 버튼
screen schedule_wide_button(title, description, click_action):
    button:
        xsize 500
        ysize 150
        background "#aaa9ca"
        tooltip description
        text title
        action click_action
