from . import elements as el_from_alchemy
import elements as el_raw


def healing_potion():
    return f"Healing potion brewed with {el_from_alchemy.create_earth()} " \
        f"and {el_from_alchemy.create_air()}"


def strength_potion():
    return f"Strength potion brewed with {el_raw.create_fire()} " \
        f"and {el_raw.create_water()}"
