import sys

from urllib.parse import urlparse
from anyshare_unofficial import AnonymousClient
from anyshare_unofficial.models.fileobj import FolderItem, FileItem


def octal_encode(s: str) -> str:
    result = []
    for b in s.encode('utf-8'):
        if 32 <= b <= 126 and b != ord('\\'):
            result.append(chr(b))
        else:
            result.append(f'\\{b:03o}')
    return ''.join(result)


def print_entry(entry: FolderItem | FileItem, path: str, type: str):
    encoded_path = octal_encode(path)
    crtime = entry.created_at.timestamp()
    time = entry.modified_at.timestamp()
    cruname = entry.created_by.name if entry.created_by else ''
    uname = entry.modified_by.name if entry.modified_by else ''

    print(f'# {path}')
    print(f'{encoded_path} type={type} crtime={crtime:.9f} time={time:.9f} cruname={cruname} uname={uname} size={entry.size}')


def walk(client: AnonymousClient, entry_id: str, entry_path: str):
    contents = client.browse_folder(entry_id)
    for dir in contents.dirs:
        path = f'{entry_path}/{dir.name}'
        print_entry(dir, path, 'dir')
        print(dir, file=sys.stderr)
        walk(client, dir.id, path)
    for file in contents.files:
        path = f'{entry_path}/{file.name}'
        print_entry(file, path, 'file')
        print(file, file=sys.stderr)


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
