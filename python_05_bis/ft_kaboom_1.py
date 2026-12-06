from alchemy.grimoire.dark_spellbook import dark_spell_record as ds


def main():
    print('=== Kaboom 1 ===')
    print("Access to alchemy/grimoire/dark_spellbook.py directyl")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    ds('Raise', 'exception')


if __name__ == '__main__':
    main()
