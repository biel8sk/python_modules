from ex4.battle_strategy import BattleStrategy
from ex3.capability import TransformCapability
from ex3.creature import Creature


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature):
        return (isinstance(creature, Creature)
                and isinstance(creature, TransformCapability))

    def act(self, creature):
        if not self.is_valid(creature):
            raise Exception(f"Invalid Creature '{creature.name}'"
                            "for this aggressive strategy")
        creature.transform()
        creature.attack()
        creature.revert()
