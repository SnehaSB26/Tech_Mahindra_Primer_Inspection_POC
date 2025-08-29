
"""
===============================================================
YOLOv8 Classification Training Script
===============================================================

Functionality:
--------------
This script uses the Ultralytics YOLOv8 classification model (`yolov8n-cls.pt`)
to train on a custom image classification dataset.

Steps performed:
1. Loads a pretrained YOLOv8 classification model.
2. Trains the model using a specified dataset directory.
3. Training is configured with:
   - 50 epochs
   - Batch size of 16
   - Early stopping patience of 30 epochs (if no improvement)

Ensure the dataset directory is structured as:
dataset/
├── train/
│   ├── class_1/
│   ├── class_2/
│   └── ...
└── val/
    ├── class_1/
    ├── class_2/
    └── ...

Dependencies:
-------------
- Ultralytics YOLOv8 (`pip install ultralytics`)
"""

from ultralytics import YOLO

model = YOLO('yolov8n-cls.pt')
# model = YOLO('/home/eternal/sneha/ip_cluster_gurgoan/classification models/runs/classify/train2/weights/meter_switches_cls_v1.pt')


# Train the model
results = model.train(
    data='primer_var2_cls_v1_split',   # Path to your dataset
    epochs=300,                     
    batch=32,                     
    patience=25,
    imgsz=64              
)


