"""Build or verify the public guide index offline with Python 3."""

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog.json"


def generate():
    skills = []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir() or folder.is_symlink():
            raise ValueError(f"Unexpected entry in skills: {folder.name}")
        entry = folder / "SKILL.md"
        hashes = {}
        for path in sorted(folder.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Symlink not supported: {path.name}")
            if path.is_dir():
                continue
            if path.suffix not in {".md", ".json", ".yaml"}:
                raise ValueError(f"Unexpected file: {path.name}")
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
            hashes[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        header, separator, _ = entry.read_text(encoding="utf-8").partition("\n---\n")
        version = re.search(r'^  version: "([0-9]+\.[0-9]+\.[0-9]+)"$', header, re.M)
        if not (separator and version and f"name: {folder.name}" in header.splitlines()):
            raise ValueError(f"Check skill name and metadata.version in {entry}")
        skills.append({
            "name": folder.name,
            "version": version.group(1),
            "entry": entry.relative_to(ROOT).as_posix(),
            "sha256": hashes,
        })
    if not skills:
        raise ValueError("No skills found")
    return {"schema_version": 1, "skills": skills}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Replace the local index")
    args = parser.parse_args()
    catalog = generate()
    if args.write:
        CATALOG.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    elif json.loads(CATALOG.read_text(encoding="utf-8")) != catalog:
        parser.error("catalog.json is out of date")
    print(f"OK: {len(catalog['skills'])} skill(s)")
