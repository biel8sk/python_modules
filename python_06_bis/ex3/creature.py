import typing
from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str):
        self.name = name
        self.type = type


    def describe(self):
        print(f"{self.name} is {self.type} type Creature")


    @abstractmethod
    def atack(self):
        pass


class Flameling(Creature):
    def __init__(self):
            self.name = "Flameling"
            self.type = "Fire"

    def atack(self):
        print(f"{self.name} uses Ember")


class Pyrodon(Creature):
    def __init__(self):
        self.name = "Pyrodon"
        self.type = "Fire/Flying"

    def atack(self):
        print(f"{self.name} uses Flamethrower")


