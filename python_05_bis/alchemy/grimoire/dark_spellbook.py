from  .dark_validator import validate_ingredients as vi


def dark_spell_allowed_ingredients():
    return ['bats', 'frogs', 'arsenic', 'eyeball']


def dark_spell_record(spell_name: str, ingredients: str):
    veredict = vi(ingredients) 
    if veredict.endswith('VALID'):
        return f'Spell recorded: {spell_name} ({veredict})'
    return f'Spell rejected: {spell_name} ({veredict})'
