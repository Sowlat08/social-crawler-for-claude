"""Shows where crawls are saved, and which ones nobody has decided on yet.

--root  prints the folder everything is saved in, and creates it if needed.
--list  prints the crawl folders with no route yet, and those waiting for a choice.

The folder is Documents/social-crawler in the user's home folder. Set the
SOCIAL_CRAWLER_DIR environment variable to use a different one.

A folder is pending when it has items.md (the crawler's last file) and no
skill-status.json, or one stuck on "in-progress" for over 3 hours.
"""
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(os.environ.get("SOCIAL_CRAWLER_DIR")
            or Path.home() / "Documents" / "social-crawler").expanduser().resolve()
VIDEOS = ROOT / "videos"
STALE_SECONDS = 3 * 60 * 60


def is_waiting(folder):
    """The user was asked what to do with it and has not answered yet."""
    try:
        status = json.loads((folder / "skill-status.json").read_text(encoding="utf-8-sig"))
        return status.get("status") == "waiting-for-choice"
    except (ValueError, AttributeError, OSError):
        return False


def is_pending(folder):
    if not (folder / "items.md").is_file():
        return False
    status_file = folder / "skill-status.json"
    if not status_file.is_file():
        return True
    try:
        status = json.loads(status_file.read_text(encoding="utf-8-sig")).get("status")
    except (ValueError, AttributeError, OSError):
        return False  # unreadable: leave it alone rather than redo the work
    age = time.time() - status_file.stat().st_mtime
    return status == "in-progress" and age > STALE_SECONDS


def names(test):
    if not VIDEOS.is_dir():
        return []
    return sorted(f.name for f in VIDEOS.iterdir() if f.is_dir() and test(f))


def main():
    if "--root" in sys.argv:
        VIDEOS.mkdir(parents=True, exist_ok=True)
        print(ROOT.as_posix())
    elif "--list" in sys.argv:
        waiting = [n + " (waiting for the user's choice)" for n in names(is_waiting)]
        print("\n".join(names(is_pending) + waiting) or "No new crawl folders.")
    else:
        sys.exit("Use --root or --list.")


if __name__ == "__main__":
    main()
