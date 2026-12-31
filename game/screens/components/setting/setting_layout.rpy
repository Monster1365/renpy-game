# 설정 화면. 왼쪽은 저장 칸, 오른쪽 위는 환경설정, 오른쪽 아래는 저장, 불러오기, 종료 등의 버튼
# 닫기: 배경을 누르거나 Esc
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

    # 배경을 누르면 설정을 닫는다. 두 패널은 modal이라 안쪽을 눌러도 닫히지 않는다.
    button:
        style "empty"
        xysize (X_FULL, Y_FULL)
        action Return()

    use file_slots(selected_slot)
    use system_setting

    # 왼쪽: 고른 칸에 저장하거나 불러오는 버튼. 칸을 고르기 전에는 나오지 않는다.
    if selected_slot:
        $ page, number = selected_slot

        # 저장: 고른 칸에 저장한다. 이미 있으면 덮어쓸지 묻는다.
        # 자동 저장 칸과 메인 메뉴에서는 저장할 수 없으므로 나오지 않는다.
        if page != "auto" and not main_menu:
            textbutton _("저장하기"):
                style "setting_button"
                pos (974, 785)
                action FileSave(number, page=page, newest=False)

        # 불러오기: 빈 칸이면 눌리지 않는다.
        textbutton _("불러오기"):
            style "setting_button"
            pos (974, 920)
            action FileLoad(number, page=page, newest=False)

    # 오른쪽: 게임을 나가는 버튼. 저장하지 않은 내용은 사라지므로, 먼저 확인을 받는다.
    if not main_menu:
        textbutton _("메인 화면으로"):
            style "setting_button"
            pos (1414, 785)
            action MainMenu()

    textbutton _("게임 종료"):
        style "setting_button"
        pos (1414, 920)
        action Quit(confirm=True)

style setting_button is ui_button:
    xysize (423, 115)

style setting_button_text is ui_button_text:
    size 38
