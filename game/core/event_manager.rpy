# 이벤트 로직: 조건에 맞는 이벤트를 하나 골라 재생 큐에 넣고, 플레이어의 선택을 기록한다.
# 보여주는 것은 labels/play_schedule_label.rpy, 이벤트 목록은 data/event_data.rpy가 한다.

init python:

# 재생 큐 #####################################################################

    def add_playback(kind, content):
        """
        플레이어에게 보여줄 장면 하나를 재생 큐의 맨 뒤에 넣는다.
        kind가 "event"면 content는 이벤트 이름, "result"면 스케줄 결과다.
        """
        playback_queue.append({
            "kind": kind,
            "content": content,
            "date": player.date.to_text(), # 재생할 때 상단에 보여줄 날짜
        })

# 이벤트 고르기 ###############################################################

    # 조건 이름 -> 검사 함수. 조건의 뜻은 data/event_data.rpy에 적혀 있다.
    # need는 이벤트에 적힌 값, finished와 upcoming은 방금 끝난 스케줄과 다음 스케줄이다.
    condition_checks = {
        "finished": lambda need, finished, upcoming: finished in need,
        "upcoming": lambda need, finished, upcoming: upcoming in need,
        "years": lambda need, finished, upcoming: player.date.year in need,
        "months": lambda need, finished, upcoming: player.date.month in need,
        "status": lambda need, finished, upcoming: all(
            player.status.get(name) >= value for name, value in need.items()),
        "affection": lambda need, finished, upcoming: all(
            main_characters[name].relationship.affection >= value for name, value in need.items()),
        "seen": lambda need, finished, upcoming: all(name in seen_events for name in need),
        "choices": lambda need, finished, upcoming: all(
            event_choices.get(name) == choice for name, choice in need.items()),
        "custom": lambda need, finished, upcoming: need(),
    }

    def can_happen(name, finished, upcoming):
        """이벤트에 적힌 조건을 모두 만족하면 True. 적지 않은 조건은 검사하지 않는다."""
        option = event_options[name]
        if option["once"] and name in seen_events:
            return False
        # 이번 달 큐에 이미 들어간 이벤트는 다시 넣지 않는다.
        if any(playback["content"] == name for playback in playback_queue):
            return False
        return all(
            condition_checks[key](need, finished, upcoming)
            for key, need in option["when"].items()
        )

    def add_random_event(finished, upcoming):
        """
        지금 일어날 수 있는 이벤트 중 하나를 랜덤으로 골라 재생 큐에 넣는다. 없으면 넘어간다.
        finished나 upcoming이 없는 한 달의 처음과 끝에는 None을 받는다.
        """
        candidates = [name for name in event_options if can_happen(name, finished, upcoming)]
        if candidates:
            add_playback("event", renpy.random.choice(candidates))

# 이벤트 기록 (재생할 때 부른다) ##############################################

    def mark_event_seen(name):
        if name not in seen_events:
            seen_events.append(name)

    def record_choice(choice):
        """지금 재생 중인 이벤트에서 고른 선택지를 기록한다. 이벤트 label의 menu에서 부른다."""
        event_choices[current_playback["content"]] = choice

    def apply_impression(character, relation_change, affection_change):
        """인상도 조정창(screens/impression_screen.rpy)에서 확정한 변화량을 적용한다."""
        impression = main_characters[character].impression
        impression.add_relation(relation_change)
        impression.add_affection(affection_change)

# 이벤트 데이터 검사 ##########################################################

# 이벤트가 모두 등록된 뒤 게임을 켤 때 실행된다. 잘못된 이름이 있으면 바로 오류를 낸다.
init 2 python:

    def validate_events():
        known_names = {
            "finished": schedule_options,
            "upcoming": schedule_options,
            "status": [name for label, name in STATUS_LABELS],
            "affection": main_character_data,
            "seen": event_options,
            "choices": event_options,
        }
        for event, option in event_options.items():
            if not renpy.has_label(event):
                raise Exception("이벤트 {}: 같은 이름의 label이 없습니다.".format(event))
            if "character" in option and option["character"] not in main_character_data:
                raise Exception("이벤트 {}: 없는 주요 인물입니다: {}".format(event, option["character"]))
            for key, need in option["when"].items():
                if key not in condition_checks:
                    raise Exception("이벤트 {}: 없는 조건입니다: {}".format(event, key))
                for name in need if key in known_names else []:
                    if name not in known_names[key]:
                        raise Exception("이벤트 {}: {} 조건에 없는 이름이 있습니다: {}".format(event, key, name))

    validate_events()
