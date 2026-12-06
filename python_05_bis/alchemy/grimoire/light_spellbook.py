from alchemy.grimoire import light_validator as lv


def light_spell_allowed_ingredients():
    return ['earth', 'air', 'fire', 'water']


def light_spell_record(spell_name: str, ingredients: str):
    veredict = lv.validate_ingredients(ingredients) 
    if veredict.endswith('VALID'):
        return f'Spell recorded: {spell_name} ({veredict})'
    return f'Spell rejected: {spell_name} ({veredict})'
