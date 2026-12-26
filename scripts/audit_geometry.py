"""Report literal geometry duplicates for visual review; do not rename/delete icons."""
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
def canonical(element):
    # Include paint, fill-rule, transform and all other attributes in fingerprint.
    return (element.tag, tuple(sorted(element.attrib.items())),
            tuple(canonical(c) for c in element))

writer = csv.writer(sys.stdout)
writer.writerow(["style","group","name"])
for style in ("line","filled"):
    groups = defaultdict(list)
    for f in sorted((ROOT/style).glob("*.svg")):
        groups[canonical(ET.parse(f).getroot())].append(f.stem)
    duplicates = [names for names in groups.values() if len(names)>1]
    for i,names in enumerate(duplicates,1):
        for name in names:
            writer.writerow([style,i,name])
    print(f"{style}: {len(duplicates)} exact duplicate groups, {sum(len(n) for n in duplicates)} icons to review", file=sys.stderr)
