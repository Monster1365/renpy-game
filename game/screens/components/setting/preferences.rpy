# 설정 화면 오른쪽 위의 환경설정
# 값은 Ren'Py가 저장 파일과 별도로 보관하므로, 불러오기를 해도 바뀌지 않는다.

screen system_setting():
    frame:
        style "ui_panel"
        pos (974, 35)
        modal True
        xysize (863, 600)
        padding (35, 32)

        vbox:
            spacing 16

            hbox:
                spacing 16

                frame:
                    style "ui_inner"
                    xysize (388, 236)
                    vbox:
                        style_prefix "radio"
                        label _("화면 모드")
                        if renpy.variant("pc") or renpy.variant("web"):
                            textbutton _("창 화면") action Preference("display", "window")
                            textbutton _("전체 화면") action Preference("display", "fullscreen")

                frame:
                    style "ui_inner"
                    xysize (388, 236)
                    vbox:
                        style_prefix "check"
                        label _("넘기기")
                        textbutton _("읽지 않은 지문") action Preference("skip", "toggle")
                        textbutton _("선택지 이후") action Preference("after choices", "toggle")
                        textbutton _("화면 전환 효과") action InvertSelected(Preference("transitions", "toggle"))

            frame:
                style "ui_inner"
                xysize (792, 284)
                vbox:
                    spacing 2
                    use setting_slider(_("텍스트 속도"), Preference("text speed"))
                    use setting_slider(_("자동 진행 시간"), Preference("auto-forward time"))
                    if config.has_music:
                        use setting_slider(_("배경음 음량"), Preference("music volume"))
                    if config.has_sound:
                        use setting_slider(_("효과음 음량"), Preference("sound volume"))
                    if config.has_voice:
                        use setting_slider(_("음성 음량"), Preference("voice volume"))
                    if config.has_music or config.has_sound or config.has_voice:
                        textbutton _("모두 음소거"):
                            style "check_button"
                            action Preference("all mute", "toggle")

# 이름과 슬라이더 한 줄
screen setting_slider(title, setting):
    hbox:
        spacing 20
        text title size 26 min_width 200 yalign 0.5
        bar value setting style "slider_slider" yalign 0.5

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_slider is gui_slider

style pref_label:
    bottom_margin 3

style pref_label_text:
    size 28
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")
    size 26

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")
    size 26

style slider_slider:
    xsize 525
