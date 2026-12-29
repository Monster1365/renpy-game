# 무사수행 화면
# 좌표 계산은 core/adventure_logic.rpy에 있고, 여기서는 키 입력과 그리기만 한다.

transform map_zoom:
    zoom MAP_SCALE

transform player_zoom:
    zoom 0.25

screen adventure_main_screen():
    zorder 5

    # 화면을 클릭하면 나간다.
    button:
        action [Function(release_all_keys), Show("main_screen"), Return()]

        # TODO: 맵과 플레이어는 임시 이미지다. 필요한 에셋: 무사수행 맵, 플레이어 캐릭터
        add "assets/images/washington.jpg":
            at map_zoom
            xpos int(-camera_position.x)
            ypos int(-camera_position.y)

        add "assets/images/test.webp":
            at player_zoom
            anchor (0.5, 0.5)
            pos (int(player_position.x - camera_position.x), int(player_position.y - camera_position.y))

        # 방향키를 누르고 있는 동안 True가 된다.
        for direction in ["up", "down", "left", "right"]:
            key "K_" + direction.upper() action SetDict(pressed_keys, direction, True)
            key "keyup_K_" + direction.upper() action SetDict(pressed_keys, direction, False)

        # TODO: 개발용 좌표 표시. 출시 전에 지운다.
        frame:
            vbox:
                text "player: [player_position.x], [player_position.y]"
                text "camera: [camera_position.x], [camera_position.y]"

        # 약 60fps
        timer 0.016 repeat True action Function(update_adventure)
