from abc import ABC, abstractmethod
from typing import NoReturn

from ex3.creature import Creature, TransformCapability


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):
    name: str

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...

    @abstractmethod
    def act(self, creature: Creature) -> None:
        ...

    def _raise_error(self, creature: Creature) -> NoReturn:
        raise InvalidStrategyError(
            f"Invalid Creature '{creature.name}' "
            f"for this {self.name} strategy"
        )


class NormalStrategy(BattleStrategy):
    name = "normal"

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            self._raise_error(creature)
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    name = "aggressive"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            self._raise_error(creature)
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())