#!/usr/bin/python3

import alchemy.transmutation.recipes as rec


def main():
    print("=== Trasnmutation 0 ===")
    print("Using file alchemy/transmutation/recipes.py directly")
    print(f"Testing lead to gold: { rec.lead_to_gold()}")


if __name__ == "__main__":
    main()
