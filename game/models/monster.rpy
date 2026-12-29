# 몬스터 클래스 초안 (아직 사용하지 않음)
# 데이터는 data/monster_data.rpy에 있다.

init python:

    class Monster:
        def __init__(self, name, hp, attack, defense, money, drop, rate):
            self.name = name
            self.hp = hp
            # 아래의 attack() 메서드와 이름이 겹치지 않게 attack_power로 저장한다.
            self.attack_power = attack
            self.defense = defense
            self.money = money
            self.drop = drop
            self.rate = rate

        def take_damage(self, damage):
            """방어력을 뺀 만큼 체력이 깎인다."""
            self.hp = max(0, self.hp - max(0, damage - self.defense))

        # TODO: 전투를 만들 때 구현. 필요한 에셋: 몬스터 이미지, 전투 효과음
        def attack(self):
            pass

        def drop_money(self):
            pass # TODO: money 범위에서 랜덤

        def drop_item(self):
            pass # TODO: drop 목록에서 랜덤
