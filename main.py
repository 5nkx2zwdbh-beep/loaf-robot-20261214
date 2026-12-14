#!/usr/bin/env python3
"""Loaf achieved: flour-dusted robot hoists its first sourdough.

entry.png was generated whole with Nano Banana 3 and viewed
before entry: robot, flour and lopsided loaf read at a glance.
"""
import os
import shutil
from pathlib import Path

loaf_picture = Path(__file__).resolve().parent / "entry.png"
assert loaf_picture.exists(), "the robot picture must ship in the repo"
assert loaf_picture.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", "real PNG"
assert loaf_picture.stat().st_size > 100000, "full picture, no thumbnail"
kitchen_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
kitchen_out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(loaf_picture, kitchen_out / "entry.png")
# Revised compact: the picture is the entry, this ships it.
print(f"loaf hoisted overhead; robot proud, {loaf_picture.stat().st_size} bytes")
