import os
from pathlib import Path

import requests

INPUT = Path('entrada')
NEXT = os.environ.get('NEXT', None)

def main():
    for path in sorted(INPUT.iterdir()):
        if not path.is_file():
            continue
        response = requests.post(
            f'http://{NEXT}/pipeline',
            params={'name': path.name},
            data=path.read_bytes()
        )
        print(f'{path.name}: {response.status_code}', flush=True)

        if not response.ok:
            print(f'{response.text}', flush=True)

if __name__ == '__main__':
    main()