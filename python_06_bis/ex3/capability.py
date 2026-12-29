from abc import ABC, abstractmethod
from ex3.creature import Creature


class TransformCapability(ABC):
    @abstractmethod
    def transform(self):
        pass

    @abstractmethod
    def revert(self):
        pass


class Shiftling(Creature, TransformCapability):
    def __init__(self):
        super().__init__(name="Shiftling", type="Normal")
        self.transformed = False

    def attack(self):
        if (self.transformed):
            print(f"{self.name} performs a boosted strike!")
        else:
            print(f"{self.name} atacks normally")

    def transform(self):
        print(f"{self.name} shifts into a sharper form!")
        self.transformed = True

    def revert(self):
        print(f"{self.name} returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self):
        super().__init__(name="Morphagon", type="Normal/Dragon")
        self.transformed = False

    def attack(self):
        if (self.transformed):
            print(f"{self.name} unleashes a devastating morph strike!")
        else:
            print(f"{self.name} attacks normally")

    def transform(self):
        print(f"{self.name} morphs into a dragonic battle form!")
        self.transformed = True

    def revert(self):
        print(f"{self.name} returns to normal.")
