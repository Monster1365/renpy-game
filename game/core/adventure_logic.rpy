## 무사수행 이동 로직
##
## 플레이어와 카메라 모두 맵 왼쪽 위를 (0, 0)으로 하는 "맵 좌표"를 쓴다.
## 화면에 그릴 때만 카메라 좌표를 빼서 화면 좌표로 바꾼다.
##   화면 좌표 = 맵 좌표 - 카메라 좌표
##
## 카메라는 플레이어를 화면 가운데에 두고 따라가다가 맵 끝에서 멈춘다.
## 그때부터는 플레이어만 화면 가장자리로 움직인다.

init python:

    def clamp(value, minimum, maximum):
        return max(minimum, min(value, maximum))

    def move_player():
        # 반대 방향을 함께 누르면 서로 상쇄된다. (True는 1, False는 0)
        dx = (pressed_keys["right"] - pressed_keys["left"]) * PLAYER_STEP
        dy = (pressed_keys["down"] - pressed_keys["up"]) * PLAYER_STEP
        player_position.x = clamp(player_position.x + dx, 0, MAP_WIDTH)
        player_position.y = clamp(player_position.y + dy, 0, MAP_HEIGHT)

    def move_camera():
        camera_position.x = clamp(player_position.x - X_FULL / 2, 0, MAP_WIDTH - X_FULL)
        camera_position.y = clamp(player_position.y - Y_FULL / 2, 0, MAP_HEIGHT - Y_FULL)

    def update_adventure():
        """무사수행 화면이 매 프레임 부르는 함수"""
        move_player()
        move_camera()
        # todo: 충돌 검사 (AABB)

    def release_all_keys():
        """키를 누른 채 화면을 나가도 다음에 저절로 움직이지 않게 한다."""
        for key in pressed_keys:
            pressed_keys[key] = False
