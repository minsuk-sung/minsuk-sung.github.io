#!/usr/bin/env python3
"""Render the CV page to assets/cv/*.pdf with headless Chromium.

Usage: python3 scripts/build_cv_pdf.py [--site https://minsuksung.com] [--chrome /path/to/chrome]
Run after the CV content has been deployed (or against a local `jekyll serve`), then commit the PDFs.
"""

import argparse
import shutil
import subprocess
from pathlib import Path

OUTPUTS = {"en": "assets/cv/minsuk-sung-cv.pdf", "ko": "assets/cv/minsuk-sung-cv-ko.pdf"}


def find_chrome(explicit):
    candidates = [explicit, shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]
    candidates += [str(p) for p in Path.home().glob(".cache/ms-playwright/chromium-*/chrome-linux*/chrome")]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return candidate
    raise SystemExit("No Chromium binary found; pass --chrome")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", default="https://minsuksung.com")
    parser.add_argument("--chrome")
    args = parser.parse_args()
    chrome = find_chrome(args.chrome)
    for language, output in OUTPUTS.items():
        Path(output).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=10000",
            "--no-pdf-header-footer", f"--print-to-pdf={Path(output).resolve()}",
            f"{args.site}/cv/?lang={language}",
        ], check=True, capture_output=True)
        print(f"{output}: {Path(output).stat().st_size} bytes")
