# Burn assessment

Burn images → annotate regions → crop → train a **burn-stage classifier** (first / second / third degree).

**Labels:** `first_degree`, `second_degree`, `third_degree`

---

## One-time setup (you and anyone you share with)

```bash
cd burn_assessment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install labelme labelme-toolkit Pillow
```

---

## How **you** run and preprocess (full pipeline)

Do these steps **in order**.

### Step 0 — Raw data layout

Put original images in class folders (if not already there):

```
dataset/
  1/          ← images (folder name = your source grouping)
  2/
  ...
  6/
```

### Step 1 — Flatten images (preprocess)

Copy all images into one folder for easier annotation:

```bash
python flatten_dataset.py
```

**Output:** `dataset/flattened/` (one copy of each image).

### Step 2 — Annotate with LabelMe

```bash
labelme dataset/flattened --nodata
```

In the GUI:

1. **File → Open Dir** → `dataset/flattened`
2. **File → Change Output Dir** → `dataset/labels` (important: JSONs go here, not inside `flattened/`)
3. **Edit → Edit Label** → add: `first_degree`, `second_degree`, `third_degree`  
   (or load `dataset/predefined_classes.txt`)
4. Draw polygons (or rectangles) around each burn region.
5. Assign the correct stage label per region.
6. **Ctrl+S** to save, **D** for next image.

Repeat until the images you care about are annotated.  
Each image gets a JSON file like `dataset/labels/1.json` pointing at `../flattened/1.JPG`.

### Step 3 — Crop regions (preprocess for the classifier)

```bash
python crop_regions.py
```

**Output:**

```
dataset/crops/
  first_degree/     ← one .jpg per annotated region
  second_degree/
  third_degree/
```

This is your **training set**: each file is one region + label from the folder name.

### Step 4 — (Optional) Export VOC XML

Only if another tool needs Pascal VOC format:

```bash
python labelme_to_voc.py
```

**Output:** `dataset/voc_annotations/*.xml`

### Step 5 — Train the classifier (later)

Use `dataset/crops/` with any image classifier (PyTorch, Keras, etc.):

- 3 classes = folder names
- Split train/val (e.g. 80/20) before training
- At inference: crop a region → model → `first_degree` / `second_degree` / `third_degree`

See `NEXT_STEPS.md` for more detail.

---

## How **someone else** should run it

They receive the project **without** `.venv` (you zip or git without `.venv`).

1. **Setup** — same commands as [One-time setup](#one-time-setup-you-and-anyone-you-share-with) above.
2. **If they only annotate** — Steps 2 only (`labelme`), after you already ran Step 1 or they have `dataset/flattened/`.
3. **If they continue your work** — Steps 1 → 2 → 3 in order (flatten → annotate → crop).
4. **Read** — `ANNOTATION_STEPS_LABELME.md`, `NEXT_STEPS.md`.

They do **not** need to re-run flatten if `dataset/flattened/` and `dataset/labels/` are already in the zip.

---

## Quick reference

| Step | Command | Result |
|------|---------|--------|
| Flatten | `python flatten_dataset.py` | `dataset/flattened/` |
| Annotate | `labelme dataset/flattened --nodata` | `dataset/labels/*.json` |
| Crop | `python crop_regions.py` | `dataset/crops/<label>/` |
| VOC (optional) | `python labelme_to_voc.py` | `dataset/voc_annotations/` |

---

## Folder map

```
dataset/
  1/ … 6/           raw images (optional source)
  flattened/        all images in one place
  labels/           LabelMe JSON annotations
  crops/            cropped regions by burn stage (for ML)
  voc_annotations/  Pascal VOC XML (optional)
  predefined_classes.txt
```

---

## Troubleshooting

- **`crop_regions.py` skips images** — Check JSON `imagePath` (e.g. `../flattened/1.JPG`) and that the file exists under `dataset/flattened/`.
- **Huge JSON files** — Re-annotate with `labelme ... --nodata` or save with Output Dir = `dataset/labels` and no embedded image data.
- **Update dependencies** — After `pip install` new packages: `.venv/bin/pip freeze > requirements.txt`
