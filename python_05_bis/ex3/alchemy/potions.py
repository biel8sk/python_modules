from ...ex2.alchemy import elements as el_f
from ...ex2 import elements as el_raw

def healing_potion():
    return f"Healing potion brewed with {el_f.create_earth()} " \
    f"and {el_f.create_air()}"


def strength_potion():
    return f"Strength potion brewed with {el_raw.create_fire()} " \
    f"and {el_raw.create_water()}"
