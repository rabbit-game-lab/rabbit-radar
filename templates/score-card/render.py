#!/usr/bin/env python3
"""Render the 1080x1350 AEO Score card to PNG.

Usage: python3 render.py data.json score.png

Fills {{PLACEHOLDERS}} in score-card.html from a JSON object and screenshots it
with headless Chrome/Chromium. Requires only a Chrome/Chromium binary on PATH.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RAW_KEYS = {"IS_RANGE", "A_MEASURED", "B_MEASURED", "C_MEASURED", "D_MEASURED", "E_MEASURED"}


def chrome_binary():
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("No Chrome/Chromium binary found on PATH")


def fill(template, data):
    def repl(m):
        key = m.group(1)
        if key not in data:
            raise KeyError(f"missing placeholder {key}")
        value = str(data[key])
        return value if key in RAW_KEYS else html.escape(value, quote=True)

    out = re.sub(r"\{\{([A-Z0-9_]+)\}\}", repl, template)
    # percentages must be numeric
    for pct in re.findall(r'style="width:([^%"]+)%"', out):
        float(pct)
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    template = open(os.path.join(HERE, "score-card.html"), encoding="utf-8").read()
    filled = fill(template, data)
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, "card.html")
        shutil.copy(os.path.join(HERE, "rabbit-orange.png"), tmp)
        open(page, "w", encoding="utf-8").write(filled)
        subprocess.run(
            [chrome_binary(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
             "--force-device-scale-factor=1", "--window-size=1080,1350",
             f"--screenshot={os.path.abspath(sys.argv[2])}", f"file://{page}"],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    print(f"wrote {sys.argv[2]}")


if __name__ == "__main__":
    main()
