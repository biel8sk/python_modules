from ex3.creature import Creature
from ex3.factories import CreatureFactory
from ex3.factories import FlameFactory, TransformCreatureFactory


def battle(creature1: Creature, creature2: Creature):
    print(creature1.describe())
    print(" vs.")
    print(creature2.describe())
    creature1.attack()
    creature2.attack()


def description(factory: CreatureFactory):
    print("Testing factory")
    creature_base = factory.create_base()
    creature_evolved = factory.create_evolved()
    print(creature_base.describe())
    creature_base.attack()
    print(creature_evolved.describe())
    creature_evolved.attack()
    print()
    return (creature_base, creature_evolved)


def main():
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()
    cr1, cr2 = description(flame_factory)
    cr3, cr4 = description(transform_factory)
    battle(cr1, cr3)


if __name__ == '__main__':
    main()
