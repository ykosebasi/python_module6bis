from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (AggressiveStrategy, BattleStrategy, InvalidStrategyError,
                 NormalStrategy)

Opponent = tuple[CreatureFactory, BattleStrategy]


def label(opponents: list[Opponent]) -> str:
    items = [f"({f.create_base().name}+{s.name.capitalize()})"
             for f, s in opponents]
    return "[ " + ", ".join(items) + " ]"


def battle(opponents: list[Opponent]) -> None:
    print(label(opponents))
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for i, (fa, sa) in enumerate(opponents):
            for fb, sb in opponents[i + 1:]:
                a, b = fa.create_base(), fb.create_base()
                print("\n* Battle *")
                print(a.describe())
                print(" vs.")
                print(b.describe())
                print(" now fight!")
                sa.act(a)
                sb.act(b)
    except InvalidStrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    flame, shift = FlameFactory(), TransformCreatureFactory()
    normal, aggressive = NormalStrategy(), AggressiveStrategy()
    print("Tournament 0 (basic)")
    battle([(flame, normal), (shift, aggressive)])
    print("\nTournament 1 (error)")
    battle([(shift, aggressive), (flame, aggressive)])