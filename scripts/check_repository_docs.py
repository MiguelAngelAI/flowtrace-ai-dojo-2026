"""Check current local Markdown links and the lossless pre-T09.1 archive.

Historical paths inside archive records are interpreted at their source commit,
not as live links. --history prints one original without changing the checkout.
Uses only the Python standard library; also works in an extracted source package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "883450550615b5e89bc431c2428c421bf1d057b3"
EXCLUDED = {".git", ".venv", "node_modules", ".next", "artifacts", "output",
            "__pycache__", ".pytest_cache", "build", "dist", "public"}


def archive_records(root: Path) -> dict[str, dict]:
    records = {}
    for line in (root / "docs/archive/pre-t09.1.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        name = record["path"]
        if name in records or record["source_commit"] != SOURCE:
            raise ValueError("Duplicate archive path or incorrect source: " + name)
        data = record["content_utf8"].encode("utf-8")
        if hashlib.sha256(data).hexdigest() != record["sha256"]:
            raise ValueError("Archive SHA-256 mismatch: " + name)
        blob = b"blob " + str(len(data)).encode() + b"\0" + data
        if hashlib.sha1(blob).hexdigest() != record["git_blob"]:
            raise ValueError("Archive Git blob mismatch: " + name)
        records[name] = record
    if len(records) != 53:
        raise ValueError("Expected 53 original Markdown records")
    return records


def markdown_files(root: Path) -> list[Path]:
    result = []
    for directory, folders, files in os.walk(root):
        folders[:] = [name for name in folders if name not in EXCLUDED and not name.startswith(".venv-")]
        result.extend(Path(directory) / name for name in files if name.lower().endswith(".md"))
    return sorted(result)


def anchors(text: str) -> set[str]:
    found = set()
    counts: dict[str, int] = {}
    for title in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        found.add(slug + ("-" + str(count) if count else ""))
    found.update(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', text))
    return found


def check(root: Path) -> dict:
    records = archive_records(root)
    files = markdown_files(root)
    checked = 0
    errors = []
    for path in files:
        body = path.read_text(encoding="utf-8-sig")
        body = re.sub(r"^```.*?^```\s*$", "", body, flags=re.M | re.S)
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", body):
            target = target.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            checked += 1
            if not destination.is_relative_to(root) or not destination.exists():
                errors.append(f"{path.relative_to(root)}: missing/outside target {target}")
            elif parsed.fragment and destination.suffix.lower() == ".md":
                if unquote(parsed.fragment) not in anchors(destination.read_text(encoding="utf-8-sig")):
                    errors.append(f"{path.relative_to(root)}: missing anchor {target}")
    if errors:
        raise ValueError("\n".join(errors))
    return {"status": "PASS", "markdown_count": len(files),
            "markdown": [p.relative_to(root).as_posix() for p in files],
            "local_links_checked": checked, "original_records_verified": len(records)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--history", help="Original path to print, for example docs/T07_RELEASE_READINESS.md")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.history:
        sys.stdout.buffer.write(archive_records(root)[args.history]["content_utf8"].encode("utf-8"))
    else:
        print(json.dumps(check(root), indent=2))
