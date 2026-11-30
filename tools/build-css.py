#!/usr/bin/env python3
"""Build the production stylesheet from the readable styles.css source.

Install development dependency: python -m pip install -r requirements-dev.txt
Run from the repository root: python tools/build-css.py
"""
from pathlib import Path
import rcssmin

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "styles.css"
target = ROOT / "styles.min.css"
css = source.read_text(encoding="utf-8")
target.write_text(rcssmin.cssmin(css).strip() + "\n", encoding="utf-8")
print(f"Built {target.name} from {source.name}")
