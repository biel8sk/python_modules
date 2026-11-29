import potions as p
from ex2.elements import create_fire
from ex2.alchemy import elements as el

def lead_to_gold():
    return f"Recipe transmuting Lead to Gold: brew {el.create_air()} " \
    f"and {p.strength_potion()} mixed with {create_fire()}"