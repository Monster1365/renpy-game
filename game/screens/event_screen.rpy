# 이벤트가 재생되는 동안 보여줄 화면. 상단(날짜, 돈, 이름)은 메인 화면의 것이 그대로 보인다.
# 대화창은 script_bar.rpy, 캐릭터는 character_image_card.rpy가 이 위에 그린다.

# label play_schedule이 이벤트 앞뒤로 켜고 끈다.
# picture: 이벤트 그림. 이벤트 label 안에서 아래처럼 다시 부르면 그림이 바뀐다.
#   show screen event_screen("assets/images/그림.png")
# TODO: 필요한 에셋: 이벤트 그림 (1496 x 592). 없으면 어두운 칸만 보인다.
screen event_screen(picture=None):
    # 메인 화면의 중단과 하단을 가린다.
    add Solid(UI_BACKGROUND) ypos TOP_LAYOUT_HEIGHT

    frame:
        pos (CONTENT_X, 166)
        xysize (CONTENT_WIDTH, 612)
        padding (10, 10)
        background "#141317"
        foreground Frame("gui/ui/picture_border.png", 60, 60)

        if picture:
            add picture:
                xysize (CONTENT_WIDTH - 20, 592)
                fit "contain"
                align (0.5, 0.5)

# 이벤트 중의 선택지. choice 화면(screens/main/screens.rpy)이 event_screen이 켜져 있을 때 부른다.
# 선택지마다 테두리가 하나씩 있다.
screen event_choice(items):
    vbox:
        pos (1650, 472)
        anchor (1.0, 0.5)
        spacing 20

        for item in items:
            textbutton item.caption:
                style "event_choice_button"
                action item.action

style event_choice_button is ui_button:
    xsize 486
    yminimum 100

style event_choice_button_text is ui_button_text
