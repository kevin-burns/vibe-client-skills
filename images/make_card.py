#!/usr/bin/env python3
"""Render images/social-preview.png from images/card.svg.tmpl.

The skill count is filled from SOURCES.json rather than typed, so the card cannot claim a
number the repo no longer has. GitHub's social card is uploaded by hand under the repository's
Settings > General; no API sets it, so rerun this and upload again after the count changes.

Usage: python3 images/make_card.py   (needs rsvg-convert: brew install librsvg)
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMPL = ROOT / "images" / "card.svg.tmpl"
SVG = ROOT / "images" / "card.svg"
PNG = ROOT / "images" / "social-preview.png"


def main() -> int:
    count = len(json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8")))
    svg = TMPL.read_text(encoding="utf-8").replace("{{COUNT}}", str(count))
    left = re.findall(r"\{\{[A-Z_]+\}\}", svg)
    if left:
        raise SystemExit(f"template placeholders with no value: {sorted(set(left))}")
    SVG.write_text(svg, encoding="utf-8")
    if not shutil.which("rsvg-convert"):
        print("wrote card.svg; rsvg-convert not on PATH, so no PNG (brew install librsvg)",
              file=sys.stderr)
        return 1
    subprocess.run(["rsvg-convert", "-w", "1280", "-h", "640", str(SVG), "-o", str(PNG)],
                   check=True)
    print(f"wrote {SVG.name} and {PNG.name} ({count} skills)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
