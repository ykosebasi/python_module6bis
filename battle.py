from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())
    print()


def test_battle(f1: CreatureFactory, f2: CreatureFactory) -> None:
    a, b = f1.create_base(), f2.create_base()
    print("Testing battle")
    print(a.describe())
    print(" vs.")
    print(b.describe())
    print(" fight!")
    print(a.attack())
    print(b.attack())


if __name__ == "__main__":
    flame, transform = FlameFactory(), TransformCreatureFactory()
    test_factory(flame)
    test_factory(transform)
    test_battle(flame, transform)