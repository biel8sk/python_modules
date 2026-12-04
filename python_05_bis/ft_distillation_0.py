#!/usr/bin/python3

from alchemy import potions as p


def main():
    print("=== Distillation 0 ===")
    print("Directet access to alchemy/potions.py")
    print(f"Testing strength_potion: {p.strength_potion()}")
    print(f"Testing healing_potion: {p.healing_potion()}")


if __name__ == "__main__":
    main()
