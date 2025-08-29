
"""
===============================================================
Dataset Split Script for Classification Tasks
===============================================================

Functionality:
--------------
This script splits a classification dataset into training and validation sets.

Steps performed:
1. Iterates through each class folder in the source dataset directory.
2. Randomly shuffles the images within each class.
3. Splits the images based on a specified split ratio (default is 80% train / 20% val).
4. Copies the images into the respective `train/` and `val/` folders in the destination directory,
   preserving the class subfolder structure.

Expected directory structure:
source_dir/
├── class_1/
│   ├── img1.jpg
│   ├── ...
├── class_2/
│   ├── img1.jpg
│   ├── ...
...

Resulting directory structure:
dest_dir/
├── train/
│   ├── class_1/
│   ├── class_2/
├── val/
│   ├── class_1/
│   ├── class_2/

Dependencies:
-------------
- Python standard libraries: os, shutil, random
"""

import os
import shutil
import random

def split_dataset(source_dir, dest_dir, split_ratio=0.8):
    # Get class folders
    classes = [d for d in os.listdir(source_dir) if os.path.isdir(os.path.join(source_dir, d))]

    for cls in classes:
        cls_path = os.path.join(source_dir, cls)
        images = os.listdir(cls_path)
        random.shuffle(images)

        split_index = int(len(images) * split_ratio)
        train_images = images[:split_index]
        val_images = images[split_index:]

        for phase, image_list in zip(['train', 'val'], [train_images, val_images]):
            phase_dir = os.path.join(dest_dir, phase, cls)
            os.makedirs(phase_dir, exist_ok=True)

            for img in image_list:
                src_path = os.path.join(cls_path, img)
                dst_path = os.path.join(phase_dir, img)
                shutil.copy2(src_path, dst_path)

    print("Dataset split completed.")

# Example usage:
source_folder = 'primer_var2_cls_v1'       # Replace with your actual dataset folder path
destination_folder = 'primer_var2_cls_v1_split'   # Destination to store train/val split
split_dataset(source_folder, destination_folder, split_ratio=0.8)
