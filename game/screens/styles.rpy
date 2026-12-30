# 여러 화면에서 함께 쓰는 스타일
# 검정 바탕에 금색 테두리. 이미지는 gui/ui/에 있고, 글자 기본색과 Ren'Py 기본 화면의 색은 gui.rpy에 있다.

# 이미지 ######################################################################

# 숫자는 늘어나지 않는 모서리의 크기(픽셀)라서, 상자 크기가 달라도 장식이 찌그러지지 않는다.
define UI_PANEL = Frame("gui/ui/panel.png", 60, 60)          # 팝업의 큰 창
define UI_INNER = Frame("gui/ui/inner.png", 30, 30)          # 창 안의 어두운 칸
define UI_BACKGROUND = "#1b1a1f"                             # 메인 화면과 이벤트 화면의 바탕

# 위치 ########################################################################

style center:
    align(0.5, 0.5)

# 창 ##########################################################################

style ui_panel is default:
    background UI_PANEL
    padding (25, 25)

style ui_inner is default:
    background UI_INNER
    padding (25, 20)

style ui_title is default:
    color gui.accent_color
    size 38
    xalign 0.5

# 버튼 ########################################################################

# 평소에는 검정, 마우스를 올리면 금색, 누를 수 없으면 흐리게 보인다.
style ui_button is default:
    background Frame("gui/ui/button_idle.png", 28, 28)
    hover_background Frame("gui/ui/button_hover.png", 28, 28)
    selected_background Frame("gui/ui/button_hover.png", 28, 28)
    insensitive_background Frame("gui/ui/button_insensitive.png", 28, 28)
    padding (24, 16)

style ui_button_text is default:
    align (0.5, 0.5)
    textalign 0.5
    color gui.text_color
    hover_color gui.dark_text_color
    selected_color gui.dark_text_color
    insensitive_color gui.insensitive_color

# 선택지처럼 세로로 쌓는 버튼. 왼쪽에 마름모가 붙는다.
style ui_row_button is default:
    background Frame("gui/ui/choice_idle.png", 20, 20)
    hover_background Frame("gui/ui/choice_hover.png", 20, 20)
    foreground Image("gui/ui/diamond_idle.png", xpos=22, yalign=0.5)
    hover_foreground Image("gui/ui/diamond_hover.png", xpos=22, yalign=0.5)
    padding (64, 18, 20, 18)
    xfill True

style ui_row_button_text is ui_button_text:
    align (0.0, 0.5)
    textalign 0.0

# 화면별 크기 #################################################################

style itembox is ui_button:
    xysize (100, 100)
    align (0.5, 0.5)
    padding (10, 10)

style itembox_text is ui_button_text:
    size 22

style schedule_cmp_button is ui_button:
    xysize (235, 100)

style outing_cmp_button is ui_button:
    xysize (240, 120)

style outing_choice_cmp_frame is ui_panel:
    xysize (740, 330)

style outing_choice_cmp_button is ui_button:
    xysize (220, 90)
    padding (12, 10)

style outing_buy_frame is ui_panel:
    xysize (460, 250)

style outing_buy_result_frame is ui_panel:
    xysize (700, 260)
    align (0.5, 0.5)
