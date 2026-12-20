from abc import ABC, abstractmethod
from ex3.creature import Creature

class TransformCapability(ABC):
    @abstractmethod
    def transform():
        pass

    @abstractmethod
    def revert():
        pass


class Shiftling(Creature, TransformCapability):
    def __init__(self):
        self.transformed = False
        self.name = "Shiftling"
        self.type = "Normal"

    def atack(self):
        if (self.transformed):
            print(f"{self.name} shifts into a sharper form!")
        else:
            print(f"{self.name} atacks normally")

    def transform(self):
        print(f"{self.name} shifts into a sharper form!")
        self.transformed = True

    def revert(self):
        print(f"{self.name} returns to normal.")

class Morphagon(Creature, TransformCapability):
    def __init__(self):
            self.transformed = False
            self.name = "Morphagon"
            self.type = "Normal/Dragon"

    def atack(self):
        if (self.transformed):
            print(f"{self.name} unleashes a devastating morph strike!")
        else:
            print(f"{self.name} atacks normally")

    def transform(self):
        print(f"{self.name} morphs into a dragonic battle form!")
        self.transformed = True

    def revert(self):
        print(f"{self.name} returns to normal.")
