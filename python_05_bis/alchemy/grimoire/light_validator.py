from alchemy.grimoire import light_spellbook as ls


def validate_ingredients(ingredients: str):
    allowed = ls.light_spell_allowed_ingredients()
    if any([ingredient.lower() in allowed for ingredient in ingredients]):
        return f'{ingredients} - VALID'
    return f'{ingredients} - INVALID'
