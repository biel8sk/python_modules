from ex2.elements import (
    create_fire,
    create_water,
    create_earth,
    create_air,
)

def healing_potion():
    return f"Healing potion brewed with {el_f.create_earth()} " \
    f"and {el_f.create_air()}"


def strength_potion():
    return f"Strength potion brewed with {el_raw.create_fire()} " \
    f"and {el_raw.create_water()}"
