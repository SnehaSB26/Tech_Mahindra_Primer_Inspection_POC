
"""
This script uses the Ultralytics YOLO library to train a YOLOv8 model.

- Loads a pre-trained YOLOv8 nano model ('yolov8n.pt').
- Trains the model on a custom dataset specified in 'data.yaml'.
- Training runs for up to 200 epochs with a batch size of 16.
- The input image size is set to 640x640 pixels.
- Training will stop early if the validation loss does not improve for 30 epochs (patience).

This is a simple setup for training an object detection model using YOLOv8.
"""

from ultralytics import YOLO
#from ultralytics.nn.tasks import DetectionModel
#mport torch

model = YOLO("yolov8n-obb.pt")  


model.train(
    data="data.yaml", 
    epochs=300,         
    batch=32,
    imgsz=640,
    patience=30,
    task="obb"
    )
