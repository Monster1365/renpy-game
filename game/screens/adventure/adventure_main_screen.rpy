# 간단 정리
# 맵좌표계: 상대좌표, 플레이어 좌표, 카메라 좌표, 물체 좌표
# 카메라 좌표계: 절대좌표, 플레이어좌표(가로/2, 세로/2)
# 맵 좌표 스케일업 -> 맵 좌표계 좌표요소 모두 스케일업
# map_position만 카메라 좌표계 씀
# 나머지는 맵좌표계

# 좌표는 어떻게 관리?
# 포지션 객체 안에 플레이어, 카메라 모두 좌표 상태 관리
# 물체 좌표 -> 변화 x, 딕셔너리로 맵좌표계 좌표 저장, 이후 충돌함수에서 이용
# 플레이어 이동 함수 고려할거 -> 한걸음에 몇픽셀 움직일지(스텝), 이동키 꾹 누르는거(키다운,, 키업으로 처리), 키 두개 동시에 누르는거
# 충돌함수 구현: AABB기법

default keys = {
    "up": False,
    "down": False,
    "left": False,
    "right": False,
}


init python:

    def go_step():
        # 플레이어가 가운데에 있을때만 전체 좌표 변환
        if player_position.isPositionY(center_position.y):
            if keys["up"]:
                map_position.addPositionY(STEP)
                camera_position.addPositionY(-STEP)
                center_position.addPositionY(-STEP)
                player_position.addPositionY(-STEP)
            if keys["down"]:
                map_position.addPositionY(-STEP)
                camera_position.addPositionY(STEP)
                center_position.addPositionY(STEP)
                player_position.addPositionY(STEP)
        if player_position.isPositionX(center_position.x):
            if keys["left"]:
                map_position.addPositionX(STEP)
                camera_position.addPositionX(-STEP)
                center_position.addPositionX(-STEP)
                player_position.addPositionX(-STEP)
            if keys["right"]:
                map_position.addPositionX(-STEP)
                camera_position.addPositionX(STEP)
                center_position.addPositionX(STEP)
                player_position.addPositionX(STEP)
    
    def check_out_bound():
        # 맵탈출 막는 용도
        if camera_position.x < 0:
            camera_position.setPositionX(0)
        if camera_position.y < 0:
            camera_position.setPositionY(0)
        if center_position.x < CAMERA_WIDTH/2:
            center_position.setPositionX(CAMERA_WIDTH/2)
        if center_position.y < CAMERA_HEIGHT/2:
            center_position.setPositionY(CAMERA_HEIGHT/2)
        if player_position.x < 0:
            player_position.setPositionX(0)
        if player_position.y < 0:
            player_position.setPositionY(0)
        if map_position.x > 0:
            map_position.setPositionX(0)
        if map_position.y > 0:
            map_position.setPositionY(0)
    
    def player_move():
        if (player_position.x - CAMERA_WIDTH/2) < 1 and camera_position.x == 0:
            if keys["left"]:
                player_position.addPositionX(-STEP)
            if keys["right"]:
                player_position.addPositionX(STEP) 
        elif player_position.x < center_position.x:
            player_position.setPositionX(center_position.x)

        if (player_position.y - CAMERA_HEIGHT/2) < 1 and camera_position.y == 0:
            if keys["up"]:
                player_position.addPositionY(-STEP)
            if keys["down"]:
                player_position.addPositionY(STEP)
        elif player_position.y < center_position.y:
            player_position.setPositionY(center_position.y)
    
    # 키보드 이동, 맵 경계, 충돌 감지 등 모든 핵심 로직 포함한 함수
    def game_loop():
        go_step()
        player_move()
        check_out_bound()
        renpy.restart_interaction()

transform map_zoom:
    zoom SCALE

transform player_zoom:
    zoom 0.25

screen adventure_main_screen:
    zorder 5
    button:
        action [Show("main_screen"), Return()]

        add "assets/images/washington.jpg":
            at map_zoom
            xpos map_position.x
            ypos map_position.y
        
        key "K_UP" action SetDict(keys, "up", True)
        key "keyup_K_UP" action SetDict(keys, "up", False)

        key "K_DOWN" action SetDict(keys, "down", True)
        key "keyup_K_DOWN" action SetDict(keys, "down", False)

        key "K_LEFT" action SetDict(keys, "left", True)
        key "keyup_K_LEFT" action SetDict(keys, "left", False)

        key "K_RIGHT" action SetDict(keys, "right", True)
        key "keyup_K_RIGHT" action SetDict(keys, "right", False)

        add "assets/images/test.webp":
            at player_zoom
            anchor (0.5, 0.5)
            pos (int(player_position.x - camera_position.x), int(player_position.y - camera_position.y))
        
        frame:
            vbox:
                text "p_x: [player_position.x]"
                text "p_y: [player_position.y]"
                text "c_x: [camera_position.x]"
                text "c_y: [camera_position.y]"
                text "center_x: [center_position.x]"
                text "center_y: [center_position.y]"
        
        timer 0.016 repeat True action Function(game_loop)
