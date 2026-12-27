#!/usr/bin/env python3
import json, re, sys
from pathlib import Path
lines = Path('graph/items.jsonl').read_text(encoding='utf-8').splitlines()
ids = set()
for i, line in enumerate(lines, 1):
    obj = json.loads(line)
    assert obj['id'] not in ids, f'duplicate id {obj["id"]}'
    ids.add(obj['id'])
    assert obj['link'].startswith('https://'), f'non-https link at line {i}'
    assert '\u2014' not in line and '\u2013' not in line, f'em/en dash at line {i}'
    assert not re.search(r'/home/[a-z0-9_-]+/|tl_live_|sk_live_|ghp_', line), f'leak at line {i}'
print(f'VERIFIED {len(ids)} unique public Intel bits')
