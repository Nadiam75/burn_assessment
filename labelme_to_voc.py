#!/usr/bin/env python3
"""Convert LabelMe JSON annotations to Pascal VOC XML (bounding boxes from polygons)."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path


def bbox_from_points(points):
    """Min/max x,y from list of [x,y] points."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def json_to_voc_xml(json_path, out_path, round_coords=True):
    """Convert one LabelMe JSON to one Pascal VOC XML file."""
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    h = data.get("imageHeight", 0)
    w = data.get("imageWidth", 0)
    image_path = data.get("imagePath", "")
    filename = Path(image_path).name

    root = ET.Element("annotation")
    ET.SubElement(root, "folder").text = "images"
    ET.SubElement(root, "filename").text = filename
    ET.SubElement(root, "path").text = str(Path(out_path).parent / filename)

    source = ET.SubElement(root, "source")
    ET.SubElement(source, "database").text = "Unknown"

    size = ET.SubElement(root, "size")
    ET.SubElement(size, "width").text = str(int(w))
    ET.SubElement(size, "height").text = str(int(h))
    ET.SubElement(size, "depth").text = "3"

    ET.SubElement(root, "segmented").text = "0"

    for shape in data.get("shapes", []):
        label = shape.get("label", "")
        points = shape.get("points", [])
        if not points or not label:
            continue
        xmin, ymin, xmax, ymax = bbox_from_points(points)
        if round_coords:
            xmin, ymin, xmax, ymax = int(round(xmin)), int(round(ymin)), int(round(xmax)), int(round(ymax))
        obj = ET.SubElement(root, "object")
        ET.SubElement(obj, "name").text = label
        ET.SubElement(obj, "pose").text = "Unspecified"
        ET.SubElement(obj, "truncated").text = "0"
        ET.SubElement(obj, "difficult").text = "0"
        bndbox = ET.SubElement(obj, "bndbox")
        ET.SubElement(bndbox, "xmin").text = str(xmin)
        ET.SubElement(bndbox, "ymin").text = str(ymin)
        ET.SubElement(bndbox, "xmax").text = str(xmax)
        ET.SubElement(bndbox, "ymax").text = str(ymax)

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True, default_namespace=None)


def main():
    labels_dir = Path(__file__).resolve().parent / "dataset" / "labels"
    out_dir = Path(__file__).resolve().parent / "dataset" / "voc_annotations"
    out_dir.mkdir(parents=True, exist_ok=True)

    for jpath in sorted(labels_dir.glob("*.json")):
        out_path = out_dir / (jpath.stem + ".xml")
        json_to_voc_xml(jpath, out_path)
        print(out_path.name)

    print("Done. VOC XMLs saved to:", out_dir)


if __name__ == "__main__":
    main()
