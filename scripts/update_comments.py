#!/usr/bin/env python3

import json
import sys
import requests

from typing import List

COMMENTS_MANIFEST_URL = "https://borzoi-horse-comment-approval.suckyblowfish.workers.dev/manifest"
COMMENTS_JSON = "content/comments.json"

def main(args: List[str]) -> None:
    comments = json.loads(requests.get(COMMENTS_MANIFEST_URL).text)
    with open(COMMENTS_JSON, 'w') as comments_json:
        comments_json.write(json.dumps(comments, indent=2))
    

if __name__ == '__main__':
    main(sys.argv[1:])