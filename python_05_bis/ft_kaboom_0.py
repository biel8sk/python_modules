from alchemy.grimoire.light_spellbook import light_spell_record as ls


def main():
    print('=== Kaboom 0 ===')
    print('Using grimoire module directly')
    result = ls('Fantasy', 'tree, earth')
    print(f'Testing record light spell: {result}')


if __name__ == '__main__':
    main()
