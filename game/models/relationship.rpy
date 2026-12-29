## 주요 인물과의 관계 클래스 초안 (아직 사용하지 않음)

init python:

    # 인상도
    class Impression:
        def __init__(self, relation, affection):
            self.relation = relation
            self.affection = affection

        def add_relation(self, amount):
            self.relation += amount

        def add_affection(self, amount):
            self.affection = max(0, self.affection + amount)

    # 호감도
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
