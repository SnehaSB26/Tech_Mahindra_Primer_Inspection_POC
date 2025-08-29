import os
import torch
from ultralytics import YOLO

def main():
    # ==============================
    # ✅ GPU check and model loading
    # ==============================
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Using device: {device}")

    # Load classification model
    model = YOLO('yolov8n-cls.pt')  # replace with your desired YOLO classification model

    # ==============================
    # ✅ Training Configuration
    # ==============================
    data_dir = '/home/eternal/sneha/sealant/sealant_boxes_split'  # your dataset folder (must contain subfolders per class)

    model.train(
        data=data_dir,
        epochs=300,
        imgsz=64,
        # project='20250520_ac_control',
        # name='model_classification_ac_control',
        # val=True,
        patience=20,
        flipud=0.2,
        fliplr=0.2,
        hsv_h=0.35,
        hsv_s=0.8,
        hsv_v=0.8,
        batch=4
    )

    # Clear GPU cache
    torch.cuda.empty_cache()

# ✅ Windows-safe multiprocessing entry point
if __name__ == "__main__":
    main()
