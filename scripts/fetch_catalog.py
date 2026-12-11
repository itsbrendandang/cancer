#!/usr/bin/env python3
"""Download the public cancer model catalog, media recipe index and SOP PDFs.

Source URLs come from .env (git-ignored); see .env.example. Files are saved
under neutral names in data/public/catalog/ and column headers are normalized.

Usage: python scripts/fetch_catalog.py
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "public" / "catalog"

# Source file key -> saved name. Keys are matched after stripping any program prefix.
NAMES = {
    "verified_models": "verified_models.tsv",
    "media_recipes": "media_recipes.csv",
    "publications": "publications.tsv",
}

# Header rewrites for the verified models table (regex -> replacement).
HEADER_RULES = [
    (r"^Internal \w+ ID$", "Internal Model ID"),
    (r"^\w+ Publication ID, if applicable$", "Published Model Name, if applicable"),
    (r"^(WGS/WES|RNAseq) data available at \w+\?$", r"\1 data available?"),
]


def rename(col: str) -> str:
    for pat, rep in HEADER_RULES:
        col = re.sub(pat, rep, col)
    return col


def load_env() -> dict[str, str]:
    env = dict(os.environ)
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip())
    return env


def get(base: str, path: str) -> bytes | None:
    try:
        with urllib.request.urlopen(base + urllib.parse.quote(path), timeout=60) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        print(f"skip {path}: HTTP {e.code}")
        return None
    if b'<div id="app">' in data[:4000]:
        print(f"skip {path}: not found (site fallback page)")
        return None
    return data


def normalize_headers(data: bytes, sep: str) -> bytes:
    text = data.decode("utf-8", errors="replace")
    head, _, rest = text.partition("\n")
    cols = [rename(c.strip().strip('"')) for c in head.split(sep)]
    return (sep.join(cols) + "\n" + rest).encode()


def main() -> None:
    env = load_env()
    base, index_path = env.get("CATALOG_BASE_URL"), env.get("CATALOG_INDEX_PATH")
    if not base or not index_path:
        sys.exit("set CATALOG_BASE_URL and CATALOG_INDEX_PATH in .env (see .env.example)")
    OUT.mkdir(parents=True, exist_ok=True)
    raw = get(base, index_path)
    if raw is None:
        sys.exit("catalog index not reachable")
    meta = {}
    for entry in json.loads(raw):
        key = re.sub(r"^[a-z]+_(?=verified|media|publications)", "", entry["fileName"])
        if key not in NAMES:
            continue
        data = get(base, entry["filePath"])
        if data is None:
            continue
        name = NAMES[key]
        if name == "verified_models.tsv":
            data = normalize_headers(data, "\t")
            meta["catalog_updated"] = entry.get("dateUpdated", "")
        (OUT / name).write_bytes(data)
        print(f"saved data/public/catalog/{name} ({len(data):,} bytes)")
    for path in filter(None, env.get("CATALOG_SOP_PATHS", "").split("|")):
        data = get(base, path)
        if data:
            dest = OUT / "sops" / pathlib.Path(path).name
            dest.parent.mkdir(exist_ok=True)
            dest.write_bytes(data)
            print(f"saved data/public/catalog/sops/{dest.name}")
    (OUT / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")


if __name__ == "__main__":
    main()
