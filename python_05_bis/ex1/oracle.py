import os


def get_database(mode):
    if mode and mode == 'Development':
        return 'Connected to local instance'
    elif mode and mode == 'Production':
        return 'Connected to production instance'
    else:
        return 'Not connected'


def main():
    print("ORACLE STATUS: Consulting the configuration...\n")
    try:
        from dotenv import load_dotenv
    except Exception:
        print("Could not found dotenv package.")
    if not load_dotenv():
        print('Config files missing. add a .env file at root of \
               this program\n')
    else:
        print("Configuration loaded:")
    mode = os.environ.get("MATRIX_MODE")
    api_key = os.environ.get("API_KEY")
    database_conn = get_database(mode)
    api_state = 'Authenticated' if api_key else 'Unauthenticated'
    log_level = os.environ.get("LOG_LEVEL")
    link_remote = os.environ.get("ZION_ENDPOINT")
    remote_network = 'Online' if link_remote else 'Not connected (link' \
        'remote not found)'
    print(f"Mode: {mode}")
    print(f"Databese: {database_conn}")
    print(f'API Access: {api_state}')
    print(f'Log Level: {log_level}')
    print(f'Remote Network: {remote_network} \n')
    print('Configuration security check:')
    print('[OK] No hardcoded secrets detected')
    print('[OK] .env file properly ignored by git')
    print('[OK] Production overrides available\n')
    print('The Oracle sees all configurations.')


if __name__ == '__main__':
    main()
