#!/usr/bin/env python3

import argparse
import json
import os
import sys
import tomllib
import concurrent.futures

from typing import List, Optional, Set, Tuple
from io import BytesIO

from dataclasses import dataclass
from r2 import R2Client, HeadObject
from PIL import Image, ImageOps

# Load credentials from "credentials.json" in the form
# {
#   "R2_ACCESS_KEY_ID": "xxxxxx",
#   "R2_SECRET_ACCESS_KEY": "xxxxxxxxxxxxx",
#   "R2_ENDPOINT": "https://xxx.r2.cloudflarestorage.com"
# }
with open(os.path.join(os.path.dirname(__file__), 'credentials.json'), 'r') as credentials_file:
    credentials = json.load(credentials_file)

access_key = credentials['R2_ACCESS_KEY_ID']
secret_key = credentials['R2_SECRET_ACCESS_KEY']
endpoint = credentials['R2_ENDPOINT']

url_prefix = 'https://assets.borzoi.horse/'
bucket = 'assets-borzoi-horse'

thumbnail_sizes = [
    320,
    640,
    1080,
    1280,
]
thumbnail_prefix = "thumbnail/"

thumbnail_manifest = 'content/thumbnails.toml'


def is_image(head_object: HeadObject) -> bool:
    content_type = head_object.content_type()
    return content_type.startswith('image/')


def key_is_thumbnail(key: str) -> bool:
    return key.startswith(thumbnail_prefix)


def insert_size_into_key(key: str, size: int) -> str:
    components = key.split('/')
    file_name = components[-1].rsplit('.', maxsplit=1)
    file_name.insert(len(file_name) - 1, f'{size}w')
    file_name[-1] = 'webp'
    components[-1] = '.'.join(file_name)
    return '/'.join(components)


def thumbnail_key(key: str, size: int) -> List[str]:
    return f'{thumbnail_prefix}{size}w/{insert_size_into_key(key, size)}' 


def discover_missing_sizes(key: str, all_objects: Set[str]) -> List[int]:
    return [size for size in thumbnail_sizes if thumbnail_key(key, size) not in all_objects]


def put_thumbnail(client: R2Client, img: Image, image_key: str, size: int, all_objects):
    img = ImageOps.exif_transpose(img)

    img = ImageOps.contain(img, (size, size), method=Image.Resampling.BICUBIC)
    img = img.convert("RGB")

    img_io = BytesIO()
    img.save(img_io, 'webp')

    new_key = thumbnail_key(image_key, size)

    user_metadata = {'exclude-from-gallery': 'true'}
    client.put_object(bucket, new_key, img_io.getvalue(), user_metadata=user_metadata)


@dataclass
class DownscaleResult:
    key: str
    # (size, key) pairs for each thumbnail
    thumbnails: List[Tuple[int, str]]

    # this will be used by the templating code to look up the proper srcset
    def as_toml(self):
        srcset_string = ', '.join(f'{url_prefix}{key} {size}w' for (size, key) in self.thumbnails)
        return f'''\
[images."{url_prefix}{self.key}"]
srcset = "{srcset_string}"

'''


def maybe_downscale(key: str, all_objects: Set[str]):
    if key_is_thumbnail(key):
        return None

    client = R2Client(access_key=access_key, secret_key=secret_key, endpoint=endpoint)

    head_object = client.head_object(bucket, key)
    if not is_image(head_object):
        return None

    missing_sizes = discover_missing_sizes(key, all_objects);
    if missing_sizes:
        contents = client.get_object(bucket, key)
        io = BytesIO(contents)
        img = Image.open(io)

        for size in missing_sizes:
            put_thumbnail(client, img, key, size, all_objects)

    thumbnails = [(size, thumbnail_key(key, size)) for size in thumbnail_sizes]
    return DownscaleResult(key, thumbnails)


def generate_thumbnails(all_objects_in_prefix: Optional[str], no_manifest_output: bool):
    client = R2Client(access_key=access_key, secret_key=secret_key, endpoint=endpoint)
    all_objects = list(client.list_all_objects(bucket, prefix=''))

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(lambda key: maybe_downscale(key, set(all_objects)), all_objects_in_prefix)

    with open(thumbnail_manifest, 'w') as manifest:
        for result in results:
            if result:
                manifest.write(result.as_toml())


def delete_thumbnail(key):
    if not key_is_thumbnail(key):
        return None

    client = R2Client(access_key=access_key, secret_key=secret_key, endpoint=endpoint)
    client.delete_object(bucket, key)
    return key


def delete_thumbnails(all_objects_in_prefix: Optional[str]):
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(delete_thumbnail, all_objects_in_prefix)

    for key in results:
        if key is not None:
            print(f'deleted {key}')


def main(args: List[str]) -> None:

    parser = argparse.ArgumentParser()

    parser.add_argument('action', choices=['generate', 'delete'])
    parser.add_argument('--prefix', required=False)
    parser.add_argument('--no-manifest-output', type=bool, required=False, default=False)

    args = parser.parse_args(args)


    client = R2Client(access_key=access_key, secret_key=secret_key, endpoint=endpoint)
    all_objects_in_prefix = list(client.list_all_objects(bucket, prefix=args.prefix))

    if args.action =='generate':
        generate_thumbnails(all_objects_in_prefix, args.no_manifest_output)
    elif args.action == 'delete':
        delete_thumbnails(all_objects_in_prefix)
    else:
        print(f'invalid action specified: {args.action}')

if __name__ == '__main__':
    main(sys.argv[1:])