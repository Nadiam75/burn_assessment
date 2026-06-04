# Next steps: crops → burn-stage classifier

You can **annotate now** with LabelMe and **handle cropping and the classifier later**. This file is for when you're ready.

---

## Your pipeline

1. **Annotate** (now) – LabelMe: draw regions, label as `first_degree`, `second_degree`, `third_degree`. Save JSON in `dataset/labels/`.
2. **Crop regions** (later) – From each JSON, crop each annotated region (using bounding box of the polygon). Save crops with their label.
3. **Train / run classifier** (later) – Train a model that takes one crop and predicts burn stage (3 classes). At inference, feed each crop and get first/second/third degree.

---

## Step 2: Crop regions from LabelMe JSON

Use the script:

```bash
python crop_regions.py
```

- **Input:** `dataset/labels/*.json` and the images (path in each JSON, e.g. `../flattened/1.JPG`).
- **Output:** `dataset/crops/` with subfolders `first_degree/`, `second_degree/`, `third_degree/`. Each crop is saved as `<image_stem>_<region_index>.jpg` in the folder of its label.

That gives you a **classification dataset**: one image per crop, folder name = class. You can then train a classifier (e.g. CNN) on these crops.

---

## Step 3: Burn-stage classifier

- **Input:** One cropped region (image).
- **Output:** Class: first_degree, second_degree, or third_degree.

Options:

- Train a small CNN (e.g. ResNet, EfficientNet) on `dataset/crops/` (train/val split by folder).
- Or use a pretrained model and fine-tune the head for 3 classes.

You can add a separate script or notebook for training and inference when you get there.

---

## Summary

| Phase   | What you do |
|--------|-------------|
| **Now** | Annotate in LabelMe; save JSONs in `dataset/labels/`. |
| **Later** | Run `python crop_regions.py` → get `dataset/crops/{first,second,third}_degree/`. |
| **Then** | Train a classifier on crops; at inference, crop regions (e.g. from new images or from detection), feed each crop to the model, get burn stage. |

You can study this file and the scripts when you're ready to do cropping and training.
