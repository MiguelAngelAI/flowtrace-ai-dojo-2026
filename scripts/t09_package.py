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
import stat
import subprocess
import zipfile

from check_repository_docs import archive_records, check as check_documentation

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "8fd506fccaa617f0dd47f9db4d455c5e695f044d"
RECORDED = "ed232255f09da83f684c8803f4bb862816e4443a"
REVIEWED_MEDIA = {"media/flowtrace-demo.mp4", "media/FlowTrace-AI-Pitch.pptx",
                  "media/FlowTrace-AI-Pitch.pdf", "media/subtitles.srt"}


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_name(name: str) -> None:
    parts = PurePosixPath(name).parts
    if not parts or name.startswith("/") or "\\" in name or ":" in name or ".." in parts:
        raise ValueError("Unsafe package entry")


def check_text(name: str, data: bytes) -> None:
    if Path(name).suffix not in {".json", ".jsonl", ".md", ".txt", ".patch", ".py", ".ts", ".tsx", ".ps1", ".srt",
                                 ".tsv", ".mjs", ".cjs", ".toml", ".lock", ".css", ".html", ".svg", ".xml"} and Path(name).name != ".gitignore":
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


def reviewed_media(root: Path, assets: dict) -> dict[str, bytes]:
    """Read hash-reviewed media only from approved local release directories."""
    entries = {}
    allowed = tuple((root / name).resolve() for name in (
        "artifacts/t092/media", "artifacts/t093/video", "artifacts/t093/deck"))
    for destination, item in assets.items():
        if destination not in REVIEWED_MEDIA:
            raise ValueError("Unapproved media destination")
        safe_name(item["path"])
        path = root / item["path"]
        if not any(path.resolve().is_relative_to(directory) for directory in allowed):
            raise ValueError("Media source outside approved artifact directory")
        for part in (path, *path.parents):
            if part == root:
                break
            if part.is_symlink() or (part.exists() and getattr(part.lstat(), "st_file_attributes", 0)
                                    & stat.FILE_ATTRIBUTE_REPARSE_POINT):
                raise ValueError("Linked media source")
        data = path.read_bytes()
        if sha(data) != item["sha256"]:
            raise ValueError("Reviewed media hash mismatch")
        entries[destination] = data
    return entries


def build(ref: str, output: Path, media_manifest: str | None = None) -> dict:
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
    historical_docs = {}
    archive_name = "docs/archive/pre-t09.1.jsonl"
    archive_data = git("show", commit + ":" + archive_name)
    for record in map(json.loads, archive_data.decode("utf-8").splitlines()):
        historical_docs[record["path"]] = record
    updated_guidance = []
    for name, expected in t07["tested_source_sha256"].items():
        if sha(git("show", commit + ":" + name)) != expected:
            if name not in {"web/DESIGN.md", "web/PRODUCT.md"} or sha(historical_docs[name]["content_utf8"].encode("utf-8")) != expected:
                raise ValueError("Application changed since tested recording: " + name)
            updated_guidance.append(name)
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
    media_review = None
    if media_manifest:
        safe_name(media_manifest)
        media_review = json.loads(git("show", commit + ":" + media_manifest))
        if set(media_review["package_assets"]) != REVIEWED_MEDIA:
            raise ValueError("Incomplete reviewed media manifest")
        replacement = reviewed_media(ROOT, media_review["package_assets"])
        entries = {name: data for name, data in entries.items() if not name.startswith("media/")}
        entries.update(replacement)
    # Portable original T07 measurements supplement its unchanged manifest.
    # Raw JUnit/install logs can contain operator paths and stay local.
    for name, expected in t07["artifacts"].items():
        if Path(name).name not in {"performance.json", "render.json", "graph-200.png", "run-report.json"}:
            continue
        data = (ROOT / name).read_bytes()
        if sha(data) != expected:
            raise ValueError("T07 evidence changed: " + name)
        entries["evidence/release-t07/" + Path(name).name] = data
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
    regression_name = "source/docs/evidence/T09_2_REGRESSION.json"
    if media_review and regression_name in entries:
        regression = json.loads(entries[regression_name])
        evidence = dict(regression["authentic_Playwright_screenshots_sha256"])
        evidence.update({name: digest for name, digest in regression["new_raw_artifact_sha256"].items()
                         if Path(name).name in {"sdk-results.json", "run-report.json"}})
        for name, expected in evidence.items():
            safe_name(name)
            path = ROOT / name
            if not path.resolve().is_relative_to((ROOT / "artifacts/t092/validation").resolve()):
                raise ValueError("Unexpected T09.2 evidence path")
            data = path.read_bytes()
            if sha(data) != expected:
                raise ValueError("T09.2 evidence hash mismatch")
            entries["evidence/release-t092/" + path.name] = data
    history = git("log", "--reverse", "--format=%H%x09%P%x09%aI%x09%an%x09%ae%x09%s", commit).decode()
    entries["history/commits.tsv"] = history.encode()
    identity = {
        "source_commit": commit, "application_recording_commit": RECORDED,
        "starting_public_baseline": BASELINE,
        "assembled_at": datetime.now(timezone(timedelta(hours=-6))).isoformat(),
        "timezone": "America/Costa_Rica",
        "T07_current_source_hashes_verified": len(t07["tested_source_sha256"]) - len(updated_guidance),
        "T07_original_guidance_hashes_verified_in_archive": updated_guidance,
        "publication": "Not performed; local reviewer package only",
        "media_review": media_manifest,
        "narration": media_review["narration_status"] if media_review else "Original Microsoft Zira Desktop; public output rights unconfirmed",
        "clearance": "Distribution requires owner approval and review of the documented third-party/platform conditions; see source/THIRD_PARTY_NOTICES.md, the selected media review and source/docs/HACKATHON.md.",
        "not_included": [".git", "private prototype", "backup bundles", "databases", "environment files", "tokens", "venv", "node_modules", ".next", "font binaries", "browser or FFmpeg binaries", "raw installation logs"],
    }
    if media_review:
        identity["not_included"].extend(["temporary audio", "raw ElevenLabs responses", "intermediate renders", "original Zira and silent backup videos"])
    entries["PACKAGE.json"] = (json.dumps(identity, indent=2) + "\n").encode()
    entries["README-FIRST.md"] = (
        "# FlowTrace AI reviewer package\n\n"
        "Local preparation only. Read [release status](source/docs/HACKATHON.md) and "
        "[third-party decisions](source/THIRD_PARTY_NOTICES.md) before redistribution.\n\n"
        "Application/setup: [README](source/README.md). Run commands from source/. "
        "Install pinned dependencies separately; no environment or database is bundled.\n\n"
        "media/ contains the recorded demonstration and editable pitch. "
        "Check PACKAGE.json for the selected narration and media review before playback or distribution. "
        "evidence/ contains two actual reset rehearsals and intentionally synthetic "
        "service observations. These are not production data or proof of a production fix.\n\n"
        "Source commit: " + commit + ". Recording: " + RECORDED + ".\n"
        "history/ preserves full chronological commit identities; original Git history stays in the repository. "
        "source/docs/archive/pre-t09.1.jsonl preserves the exact original documentation. "
        "No private prototype or backup is included.\n"
    ).encode()
    required = {"media/flowtrace-demo.mp4", "media/FlowTrace-T08-Pitch.pptx",
                "media/FlowTrace-T08-Pitch.pdf", "media/subtitles.srt",
                "source/README.md", "source/PUBLIC_BASELINE.md",
                "source/docs/DEVELOPMENT.md", "source/docs/HACKATHON.md",
                "source/requirements-win-py312.lock", "source/web/package-lock.json",
                "source/docs/archive/pre-t09.1.jsonl", "source/docs/evidence/T09_1_VERIFICATION.json"}
    if media_review:
        required -= {"media/FlowTrace-T08-Pitch.pptx", "media/FlowTrace-T08-Pitch.pdf"}
        required |= REVIEWED_MEDIA | {"source/" + media_manifest}
    if required - entries.keys():
        raise ValueError("Missing required deliverables: " + ", ".join(sorted(required - entries.keys())))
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
    documentation = check_documentation(target / "source")
    archive_records(target / "source")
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
              "all_entry_hashes_and_crc_verified": True, "documentation": documentation}
    zip_path.with_suffix(".verification.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--media-manifest", help="Tracked JSON with reviewed release media hashes")
    args = parser.parse_args()
    print(json.dumps(build(args.ref, args.output, args.media_manifest), indent=2))
