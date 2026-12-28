from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str):
        self.name = name
        self.type = type
        super().__init__()

    def describe(self):
        print(f"{self.name} is {self.type} type Creature")

    @abstractmethod
    def attack(self):
        pass


class Flameling(Creature):
    def __init__(self):
        super().__init__(name="Flameling", type="Fire")

    def attack(self):
        print(f"{self.name} uses Ember")


class Pyrodon(Creature):
    def __init__(self):
        super().__init__(name="Pyrodon", type="Fire/Flying")

    def attack(self):
        print(f"{self.name} uses Flamethrower")
