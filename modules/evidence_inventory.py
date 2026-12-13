import argparse
import hashlib
import json
from pathlib import Path

def inventory(folder):
    records = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and not path.is_symlink():
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(65536), b""):
                    digest.update(chunk)
            records.append({"file": path.relative_to(folder).as_posix(), "sha256": digest.hexdigest(), "bytes": path.stat().st_size})
    return records

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inventory collected evidence")
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Evidence folder does not exist")
    print(json.dumps(inventory(args.folder), indent=2))
