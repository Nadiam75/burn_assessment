# Annotating the burn dataset with LabelMe

LabelMe is an image annotation tool that supports **polygons**, **rectangles**, **circles**, **lines**, and **points**. Annotations are saved as **JSON** (one file per image). You can later export to VOC or YOLO with the labelme toolkit.

**Labels (burn stages):** `first_degree`, `second_degree`, `third_degree`

---

## 1. Install LabelMe

pip install labelme
```

Or add `labelme` to `requirements.txt` and run:

```bash
pip install -r requirements.txt
```

---

## 2. Launch LabelMe


```bash
labelme
```

Or open a specific image folder directly (images + output will be in that folder):

```bash
labelme dataset/flattened
```

To avoid embedding image data in JSON (keeps files small; image path is stored instead):

```bash
labelme dataset/flattened --nodata
```

A GUI window will open.

---

## 3. Open your image folder

1. **File → Open Dir** (or **Ctrl+U**)  
   Select the folder with your images, e.g.:
   - `dataset/flattened` (all images), or

2. **File → Change Output Dir** (optional)  
   Choose where to save JSON files. If you don’t set this, they are saved next to each image in the same folder.

---

## 4. Set your labels (burn stages)

1. **Edit → Create Polygons** (or **Edit → Edit Label**) to manage the label list.
2. Add your three burn stages:
   - `first_degree`
   - `second_degree`
   - `third_degree`

You can also load labels from a file if your LabelMe version supports it, or type the label when prompted after drawing a shape.

**Tip:** You can copy the contents of `dataset/predefined_classes.txt` (one label per line) and paste into LabelMe’s label list if the UI allows it.

---

## 5. Draw shapes and annotate

1. **Create Polygons** (default) – Click to add polygon points; **Enter** to close the shape. Use this for irregular burn regions.
2. **Create Rectangle** – Draw a bounding box (similar to LabelImg). Use **Edit** menu or toolbar if available.
3. After drawing, choose or enter the label: **first_degree**, **second_degree**, or **third_degree**.
4. **Ctrl+S** (or **File → Save**) – Save the current image’s annotation (creates a `.json` next to the image or in Output Dir).
5. **D** – Next image. **A** – Previous image.
6. Repeat for all images.

**Useful shortcuts:**

| Action           | Shortcut   |
|------------------|------------|
| Open Dir         | **Ctrl+U** |
| Save             | **Ctrl+S** |
| Next image       | **D**      |
| Previous image   | **A**      |
| Create polygon  | (toolbar / Edit menu) |
| Edit labels      | **Edit → Edit Label** |

---

## 6. Output format

- **One JSON file per image** (e.g. `image_name.jpg` → `image_name.json`).
- Each JSON contains:
  - Image path or embedded image data (unless you used `--nodata`).
  - List of shapes (polygon, rectangle, etc.) with coordinates and `label` (e.g. `first_degree`, `second_degree`, `third_degree`).

---

## 7. Export to Pascal VOC (optional)

The free **labelme-toolkit** does **not** include `export-to-voc` (that’s in Toolkit Pro). Use the project script instead:

```bash
python labelme_to_voc.py
```

This reads all JSON files in `dataset/labels/` and writes Pascal VOC XML files to `dataset/voc_annotations/`. Each polygon is converted to its bounding box (xmin, ymin, xmax, ymax) with the same label (first_degree, second_degree, third_degree).

---

## 8. Summary

| Step | Action |
|------|--------|
| 1 | `pip install labelme` |
| 2 | `labelme dataset/flattened --nodata` (or `labelme` then Open Dir) |
| 3 | **File → Open Dir** → select image folder |
| 4 | **File → Change Output Dir** (optional) |
| 5 | **Edit → Edit Label** → add `first_degree`, `second_degree`, `third_degree` |
| 6 | Draw polygons or rectangles around burn regions, assign label, **Ctrl+S**, then **D** for next image |

Your predefined labels are in `dataset/predefined_classes.txt` (first_degree, second_degree, third_degree). Use them when setting the label list in LabelMe.
