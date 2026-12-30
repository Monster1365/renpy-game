# 스케줄 전후에 일어나는 이벤트를 담당할 파일
# TODO: 이벤트 조건과 실행. core/schedule_manager.rpy의 run()에서 부를 예정

init python:
    class EventManager():
        pass

    def check_event(): #스케줄 매니저 run()에서 호출, 조건 맞는 이벤트 확인하고 이벤트 큐에 넣은 후 이벤트 매니저 실행시킴
        pass

    def add_event(event):
        event_queue.append(event)

    def remove_last_event():
        if event_queue:
            event_queue.pop()
    
    def run_events():
        pass

    
