"""Verify public download URLs against the manifest without saving mod files."""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
files = json.loads((ROOT / "modrinth.index.json").read_text(encoding="utf-8"))["files"]

def verify(entry):
    sha1, sha512, size = hashlib.sha1(), hashlib.sha512(), 0
    req = Request(entry["downloads"][0], headers={"User-Agent": "Aventura26.3Pack/1.0"})
    with urlopen(req, timeout=60) as response:
        while block := response.read(1024 * 1024):
            size += len(block)
            sha1.update(block)
            sha512.update(block)
    if size != entry["fileSize"] or sha1.hexdigest() != entry["hashes"]["sha1"] or sha512.hexdigest() != entry["hashes"]["sha512"]:
        raise ValueError(f"Download mismatch: {entry['path']}")
    return entry["path"]

with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    for path in pool.map(verify, files):
        print("OK", path)
print(f"Verified {len(files)} public downloads")
