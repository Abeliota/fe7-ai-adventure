#!/usr/bin/env python3
"""Install prebuilt wheels into tools/pylibs without pip's temp-dir cleanup.

Our sandbox gives the bundled Python an awkward TEMP directory; pip's unpack
step hit permission errors there. This tiny downloader fetches the matching
wheel straight from PyPI and unzips it into the project-local library folder.
"""
from __future__ import annotations

import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "tools" / "pylibs"
WHEELS = ROOT / "tools" / "wheels"


def choose_wheel(files):
    cands = []
    for f in files:
        name = f["filename"]
        if not name.endswith(".whl"):
            continue
        low = name.lower()
        if "win_amd64" not in low and "none-any" not in low:
            continue
        if "cp312" in low or "abi3" in low or "py3-none-any" in low or "py2.py3-none-any" in low:
            cands.append(f)
    # Prefer cp312 exact, then abi3, then pure-python.
    def score(f):
        n = f["filename"].lower()
        return (2 if "cp312" in n else 1 if "abi3" in n else 0, -f.get("size", 0))
    return max(cands, key=score) if cands else None


def main(pkgs):
    LIBS.mkdir(parents=True, exist_ok=True)
    WHEELS.mkdir(parents=True, exist_ok=True)
    for pkg in pkgs:
        meta = json.load(urllib.request.urlopen(f"https://pypi.org/pypi/{pkg}/json", timeout=60))
        ver = meta["info"]["version"]
        files = meta["releases"][ver]
        f = choose_wheel(files)
        if not f:
            print(f"!! no matching wheel for {pkg} {ver}")
            continue
        dest = WHEELS / f["filename"]
        if not dest.exists():
            print(f"downloading {f['filename']} ({f['size'] / 1e6:.1f} MB)...", flush=True)
            data = urllib.request.urlopen(f["url"], timeout=180).read()
            dest.write_bytes(data)
        else:
            print(f"cached {dest.name}")
        with zipfile.ZipFile(dest) as z:
            z.extractall(LIBS)
        print(f"installed {pkg} {ver} -> {LIBS}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["zstandard"])
