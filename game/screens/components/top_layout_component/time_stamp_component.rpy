# 상단의 현재 날짜 (년 / 월 / 일)

screen time_stamp_component():
    # 스케줄 재생 중에는 player.date가 이미 다음 달이므로, 보고 있는 장면의 날짜를 쓴다.
    $ date_text = current_playback["date"] if current_playback else player.date.to_text()
    $ year, month, day = date_text.split(".")

    frame:
        hbox:
            text "[year] /" style "date_year_text"
            text "[month]  /"
            text "[day]  /"

style date_year_text:
    color "#d87f7f"
    size 30
