# Annotating the burn dataset with LabelImg

## 1. Install LabelImg

With your virtual environment activated:

```bash
source .venv/bin/activate   # macOS/Linux
pip install labelImg
```

Or install all project dependencies:

```bash
pip install -r requirements.txt
```

## 2. Load burn-stage classes

Labels are **burn stages**: first degree, second degree, third degree.

A predefined class file is in the project:

- **File:** `dataset/predefined_classes.txt`  
  Contains:
  ```
  first_degree
  second_degree
  third_degree
  ```

- In LabelImg: **Edit → Predefined classes** and load `dataset/predefined_classes.txt`.  
  You can then pick the stage from the list instead of typing.

## 3. Launch LabelImg

From the project root, with venv activated:

```bash
labelImg
```

A GUI window will open.

## 4. Choose image and output folders

1. **Open Dir** – Select the folder that contains your images, e.g.:
   - `dataset/flattened` (all images in one folder), or
   - `dataset/1`, `dataset/2`, … (one class folder at a time).
2. **Change Save Dir** – Select where to save annotation files (e.g. same folder as images, or a dedicated folder like `dataset/annotations`).  
   Annotations will be saved as one file per image (e.g. `image_name.xml` for Pascal VOC).

## 5. Choose annotation format

- **PascalVOC** – XML files (default). Good for many frameworks.
- **YOLO** – One `.txt` per image with `class_id x_center y_center width height` (normalized).  
  Switch via **View → Auto Save mode** and **View → default label save format** (or the format dropdown), depending on your LabelImg version.

## 6. Annotate images

1. **W** – Create a new bounding box (or use the “Create RectBox” button).
2. Draw a rectangle around the burn region.
3. Choose the burn stage: **first_degree**, **second_degree**, or **third_degree** (from the list if you loaded predefined classes).
4. **Ctrl + S** (or **Save**) – Save the current image’s annotations.
5. **D** – Next image. **A** – Previous image.
6. Repeat until all images in the folder are done.

Tip: Enable **View → Auto Save** so annotations are saved when you go to the next image.

## 7. Where annotations are saved

- **PascalVOC:** One `.xml` per image in the “Save Dir” you chose, with bounding box coordinates and class names.
- **YOLO:** One `.txt` per image; you may need to copy a `classes.txt` (class list) from LabelImg’s data folder for training.

## 8. Use annotations in training

- For PascalVOC: use the XMLs with frameworks that support VOC (e.g. TensorFlow Object Detection API, Detectron2, etc.).
- For YOLO: point your YOLO config/dataset to the images folder and the folder containing the `.txt` annotations. Use `dataset/predefined_classes.txt` as your `classes.txt` (class IDs: 0 = first_degree, 1 = second_degree, 2 = third_degree).

---

**Shortcut summary**

| Action           | Shortcut   |
|------------------|------------|
| Create box       | **W**      |
| Save             | **Ctrl+S** |
| Next image       | **D**      |
| Previous image   | **A**      |
| Delete box       | **Ctrl+D** |
