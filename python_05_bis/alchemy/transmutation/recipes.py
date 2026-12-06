from alchemy import potions as p
import elements as el_raw
from .. import elements as el


def lead_to_gold():
    return f"Recipe transmuting Lead to Gold: brew {el.create_air()} " \
        f"and {p.strength_potion()} mixed with {el_raw.create_fire()}"
