# 저장 로직: 한 달에 한 번 하는 자동 저장과, 저장 칸에 보여줄 정보
# 저장 칸 화면은 screens/components/setting/file_slots.rpy에 있다.

# Ren'Py의 기본 자동 저장(선택지, 종료 등)을 끈다. 켜 두면 달마다 저장한 칸을 덮어쓴다.
define config.has_autosave = False

init python:

    # 자동 저장 칸의 이름. 화면에서는 page="auto", name=1로 찾는다.
    AUTOSAVE_SLOT = "auto-1"

    # 자동 저장과 퀵세이브 페이지는 목록에 없으므로, 예전에 열어 두었다면 1페이지로 돌린다.
    if persistent._file_page in ("auto", "quick"):
        persistent._file_page = "1"

    def autosave_month():
        """
        지금 상태를 자동 저장한다. 칸이 하나라서 이전 자동 저장은 사라진다.
        한 달 재생이 끝난 뒤 label play_schedule이 부른다.
        """
        # 자동 저장을 불러오면 저장하던 이 줄부터 다시 실행된다. 그때는 또 저장하지 않는다.
        if renpy.game.after_rollback:
            return

        renpy.take_screenshot()
        renpy.save(AUTOSAVE_SLOT)

    def add_save_info(info):
        """저장할 때마다 Ren'Py가 부른다. 저장 칸에 보여줄 정보를 저장 파일에 함께 넣는다."""
        info["player_name"] = player.profile.name
        info["game_date"] = player.date.to_text()

    config.save_json_callbacks.append(add_save_info)
