import json
import os
import sys
from typing import Literal, TypedDict


class FileMetadata(TypedDict):
    path: str
    type: Literal['folder', 'file']
    size: int


def main() -> None:
    with open('metadata.json') as f:
        data = json.load(f)
    metadata: list[FileMetadata] = data['metadata']

    entry_path = metadata[0]['path']
    pos = entry_path.rfind('/')
    prefix = entry_path[:pos + 1]

    for file_metadata in metadata:
        path = file_metadata['path']
        assert path.startswith(prefix)
        path = path.removeprefix(prefix)

        if file_metadata['type'] == 'folder':
            if not os.path.isdir(path):
                print(f'{path}: type mismatch (expected folder)', file=sys.stderr)
        elif file_metadata['type'] == 'file':
            if not os.path.isfile(path):
                print(f'{path}: type mismatch (expected file)', file=sys.stderr)
            else:
                expected_size = file_metadata['size']
                actual_size = os.path.getsize(path)
                if actual_size != expected_size:
                    print(f'{path}: size mismatch (expected {expected_size}, actual {actual_size})', file=sys.stderr)
        else:
            raise Exception(f"{path}: unknown type {file_metadata['type']}")
