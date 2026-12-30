# 설정 화면. 왼쪽은 저장 칸, 오른쪽 위는 환경설정, 오른쪽 아래는 저장 / 불러오기 / 돌아가기 버튼
# 하단의 설정 버튼, Esc, 메인 메뉴 중 어디서 열어도 같은 화면이 나온다.

# save, load, preferences는 Ren'Py의 메뉴가 찾는 이름이라 바꾸면 안 된다.
# selected_slot : 고른 저장 칸. None (고르지 않음) 또는 (페이지 이름, 번호). 자동 저장은 ("auto", 1)
#                 저장 칸 버튼의 SetScreenVariable은 가장 바깥 화면의 변수를 바꾸므로 여기에 둔다.
screen save():
    tag menu
    default selected_slot = None
    use setting_layout(selected_slot)

screen load():
    tag menu
    default selected_slot = None
    use setting_layout(selected_slot)

screen preferences():
    tag menu
    default selected_slot = None
    use setting_layout(selected_slot)

screen setting_layout(selected_slot):
    # 배경: 열기 직전의 게임 화면을 흐리게 보여준다. 메인 메뉴에서는 메뉴 배경을 쓴다.
    if main_menu:
        add gui.game_menu_background
    else:
        add FileCurrentScreenshot():
            xysize (X_FULL, Y_FULL)
            fit "fill"
            blur 12
        add Solid("#0b0a0db0")

    use file_slots(selected_slot)
    use system_setting

    if selected_slot:
        $ page, number = selected_slot

        # 저장: 고른 칸에 저장한다. 이미 있으면 덮어쓸지 묻는다.
        # 자동 저장 칸과 메인 메뉴에서는 저장할 수 없으므로 나오지 않는다.
        if page != "auto" and not main_menu:
            textbutton _("저장하기"):
                style "setting_button"
                ypos 650
                action FileSave(number, page=page, newest=False)

        # 불러오기: 빈 칸이면 눌리지 않는다.
        textbutton _("불러오기"):
            style "setting_button"
            ypos 785
            action FileLoad(number, page=page, newest=False)

    textbutton _("돌아가기"):
        style "setting_button"
        ypos 920
        action Return()

style setting_button is ui_button:
    xpos 1401
    xysize (436, 115)

style setting_button_text is ui_button_text:
    size 38
