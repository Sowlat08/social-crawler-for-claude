"""Rename a crawl folder and update the paths saved in its meta.json.

Usage: python rename_crawl.py "<current folder>" "<new folder name>"
Prints the new path. Refuses to replace a folder that already exists.
"""
import json
import sys
from pathlib import Path


def swap(value, old, new):
    if isinstance(value, dict):
        return {k: swap(v, old, new) for k, v in value.items()}
    if isinstance(value, list):
        return [swap(v, old, new) for v in value]
    if isinstance(value, str):
        for a, b in ((str(old), str(new)), (old.as_posix(), new.as_posix())):
            if value == a or value.startswith((a + "\\", a + "/")):
                return b + value[len(a):]
    return value


def main():
    old = Path(sys.argv[1]).resolve()
    new = old.with_name(sys.argv[2])
    if new.name != sys.argv[2] or new.exists():
        sys.exit(f"Not renamed: {sys.argv[2]} already exists or is not a plain folder name.")
    meta = json.loads((old / "meta.json").read_text(encoding="utf-8"))
    old.rename(new)
    (new / "meta.json").write_text(
        json.dumps(swap(meta, old, new), indent=2, ensure_ascii=False), encoding="utf-8")
    print(new.as_posix())


if __name__ == "__main__":
    main()
