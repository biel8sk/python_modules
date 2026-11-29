from importlib.metadata import version, PackageNotFoundError


def check_installed(lib_name: str):
    try:
        lib_version = version(lib_name)
        print(f"[OK] {lib_name} ({lib_version}) - installed and available")
    except PackageNotFoundError as ex:
        print(f"[Error] {lib_name} missing: {ex}")
        return False
    

def main():
    print('\nREAGENT STATUS: Loading reagents...\n')
    print('Checking dependencies:\n')
    check1 = check_installed('pandas')
    check2 = check_installed('numpy')
    print()
    print("pip vs Poetry:")
    print('''
    requirements.txt declares what to install; pip resolves it at install time.
    pyproject.toml declares the same constraints, and Poetry pins the resolved
    versions in poetry.lock so every install is identical.''')
    if check1 and check2:
        print("All reagents present and accounted for.")
    

if __name__ == '__main__':
    main()
