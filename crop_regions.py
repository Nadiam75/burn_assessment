#!/usr/bin/env python3
"""
Crop annotated regions from LabelMe JSONs and save by burn-stage label.

Use after annotating with LabelMe. Reads dataset/labels/*.json, loads the
referenced image, crops each shape's bounding box, and saves to
dataset/crops/{first_degree,second_degree,third_degree}/ for training a
burn-stage classifier.

Requires: pip install Pillow
"""
import json
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    raise SystemExit("Install Pillow: pip install Pillow")


def bbox_from_points(points):
    """Min/max x,y from list of [x,y] points."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def main():
    project_root = Path(__file__).resolve().parent
    labels_dir = project_root / "dataset" / "labels"
    crops_dir = project_root / "dataset" / "crops"
    # Resolve image path relative to each JSON file (e.g. ../flattened/1.JPG)
    for jpath in sorted(labels_dir.glob("*.json")):
        with open(jpath, encoding="utf-8") as f:
            data = json.load(f)
        image_path = (jpath.parent / data.get("imagePath", "")).resolve()
        if not image_path.exists():
            print("Skip (image not found):", image_path)
            continue
        img = Image.open(image_path).convert("RGB")
        w, h = img.size
        stem = jpath.stem
        for idx, shape in enumerate(data.get("shapes", [])):
            label = shape.get("label", "").strip()
            points = shape.get("points", [])
            if not label or not points:
                continue
            xmin, ymin, xmax, ymax = bbox_from_points(points)
            xmin = max(0, int(xmin))
            ymin = max(0, int(ymin))
            xmax = min(w, int(xmax) + 1)
            ymax = min(h, int(ymax) + 1)
            if xmax <= xmin or ymax <= ymin:
                continue
            crop = img.crop((xmin, ymin, xmax, ymax))
            out_dir = crops_dir / label
            out_dir.mkdir(parents=True, exist_ok=True)
            out_path = out_dir / f"{stem}_{idx}.jpg"
            crop.save(out_path, "JPEG", quality=95)
            print(out_path.relative_to(project_root))
    print("Done. Crops saved under dataset/crops/")


if __name__ == "__main__":
    main()
