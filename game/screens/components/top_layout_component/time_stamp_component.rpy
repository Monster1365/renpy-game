## 상단의 현재 날짜 (년 / 월 / 일)

screen time_stamp_component():
    frame:
        hbox:
            text "[player.date.year] /" style "date_year_text"
            text "[player.date.month]  /"
            text "[player.date.day]  /"

style date_year_text:
    color "#d87f7f"
    size 30
