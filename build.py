"""Build a small, deterministic .mrpack from the pinned manifest and overrides."""
from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
index_path = ROOT / "modrinth.index.json"
index = json.loads(index_path.read_text(encoding="utf-8"))
assert index["formatVersion"] == 1 and index["game"] == "minecraft"
seen = set()
for entry in index["files"]:
    path = PurePosixPath(entry["path"])
    if path.is_absolute() or ".." in path.parts or path.parts[0] != "mods":
        raise ValueError(f"Unsafe mod path: {path}")
    if str(path) in seen or not entry.get("downloads") or entry["fileSize"] <= 0:
        raise ValueError(f"Duplicate or incomplete entry: {path}")
    if len(entry["hashes"]["sha1"]) != 40 or len(entry["hashes"]["sha512"]) != 128:
        raise ValueError(f"Invalid hashes: {path}")
    seen.add(str(path))

out_dir = ROOT / "dist"
out_dir.mkdir(exist_ok=True)
output = out_dir / "aventura-26.3-public5.mrpack"
with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
    inputs = [("modrinth.index.json", index_path)]
    inputs += [(p.relative_to(ROOT).as_posix(), p) for p in (ROOT / "overrides").rglob("*") if p.is_file()]
    for name, source in sorted(inputs):
        info = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        archive.writestr(info, source.read_bytes())
print(f"Built {output} with {len(seen)} pinned mods")
