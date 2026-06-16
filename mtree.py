import sys

from urllib.parse import urlparse
from anyshare_unofficial import AnonymousClient

def octal_encode(s: str) -> str:
    result = []
    for b in s.encode('utf-8'):
        if 32 <= b <= 126 and b != ord('\\'):
            result.append(chr(b))
        else:
            result.append(f'\\{b:03o}')
    return ''.join(result)


def walk(client: AnonymousClient, entry_id: str, entry_path: str):
    contents = client.browse_folder(entry_id)
    for dir in contents.dirs:
        path = f'{entry_path}/{dir.name}'
        encoded_path = octal_encode(path)
        print(f'# {encoded_path}')
        print(f'{path} type=dir')
        walk(client, dir.id, path)
    for file in contents.files:
        path = f'{entry_path}/{file.name}'
        encoded_path = octal_encode(path)
        print(f'# {encoded_path}')
        print(f'{path} type=file')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f'Usage: {sys.argv[0]} <sharing_link> <password>')
        sys.exit(1)

    # https://stackoverflow.com/a/9626596/20025220
    base_url = '{0.scheme}://{0.netloc}'.format(urlparse(sys.argv[1]))

    client = AnonymousClient(
        sys.argv[1],
        base_url=base_url,
        password=sys.argv[2],
    )

    print('#mtree')
    entry = client.get_first_entry()
    walk(client, entry.id, ".")
