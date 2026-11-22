"""Reviewer packages must use the exact reviewed local media."""
import hashlib
import importlib.util
from pathlib import Path

import pytest


@pytest.fixture
def packager(monkeypatch):
    scripts = Path(__file__).resolve().parents[1] / "scripts"
    monkeypatch.syspath_prepend(str(scripts))
    spec = importlib.util.spec_from_file_location("release_package", scripts / "t09_package.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def reviewed(tmp_path):
    path = tmp_path / "artifacts/t092/media/verified.mp4"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"reviewed synthetic artifact")
    item = {"path": path.relative_to(tmp_path).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return {"media/flowtrace-demo.mp4": item}


def test_reads_exact_reviewed_bytes(packager, reviewed, tmp_path):
    assert packager.reviewed_media(tmp_path, reviewed) == {
        "media/flowtrace-demo.mp4": b"reviewed synthetic artifact"}


def test_rejects_changed_media(packager, reviewed, tmp_path):
    (tmp_path / reviewed["media/flowtrace-demo.mp4"]["path"]).write_bytes(b"changed")
    with pytest.raises(ValueError, match="hash"):
        packager.reviewed_media(tmp_path, reviewed)


@pytest.mark.parametrize("source", ["../private.mp4", "artifacts/t092/../backup.mp4",
                                  "C:/private.mp4", "backend/private.mp4"])
def test_rejects_unapproved_source(packager, reviewed, tmp_path, source):
    reviewed["media/flowtrace-demo.mp4"]["path"] = source
    with pytest.raises(ValueError):
        packager.reviewed_media(tmp_path, reviewed)


@pytest.mark.parametrize("destination", ["../escaped.mp4", "source/.env", "media/key.txt"])
def test_rejects_unapproved_destination(packager, reviewed, tmp_path, destination):
    with pytest.raises(ValueError):
        packager.reviewed_media(tmp_path, {destination: next(iter(reviewed.values()))})


def test_rejects_symlink_source(packager, reviewed, tmp_path):
    original = tmp_path / reviewed["media/flowtrace-demo.mp4"]["path"]
    outside = tmp_path / "outside.mp4"
    outside.write_bytes(original.read_bytes())
    original.unlink()
    try:
        original.symlink_to(outside)
    except OSError:
        pytest.skip("This Windows account cannot create symbolic links")
    with pytest.raises(ValueError):
        packager.reviewed_media(tmp_path, reviewed)
