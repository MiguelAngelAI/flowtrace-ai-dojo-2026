"""Remove personal Office metadata, then verify native content and embedded captures."""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

pptx, captures = map(Path, sys.argv[1:])
ns = {
    "dc": "http://purl.org/dc/elements/1.1/",
    "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "ep": "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties",
}
with zipfile.ZipFile(pptx) as archive:
    files = {name: archive.read(name) for name in archive.namelist()}
def metadata_text(raw, local, prefix, value, create=False):
    # Preserve Office's namespace declarations and QName attribute values exactly.
    text = raw.decode("utf-8")
    pattern = rf"<(?:\w+:)?{local}(?:\s[^>]*)?>.*?</(?:\w+:)?{local}>|<(?:\w+:)?{local}(?:\s[^>]*)?/>"
    replacement = f'<{prefix}:{local} xmlns:{prefix}="{ns[prefix]}">{value}</{prefix}:{local}>'
    text, changed = re.subn(pattern, lambda _: replacement, text, flags=re.S)
    if create and not changed:
        position = text.rfind("</")
        text = text[:position] + replacement + text[position:]
    ET.fromstring(text)  # Validate well-formedness without reserializing.
    return text.encode("utf-8")

for key in ("dc:creator", "cp:lastModifiedBy"):
    prefix, local = key.split(":")
    files["docProps/core.xml"] = metadata_text(files["docProps/core.xml"], local, prefix, "FlowTrace project", True)
for local in ("Company", "Manager", "Template"):
    files["docProps/app.xml"] = metadata_text(files["docProps/app.xml"], local, "ep", "")
slides = sorted(name for name in files if re.fullmatch(r"ppt/slides/slide\d+\.xml", name))
notes = sorted(name for name in files if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", name))
assert len(slides) == len(notes) == 8
paragraphs = 0
for name in slides:
    text = [e.text for e in ET.fromstring(files[name]).findall(".//a:t", ns) if e.text]
    assert len(text) >= 3, name
    paragraphs += len(text)
for name, raw in files.items():
    if not name.endswith((".xml", ".rels")):
        continue
    text = raw.decode("utf-8")
    assert not re.search(r"(?i)[A-Z]:[\\/]+Users[\\/]", text), name
    if name.endswith(".rels"):
        assert 'TargetMode="External"' not in text, name
core = ET.fromstring(files["docProps/core.xml"])
assert all(core.find(key, ns).text == "FlowTrace project" for key in ("dc:creator", "cp:lastModifiedBy"))
app = ET.fromstring(files["docProps/app.xml"])
assert all(element.text in (None, "") for key in ("ep:Company", "ep:Manager", "ep:Template") if (element := app.find(key, ns)) is not None)
capture_names = ["d01-graph.png", "d01-understand.png", "d02-graph.png", "uncertainty.png"]
image_hashes = {hashlib.sha256(raw).hexdigest() for name, raw in files.items() if name.startswith("ppt/media/")}
capture_hashes = {name: hashlib.sha256((captures/name).read_bytes()).hexdigest() for name in capture_names}
assert set(capture_hashes.values()) <= image_hashes, "PowerPoint changed or failed to embed a source image"
with zipfile.ZipFile(pptx, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for name, raw in files.items():
        archive.writestr(name, raw)
result = {"slides": 8, "speaker_notes": 8, "editable_text_runs": paragraphs,
          "embedded_original_capture_sha256": capture_hashes, "external_links": 0,
          "personal_path_hits": 0, "author": "FlowTrace project"}
(pptx.parent / "package-verification.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
