from  .dark_spellbook import dark_spell_allowed_ingredients as get_allowed


def validate_ingredients(ingredients: str):
    allowed = get_allowed()
    if any([ingredient.lower() in allowed for ingredient in ingredients]):
        return f'{ingredients} - VALID'
    return f'{ingredients} - INVALID'
