#!/usr/bin/env python3
"""Flatten dataset subdirs (1/, 2/, ...) into dataset/flattened/ with unique names."""
import os
import shutil
from pathlib import Path
import pandas as pd
dataset = Path(__file__).resolve().parent / "dataset"
flattened = dataset / "flattened"
flattened.mkdir(exist_ok=True)

SKIP_DIRS = {"flattened", "labels", "crops", "voc_annotations"}
for subdir in sorted(dataset.iterdir()):
    if subdir.is_dir() and subdir.name not in SKIP_DIRS:
        prefix = subdir.name
        for f in subdir.iterdir():
            if f.is_file():
                # Avoid overwrites: prefix with subdir name (e.g. 1_251.JPG)
                base = f.name
                if not base.startswith(prefix + "_"):
                    base = f"{base}"
                dest = flattened / base
                # Handle duplicate base names within same subdir
                n = 0
                stem, ext = os.path.splitext(base)
                while dest.exists() and dest.stat().st_size != f.stat().st_size:
                    n += 1
                    base = f"{stem}_{n}{ext}"
                    dest = flattened / base
                if not dest.exists():
                    shutil.copy2(f, dest)
                    print(dest.name)

print("Done. Flattened files are in:", flattened)
