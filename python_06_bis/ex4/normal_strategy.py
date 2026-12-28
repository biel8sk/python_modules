from ex4.battle_strategy import BattleStrategy
from ex3.creature import Creature


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature):
        return isinstance(creature, Creature)

    def act(self, creature: Creature):
        if not self.is_valid(creature):
            raise Exception("Invalid creature for this strategy")
        creature.attack()
