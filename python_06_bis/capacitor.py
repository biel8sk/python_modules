from ex3.factories import TransformCreatureFactory


def main():
    print("Testing Creature with transform capability")
    transform_factory = TransformCreatureFactory()
    cr_base = transform_factory.create_base()
    cr_evolved = transform_factory.create_evolved()
    print(" base:")
    print(cr_base.describe())
    cr_base.attack()
    cr_base.transform()
    cr_base.attack()
    cr_base.revert()
    print(" evolved:")
    print(cr_evolved.describe())
    cr_evolved.attack()
    cr_evolved.transform()
    cr_evolved.attack()
    cr_evolved.revert()


if __name__ == '__main__':
    main()
