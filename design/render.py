"""Render the profile README artwork from handbook.html with headless Chrome.

    python design/render.py

Set CHROME to a Chrome or Chromium executable if it is not in the default
Windows location. Images are written to assets/ at twice their CSS size.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
PAGE = (HERE / "handbook.html").as_uri()
CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
SCALE = 2

# Part ids in handbook.html are also the file names in assets/:
# cover, ach-<name> for each achievement and badge-<name>.


def chrome(*args):
    with tempfile.TemporaryDirectory() as profile:
        return subprocess.run(
            [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--default-background-color=00000000",
             f"--user-data-dir={profile}", "--virtual-time-budget=10000", *args],
            capture_output=True, text=True, encoding="utf-8", check=True,
        ).stdout


def main():
    dom = chrome("--dump-dom", "--window-size=1200,900", PAGE + "#measure")
    found = re.search(r'<pre id="sizes">(.*?)</pre>', dom)
    if not found:
        sys.exit("Could not measure the artwork: fonts or script did not load.")
    sizes = json.loads(found.group(1))
    ASSETS.mkdir(exist_ok=True)
    for part, (width, height) in sizes.items():
        if not width or not height:
            continue
        name = f"{part}.png"
        out = ASSETS / name
        chrome(f"--screenshot={out}", f"--window-size={width},{height}",
               f"--force-device-scale-factor={SCALE}", PAGE + "#" + part)
        print(f"{name}: {width}x{height} css px, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
