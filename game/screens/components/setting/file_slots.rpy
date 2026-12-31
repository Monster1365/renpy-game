# 설정 화면 왼쪽의 저장 칸 목록
# 맨 위는 자동 저장 한 칸, 그 아래는 수동 저장이다. 페이지를 넘기면 수동 저장 칸만 바뀐다.

# 칸을 누르면 고르기만 한다. 저장과 불러오기는 setting_layout.rpy의 버튼이 한다.
# selected : 고른 칸 (페이지 이름, 번호) 또는 None. setting_layout.rpy의 변수 selected_slot
screen file_slots(selected):
    frame:
        style "ui_panel"
        pos (36, 35)
        modal True
        xysize (842, 1000)

        vbox:
            align (0.5, 0.5)
            spacing 20

            use file_slot("auto", 1, _("자동 저장"), selected)

            for number in range(1, MANUAL_SLOTS + 1):
                use file_slot(FileCurrentPage(), number, _("저장 [number]"), selected)

            # 페이지 이동. 다른 페이지로 가면 고른 칸을 취소한다.
            hbox:
                xalign 0.5
                spacing 60

                textbutton "<":
                    style "page_arrow"
                    action [FilePagePrevious(auto=False, quick=False), SetScreenVariable("selected_slot", None)]
                    sensitive FileCurrentPage() != "1"

                text FileCurrentPage() size 40 yalign 0.5

                textbutton ">":
                    style "page_arrow"
                    action [FilePageNext(), SetScreenVariable("selected_slot", None)]

# 저장 칸 하나. 위에는 미리보기, 아래 띠에는 저장한 날짜와 플레이어 이름이 나온다.
screen file_slot(page, number, title, selected):
    $ slot_date = FileTime(number, page=page, format=_("{#file_time}%Y/%m/%d"), empty="")

    button:
        style "file_slot"
        selected selected == (page, number)
        action SetScreenVariable("selected_slot", (page, number))

        add FileScreenshot(number, page=page):
            pos (8, 8)
            xysize (240, 135)
            fit "contain"

        vbox:
            pos (275, 25)
            spacing 8
            text title color gui.accent_color
            if slot_date:
                text _("게임 날짜 ") + FileJson(number, "game_date", missing="", page=page) size 26
            else:
                text _("빈 슬롯") size 26 color gui.insensitive_color

        frame:
            style "file_slot_caption"
            if slot_date:
                text slot_date + ". " + FileJson(number, "player_name", missing="", page=page) size 22 yalign 0.5

style file_slot is default:
    xysize (760, 195)
    padding (6, 6)
    background Frame("gui/button/slot_idle_background.png", 15, 15)
    hover_background Frame("gui/button/slot_hover_background.png", 15, 15)
    selected_background Frame("gui/button/slot_hover_background.png", 15, 15)

style file_slot_caption is default:
    align (0.5, 1.0)
    xfill True
    ysize 36
    xpadding 16
    background "#4a3c2a"

style page_arrow is default

style page_arrow_text is default:
    size 48
    color gui.accent_color
    hover_color gui.hover_color
    insensitive_color gui.insensitive_color
