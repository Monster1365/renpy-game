# 주요 인물과의 관계 클래스
# relation은 양수일땐 애정, 음수일땐 증오이다.
init python:

    # 인상도: 플레이어가 상대 캐릭터에게 가지는 감정
    class Impression:
        def __init__(self, relation, affection):
            self.relation = relation   # 관계. 음수도 된다.
            self.affection = affection # 호감. 0 이상

        def add_relation(self, amount):
            self.relation += amount

        def add_affection(self, amount):
            self.affection = max(0, self.affection + amount)

    # 호감도: 상대 캐릭터가 플레이어에게 가지는 감정
    class Relationship:
        def __init__(self, relation, affection):
            self.relation = relation
            self.affection = affection

        def add_relation(self, amount):
            self.relation += amount

        def add_affection(self, amount):
            self.affection = max(0, self.affection + amount)

    class MainCharacter:
        def __init__(self, name, relation=0, affection=0):
            self.name = name
            self.relationship = Relationship(relation, affection)
            self.impression = Impression(relation, affection)
