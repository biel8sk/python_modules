#!/user/bin/python3

def main():
    print('=== Alembic 1 ===')
    print("Accessing the alchemy module using import alchemy")
    import alchemy
    print(f'Testing create_air: {alchemy.create_air()}')
    print('Now show that not all functions can be reached')
    print('This will raise an exception')
    alchemy.create_earth()


if __name__ == '__main__':
    main()
