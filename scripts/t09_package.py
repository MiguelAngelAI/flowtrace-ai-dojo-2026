"""Build a local reviewer package from one commit and reviewed synthetic assets.

No network, Git mutation, dependency copying or publication. Existing outputs
are rejected. Generated package files remain under ignored artifacts/t09/.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "8fd506fccaa617f0dd47f9db4d455c5e695f044d"
RECORDED = "ed232255f09da83f684c8803f4bb862816e4443a"


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_name(name: str) -> None:
    parts = PurePosixPath(name).parts
    if not parts or name.startswith("/") or "\\" in name or ":" in name or ".." in parts:
        raise ValueError("Unsafe package entry")


def check_text(name: str, data: bytes) -> None:
    if Path(name).suffix not in {".json", ".jsonl", ".md", ".txt", ".patch", ".py", ".ts", ".tsx", ".ps1", ".srt"}:
        return
    text = data.decode("utf-8-sig")
    # The only user-directory literal is an intentionally fictional traversal
    # rejection fixture retained in source/history, not an operator path.
    paths = re.findall(r"(?i)[A-Z]:[/\\]+Users[/\\]+[^\s/\\\"']+", text)
    if any(path != "C:/Users/private" for path in paths):
        raise ValueError("Personal path in " + name)
    for pattern in (
        r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})",
        r"AKIA[0-9A-Z]{16}",
        r"sk-(?:live-|proj-)?[A-Za-z0-9_-]{32,}",
    ):
        if re.search(pattern, text):
            raise ValueError("Credential pattern in " + name)


def build(ref: str, output: Path) -> dict:
    commit = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Expected full commit")
    subprocess.run(["git", "merge-base", "--is-ancestor", BASELINE, commit], cwd=ROOT, check=True)
    target = output.resolve()
    allowed = (ROOT / "artifacts/t09").resolve()
    if not target.is_relative_to(allowed) or target == allowed:
        raise ValueError("Output must be a new child of artifacts/t09")
    if target.exists() or target.with_suffix(".zip").exists():
        raise ValueError("Existing package; choose a new output")

    t07 = json.loads(git("show", commit + ":docs/evidence/T07_VERIFICATION.json"))
    for name, expected in t07["tested_source_sha256"].items():
        if sha(git("show", commit + ":" + name)) != expected:
            raise ValueError("Application changed since tested recording: " + name)
    t08 = json.loads(git("show", commit + ":docs/evidence/T08_VERIFICATION.json"))
    entries: dict[str, bytes] = {}
    with zipfile.ZipFile(io.BytesIO(git("archive", "--format=zip", commit))) as archive:
        if archive.testzip():
            raise ValueError("Source archive CRC failure")
        for member in archive.infolist():
            if member.is_dir():
                continue
            safe_name(member.filename)
            if any(part in {".git", ".venv", "node_modules", ".next", "artifacts", "backups", "raw_evidence"} for part in PurePosixPath(member.filename).parts):
                raise ValueError("Excluded source path " + member.filename)
            entries["source/" + member.filename] = archive.read(member)

    accepted = {
        "artifacts/t08/captures/final/run-1/": "evidence/rehearsal-1/",
        "artifacts/t08/captures/guarded/run-2/": "evidence/rehearsal-2/",
    }
    media = {
        "artifacts/t08/video/flowtrace-demo.mp4": "media/flowtrace-demo.mp4",
        "artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pptx": "media/FlowTrace-T08-Pitch.pptx",
        "artifacts/t08/deck/v5/FlowTrace-T08-Pitch.pdf": "media/FlowTrace-T08-Pitch.pdf",
    }
    for name, expected in t08["artifact_sha256"].items():
        destination = media.get(name)
        for prefix, package_prefix in accepted.items():
            if name.startswith(prefix):
                relative = name[len(prefix):]
                # Raw Playwright reports contain machine paths. Portable
                # browser/SDK summaries and actual synthetic execution suffice.
                if relative in {"playwright.json", "sdk-stdout.txt"}:
                    continue
                destination = package_prefix + relative
        if destination is None:
            continue
        data = (ROOT / name).read_bytes()
        if sha(data) != expected:
            raise ValueError("Accepted artifact changed: " + name)
        entries[destination] = data
    entries["media/subtitles.srt"] = git("show", commit + ":presentation/t08/video/subtitles.srt")
    verification_name = "source/docs/evidence/T09_VERIFICATION.json"
    if verification_name in entries:
        verified = json.loads(entries[verification_name])["clean_package"]
        for name, expected in verified["new_actual_screenshot_sha256"].items():
            data = (ROOT / name).read_bytes()
            if sha(data) != expected:
                raise ValueError("Package-smoke screenshot changed")
            entries["evidence/package-install/" + Path(name).name] = data
        run = verified["standalone_demo"]
        data = (ROOT / run["report"]).read_bytes()
        if sha(data) != run["sha256"]:
            raise ValueError("Package-smoke execution report changed")
        entries["evidence/package-install/run-report.json"] = data
    history = git("log", "--reverse", "--format=%H%x09%P%x09%aI%x09%an%x09%ae%x09%s", commit).decode()
    entries["history/commits.tsv"] = history.encode()
    entries["history/baseline-to-candidate.patch"] = git("diff", "--binary", BASELINE, commit)
    identity = {
        "source_commit": commit, "application_recording_commit": RECORDED,
        "starting_public_baseline": BASELINE,
        "assembled_at": datetime.now(timezone(timedelta(hours=-6))).isoformat(),
        "timezone": "America/Costa_Rica", "T07_source_hashes_verified": 86,
        "publication": "Not performed; local reviewer package only",
        "clearance": "Project license, narration/media rights, owner approvals and event form requirements remain subject to the T09 review.",
        "not_included": [".git", "private prototype", "backup bundles", "databases", "environment files", "tokens", "venv", "node_modules", ".next", "font binaries", "browser or FFmpeg binaries", "raw installation logs"],
    }
    entries["PACKAGE.json"] = (json.dumps(identity, indent=2) + "\n").encode()
    entries["README-FIRST.md"] = (
        "# FlowTrace reviewer package\n\n"
        "Local preparation only. Read source/docs/T09_SUBMISSION_READINESS.md and "
        "source/docs/T09_LICENSE_REVIEW.md before any redistribution.\n\n"
        "Application/setup: source/README.md. Run commands from source/. "
        "Install pinned dependencies separately; no environment or database is bundled.\n\n"
        "media/ contains the edited recorded demonstration and editable pitch. "
        "evidence/ contains two actual reset rehearsals and intentionally synthetic "
        "service observations. These are not production data or proof of a production fix.\n\n"
        "Source commit: " + commit + ". Recording: " + RECORDED + ".\n"
        "history/ preserves a readable event delta; original Git history stays in the repository. "
        "No private prototype or backup is included.\n"
    ).encode()
    inventory = []
    for name, data in sorted(entries.items()):
        safe_name(name)
        check_text(name, data)
        inventory.append({"path": name, "bytes": len(data), "sha256": sha(data)})
    entries["FILES.json"] = (json.dumps(inventory, indent=2) + "\n").encode()
    target.mkdir(parents=True, exist_ok=False)
    for name, data in entries.items():
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    zip_path = target.with_suffix(".zip")
    with zipfile.ZipFile(zip_path, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(entries.items()):
            archive.writestr(target.name + "/" + name, data)
    with zipfile.ZipFile(zip_path) as archive:
        if archive.testzip():
            raise ValueError("Package archive CRC failure")
        for name, data in entries.items():
            if archive.read(target.name + "/" + name) != data:
                raise ValueError("Package byte mismatch " + name)
    result = {**identity, "directory": target.relative_to(ROOT).as_posix(),
              "zip": zip_path.relative_to(ROOT).as_posix(), "files": len(entries),
              "source_files": sum(name.startswith("source/") for name in entries),
              "zip_bytes": zip_path.stat().st_size, "zip_sha256": sha(zip_path.read_bytes()),
              "all_entry_hashes_and_crc_verified": True}
    zip_path.with_suffix(".verification.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.ref, args.output), indent=2))
