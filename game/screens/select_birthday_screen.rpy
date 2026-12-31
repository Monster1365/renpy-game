# 생일을 정하는 1년치 달력. init_setting_label에서 부른다.
# 게임 속 한 달이 MAX_DAY일이므로 그 날짜까지만 보여준다.
# 날짜를 누르면 바로 정해지고 (월, 일)을 돌려준다. 예: (5, 3)

init python:
    import calendar

    def get_birth_year():
        """태어난 해. 올해 안에 한 살을 더 먹는 것으로 계산한다. 예: 2026년에 12살이면 2013년"""
        return player.date.year - player.profile.age - 1

    def get_month_weeks(year, month):
        """그 달의 1일 ~ MAX_DAY일을 일요일부터 한 주씩 나눈 목록. 빈자리는 0이다."""
        weeks = calendar.Calendar(firstweekday=6).monthdayscalendar(year, month)
        weeks = [[day if day <= MAX_DAY else 0 for day in week] for week in weeks]
        return [week for week in weeks if any(week)]

screen select_birthday_screen():
    $ year = get_birth_year()
    $ hovered_date = GetTooltip()

    add Solid(UI_BACKGROUND)

    frame:
        style "ui_panel"
        align (0.5, 0.5)
        xysize (1860, 1050)

        vbox:
            xfill True
            spacing 14

            text "[player.profile.name]의 생일은 언제인가요?" style "ui_title"

            # 마우스를 올린 날짜
            text (hovered_date or "[year]년") size 28 xalign 0.5

            grid 4 3:
                xalign 0.5
                spacing 10

                for month in range(1, 13):
                    use calendar_month(year, month)

# 한 달. 줄마다 일요일부터 토요일까지 7칸이다.
screen calendar_month(year, month):
    frame:
        style "ui_inner"
        xysize (440, 290)
        padding (20, 12)

        vbox:
            xalign 0.5
            spacing 4

            text "[month]월" size 26 color gui.accent_color xalign 0.5

            hbox:
                for name in "일월화수목금토":
                    text name style "calendar_weekday"

            for week in get_month_weeks(year, month):
                hbox:
                    for day in week:
                        if day:
                            # 생일 선택: player.profile.birthday가 정해진다. 결말에는 영향이 없다.
                            textbutton "[day]":
                                style "calendar_day"
                                tooltip "{}년 {}월 {}일".format(year, month, day)
                                action Return((month, day))
                        else:
                            null width 56

style calendar_weekday is default:
    min_width 56
    size 20
    textalign 0.5
    color gui.idle_small_color

style calendar_day is default:
    xysize (56, 42)

style calendar_day_text is default:
    align (0.5, 0.5)
    size 24
    color gui.text_color
    hover_color "#d98873"
