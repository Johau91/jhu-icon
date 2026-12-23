"""Check every SVG in line/ and filled/. Needs only Python 3.9+.

Run: python3 scripts/check_icons.py
"""
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"
SHAPES = {"svg", "g", "path", "circle", "rect", "ellipse", "line", "polyline", "polygon"}
PAINT = {"line": ("none", "currentColor"), "filled": ("currentColor", "none")}
errors = []
names = {}

for style, paint in PAINT.items():
    files = sorted((ROOT / style).iterdir())
    names[style] = {f.stem for f in files}
    for file in files:
        where = f"{style}/{file.name}"
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.svg", file.name):
            errors.append(f"{where}: use lowercase words joined by hyphens")
            continue
        source = file.read_text(encoding="utf-8")
        # Icons need no DTD, so entity tricks are refused before parsing.
        if "<!" in source or "<?" in source:
            errors.append(f"{where}: comments, DTDs and processing instructions are not allowed")
            continue
        try:
            root = ET.fromstring(source)
        except ET.ParseError as error:
            errors.append(f"{where}: invalid XML ({error})")
            continue
        size = (root.get("width"), root.get("height"), root.get("viewBox"))
        if size != ("24", "24", "0 0 24 24"):
            errors.append(f"{where}: size must be 24 x 24, found {size}")
        if (root.get("fill"), root.get("stroke")) != paint:
            errors.append(f"{where}: root fill and stroke must be {paint}")
        if style == "line" and root.get("stroke-width") != "1.75":
            errors.append(f"{where}: stroke-width must be 1.75")
        if len(root) == 0:
            errors.append(f"{where}: the icon is empty")
        for node in root.iter():
            if node.tag.removeprefix(NS) not in SHAPES or not node.tag.startswith(NS):
                errors.append(f"{where}: <{node.tag}> is not allowed")
            for key, value in node.attrib.items():
                if key in {"fill", "stroke"} and value not in {"none", "currentColor"}:
                    errors.append(f"{where}: {key} must be currentColor or none, found {value}")
                if key.lower().startswith("on") or "href" in key.lower() or key == "style" or "url(" in value:
                    errors.append(f"{where}: attribute {key} is not allowed")

for name in sorted(names["line"] ^ names["filled"]):
    errors.append(f"{name}: must exist in both line/ and filled/")

# The numbers in the READMEs must match the files.
count = len(names["line"])
for readme in ("README.md", "README.ko.md"):
    text = (ROOT / readme).read_text(encoding="utf-8")
    for number in (f"{count:,}", f"{count * 2:,}"):
        if number not in text:
            errors.append(f"{readme}: icon counts are out of date, expected {number}")

if errors:
    print("\n".join(errors[:50]))
    sys.exit(f"{len(errors)} problems found")
print(f"OK: {count:,} icons, {count * 2:,} SVG files")
